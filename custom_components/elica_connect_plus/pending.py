# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""What the hood reported and what it was asked to do.

Every code has the queue of the values asked for, the last one on screen. A command takes the place
of the older ones only when the cloud accepts it: a refused one leaves the queue, and what was
there before is on screen again.
"""

import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass

from .elica_api import Code, is_auto

# How long a sent value is shown before the hood confirms it.
CONFIRMATION_TIME = 40
# After this time a read of the cloud is trusted again on a command that had no confirmation.
DOUBT_TIME = 600


@dataclass(eq=False, slots=True)
class Command:
    """Codes sent together."""

    number: int
    codes: tuple[int, ...]
    asked: float
    # False while it waits for its turn.
    sent: bool = False
    # None until the cloud has accepted it.
    end: float | None = None
    # Its time is over and the cloud is being read once more.
    closing: bool = False


@dataclass(eq=False, slots=True)
class Wish:
    """Value that a command asks for a code."""

    command: Command
    # None: the hood chooses, as the speed in automatic mode.
    value: int | None
    before: int | None
    # The hood already is as asked, and nothing older is on its way: it will not report anything.
    idle: bool


@dataclass(eq=False, slots=True)
class Lost:
    """Wish that the hood did not confirm in time, and what was shown instead."""

    wish: Wish
    shown: int | None


class HoodCodes:
    """Codes of a hood: a value older than a command or a message never replaces it."""

    def __init__(self) -> None:
        self.reported: dict[int, int] = {}
        # Values of `Features`: the automatic modes and the countdown have their own comparison.
        self.auto = 0
        self.timer = 0
        self._asked = 0
        self._queues: dict[int, list[Wish]] = {}
        self._lost: dict[int, Lost] = {}
        # Last wish that the hood has not answered yet, and since when.
        self._doubts: dict[int, tuple[Wish, float]] = {}
        self._reported_at: dict[int, float] = {}

    # --- what is shown

    @property
    def waiting(self) -> dict[int, int]:
        """Values on screen that the hood has not confirmed yet."""
        last = {code: queue[-1].value for code, queue in self._queues.items()}
        return {code: value for code, value in last.items() if value is not None}

    def shown(self, code: int) -> int | None:
        """Value asked for, while it waits for the hood; then the reported one."""
        return self.waiting.get(code, self.reported.get(code))

    @property
    def unconfirmed(self) -> dict[int, int]:
        """Values that the hood did not confirm in time."""
        return {c: lost.wish.value for c, lost in self._lost.items() if lost.wish.value is not None}

    def is_certain(self, code: int) -> bool:
        """Tell whether no command can still change what the hood has reported."""
        return code not in self._queues and code not in self._doubts

    # --- what the hood says

    def message(self, codes: Mapping[int, int]) -> None:
        """Take a live message: only the codes it holds can confirm a command."""
        confirmed = set()
        for code, value in codes.items():
            self.reported[code] = value
            self._reported_at[code] = time.monotonic()
            self._doubts.pop(code, None)
            self._look_at_lost(code)
            queue = self._queues.get(code, [])
            done = [
                n for n, wish in enumerate(queue)
                if wish.command.sent and wish.value is not None and self._is_done(code, wish)
            ]
            if done:
                # The older ones have been carried out before, or never will be.
                confirmed |= {wish.command for wish in queue[: done[-1] + 1]}
                self._keep(code, queue[done[-1] + 1 :])
            elif queue and queue[-1].command.end and self._is_idle(queue[-1].command):
                # Nothing was on its way: somebody has moved the hood after the command.
                self.refuse(queue[-1].command)
        for command in confirmed:
            # The hood reports only the changes: the rest was already as asked. A code that it
            # has never reported will not be reported now.
            rest = self._wishes(command)
            if all(c not in self.reported or self._is_done(c, wish) for c, wish in rest):
                self._settle(command)

    def read(self, codes: Mapping[int, int], started: float) -> None:
        """Take a read of the cloud, except what the hood has reported after its start."""
        for code, value in codes.items():
            if self._reported_at.get(code, started) > started:
                continue
            self.reported[code] = value
            self._look_at_lost(code)
            if doubt := self._doubts.get(code):
                wish, since = doubt
                done = started > since and self._is_done(code, wish)
                if done or started > since + DOUBT_TIME:
                    del self._doubts[code]

    # --- what the hood is asked

    def ask(self, codes: Mapping[int, int]) -> Command:
        """Show some codes at once."""
        values: dict[int, int | None] = dict(codes)
        if Code.FAN_MODE in codes:
            # Mode and speed of the motor are one choice.
            values.setdefault(Code.FAN_SPEED, None)
        self._asked += 1
        command = Command(self._asked, tuple(values), time.monotonic())
        for code, value in values.items():
            before = self.reported.get(code)
            idle = value is None or (self.is_certain(code) and before == value)
            self._queues.setdefault(code, []).append(Wish(command, value, before, idle))
        return command

    def sent(self, command: Command) -> None:
        """It is its turn: from now on the hood can answer it."""
        command.sent = True

    def accepted(self, command: Command) -> None:
        """The cloud has taken the command: it replaces the older ones, and the hood has its time."""
        now = time.monotonic()
        command.end = now + CONFIRMATION_TIME
        for code in command.codes:
            self._lost.pop(code, None)
            self._drop(code, lambda wish: wish.command.number < command.number)
        for code, wish in self._wishes(command):
            # The hood may have moved while the command was in the queue.
            wish.idle = wish.idle and self._is_done(code, wish)
            if not wish.idle:
                self._doubts[code] = (wish, now)

    def refuse(self, command: Command) -> None:
        """The command had no effect."""
        for code in command.codes:
            self._drop(code, lambda wish: wish.command is command)

    def abandon(self, command: Command) -> None:
        """Without an answer nobody knows what the hood received: show what it reports."""
        now = time.monotonic()
        self._doubts |= {code: (wish, now) for code, wish in self._wishes(command)}
        for code in command.codes:
            self._drop(code, lambda wish: wish.command.number <= command.number)

    # --- end of the wait

    def _ends(self) -> dict[Command, float]:
        """Accepted commands on screen; under a newer one they wait for its answer."""
        last = {queue[-1].command for queue in self._queues.values()}
        covered = {wish.command for queue in self._queues.values() for wish in queue[:-1]}
        return {c: c.end for c in last - covered if c.end is not None and not c.closing}

    @property
    def next_end(self) -> float | None:
        """When the first command ends its wait."""
        return min(self._ends().values(), default=None)

    def overdue(self) -> list[Command]:
        """Commands just out of time: read the cloud, then close them."""
        now = time.monotonic()
        late = [command for command, end in self._ends().items() if end <= now]
        for command in late:
            command.closing = True
        return late

    def close(self, command: Command, *, read: bool) -> bool:
        """End a wait; tell whether something was lost. Without a read an old value proves nothing."""
        command.closing = False
        if command not in self._ends():
            # Confirmed or replaced in the meantime, or a newer one has no answer yet.
            return False
        wishes = self._wishes(command)
        lost = [
            code for code, wish in wishes
            if not self._is_done(code, wish)
            or not (read or wish.idle or self._reported_at.get(code, 0) > command.asked)
        ]
        if not lost:
            self._settle(command)
            return False
        self.refuse(command)
        self._lost |= {
            code: Lost(wish, self.reported.get(code))
            for code, wish in wishes if code in lost or wish.value is None
        }
        return True

    # --- queues

    def _wishes(self, command: Command) -> list[tuple[int, Wish]]:
        return [(c, w) for c in command.codes for w in self._queues.get(c, ()) if w.command is command]

    def _is_idle(self, command: Command) -> bool:
        return all(wish.idle for _, wish in self._wishes(command))

    def _keep(self, code: int, wishes: list[Wish]) -> None:
        if wishes:
            self._queues[code] = wishes
        else:
            self._queues.pop(code, None)

    def _drop(self, code: int, condition: Callable[[Wish], bool]) -> None:
        self._keep(code, [wish for wish in self._queues.get(code, ()) if not condition(wish)])

    def _settle(self, command: Command) -> None:
        """The hood is as asked."""
        for code, _ in self._wishes(command):
            self._doubts.pop(code, None)
        self.refuse(command)

    # --- comparisons

    def _look_at_lost(self, code: int) -> None:
        """Forget a lost wish when it comes true late, or when something else has moved the hood."""
        if (lost := self._lost.get(code)) is None:
            return
        value = self.reported[code]
        if lost.wish.value is not None and self._is_done(code, lost.wish):
            del self._lost[code]
        elif value != lost.shown and not (code == self.timer and 0 < value < (lost.shown or 0)):
            # The other codes of the command may not change, and would never say it.
            command = lost.wish.command
            self._lost = {c: other for c, other in self._lost.items() if other.wish.command is not command}

    def _is_done(self, code: int, wish: Wish) -> bool:
        """Tell whether the reported value is the effect of a command."""
        value = self.reported.get(code)
        if wish.value is None or value is None or value == wish.value:
            return wish.value is None or value is not None
        if code == Code.FAN_MODE and is_auto(wish.value, self.auto):
            return is_auto(value, self.auto)
        if code == self.timer and value != wish.before:
            # The countdown may skip the value sent, but it cannot run faster than the clock.
            run = 1 + int((time.monotonic() - wish.command.asked) // 60)
            return 0 < value < wish.value <= value + run
        return False
