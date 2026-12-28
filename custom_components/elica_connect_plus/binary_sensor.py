# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Link between the hood and the Elica cloud."""

from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .coordinator import ElicaConfigEntry
from .entity import ElicaEntity

# The coordinator reads the data.
PARALLEL_UPDATES = 0


async def async_setup_entry(
    _hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the link."""
    async_add_entities([ElicaConnection(entry.runtime_data, "connection")])


class ElicaConnection(ElicaEntity, BinarySensorEntity):
    """Off only after a lasting loss: short ones are normal."""

    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _needs_hood = False

    @property
    def is_on(self) -> bool | None:
        """What the cloud says about the hood."""
        return self.coordinator.hood_connected
