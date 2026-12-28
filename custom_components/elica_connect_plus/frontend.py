# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Serve the script that completes the settings dialog: icons, way back to the menu, flags."""

import hashlib
from pathlib import Path

from homeassistant.components.frontend import add_extra_js_url, remove_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import HomeAssistant, callback
from homeassistant.util.hass_dict import HassKey

from .const import DOMAIN
from .coordinator import ElicaConfigEntry

FOLDER = Path(__file__).parent / "frontend"
FILES = ("settings.js", "country-flags.woff2")
# Address of the script and the entries that use it.
SCRIPT: HassKey[tuple[str, set[str]]] = HassKey(f"{DOMAIN}_settings_script")


def _content_mark() -> str:
    """Change the address when a file changes: browsers keep the old one for a month."""
    content = b"".join((FOLDER / name).read_bytes() for name in FILES)
    return hashlib.sha256(content).hexdigest()[:12]


async def async_setup_settings_script(hass: HomeAssistant, entry: ElicaConfigEntry) -> None:
    """Add the script to the pages of Home Assistant while at least one hood is loaded."""
    if "frontend" not in hass.config.components:
        return
    if SCRIPT not in hass.data:
        base = f"/{DOMAIN}/{await hass.async_add_executor_job(_content_mark)}"
        # Several hoods start together: only the first registers the addresses.
        if SCRIPT not in hass.data:
            hass.data[SCRIPT] = (f"{base}/{FILES[0]}", set())
            await hass.http.async_register_static_paths(
                [StaticPathConfig(f"{base}/{name}", str(FOLDER / name), True) for name in FILES]
            )
    address, users = hass.data[SCRIPT]
    if not users:
        add_extra_js_url(hass, address)
    users.add(entry.entry_id)

    @callback
    def remove() -> None:
        users.discard(entry.entry_id)
        if not users:
            remove_extra_js_url(hass, address)

    entry.async_on_unload(remove)
