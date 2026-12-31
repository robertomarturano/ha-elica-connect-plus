# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Readings of the hood."""

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import (
    EVENT_CORE_CONFIG_UPDATE,
    PERCENTAGE,
    EntityCategory,
    UnitOfTemperature,
    UnitOfTime,
)
from homeassistant.core import Event, HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.helpers.translation import async_get_translations

from .const import DOMAIN, EFFECTS, OPT_SPEED_TEXT_SENSOR, kelvin
from .coordinator import ElicaConfigEntry, ElicaCoordinator
from .elica_api import FILTERS_WITH_CHARCOAL, Code
from .entity import ElicaEntity
from .localization import localized_key

_LOGGER = logging.getLogger(__name__)

# The coordinator reads the data.
PARALLEL_UPDATES = 0

AIR_QUALITY = ("excellent", "good", "fair", "poor", "very_poor")


@dataclass(frozen=True, kw_only=True)
class CodeSensorDescription(SensorEntityDescription):
    """Sensor that shows the number of a code."""

    find: Callable[[ElicaCoordinator], int]
    present: Callable[[ElicaCoordinator], bool] = lambda _: True


CODE_SENSORS = (
    CodeSensorDescription(
        key="speed_timer",
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        state_class=SensorStateClass.MEASUREMENT,
        find=lambda hood: hood.features.speed_timer,
        present=lambda hood: bool(hood.features.speed_timer),
    ),
    CodeSensorDescription(
        key="charcoal_filter",
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        entity_category=EntityCategory.DIAGNOSTIC,
        entity_registry_enabled_default=False,
        find=lambda _: Code.CHARCOAL_FILTER,
        present=lambda hood: hood.data.get(Code.ENABLED_FILTERS) == FILTERS_WITH_CHARCOAL,
    ),
    CodeSensorDescription(
        key="fault_code",
        entity_category=EntityCategory.DIAGNOSTIC,
        entity_registry_enabled_default=False,
        find=lambda _: Code.FAULT,
    ),
)


async def async_setup_entry(
    _hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the readings this hood offers."""
    coordinator = entry.runtime_data
    entities: list[ElicaEntity] = [
        GreaseFilterSensor(coordinator, "filter"),
        LightLevelSensor(coordinator, "light_level"),
    ]
    if coordinator.features.color:
        entities.append(LightToneSensor(coordinator, "light_tone"))
    if coordinator.features.air_quality:
        entities.append(AirQualitySensor(coordinator, "air_quality"))
    if entry.options.get(OPT_SPEED_TEXT_SENSOR):
        entities.append(SpeedNameSensor(coordinator, "speed_text"))
    if coordinator.features.timer:
        entities.append(TimerEndSensor(coordinator, "timer_end"))
    entities += [CodeSensor(coordinator, d) for d in CODE_SENSORS if d.present(coordinator)]
    async_add_entities(entities)


class CodeSensor(ElicaEntity, SensorEntity):
    """Plain number."""

    entity_description: CodeSensorDescription

    def __init__(self, coordinator: ElicaCoordinator, description: CodeSensorDescription) -> None:
        super().__init__(coordinator, description.key)
        self.entity_description = description

    @property
    def native_value(self) -> int | None:
        """Value of the code."""
        return self.code(self.entity_description.find(self.coordinator))


class LightSensor(ElicaEntity, SensorEntity):
    """Reading of the main light, which exists only while the light is on."""

    @property
    def _level(self) -> int | None:
        """Percentage that the hood reports; none while the light is off."""
        level = self.code(Code.LIGHT)
        return level if level in range(1, 101) else None


class LightLevelSensor(LightSensor):
    """Brightness of the light that is on."""

    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def native_value(self) -> int | None:
        """Percentage of the hood."""
        return self._level


class LightToneSensor(LightSensor):
    """Tone of the light that is on: name of the nearest point, and kelvin.

    The state is one text in the language of the hood, or of Home Assistant. Automations have
    the attributes, which do not change with the language.
    """

    def __init__(self, coordinator: ElicaCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        self._names: dict[str, str] = {}

    async def async_added_to_hass(self) -> None:
        """Read the names now, and again when Home Assistant changes language."""
        await super().async_added_to_hass()
        self.async_on_remove(
            self.hass.bus.async_listen(EVENT_CORE_CONFIG_UPDATE, self._async_config_changed)
        )
        await self._async_read_names()

    async def _async_config_changed(self, event: Event) -> None:
        if "language" in event.data:
            await self._async_read_names()
            self.async_write_ha_state()

    async def _async_read_names(self) -> None:
        """Keep the names: Home Assistant can clear its own copy before a restart."""
        language = self.hass.config.language
        try:
            texts = await async_get_translations(self.hass, language, "entity", [DOMAIN])
        except (HomeAssistantError, OSError, ValueError) as err:
            # A damaged file of the integration: the temperature is enough.
            _LOGGER.warning("The names of the tones cannot be read: %s", type(err).__name__)
            return
        if language != self.hass.config.language:
            return
        light = localized_key("light", self.coordinator.config_entry.options)
        start = f"component.{DOMAIN}.entity.light.{light}.state_attributes.effect.state."
        self._names = {tone: texts[start + tone] for tone in EFFECTS if start + tone in texts}

    @property
    def _color(self) -> int | None:
        color = self.code(self.coordinator.features.color)
        return color if self._level and color in range(101) else None

    @property
    def _tone(self) -> str | None:
        if (color := self._color) is None:
            return None
        return min(EFFECTS, key=lambda name: abs(EFFECTS[name] - color))

    @property
    def native_value(self) -> str | None:
        """Name, the same as the effect of the light, with the temperature in brackets."""
        if self._color is None or self._tone is None:
            return None
        temperature = f"{kelvin(self._color)} {UnitOfTemperature.KELVIN}"
        name = self._names.get(self._tone)
        return f"{name} ({temperature})" if name else temperature

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Tone and temperature apart, for automations."""
        return {
            "tone": self._tone,
            "color_temp_kelvin": None if self._color is None else kelvin(self._color),
        }


class TimerEndSensor(ElicaEntity, SensorEntity):
    """When the hood will switch the motor off; unknown without a timer."""

    _attr_device_class = SensorDeviceClass.TIMESTAMP

    @property
    def native_value(self) -> datetime | None:
        """Time computed from the minutes that the hood reports."""
        return self.coordinator.timer_end


class GreaseFilterSensor(ElicaEntity, SensorEntity):
    """Efficiency computed by the cloud: 100 is a clean filter."""

    _needs_hood = False
    _attr_native_unit_of_measurement = PERCENTAGE
    _attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def available(self) -> bool:
        """Only the reads bring the filter: neither messages nor a fault change its age."""
        return self.coordinator.read_is_recent

    @property
    def native_value(self) -> int | None:
        """Efficiency of the grease filter."""
        info = self.coordinator.hood.grease_filter
        return info.efficiency if info else None

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Details of the filter."""
        if (info := self.coordinator.hood.grease_filter) is None:
            return None
        return {"status": info.status, "filter_type": info.kind, "last_reset": info.last_reset}


class AirQualitySensor(ElicaEntity, SensorEntity):
    """Air quality in words; the hood measures it only at times."""

    _attr_device_class = SensorDeviceClass.ENUM
    _attr_options = list(AIR_QUALITY)

    @property
    def _level(self) -> int | None:
        level = self.code(self.coordinator.features.air_quality)
        return level if level in range(1, len(AIR_QUALITY) + 1) else None

    @property
    def native_value(self) -> str | None:
        """Name of the level; unknown until the hood measures it."""
        return AIR_QUALITY[self._level - 1] if self._level else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Number of the level, for automations."""
        return {"level": self._level}


class SpeedNameSensor(ElicaEntity, SensorEntity):
    """Speed in words, with the names of the fan presets."""

    _attr_device_class = SensorDeviceClass.ENUM

    def __init__(self, coordinator: ElicaCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        self._names = ["off", *coordinator.features.model.presets]
        self._attr_options = self._names

    @property
    def native_value(self) -> str | None:
        """Name of the speed."""
        level = self.code(Code.FAN_SPEED)
        if level is None or not 0 <= level < len(self._names):
            return None
        return self._names[level]
