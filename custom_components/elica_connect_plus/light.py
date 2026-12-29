# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Lights of the hood."""

from typing import Any

from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ATTR_COLOR_TEMP_KELVIN,
    ATTR_EFFECT,
    ColorMode,
    LightEntity,
    LightEntityFeature,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import DOMAIN
from .coordinator import ElicaConfigEntry, ElicaCoordinator
from .elica_api import Code
from .entity import ElicaControl
from .localization import localized_key

# The coordinator queues the commands of all the platforms.
PARALLEL_UPDATES = 0

WARMEST, COLDEST = 2700, 6500
# Named points of the colour scale of the hood, 0 warm to 100 cold.
EFFECTS = {"very_warm": 0, "warm": 25, "neutral": 50, "cool": 75, "very_cool": 100}


async def async_setup_entry(
    _hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the main light and, where present, the ambient one."""
    coordinator, features = entry.runtime_data, entry.runtime_data.features
    lights = [ElicaLight(coordinator, "light", Code.LIGHT, features.color)]
    if features.ambient:
        lights.append(
            ElicaLight(coordinator, "ambient_light", features.ambient, features.ambient_color)
        )
    async_add_entities(lights)


class ElicaLight(ElicaControl, LightEntity):
    """Dimmable light, with adjustable white if a colour code is known."""

    _attr_min_color_temp_kelvin = WARMEST
    _attr_max_color_temp_kelvin = COLDEST

    def __init__(self, coordinator: ElicaCoordinator, key: str, level: int, color: int) -> None:
        super().__init__(coordinator, key)
        self._level_code = level
        self._color_code = color
        mode = ColorMode.COLOR_TEMP if color else ColorMode.BRIGHTNESS
        self._attr_color_mode = mode
        self._attr_supported_color_modes = {mode}
        if color:
            self._attr_supported_features = LightEntityFeature.EFFECT
            self._attr_effect_list = list(EFFECTS)

    @property
    def _level(self) -> int:
        return self.code(self._level_code) or 0

    @property
    def _color(self) -> int | None:
        return (self.code(self._color_code) or 0) if self._color_code else None

    @property
    def is_on(self) -> bool:
        """Any brightness above zero."""
        return self._level > 0

    @property
    def brightness(self) -> int:
        """Percentage of the hood on the scale of Home Assistant."""
        return round(self._level * 255 / 100)

    @property
    def color_temp_kelvin(self) -> int | None:
        """Colour on a linear scale."""
        if self._color is None:
            return None
        return round(WARMEST + self._color * (COLDEST - WARMEST) / 100)

    @property
    def effect(self) -> str | None:
        """Name of the colour, when it is one of the named points."""
        return next((name for name, point in EFFECTS.items() if point == self._color), None)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Without a brightness keep the current one, or full if off."""
        if ATTR_BRIGHTNESS in kwargs:
            level = max(1, round(kwargs[ATTR_BRIGHTNESS] * 100 / 255))
        else:
            level = self._level or 100
        codes = {self._level_code: level}
        if self._color_code:
            if (effect := kwargs.get(ATTR_EFFECT)) is not None:
                if effect not in EFFECTS:
                    raise ServiceValidationError(
                        translation_domain=DOMAIN,
                        translation_key=localized_key(
                            "unknown_effect", self.coordinator.config_entry.options
                        ),
                        translation_placeholders={"effect": effect},
                    )
                codes[self._color_code] = EFFECTS[effect]
            elif ATTR_COLOR_TEMP_KELVIN in kwargs:
                share = (kwargs[ATTR_COLOR_TEMP_KELVIN] - WARMEST) / (COLDEST - WARMEST)
                codes[self._color_code] = round(min(max(share, 0), 1) * 100)
        await self.async_send(codes)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Brightness zero; the colour stays."""
        await self.async_send({self._level_code: 0})
