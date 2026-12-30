# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Report to attach to an issue, without personal data."""

from collections.abc import Mapping
from typing import Any

from homeassistant.components.diagnostics import REDACTED, async_redact_data
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import HomeAssistant

from .const import CONF_DEVICE_ID, CONF_DEVICE_NAME
from .coordinator import ElicaConfigEntry

# Fields of the entry and of the cloud that identify a person, a home or a device.
PRIVATE = {
    CONF_EMAIL, CONF_PASSWORD, CONF_DEVICE_ID, CONF_DEVICE_NAME,
    "id", "deviceId", "cuid", "serial", "serialNumber", "mac", "macAddress", "hostname", "ssid",
    "name", "owner", "ownerEmail", "shares", "groups", "media", "timeZone", "purchaseDate",
    "latitude", "longitude",
}


def _hide_text(content: Any) -> Any:
    """Keep names and numbers: free text may be personal under any name."""
    if isinstance(content, Mapping):
        return {name: _hide_text(value) for name, value in content.items()}
    if isinstance(content, list):
        return [_hide_text(value) for value in content]
    return "**TEXT**" if isinstance(content, str) and content != REDACTED else content


async def async_get_config_entry_diagnostics(
    _hass: HomeAssistant, entry: ElicaConfigEntry
) -> dict[str, Any]:
    """Collect the report."""
    coordinator = entry.runtime_data
    interval = coordinator.update_interval
    return {
        "entry_data": async_redact_data(dict(entry.data), PRIVATE),
        "options": dict(entry.options),
        "model": {
            "index": coordinator.hood.model_index,
            "recognized": coordinator.features.recognized,
            "verified": coordinator.features.model.verified,
        },
        "hood_connected": coordinator.hood_connected,
        "commands": {
            "waiting": {str(code): value for code, value in coordinator.codes.waiting.items()},
            "unconfirmed": {str(code): value for code, value in coordinator.codes.unconfirmed.items()},
            "hood_seen_by_cloud": coordinator.hood_seen,
            "last_answers": list(coordinator.answers),
        },
        "counters": coordinator.counters.report(),
        "mqtt_active": coordinator.push_active,
        "update_interval_seconds": interval.total_seconds() if interval else None,
        "last_update_success": coordinator.last_update_success,
        "state_cache": {str(code): value for code, value in sorted(coordinator.data.items())},
        "last_messages": [
            {"time": when, "content": _hide_text(async_redact_data(content, PRIVATE))}
            for when, content in coordinator.messages
        ],
        "device_raw": async_redact_data(dict(coordinator.hood.raw), PRIVATE),
    }
