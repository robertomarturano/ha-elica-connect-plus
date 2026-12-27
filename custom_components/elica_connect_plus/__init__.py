"""Elica Connect integration for Home Assistant.

Protocol analysis:
  - Device: ESP32-C6, hostname ELC-HOOD-ESP32C6-<MAC>
  - Cloud MQTT broker: cloudprodmqtt.elica.com:8883 (TLS)
  - Backend: AWS ELB eu-central-1 (Reply S.p.A. eiot platform)
  - REST API: https://cloudprod.elica.com/eiot-api/v1/
  - No local API available
"""
from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import (
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    DEFAULT_MQTT_HOST,
    DEFAULT_MQTT_PORT,
    OPT_AGGRESSIVE_KEEPALIVE,
    OPT_CAP_AIR_QUALITY,
    OPT_CAP_AMBIENT_BRIGHTNESS,
    OPT_CAP_AMBIENT_COLOR,
    OPT_CAP_LIGHT_COLOR,
    OPT_CAP_SPEED_TIMER,
    OPT_CAP_TIMER,
    OPT_DISCOVERY_MODE,
    OPT_KEEPALIVE_MINUTES,
    OPT_MQTT_HOST,
    OPT_MQTT_PORT,
)
from .coordinator import ElicaConnectAPI, ElicaConnectCoordinator, InvalidAuth

_LOGGER = logging.getLogger(__name__)

PLATFORMS = [
    Platform.FAN,
    Platform.LIGHT,
    Platform.NUMBER,
    Platform.SENSOR,
]

type ElicaConfigEntry = ConfigEntry[ElicaConnectCoordinator]


async def async_setup_entry(hass: HomeAssistant, entry: ElicaConfigEntry) -> bool:
    """Set up Elica Connect from a config entry."""
    session = async_get_clientsession(hass)
    api = ElicaConnectAPI(
        session,
        entry.data[CONF_EMAIL],
        entry.data[CONF_PASSWORD],
    )

    # Validate credentials up-front so a wrong password triggers the
    # reauth flow instead of an endless setup-retry loop.
    try:
        await api.async_login()
    except InvalidAuth as err:
        raise ConfigEntryAuthFailed("Elica credentials rejected") from err

    coordinator = ElicaConnectCoordinator(
        hass,
        entry,
        api,
        device_id=entry.data[CONF_DEVICE_ID],
        device_name=entry.data[CONF_DEVICE_NAME],
        keepalive_minutes=entry.options.get(OPT_KEEPALIVE_MINUTES, 0),
        aggressive_keepalive=entry.options.get(OPT_AGGRESSIVE_KEEPALIVE, False),
        mqtt_host=entry.options.get(OPT_MQTT_HOST, DEFAULT_MQTT_HOST),
        mqtt_port=entry.options.get(OPT_MQTT_PORT, DEFAULT_MQTT_PORT),
        discovery_mode=entry.options.get(OPT_DISCOVERY_MODE, False),
        # Configured optional codes count as "known" so they aren't flagged
        known_codes={
            entry.options.get(k, 0)
            for k in (
                OPT_CAP_AIR_QUALITY,
                OPT_CAP_LIGHT_COLOR,
                OPT_CAP_AMBIENT_BRIGHTNESS,
                OPT_CAP_AMBIENT_COLOR,
                OPT_CAP_TIMER,
                OPT_CAP_SPEED_TIMER,
            )
            if entry.options.get(k, 0)
        },
    )

    await coordinator.async_config_entry_first_refresh()

    # Start MQTT push updates (cuid is now available from first REST poll)
    coordinator.async_start_mqtt()

    entry.runtime_data = coordinator

    # Discovery mode: raise this integration's log level to INFO at runtime
    # via the official logger.set_level service (no configuration.yaml edit,
    # no restart). Reverted to the default when discovery is turned off.
    await _async_apply_discovery_log_level(
        hass, entry.options.get(OPT_DISCOVERY_MODE, False)
    )

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ElicaConfigEntry) -> bool:
    """Unload a config entry."""
    if unloaded := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        entry.runtime_data.stop_mqtt()
    return unloaded


async def _async_apply_discovery_log_level(hass: HomeAssistant, enabled: bool) -> None:
    """Set this integration's log level via the logger service.

    Uses the built-in `logger.set_level` service so discovery logs become
    visible immediately when the option is on, and quiet again when off —
    without editing configuration.yaml or restarting. If the logger
    integration isn't loaded, this is a no-op (logs still go to the file).
    """
    if not hass.services.has_service("logger", "set_level"):
        _LOGGER.debug(
            "logger.set_level unavailable; discovery logs still written at INFO"
        )
        return
    level = "info" if enabled else "warning"
    try:
        await hass.services.async_call(
            "logger",
            "set_level",
            {"custom_components.elica_connect_plus": level},
            blocking=True,
        )
        _LOGGER.debug("Discovery log level set to %s", level)
    except Exception as ex:  # noqa: BLE001 - never block setup over logging
        _LOGGER.debug("Could not set discovery log level: %s", ex)
