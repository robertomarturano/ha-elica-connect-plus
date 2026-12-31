# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Base of every entity."""

import time
from collections.abc import Awaitable, Callable

from homeassistant.core import Context
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_DEVICE_NAME, DOMAIN, MANUFACTURER
from .coordinator import ElicaCoordinator
from .elica_api import (
    Code,
    CommandAnswer,
    ElicaAuthError,
    ElicaError,
    ElicaResponseError,
    is_auto,
)
from .localization import localized_key
from .pending import Command

# The cloud refuses with this status a command for a hood that it does not reach.
HOOD_NOT_REACHED = 422


class ElicaEntity(CoordinatorEntity[ElicaCoordinator]):
    """Entity of a hood, identified by a suffix that never changes."""

    _attr_has_entity_name = True
    # False for what the cloud knows also without the hood.
    _needs_hood = True

    def __init__(self, coordinator: ElicaCoordinator, key: str) -> None:
        super().__init__(coordinator)
        hood = coordinator.hood
        self._attr_translation_key = localized_key(key, coordinator.config_entry.options)
        self._attr_unique_id = f"{coordinator.device_id}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, coordinator.device_id)},
            name=coordinator.config_entry.data[CONF_DEVICE_NAME],
            manufacturer=MANUFACTURER,
            model="Elica Connect hood",
            model_id=hood.product_code,
            sw_version=hood.firmware,
            serial_number=hood.serial_number,
        )

    @property
    def available(self) -> bool:
        """The cloud answers and, where needed, reaches the hood."""
        coordinator = self.coordinator
        lost = coordinator.hood_connected is False or not coordinator.state_is_recent
        return super().available and not (self._needs_hood and lost)

    def code(self, code: int) -> int | None:
        """Value of a code, as the hood reports it."""
        return self.coordinator.data.get(code)


class ElicaControl(ElicaEntity):
    """Entity that sends commands and shows them while they wait for the hood."""

    def code(self, code: int) -> int | None:
        """Value of a code, as sent if it is still waiting for confirmation."""
        return self.coordinator.codes.shown(code)

    @property
    def _auto_mode(self) -> int:
        return self.coordinator.features.auto

    @property
    def motor_on(self) -> bool | None:
        """In automatic mode the hood is on even with the motor still."""
        if is_auto(self.code(Code.FAN_MODE), self._auto_mode):
            return True
        speed = self.code(Code.FAN_SPEED)
        return None if speed is None else speed > 0

    async def async_send(
        self,
        codes: dict[int, int],
        request: Callable[[], Awaitable[CommandAnswer]] | None = None,
        check: Callable[[], None] | None = None,
    ) -> None:
        """Send codes and show them at once; take them back if refused.

        A function with its own request passes it: the codes are what it will change. A check
        raises an error if the command makes no sense any more when its turn comes. A hood that
        has just left the cloud is awaited for a moment, and a command refused for this reason is
        sent once more: a refused command has had no effect.
        """
        coordinator = self.coordinator
        command = coordinator.async_ask(codes)
        self.async_write_ha_state()
        sending = False
        try:
            async with coordinator.sending:
                if coordinator.hood_seen is False:
                    await coordinator.async_wait_return(coordinator.return_end(command.asked))
                for again in (False, True):
                    self._check_open()
                    if check:
                        check()
                    sending, begun = True, time.monotonic()
                    coordinator.codes.sent(command)
                    try:
                        answer = await (
                            request() if request
                            else coordinator.cloud.send(coordinator.device_id, codes)
                        )
                    except ElicaError as err:
                        status = err.status if isinstance(err, ElicaResponseError) else None
                        coordinator.note_answer(command, None, err.status)
                        if status is None:
                            raise
                        coordinator.counters.add("refused_commands")
                        sending = False
                        coordinator.codes.refused(command)
                        if again or status != HOOD_NOT_REACHED or not await self._is_back(command, begun):
                            raise
                        if coordinator.codes.settle_if_done(command):
                            break
                        coordinator.counters.add("repeated_commands")
                    else:
                        coordinator.note_answer(command, answer, None)
                        break
        except ElicaError as err:
            status = err.status if isinstance(err, ElicaResponseError) else None
            if isinstance(err, ElicaAuthError):
                key = "account_refused"
            elif status is None:
                key = "command_failed"
            else:
                key = "hood_offline" if coordinator.hood_seen is False else "command_refused"
            self._take_back(command, refused=key != "command_failed")
            raise HomeAssistantError(
                translation_domain=DOMAIN,
                translation_key=localized_key(key, coordinator.config_entry.options),
                translation_placeholders={"status": str(status), "error": str(err)},
            ) from err
        except BaseException:
            # Cancelled, or a fault nobody expects: without a turn in the queue it never left.
            self._take_back(command, refused=not sending)
            raise
        coordinator.async_accepted(command)
        self.async_write_ha_state()

    async def _is_back(self, command: Command, begun: float) -> bool:
        """Wait for the hood after a refusal, unless a newer command takes the place of this one."""
        coordinator = self.coordinator
        return coordinator.codes.is_last(command) and await coordinator.async_wait_return(
            coordinator.return_end(command.asked), command.codes, begun
        )

    def _check_open(self) -> None:
        """Send nothing for an entry that was closed while the command waited."""
        if self.coordinator.closed:
            raise HomeAssistantError(
                translation_domain=DOMAIN,
                translation_key=localized_key(
                    "command_not_sent", self.coordinator.config_entry.options
                ),
            )

    def _take_back(self, command: Command, *, refused: bool) -> None:
        self.coordinator.async_failed(command, refused=refused)
        # The return to the old value is not a wish of who sent the command.
        self.async_set_context(Context())
        self.async_write_ha_state()
