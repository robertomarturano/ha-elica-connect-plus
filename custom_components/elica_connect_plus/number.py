# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Switch-off timer of the hood."""

from homeassistant.components.number import NumberDeviceClass, NumberEntity, NumberMode
from homeassistant.const import UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .coordinator import ElicaConfigEntry
from .elica_api import Code
from .entity import ElicaControl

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
    def native_value(self) -> int:
        """Minutes left."""
        return self.code(self.coordinator.features.timer) or 0

    async def async_set_native_value(self, value: float) -> None:
        """Start, change or cancel the countdown."""
        code, minutes = self.coordinator.features.timer, int(value)
        cloud, device_id = self.coordinator.cloud, self.coordinator.device_id
        own = (lambda: cloud.set_timer(device_id, minutes)) if code == Code.TIMER else None
        await self.async_send({code: minutes}, own)
