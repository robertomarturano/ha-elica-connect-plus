# ADR-0015 — The timer is set again after a new speed

## Status
Accepted — 31 December 2026, asked by the owner. It adds one case to [ADR-0012](ADR-0012-complete-state-of-the-hood.md), which had rejected a timer set again by the integration.

## Context
On 31 December 2026, on the observed hood, the timer went to zero 0.9 seconds after a command for another speed, before the cloud had answered it. The motor went on without an end, and nobody had asked for that. The measures of the same day suggest that the cloud counts the minutes, not the hood.

ADR-0012 rejected setting the timer again when the motor starts after the timer. There the user has done the two things in the wrong order, and an error says so before anything happens. Here the user has done nothing wrong, and without an action the motor may run for hours.

## Decision
- Before a new speed or the automatic mode, asked from Home Assistant with the motor on, the integration remembers when the timer ends. If the timer is reported at zero while the command is on its way, or within 30 seconds from its acceptance, the timer is set again with the minutes left, rounded up, and at least one.
- It acts only after having seen the zero, in a live message or in a read. A hood that keeps its timer receives nothing.
- After more speeds in a row the timer is set once, after the last one. The end stays the one of the first timer, also after many changes: a timer told within two minutes from it is the same one.
- Nothing is set if the motor is switched off, if somebody sets or cancels the timer from Home Assistant, or if the speed was refused and the timer is untouched. A speed accepted by the cloud and lost by the hood, or without an answer, counts as a new speed: the timer is at zero all the same. If the motor off is refused, the timer comes back.
- One attempt, with the rules of every command. If it fails, a notification says that the motor may not stop by itself; it goes away with a new timer, with a choice of the user or with the motor off. If it is accepted and lost, the usual notification tells it.
- A change from the application or the remote control is left alone: its author may want no timer.

## Alternatives
- Only explain it in the guide: the motor would still run without an end after a simple change of speed.
- Set the timer without waiting for the zero: a useless command for the hoods that keep it.

## Consequences
- The timer can end about a minute earlier than the first one, or up to a minute later, and half a minute more if the command waits for a hood that reconnects. Measured on 30 and 31 December 2026, on one hood: a timer of N minutes reaches zero after about N-1 (10 in 9 min 10 s, 5 in 4 min 11 s, 3 in 2 min 2 s). In the test of the timer set again the zero came 49 seconds before the first end.
- Limit accepted by the owner on 31 December 2026: no minute is added to make up for it. The guides already say that the motor can stop up to a minute early. A timer of one minute, the least that is set again, was not measured: it may last a few seconds only.
- If another timer is asked and refused after the old one was cleared, the old one does not come back: the error of the command tells it.
- Limit accepted: near the end each change of speed gives one more minute, so the motor does not stop while the changes go on less than a minute apart.
- Limit accepted: if the motor off has no answer, the timer is set again, because the motor may still be on. If it was off, a countdown is shown with the motor still; it starts nothing.
- Limit accepted: a hood that keeps its timer, with a change of speed in the last 30 seconds, gets a timer of one minute at its natural end.
- For a moment the timer can show zero.
- A timer cancelled from the application within 30 seconds from a new speed can be set again.
- After a restart or a reload nothing is set.
- The entity of the timer has to be enabled, as it is at first.
