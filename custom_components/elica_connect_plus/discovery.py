# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Search of the capability codes of a hood, through the log."""

from collections.abc import Collection, Mapping

from homeassistant.core import HomeAssistant

from .elica_api import Code

PREFIX = "🔍 DISCOVERY |"


def describe(
    before: Mapping[int, int], received: Mapping[int, int], chosen: Collection[int] = ()
) -> list[str]:
    """Lines that explain which codes changed and which have no known meaning."""
    unknown = {c: v for c, v in sorted(received.items()) if c not in Code and c not in chosen}

    def label(code: int) -> str:
        if code in Code:
            return f"{code} ({Code(code).name.lower()})"
        return f"{code} [UNKNOWN]" if code in unknown else str(code)

    changes = [
        f"{label(code)}: {before.get(code, 'new')}→{value}"
        for code, value in sorted(received.items())
        if before.get(code) != value
    ]
    lines = []
    if changes:
        lines.append(f"{PREFIX} changes: {', '.join(changes)}")
    if unknown:
        lines.append(f"{PREFIX} unknown codes present: {unknown}")
    return lines


async def async_set_log_level(hass: HomeAssistant, enabled: bool) -> None:
    """Show or hide the discovery lines through the logger integration."""
    if hass.services.has_service("logger", "set_level"):
        level = "info" if enabled else "warning"
        await hass.services.async_call("logger", "set_level", {__package__: level}, blocking=True)
