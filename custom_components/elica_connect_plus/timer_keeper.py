# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Remember a running timer while the speed changes, because a new speed clears it (ADR-0015)."""

import math
import time
from datetime import datetime, timedelta

# How long after a new speed a timer at zero is still its effect. Seen after one second.
CLEARED_WITHIN = 30
MINUTE = 60
# A timer set again ends up to a minute earlier or later: the hood tells whole minutes only.
SAME_END = timedelta(minutes=2)


class TimerKeeper:
    """Decide whether the timer has to be set again, and with how many minutes.

    It never acts without having seen the timer at zero: a hood that keeps its timer gets nothing.
    """

    def __init__(self) -> None:
        # When the motor has to stop, as it was before the first change of speed.
        self._end: datetime | None = None
        # Commands for the speed that are still on their way.
        self._moves = 0
        self._until = 0.0
        self._cleared = False

    @property
    def is_wanted(self) -> bool:
        """Tell whether nobody has chosen something else since the change of speed."""
        return self._end is not None

    def first_end(self, now_told: datetime) -> datetime:
        """The end of the first timer, if the one told now is the same timer set again.

        Without it each change of speed would move the end a little further.
        """
        same = self._end is not None and abs(now_told - self._end) <= SAME_END
        return self._end if same and self._end is not None else now_told

    @property
    def is_watching(self) -> bool:
        """Tell whether a zero would be the effect of a new speed."""
        return self._end is not None and (self._moves > 0 or time.monotonic() < self._until)

    def begin(self, end: datetime | None) -> None:
        """A new speed is asked; `end` is the one of the timer that runs now."""
        if not self.is_watching:
            self._end, self._cleared = end, False
        self._moves += 1

    def finish(self, *, done: bool) -> None:
        """The cloud has taken the speed, or not."""
        self._moves -= 1
        if done:
            self._until = time.monotonic() + CLEARED_WITHIN
        elif not self._moves and not self._cleared and time.monotonic() >= self._until:
            self.forget()

    def forget(self) -> None:
        """Somebody has chosen something else: another timer, none, or the motor off."""
        self._end, self._cleared, self._until = None, False, 0.0

    def put_off(self) -> None:
        """The motor looks off: if this is only asked, the answer decides about the timer."""
        if self._moves and self._end is not None:
            self._cleared = True
        else:
            self.forget()

    def timer_at_zero(self) -> None:
        """The timer has just gone to zero."""
        self._cleared = self._cleared or self.is_watching

    def minutes_due(self, now: datetime) -> int | None:
        """Minutes to set again, once, after the last of the speeds."""
        if not self._cleared or self._moves or self._end is None:
            return None
        self._cleared, self._until = False, 0.0
        # At least one: without a timer the motor would never stop.
        return max(1, math.ceil((self._end - now).total_seconds() / MINUTE))
