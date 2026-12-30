# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Counters for the diagnostics: numbers only, in memory only."""

import time
from collections import Counter, deque

DAY = 86400
# More than a disconnection a minute for a whole day.
KEPT = 2000


class Counters:
    """How many times something happened since the start and in the last day."""

    def __init__(self) -> None:
        self._total = Counter[str]()
        self._times: dict[str, deque[float]] = {}

    def add(self, name: str) -> None:
        """Count one more."""
        self._total[name] += 1
        self._times.setdefault(name, deque(maxlen=KEPT)).append(time.monotonic())

    def report(self) -> dict[str, dict[str, int]]:
        """Numbers of what has happened at least once."""
        start = time.monotonic() - DAY
        return {
            name: {
                "since_start": self._total[name],
                "last_24_hours": sum(when > start for when in times),
            }
            for name, times in sorted(self._times.items())
        }
