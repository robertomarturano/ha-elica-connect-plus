# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Capability codes and hood models."""

from dataclasses import dataclass
from enum import IntEnum


class Code(IntEnum):
    """Meaning of the capability codes."""

    FAULT = 5
    FAULT_INTERFACE = 6
    COOKTOP_TYPE = 11
    SENSOR_CALIBRATION = 45
    MOTOR_PROFILE = 48
    ACTUATOR = 53
    FAN_MODE = 64
    FAN_TIMEOUT_1 = 68
    FAN_TIMEOUT_2 = 69
    LIGHT_MODE = 70
    REMOTE_COMMAND = 71
    REMOTE_ENABLED = 72
    INTERFACE_STYLE = 80
    LIGHT = 96
    LIGHT_COLOR = 97
    AMBIENT_LIGHT = 100
    AMBIENT_LIGHT_COLOR = 101
    FAN_SPEED = 110
    AIR_QUALITY = 112
    GREASE_FILTER = 128
    CHARCOAL_FILTER = 129
    AUXILIARY_FILTER = 130
    ENABLED_FILTERS = 131
    TIMER = 432


MODE_MANUAL = 1
MODE_AUTO = 16
# Automatic operation while the motor runs at a boost speed.
MODES_AUTO_BOOST = (20, 24)
FILTERS_WITH_CHARCOAL = 3

_PRESETS = {
    4: ("low", "medium", "high", "boost"),
    5: ("low", "medium", "high", "intensive", "boost"),
}


@dataclass(frozen=True, slots=True)
class HoodModel:
    """What a hood can do. A code of 0 means that the function is missing."""

    speed_modes: tuple[int, ...]
    color: int = 0
    ambient: int = 0
    air_quality: int = 0
    auto: int = 0
    timer: int = 0
    speed_timer: int = 0
    verified: bool = False

    @property
    def presets(self) -> tuple[str, ...]:
        """Names of the speeds, from the slowest."""
        return _PRESETS[len(self.speed_modes)]

    def command(self, level: int) -> dict[int, int]:
        """Codes that set a speed; 0 stops the motor."""
        if not 0 <= level <= len(self.speed_modes):
            raise ValueError(f"The hood has no speed {level}")
        mode = self.speed_modes[level - 1] if level else MODE_MANUAL
        return {Code.FAN_MODE: mode, Code.FAN_SPEED: level}


_THREE_AND_BOOST = (1, 1, 1, 4)
_THREE_AND_TWO_BOOSTS = (1, 1, 1, 4, 8)

# Used when the model is unknown.
GENERIC = HoodModel(_THREE_AND_TWO_BOOSTS)

# By `dataModelIdx`; the names of the vendor are one higher (7 is DM8).
# Only model 7 has been verified on a real hood.
MODELS = {
    1: HoodModel(_THREE_AND_BOOST, color=Code.LIGHT_COLOR),
    2: HoodModel(_THREE_AND_TWO_BOOSTS),
    3: HoodModel(_THREE_AND_TWO_BOOSTS),
    4: HoodModel(_THREE_AND_TWO_BOOSTS, color=Code.LIGHT_COLOR, ambient=Code.AMBIENT_LIGHT),
    5: HoodModel(_THREE_AND_TWO_BOOSTS, color=Code.LIGHT_COLOR, ambient=Code.AMBIENT_LIGHT),
    6: HoodModel((1, 1, 1, 1, 4), color=Code.LIGHT_COLOR),
    7: HoodModel(
        _THREE_AND_TWO_BOOSTS,
        color=Code.LIGHT_COLOR,
        ambient=Code.AMBIENT_LIGHT,
        air_quality=Code.AIR_QUALITY,
        auto=MODE_AUTO,
        timer=Code.TIMER,
        speed_timer=Code.FAN_TIMEOUT_2,
        verified=True,
    ),
    8: HoodModel(_THREE_AND_BOOST),
    9: HoodModel((1, 1, 1, 5)),
}


def is_auto(mode: int | None, auto_value: int) -> bool:
    """Tell whether a fan mode is automatic; `auto_value` 0 means no such mode."""
    if not auto_value or mode is None:
        return False
    return mode == auto_value or (auto_value == MODE_AUTO and mode in MODES_AUTO_BOOST)
