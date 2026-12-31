# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Report to attach to an issue, without personal data."""

from collections.abc import Collection, Mapping
from typing import Any

from homeassistant.components.diagnostics import REDACTED, async_redact_data
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util

from .const import (
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    DEFAULT_MQTT_HOST,
    DOMAIN,
    OPT_MQTT_HOST,
)
from .coordinator import ElicaConfigEntry
from .log_lines import LAST_LINES, hide

# Fields of the entry and of the cloud that identify a person, a home or a device.
PRIVATE = {
    CONF_EMAIL, CONF_PASSWORD, CONF_DEVICE_ID, CONF_DEVICE_NAME,
    "id", "deviceId", "cuid", "serial", "serialNumber", "mac", "macAddress", "hostname", "ssid",
    "name", "owner", "ownerEmail", "shares", "groups", "media", "timeZone", "purchaseDate",
    "latitude", "longitude", "lat", "lon", "lng", "deviceName", "alias",
}
# Fields of the cloud whose text describes the appliance; any other text could be personal.
TECHNICAL = {"prf", "revisionInfo", "type", "status", "lastReset", "dataModel"}
# A longer number can be the one of an account or of a place; the codes of the hood are shorter.
LONGEST_NUMBER = 4
VERSION = "revisionInfo"


def _hide_text(content: Any, technical: Collection[str] = ()) -> Any:
    """Keep names and numbers: free text may be personal under any name."""
    if isinstance(content, Mapping):
        return {
            name: value if name in technical and isinstance(value, str) else _hide_text(value, technical)
            for name, value in content.items()
        }
    if isinstance(content, list):
        return [_hide_text(value, technical) for value in content]
    if isinstance(content, float) or (
        isinstance(content, int) and len(str(abs(content))) > LONGEST_NUMBER
    ):
        return REDACTED
    return "**TEXT**" if isinstance(content, str) and content != REDACTED else content


def _codes(codes: Mapping[Any, int]) -> dict[str, Any]:
    """Codes with their values, without the numbers too long for a hood."""
    return {
        str(int(code)): _hide_text(value) for code, value in sorted(codes.items())
        if len(str(int(code))) <= LONGEST_NUMBER
    }


def _hide_known(content: Any, private: set[str]) -> Any:
    """Remove from names and texts what is private, wherever it is."""
    if isinstance(content, Mapping):
        return {
            # Four numbers with dots are a version here, not an address.
            hide(str(name), private): value if name == VERSION and _is_version(value, private)
            else _hide_known(value, private)
            for name, value in content.items()
        }
    if isinstance(content, list):
        return [_hide_known(value, private) for value in content]
    if type(content) is int and len(str(content)) == LONGEST_NUMBER and str(content) in private:
        return REDACTED
    return hide(content, private) if isinstance(content, str) else content


def _is_version(value: Any, private: set[str]) -> bool:
    return isinstance(value, str) and value not in private and set(value) <= set("0123456789.")


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ElicaConfigEntry
) -> dict[str, Any]:
    """Collect the report."""
    coordinator = entry.runtime_data
    interval = coordinator.update_interval
    # The log is shared by the hoods: the private data of all of them must stay here.
    private = LAST_LINES.remember(coordinator.private_values)
    for other in hass.config_entries.async_entries(DOMAIN):
        LAST_LINES.remember({other.title, *(str(other.data[n]) for n in PRIVATE & other.data.keys())})
    options = dict(entry.options)
    if options.get(OPT_MQTT_HOST, DEFAULT_MQTT_HOST) != DEFAULT_MQTT_HOST:
        options[OPT_MQTT_HOST] = REDACTED
    report = {
        "entry_data": async_redact_data(dict(entry.data), PRIVATE),
        "options": options,
        "model": {
            "index": coordinator.model_index,
            "recognized": coordinator.features.recognized,
            "verified": coordinator.features.model.verified,
        },
        "language": hass.config.language,
        "times": {
            "started": coordinator.events.started,
            "written": dt_util.utcnow().isoformat(),
            **coordinator.last_times,
        },
        "hood_connected": coordinator.hood_connected,
        "commands": {
            "waiting": {str(code): value for code, value in coordinator.codes.waiting.items()},
            "unconfirmed": {str(code): value for code, value in coordinator.codes.unconfirmed.items()},
            "hood_seen_by_cloud": coordinator.hood_seen,
            "last_commands": [
                {
                    "time": record.time,
                    "codes": {str(int(code)): value for code, value in record.codes.items()},
                    "answers": record.answers,
                    "outcome": coordinator.codes.outcome(record),
                    "seconds": record.seconds,
                }
                for record in coordinator.commands
            ],
        },
        "counters": coordinator.counters.report(),
        "mqtt_active": coordinator.push_active,
        "update_interval_seconds": interval.total_seconds() if interval else None,
        "last_update_success": coordinator.last_update_success,
        "state_cache": _codes(coordinator.data),
        "last_events": [
            {**event, "changed": _codes(event["changed"])} if "changed" in event else event
            for event in coordinator.events.report()
        ],
        "last_messages": [
            {"time": when, "content": _hide_text(async_redact_data(content, PRIVATE))}
            for when, content in coordinator.messages
        ],
        "device_raw": _hide_text(async_redact_data(dict(coordinator.hood.raw), PRIVATE), TECHNICAL),
    }
    # The lines come out clean, and cut to their length.
    return {**_hide_known(report, private), "last_log_lines": LAST_LINES.report()}
