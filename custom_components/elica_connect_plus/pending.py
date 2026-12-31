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
from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any

from .elica_api import Code, is_auto

# How long the hood has to report a change by itself; then the cloud is read once.
CONFIRMATION_TIME = 40
# The report of a change can go missing, while every three minutes or so the hood sends its complete
# state, which tells how it went: this is the longest wait for it.
LONGEST_WAIT = 210
# After this time a read of the cloud is trusted again on a command that had no confirmation.
DOUBT_TIME = 600
# At rest the cloud leaves the timer out; just after a message it can be a little behind the hood.
TIMER_LAG = 30


@dataclass(eq=False, slots=True)
class CommandRecord:
    """What happened to a command, for the diagnostics; it keeps nothing else alive."""

    number: int
    codes: dict[int, int]
    asked: float
    time: str
    # One for each request: two if it was sent again.
    answers: list[dict[str, Any]] = field(default_factory=list)
    outcome: str | None = None
    seconds: float | None = None

    def end(self, outcome: str) -> None:
        """Note how it ended; only the first word counts, except for one that comes true late."""
        if self.outcome is None or (self.outcome, outcome) == ("lost", "confirmed_late"):
            self.outcome = outcome
            self.seconds = round(time.monotonic() - self.asked, 1)


@dataclass(eq=False, slots=True)
class Command:
    """Codes sent together."""

    number: int
    codes: tuple[int, ...]
    asked: float
    record: CommandRecord
    # False while it waits for its turn, and after a refusal.
    sent: bool = False
    tried: bool = False
    # When it was first sent no older command could still change its codes. Decided then: what
    # the hood says later about the older one does not tell whether it can still act.
    alone: bool = False
    wishes: dict[int, Wish] = field(default_factory=dict, repr=False)
    # Both None until the cloud has accepted it.
    accepted: float | None = None
    end: float | None = None
    # The hood said nothing in its first time: the next message with its codes decides.
    late: bool = False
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
    # The value of before is the one asked for, but these older commands may have changed it: only
    # a message can tell.
    older: tuple[Wish, ...] = ()
    # It was idle before the long wait, which makes every wish expect an answer.
    already: bool = False

    @property
    def unsure(self) -> bool:
        """Tell whether an old value proves nothing."""
        return bool(self.older)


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

    @property
    def is_busy(self) -> bool:
        """Tell whether a command still waits for the hood."""
        return bool(self._queues)

    def outcome(self, record: CommandRecord) -> str:
        """How a command ended, or that it still waits."""
        if record.outcome is not None:
            return record.outcome
        queued = {w.command.number for queue in self._queues.values() for w in queue}
        return "waiting" if record.number in queued else "replaced"

    def asked_at(self, code: int) -> float | None:
        """When the value on screen was asked, if the hood has not confirmed it yet."""
        queue = self._queues.get(code)
        return queue[-1].command.asked if queue else None

    def is_certain(self, code: int) -> bool:
        """Tell whether no command can still change what the hood has reported."""
        return code not in self._queues and code not in self._doubts

    def refused(self, command: Command) -> None:
        """It has had no effect: until it is sent again no message can answer it."""
        # Nor has a message during the request, which came too early.
        command.record.outcome = command.record.seconds = None
        command.sent = False

    def settle_if_done(self, command: Command) -> bool:
        """Tell whether the hood has said, since the command was asked, that it is as asked.

        Never after an older command that could still act: then only sending again is safe.
        """
        # The hood reports only the changes: one code is enough, the rest was already as asked.
        done = command.alone and any(
            self._reported_at.get(code, 0) > command.asked for code in command.codes
        ) and all(self._is_done(code, wish) for code, wish in command.wishes.items())
        if done:
            self._settle(command)
        return done

    def is_last(self, command: Command) -> bool:
        """Tell whether nothing newer was asked for its codes."""
        return all(queue[-1].command.number <= command.number
                   for code in command.codes if (queue := self._queues.get(code)))

    # --- what the hood says

    def message(self, codes: Mapping[int, int]) -> bool:
        """Take a live message: only the codes it holds can confirm a command.

        Tell whether it shows that a command was lost.
        """
        confirmed, true = set(), set()
        self.reported |= codes
        for code in codes:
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
                true |= {queue[n].command for n in done}
                self._keep(code, queue[done[-1] + 1 :])
            elif (
                queue and queue[-1].command.end and self._is_idle(queue[-1].command)
                # The same message may have confirmed it by another code, and left this one free.
                and not (queue[-1].command in confirmed and self._is_done(code, queue[-1]))
            ):
                # Nothing was on its way: somebody has moved the hood after the command.
                queue[-1].command.record.end("moved_by_others")
                self.refuse(queue[-1].command)
        for command in confirmed - true:
            command.record.end("replaced")
        for command in confirmed:
            # The hood reports only the changes: the rest was already as asked. A code that it
            # has never reported will not be reported now.
            rest = self._wishes(command)
            if all(c not in self.reported or self._is_done(c, wish) for c, wish in rest):
                self._settle(command)
        late = {queue[-1].command for queue in self._queues.values() if queue[-1].command.late}
        return any([self._decide(command, codes) for command in late])

    def _decide(self, command: Command, codes: Mapping[int, int]) -> bool:
        """End a long wait if the message contradicts it; tell whether the command was lost."""
        wishes = self._wishes(command)
        wrong = [(c, w) for c, w in wishes if c in codes and not self._is_done(c, w)]
        if self._speed_is_free and any(code == Code.FAN_MODE for code, _ in wishes):
            # Still automatic: the hood changes the speed by itself, and only the mode decides.
            wrong = [(code, wish) for code, wish in wrong if code != Code.FAN_SPEED]
        if not wrong:
            return False
        if all(
            self._is_still(code, wish.before) or any(self._is_done(code, old) for old in wish.older)
            for code, wish in wrong
        ):
            self._lose(command, [code for code, _ in wrong])
            return True
        # Neither the old value nor the one asked for: somebody else has moved the hood.
        command.record.end("moved_by_others")
        self.refuse(command)
        return False

    def read(self, codes: Mapping[int, int], started: float) -> None:
        """Take a read of the cloud, except what the hood has reported after its start."""
        if codes and self.timer not in codes and self.timer == Code.TIMER and self.reported.get(self.timer):
            # No timer: its end, or its cancellation, may never be told by a message.
            if self._reported_at.get(self.timer, started - TIMER_LAG) <= started - TIMER_LAG:
                codes = {**codes, self.timer: 0}
        for code, value in codes.items():
            if self._reported_at.get(code, started) > started:
                continue
            self.reported[code] = value
            self._look_at_lost(code)
            if doubt := self._doubts.get(code):
                wish, since = doubt
                done = started > since and self._is_done(code, wish) and not wish.unsure
                if done or started > since + DOUBT_TIME:
                    del self._doubts[code]
        for command in {queue[-1].command for queue in self._queues.values()}:
            # An old value proves nothing, the new one does.
            if command.late and all(
                (self._is_done(c, wish) and not wish.unsure) or self._is_silent(command, c)
                for c, wish in self._wishes(command)
            ):
                self._settle(command)

    # --- what the hood is asked

    def ask(self, codes: Mapping[int, int]) -> Command:
        """Show some codes at once."""
        values: dict[int, int | None] = dict(codes)
        if Code.FAN_MODE in codes:
            # Mode and speed of the motor are one choice.
            values.setdefault(Code.FAN_SPEED, None)
        self._asked += 1
        now = time.monotonic()
        record = CommandRecord(self._asked, dict(codes), now, datetime.now(UTC).isoformat())
        command = Command(self._asked, tuple(values), now, record)
        for code, value in values.items():
            before = self.reported.get(code)
            idle = value is None or (self.is_certain(code) and before == value)
            queue = self._queues.setdefault(code, [])
            older = list(queue)
            if code in self._doubts:
                older.append(self._doubts[code][0])
            unsure = value is not None and before == value
            # Automatic mode asks for no speed.
            asked = tuple(old for old in older if old.value is not None) if unsure else ()
            command.wishes[code] = Wish(command, value, before, idle, asked)
            queue.append(command.wishes[code])
        return command

    def sent(self, command: Command) -> None:
        """It is its turn: from now on the hood can answer it. Also when it is sent again."""
        if not command.tried:
            command.alone = all(
                self._queues[code][0] is wish and code not in self._doubts
                for code, wish in command.wishes.items()
            )
        for code, wish in command.wishes.items():
            # A message during the first request may have answered it too early.
            queue = self._queues.setdefault(code, [])
            if wish not in queue:
                queue.append(wish)
        command.sent = command.tried = True

    def accepted(self, command: Command) -> None:
        """The cloud has taken the command: it replaces the older ones, and the hood has its time."""
        command.accepted = now = time.monotonic()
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
        command.record.end("refused" if command.tried else "not_sent")
        for code in command.codes:
            self._drop(code, lambda wish: wish.command is command)

    def abandon(self, command: Command) -> None:
        """Without an answer nobody knows what the hood received: show what it reports."""
        command.record.end("no_answer")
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

    def hurry(self) -> None:
        """Without live messages the complete state will not come: end the long waits."""
        for queue in self._queues.values():
            for wish in queue:
                if wish.command.late:
                    wish.command.end = time.monotonic()

    def close(self, command: Command, *, read: bool, patient: bool = False) -> bool:
        """End a wait; tell whether something was lost. Without a read an old value proves nothing.

        With patience the first end is not the last: the complete state of the hood is awaited.
        """
        command.closing = False
        if command not in self._ends():
            # Confirmed or replaced in the meantime, or a newer one has no answer yet.
            return False
        wishes = self._wishes(command)
        lost = [
            code for code, wish in wishes
            if not (read or wish.idle or self._reported_at.get(code, 0) > command.asked)
            or not (self._is_done(code, wish) or self._is_silent(command, code))
        ]
        if patient and not command.late:
            # The last read proves nothing about them, the complete state will.
            lost += [code for code, wish in wishes if wish.unsure and code not in lost]
        if not lost:
            self._settle(command)
            return False
        if patient and not command.late and command.accepted is not None:
            command.late = True
            command.end = command.accepted + LONGEST_WAIT
            for code, wish in wishes:
                wish.before, wish.already, wish.idle = self.reported.get(code), wish.idle, False
            return False
        self._lose(command, lost)
        return True

    def _lose(self, command: Command, lost: list[int]) -> None:
        """Show what the hood reports, and remember what it was asked."""
        wishes = self._wishes(command)
        command.record.end("lost")
        self.refuse(command)
        self._lost |= {
            code: Lost(wish, self.reported.get(code))
            for code, wish in wishes if code in lost or wish.value is None
        }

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
        command.record.end("confirmed")
        for code, _ in self._wishes(command):
            self._doubts.pop(code, None)
        self.refuse(command)

    # --- comparisons

    @property
    def _speed_is_free(self) -> bool:
        """In automatic mode the hood chooses the speed."""
        return is_auto(self.reported.get(Code.FAN_MODE), self.auto)

    def _look_at_lost(self, code: int) -> None:
        """Forget a lost wish when it comes true late, or when something else has moved the hood."""
        if (lost := self._lost.get(code)) is None:
            return
        if code == Code.FAN_SPEED and Code.FAN_MODE in self._lost and self._speed_is_free:
            return
        if lost.wish.value is not None and self._is_done(code, lost.wish):
            del self._lost[code]
            command = lost.wish.command
            self._lost = {
                c: other for c, other in self._lost.items()
                if c in self.reported or other.wish.command is not command
            }
            if code == Code.FAN_MODE:
                # The speed waited for it.
                self._look_at_lost(Code.FAN_SPEED)
            if all(
                self._is_done(c, wish) or self._is_silent(command, c)
                for c, wish in command.wishes.items()
            ):
                command.record.end("confirmed_late")
        elif not self._is_still(code, lost.shown):
            # The other codes of the command may not change, and would never say it.
            command = lost.wish.command
            self._lost = {c: other for c, other in self._lost.items() if other.wish.command is not command}

    def _is_still(self, code: int, before: int | None) -> bool:
        """Tell whether a code is as before; an old countdown goes on by itself."""
        value = self.reported.get(code)
        if code == Code.FAN_MODE and is_auto(before, self.auto):
            return is_auto(value, self.auto)
        return value == before or (code == self.timer and 0 < (value or 0) < (before or 0))

    def _is_silent(self, command: Command, code: int) -> bool:
        """Tell whether the hood never reports a code, and another one of the command came true."""
        return code not in self.reported and any(
            other in self.reported and wish.value is not None
            and not (wish.idle or wish.already) and self._is_done(other, wish)
            for other, wish in command.wishes.items()
        )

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
