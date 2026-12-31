# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Serve the scripts of the pages: the timer dialog and what completes the settings dialog."""

import hashlib
import logging
from pathlib import Path

from homeassistant.components.frontend import add_extra_js_url, remove_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import HomeAssistant, callback
from homeassistant.util.hass_dict import HassKey

from .const import DOMAIN
from .coordinator import ElicaConfigEntry

_LOGGER = logging.getLogger(__name__)

FOLDER = Path(__file__).parent / "frontend"
SCRIPTS = ("settings.js", "timer.js")
FILES = (*SCRIPTS, "country-flags.woff2")
# Addresses of the scripts and the entries that use them; None when a file cannot be read.
LOADED: HassKey[tuple[list[str], set[str]] | None] = HassKey(f"{DOMAIN}_scripts")


def _content_mark() -> str:
    """Change the address when a file changes: browsers keep the old one for a month."""
    content = b"".join((FOLDER / name).read_bytes() for name in FILES)
    return hashlib.sha256(content).hexdigest()[:12]


async def async_setup_scripts(hass: HomeAssistant, entry: ElicaConfigEntry) -> None:
    """Add the scripts to the pages of Home Assistant while at least one hood is loaded."""
    if "frontend" not in hass.config.components:
        return
    if LOADED not in hass.data:
        try:
            mark = await hass.async_add_executor_job(_content_mark)
        except OSError as err:
            # The hood works without it. Until the next restart, this is said once.
            if LOADED not in hass.data:
                hass.data[LOADED] = None
                _LOGGER.warning(
                    "No timer dialog and no icons in the settings, a file cannot be read: %s", err.strerror
                )
            return
        base = f"/{DOMAIN}/{mark}"
        # Several hoods start together: only the first registers the addresses.
        if LOADED not in hass.data:
            hass.data[LOADED] = ([f"{base}/{name}" for name in SCRIPTS], set())
            await hass.http.async_register_static_paths(
                [StaticPathConfig(f"{base}/{name}", str(FOLDER / name), True) for name in FILES]
            )
    if (loaded := hass.data[LOADED]) is None:
        return
    addresses, users = loaded
    if not users:
        for address in addresses:
            add_extra_js_url(hass, address)
    users.add(entry.entry_id)

    @callback
    def remove() -> None:
        users.discard(entry.entry_id)
        if not users:
            for address in addresses:
                remove_extra_js_url(hass, address)

    entry.async_on_unload(remove)
