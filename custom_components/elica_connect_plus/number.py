# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Switch-off timer of the hood."""

import logging
from typing import Any

from homeassistant.components.number import NumberDeviceClass, NumberEntity, NumberMode
from homeassistant.const import UnitOfTime
from homeassistant.core import Context, HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import DOMAIN, OPT_LANGUAGE
from .coordinator import ElicaConfigEntry
from .elica_api import MODE_AUTO, Code
from .entity import ElicaControl
from .localization import language_choice, localized_key

_LOGGER = logging.getLogger(__name__)

# The coordinator queues the commands of all the platforms.
PARALLEL_UPDATES = 0


async def async_setup_entry(
    _hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the timer where the hood has one."""
    if entry.runtime_data.features.timer:
        async_add_entities([ElicaTimer(entry.runtime_data, "timer")])


class ElicaTimer(ElicaControl, NumberEntity):
    """Minutes left: the hood counts them down by itself; 0 is no timer."""

    _attr_device_class = NumberDeviceClass.DURATION
    _attr_mode = NumberMode.BOX
    _attr_native_min_value = 0
    _attr_native_max_value = 240
    _attr_native_step = 1
    _attr_native_unit_of_measurement = UnitOfTime.MINUTES

    @property
    def native_value(self) -> int | None:
        """Minutes left. The cloud leaves the timer out while there is none."""
        minutes = self.code(self.coordinator.features.timer)
        return 0 if minutes is None and self.coordinator.data else minutes

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """What the timer dialog and the automations need."""
        coordinator = self.coordinator
        code, codes = coordinator.features.timer, coordinator.codes
        pending = code in codes.waiting
        ends = coordinator.timer_end
        return {
            "elica_timer": 1,
            OPT_LANGUAGE: language_choice(coordinator.config_entry.options),
            "timer_active": (self.native_value or 0) > 0,
            "timer_ends_at": ends.isoformat() if ends and not pending else None,
            "timer_pending": pending,
            "timer_confirmation": (
                "pending" if pending else "not_confirmed" if code in codes.unconfirmed else "none"
            ),
            "motor_on": self.motor_on,
        }

    async def async_added_to_hass(self) -> None:
        """Be ready to set the timer again when a new speed clears it."""
        await super().async_added_to_hass()
        self.coordinator.set_timer_again = self._async_set_again
        self.async_on_remove(self._leave)

    @callback
    def _leave(self) -> None:
        self.coordinator.set_timer_again = None

    async def _async_set_again(self, minutes: int) -> None:
        # Nobody has asked for it just now: it is not a new wish of who chose the speed.
        self.async_set_context(Context())
        try:
            await self._async_set_minutes(minutes)
        except HomeAssistantError as err:
            if self.motor_on is False:
                # Switched off in the meantime, or asked to: its answer decides.
                self.coordinator.timer_keeper.put_off()
                return
            _LOGGER.warning("The timer was cleared by a new speed and cannot be set again: %s", err)
            await self.coordinator.async_tell_timer_lost()

    async def async_set_native_value(self, value: float) -> None:
        """Start, change or cancel the countdown."""
        self.coordinator.forget_timer()
        await self._async_set_minutes(value)

    async def _async_set_minutes(self, value: float) -> None:
        # A value shown in hours comes back as a fraction; only a real zero cancels.
        code, minutes = self.coordinator.features.timer, max(1, round(value)) if value > 0 else 0
        check = self._check_motor if minutes and code == Code.TIMER else None
        if check:
            check()
        cloud, device_id = self.coordinator.cloud, self.coordinator.device_id
        own = (lambda: cloud.set_timer(device_id, minutes)) if code == Code.TIMER else None
        # The motor can be refused while the timer waits for its turn.
        await self.async_send({code: minutes}, own, check)

    @property
    def _auto_mode(self) -> int:
        """Old installations may not have the automatic mode among their options."""
        return super()._auto_mode or MODE_AUTO

    def _check_motor(self) -> None:
        """The hood clears a timer set before the motor starts."""
        if self.motor_on is False:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key=localized_key(
                    "timer_motor_off", self.coordinator.config_entry.options
                ),
            )
