# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Motor of the hood."""

import math
from typing import Any

from homeassistant.components.fan import FanEntity, FanEntityFeature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .coordinator import ElicaConfigEntry, ElicaCoordinator
from .elica_api import Code, is_auto
from .entity import ElicaControl

# The coordinator queues the commands of all the platforms.
PARALLEL_UPDATES = 0
AUTO = "auto"


async def async_setup_entry(
    _hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the motor."""
    async_add_entities([ElicaFan(entry.runtime_data)])


class ElicaFan(ElicaControl, FanEntity):
    """Every speed has a name and an equal share of the percentage."""

    # The main function has the name of the hood.
    _attr_name = None
    _attr_supported_features = (
        FanEntityFeature.SET_SPEED
        | FanEntityFeature.PRESET_MODE
        | FanEntityFeature.TURN_ON
        | FanEntityFeature.TURN_OFF
    )

    def __init__(self, coordinator: ElicaCoordinator) -> None:
        super().__init__(coordinator, "fan")
        self._model = coordinator.features.model
        self._auto = coordinator.features.auto
        self._speeds = self._model.presets
        self._attr_speed_count = len(self._speeds)
        self._attr_preset_modes = [*([AUTO] if self._auto else []), *self._speeds]

    @property
    def _level(self) -> int | None:
        speed = self.code(Code.FAN_SPEED)
        return None if speed is None else min(max(speed, 0), len(self._speeds))

    @property
    def _is_auto(self) -> bool:
        return is_auto(self.code(Code.FAN_MODE), self._auto)

    @property
    def is_on(self) -> bool | None:
        """In automatic mode the hood is on even with the motor still."""
        return self.motor_on

    @property
    def percentage(self) -> int | None:
        """Current speed."""
        return None if self._level is None else self._level * 100 // len(self._speeds)

    @property
    def preset_mode(self) -> str | None:
        """Automatic mode, or the name of the speed."""
        if self._is_auto:
            return AUTO
        return self._speeds[self._level - 1] if self._level else None

    async def async_turn_on(
        self, percentage: int | None = None, preset_mode: str | None = None, **kwargs: Any
    ) -> None:
        """Start as asked, or at the lowest speed."""
        if preset_mode is not None:
            await self.async_set_preset_mode(preset_mode)
        elif percentage is not None:
            await self.async_set_percentage(percentage)
        else:
            await self._move(self._model.command(1))

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Stop the motor; the timer goes with it."""
        with self.coordinator.stopping_motor():
            await self.async_send(self._model.command(0))

    async def async_set_percentage(self, percentage: int) -> None:
        """Choose the first speed that reaches the percentage."""
        level = math.ceil(percentage * len(self._speeds) / 100)
        if not level:
            await self.async_turn_off()
        else:
            await self._move(self._model.command(level))

    async def async_set_preset_mode(self, preset_mode: str) -> None:
        """Choose a named speed or the automatic mode."""
        if preset_mode == AUTO:
            await self._move({Code.FAN_MODE: self._auto})
        else:
            await self._move(self._model.command(self._speeds.index(preset_mode) + 1))

    async def _move(self, codes: dict[int, int]) -> None:
        """Keep the motor on in another way, and its timer too."""
        # A timer older than the motor is cleared by its start, and stays cleared (ADR-0012).
        with self.coordinator.changing_speed(running=self.motor_on is not False):
            await self.async_send(codes)
