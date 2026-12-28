# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Base of every entity."""

import time
from collections.abc import Awaitable, Callable

from homeassistant.core import HassJob, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.event import async_call_later
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_DEVICE_NAME, DOMAIN, MANUFACTURER
from .coordinator import ElicaCoordinator
from .elica_api import ElicaError, ElicaResponseError
from .localization import localized_key

# How long a sent value is shown before the hood confirms it.
CONFIRMATION_TIME = 40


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
        # Values sent and not confirmed yet: code -> (value, end of the wait).
        self._expected: dict[int, tuple[int, float]] = {}
        self._cancel_wait: Callable[[], None] | None = None

    @property
    def available(self) -> bool:
        """The cloud answers and, where needed, reaches the hood."""
        lost = self._needs_hood and self.coordinator.hood_connected is False
        return super().available and not lost

    def code(self, code: int) -> int | None:
        """Value of a code, as sent if it is still waiting for confirmation."""
        if code in self._expected:
            return self._expected[code][0]
        return self.coordinator.data.get(code)

    async def async_send(
        self, codes: dict[int, int], request: Awaitable[None] | None = None
    ) -> None:
        """Send codes and show them at once; take them back if refused.

        A function with its own request passes it: the codes are what it will change.
        """
        end = time.monotonic() + CONFIRMATION_TIME
        sent = {code: (value, end) for code, value in codes.items()}
        self._expected |= sent
        self._wait()
        self.async_write_ha_state()
        try:
            async with self.coordinator.sending:
                await (request or self.coordinator.cloud.send(self.coordinator.device_id, codes))
        except ElicaError as err:
            # A newer command may have replaced some of these values.
            self._forget(lambda code, wait: sent.get(code) is wait)
            self.async_write_ha_state()
            status = err.status if isinstance(err, ElicaResponseError) else None
            raise HomeAssistantError(
                translation_domain=DOMAIN,
                translation_key=localized_key(
                    "command_refused" if status else "command_failed",
                    self.coordinator.config_entry.options,
                ),
                translation_placeholders={"status": str(status), "error": str(err)},
            ) from err

    @callback
    def _forget(self, condition: Callable[[int, tuple[int, float]], bool]) -> None:
        self._expected = {c: w for c, w in self._expected.items() if not condition(c, w)}

    @callback
    def _wait(self) -> None:
        if self._cancel_wait:
            self._cancel_wait()
        self._cancel_wait = async_call_later(
            self.hass, CONFIRMATION_TIME, HassJob(self._end_wait, cancel_on_shutdown=True)
        )

    @callback
    def _end_wait(self, _now: object) -> None:
        self._cancel_wait = None
        self._expected = {}
        self.async_write_ha_state()

    @callback
    def _handle_coordinator_update(self) -> None:
        now, data = time.monotonic(), self.coordinator.data
        self._forget(lambda code, wait: data.get(code) == wait[0] or now >= wait[1])
        super()._handle_coordinator_update()

    async def async_will_remove_from_hass(self) -> None:
        """Stop waiting."""
        if self._cancel_wait:
            self._cancel_wait()
        await super().async_will_remove_from_hass()
