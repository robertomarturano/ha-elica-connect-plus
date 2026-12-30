# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Base of every entity."""

from collections.abc import Awaitable, Callable

from homeassistant.core import Context
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_DEVICE_NAME, DOMAIN, MANUFACTURER
from .coordinator import ElicaCoordinator
from .elica_api import Code, ElicaAuthError, ElicaError, ElicaResponseError, is_auto
from .localization import localized_key
from .pending import Command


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
        lost = self._needs_hood and self.coordinator.hood_connected is False
        return super().available and not lost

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
        request: Callable[[], Awaitable[None]] | None = None,
        check: Callable[[], None] | None = None,
    ) -> None:
        """Send codes and show them at once; take them back if refused.

        A function with its own request passes it: the codes are what it will change. A check
        raises an error if the command makes no sense any more when its turn comes.
        """
        coordinator = self.coordinator
        command = coordinator.async_ask(codes)
        self.async_write_ha_state()
        sending = False
        try:
            async with coordinator.sending:
                if check:
                    check()
                sending = True
                coordinator.codes.sent(command)
                await (request() if request else coordinator.cloud.send(coordinator.device_id, codes))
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

    def _take_back(self, command: Command, *, refused: bool) -> None:
        self.coordinator.async_failed(command, refused=refused)
        # The return to the old value is not a wish of who sent the command.
        self.async_set_context(Context())
        self.async_write_ha_state()
