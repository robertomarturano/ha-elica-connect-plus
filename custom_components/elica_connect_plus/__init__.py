# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Elica Connect Plus: Elica hoods in Home Assistant, through the Elica cloud."""

from homeassistant.const import CONF_EMAIL, CONF_PASSWORD, EVENT_HOMEASSISTANT_STOP, Platform
from homeassistant.core import Event, HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import OPT_AUTO_FEATURES, OPT_DISCOVERY_MODE
from .coordinator import ElicaConfigEntry, ElicaCoordinator
from .discovery import async_set_log_level
from .elica_api import CloudClient, Session
from .frontend import async_setup_scripts
from .log_lines import start as keep_last_lines

PLATFORMS = [
    Platform.BINARY_SENSOR,
    Platform.FAN,
    Platform.LIGHT,
    Platform.NUMBER,
    Platform.SENSOR,
    Platform.UPDATE,
]


async def async_setup_entry(hass: HomeAssistant, entry: ElicaConfigEntry) -> bool:
    """Read the hood, create its entities, then listen to the live messages."""
    keep_last_lines()
    session = Session(
        async_get_clientsession(hass), entry.data[CONF_EMAIL], entry.data[CONF_PASSWORD]
    )
    coordinator = ElicaCoordinator(hass, entry, session, CloudClient(session))
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    await async_set_log_level(hass, entry.options.get(OPT_DISCOVERY_MODE, False))
    await async_setup_scripts(hass, entry)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    async def stop(_event: Event) -> None:
        await coordinator.async_shutdown()

    entry.async_on_unload(hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, stop))
    coordinator.async_start_push()
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ElicaConfigEntry) -> bool:
    """Remove the entities; the coordinator closes its connections by itself."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def async_migrate_entry(hass: HomeAssistant, entry: ElicaConfigEntry) -> bool:
    """Keep the behaviour of the entries created before the known models."""
    if entry.version > 1:
        return False
    if entry.minor_version < 2:
        hass.config_entries.async_update_entry(
            entry, options={OPT_AUTO_FEATURES: False, **entry.options}, minor_version=2
        )
    return True
