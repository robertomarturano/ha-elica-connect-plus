"""Names shared by the modules of the integration."""

from typing import Final

DOMAIN: Final = "elica_connect_plus"
MANUFACTURER: Final = "Elica S.p.A."

CONF_DEVICE_ID: Final = "device_id"
CONF_DEVICE_NAME: Final = "device_name"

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
OPT_KEEPALIVE_MINUTES: Final = "keepalive_minutes"
OPT_AGGRESSIVE_KEEPALIVE: Final = "aggressive_keepalive"
OPT_MQTT_HOST: Final = "mqtt_host"
OPT_MQTT_PORT: Final = "mqtt_port"

DEFAULT_KEEPALIVE_MINUTES: Final = 5
DEFAULT_MQTT_HOST: Final = "cloudprodmqtt.elica.com"
DEFAULT_MQTT_PORT: Final = 8883
