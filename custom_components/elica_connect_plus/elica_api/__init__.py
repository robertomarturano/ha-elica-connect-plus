# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Client of the Elica Connect cloud. It does not depend on Home Assistant."""

from .auth import MqttCredentials, Session
from .cloud import CloudClient, CommandAnswer
from .errors import (
    ElicaAuthError,
    ElicaConnectionError,
    ElicaError,
    ElicaLimitError,
    ElicaResponseError,
)
from .models import FILTERS_WITH_CHARCOAL, GENERIC, MODE_AUTO, MODELS, Code, HoodModel, is_auto
from .push import PushClient, PushListener
from .state import FilterInfo, Hood, PushMessage, parse_push

__all__ = [
    "FILTERS_WITH_CHARCOAL",
    "MODE_AUTO",
    "GENERIC",
    "MODELS",
    "CloudClient",
    "Code",
    "CommandAnswer",
    "ElicaAuthError",
    "ElicaConnectionError",
    "ElicaError",
    "ElicaLimitError",
    "ElicaResponseError",
    "FilterInfo",
    "Hood",
    "HoodModel",
    "MqttCredentials",
    "PushClient",
    "PushListener",
    "PushMessage",
    "Session",
    "is_auto",
    "parse_push",
]
