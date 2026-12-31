# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Names shared by the modules of the integration."""

from typing import Final

DOMAIN: Final = "elica_connect_plus"
MANUFACTURER: Final = "Elica S.p.A."
GITHUB_REPOSITORY: Final = "robertomarturano/ha-elica-connect-plus"

CONF_DEVICE_ID: Final = "device_id"
CONF_DEVICE_NAME: Final = "device_name"
# Last model read, for the starts at which the cloud leaves it out.
CONF_MODEL_INDEX: Final = "model_index"

# Stored in existing entries: never rename. A code of 0 means "not set".
OPT_AUTO_FEATURES: Final = "auto_features"
OPT_CAP_AIR_QUALITY: Final = "cap_air_quality"
OPT_CAP_AMBIENT_BRIGHTNESS: Final = "cap_ambient_brightness"
OPT_CAP_AMBIENT_COLOR: Final = "cap_ambient_color"
OPT_CAP_LIGHT_COLOR: Final = "cap_light_color"
OPT_CAP_SPEED_TIMER: Final = "cap_speed_timer"
OPT_CAP_TIMER: Final = "cap_timer"
OPT_FAN_AUTO_VALUE: Final = "fan_auto_value"
OPT_SPEED_TEXT_SENSOR: Final = "speed_text_sensor"
OPT_DISCOVERY_MODE: Final = "discovery_mode"
OPT_MQTT_HOST: Final = "mqtt_host"
OPT_MQTT_PORT: Final = "mqtt_port"
OPT_CHECK_RELEASES: Final = "check_releases"
OPT_LANGUAGE: Final = "integration_language"

DEFAULT_MQTT_HOST: Final = "cloudprodmqtt.elica.com"
DEFAULT_MQTT_PORT: Final = 8883

# Colour of the light: 0 warm to 100 cold for the hood, kelvin for Home Assistant.
WARMEST: Final = 2700
COLDEST: Final = 6500
# Named points of the scale of the hood.
EFFECTS: Final = {"very_warm": 0, "warm": 25, "neutral": 50, "cool": 75, "very_cool": 100}


def kelvin(color: int) -> int:
    """Colour of the hood on a linear scale; computed, not measured."""
    return round(WARMEST + color * (COLDEST - WARMEST) / 100)
