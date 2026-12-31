# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Links to report a problem: the user sends the report, never the integration."""

import json
from datetime import timedelta
from html import escape
from urllib.parse import quote, urlencode

from homeassistant.components.http.auth import async_sign_path
from homeassistant.const import __version__
from homeassistant.core import HomeAssistant, callback
from homeassistant.loader import async_get_loaded_integration

from .const import DOMAIN, GITHUB_REPOSITORY
from .coordinator import ElicaConfigEntry
from .diagnostics import async_get_config_entry_diagnostics

# GitHub refuses addresses over 8 KB.
LONGEST_ADDRESS = 7500
LONGEST_TITLE = 70
DOWNLOAD_TIME = timedelta(minutes=30)
# Written in the field of GitHub where the file goes, in the language of that form.
DROP_HERE = f"Drop the downloaded file here: config_entry-{DOMAIN}-….json"


@callback
def issue_address(hass: HomeAssistant, entry: ElicaConfigEntry, description: str) -> str | None:
    """Address of the form on GitHub, already filled in; None if the text does not fit."""
    coordinator = entry.runtime_data
    index, product = coordinator.model_index, coordinator.hood.product_code
    title = description.strip().splitlines()[0]
    if len(title) > LONGEST_TITLE:
        title = title[: LONGEST_TITLE - 1].rstrip() + "…"
    # The names of the fields of .github/ISSUE_TEMPLATE/bug_report.yml.
    fields = {
        "template": "bug_report.yml",
        "title": title,
        "ha-version": __version__,
        "integration-version": str(async_get_loaded_integration(hass, DOMAIN).version),
        "hood-model": f"index {'unknown' if index is None else index}, product {product or 'unknown'}",
        "description": description.strip(),
        "diagnostics": DROP_HERE,
    }
    address = f"https://github.com/{GITHUB_REPOSITORY}/issues/new?{urlencode(fields, quote_via=quote)}"
    return address if len(address) <= LONGEST_ADDRESS else None


async def async_report_content(hass: HomeAssistant, entry: ElicaConfigEntry) -> str:
    """What the integration writes in the file, to be read before sending it."""
    report = await async_get_config_entry_diagnostics(hass, entry)
    return json.dumps(report, ensure_ascii=False, indent=2, default=str)


@callback
def download_link(hass: HomeAssistant, entry: ElicaConfigEntry) -> str:
    """Link to the diagnostics of Home Assistant, good for a short time and for this user."""
    path = async_sign_path(hass, f"/api/diagnostics/config_entry/{entry.entry_id}", DOWNLOAD_TIME)
    # Without a target the page would take the address for one of its own.
    name = f"config_entry-{DOMAIN}-{entry.entry_id}.json"
    return f'<a href="{escape(path)}" target="_blank">{name}</a>'
