# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""What has happened to the hood, for the diagnostics; in memory only, also without discovery."""

from collections import deque
from collections.abc import Mapping
from typing import Any

from homeassistant.util import dt as dt_util

# With a hood that leaves the cloud fifteen times an hour, about half a day.
KEPT_EVENTS = 500


class Events:
    """The last events with their time: numbers and names of ours, never a text of the cloud."""

    def __init__(self) -> None:
        self._events: deque[dict[str, Any]] = deque(maxlen=KEPT_EVENTS)
        self.started = dt_util.utcnow().isoformat()

    def add(self, **facts: Any) -> None:
        """Note something that has just happened."""
        self._events.append({"time": dt_util.utcnow().isoformat(), **facts})

    def add_codes(
        self, source: str, received: Mapping[int, int], before: Mapping[int, int], frequent: int
    ) -> None:
        """Note the codes that changed, and how many came: a complete state proves something too.

        The frequent code changes all the time while one cooks: a run of it takes one place.
        """
        changed = {int(c): v for c, v in received.items() if before.get(c) != v}
        if set(received) == {frequent}:
            last = self._events[-1] if self._events else {}
            if "repeated" in last:
                last |= {
                    "time": dt_util.utcnow().isoformat(),
                    "changed": changed or last["changed"],
                    "repeated": last["repeated"] + 1,
                }
            else:
                self.add(source=source, received=1, changed=changed, repeated=1)
        elif changed or source != "read":
            self.add(source=source, received=len(received), changed=changed)

    def report(self) -> list[dict[str, Any]]:
        """All of them, oldest first."""
        return [dict(event) for event in self._events]
