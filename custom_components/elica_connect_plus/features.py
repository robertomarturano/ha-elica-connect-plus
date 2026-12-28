# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Functions offered for a hood, from its model and the options."""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Self

from .const import (
    OPT_AUTO_FEATURES,
    OPT_CAP_AIR_QUALITY,
    OPT_CAP_AMBIENT_BRIGHTNESS,
    OPT_CAP_AMBIENT_COLOR,
    OPT_CAP_LIGHT_COLOR,
    OPT_CAP_SPEED_TIMER,
    OPT_CAP_TIMER,
    OPT_FAN_AUTO_VALUE,
)
from .elica_api import GENERIC, MODELS, HoodModel


@dataclass(frozen=True, slots=True)
class Features:
    """Codes in use; 0 where a function is not offered."""

    model: HoodModel
    recognized: bool
    color: int
    ambient: int
    ambient_color: int
    air_quality: int
    auto: int
    timer: int
    speed_timer: int

    @classmethod
    def resolve(cls, options: Mapping[str, Any], model_index: int | None) -> Self:
        """Codes written in the options win over those of the model."""
        known = MODELS.get(model_index) if options.get(OPT_AUTO_FEATURES) and model_index else None
        model = known or GENERIC
        return cls(
            model=model,
            recognized=known is not None,
            color=options.get(OPT_CAP_LIGHT_COLOR) or model.color,
            ambient=options.get(OPT_CAP_AMBIENT_BRIGHTNESS) or model.ambient,
            ambient_color=options.get(OPT_CAP_AMBIENT_COLOR, 0),
            air_quality=options.get(OPT_CAP_AIR_QUALITY) or model.air_quality,
            auto=options.get(OPT_FAN_AUTO_VALUE) or model.auto,
            timer=options.get(OPT_CAP_TIMER) or model.timer,
            speed_timer=options.get(OPT_CAP_SPEED_TIMER) or model.speed_timer,
        )

    @property
    def codes(self) -> set[int]:
        """Codes chosen for this hood."""
        chosen = {
            self.color, self.ambient, self.ambient_color,
            self.air_quality, self.timer, self.speed_timer,
        }
        return chosen - {0}
