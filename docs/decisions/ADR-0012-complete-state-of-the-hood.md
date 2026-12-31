# ADR-0012 — The complete state of the hood tells how a command went

## Status
Accepted — 30 December 2026. It replaces the end of the wait of [ADR-0011](ADR-0011-confirmation-of-the-commands.md); the rest of that decision holds. [ADR-0015](ADR-0015-timer-after-a-new-speed.md) adds one case in which the timer is set again.

## Context
On the observed hood the message about a change can go missing. On 30 December 2026 three commands had no confirmation after 40 seconds: two had been carried out at once and were reported after 123 and 126 seconds, one had been lost. In each case the answer came with the complete state that the hood sends by itself about every three minutes, or after it joins the network again. Going back to the old state after 40 seconds was wrong two times out of three.

## Decision
- After 40 seconds the cloud is read once, as before. If the read does not confirm the command and the live messages arrive, the value asked for stays on screen.
- From then on the first message that holds a code of the command decides: the value asked for confirms it; the value of before says that it was lost, and a notification tells it; a third value means that somebody else has moved the hood, without a notification. A later read with the value asked for confirms it too; one with the old value proves nothing.
- In automatic mode the hood changes the speed by itself: only the mode decides, and another speed is not somebody else.
- When an older command had no answer, a read with the value asked for is not a proof either: it can be older than both. Only a message is.
- A read of the cloud without the code of the timer means that no timer runs, except in the 30 seconds after a message about it. It confirms the cancellation, which the complete state never tells.
- In the first 40 seconds the old value proves nothing: a complete state was seen five seconds before the report of the change.
- The wait ends in any case 210 seconds after the answer of the cloud, with one more read. The longest time measured between two complete states was about 190 seconds.
- Without live messages the complete state never comes: the wait ends after 40 seconds. A loss shorter than a minute does not count.
- A timer is refused while the motor is off, because the hood clears it when the motor starts. Only for the code 432, the one that was tried. It is checked again when the turn of the command comes, because the motor may have been refused meanwhile.

## Alternatives
- A notification after 40 seconds with the value asked for still on screen: clearer, but two warnings out of three would have been false.
- Set the timer again after the hood has cleared it: a command that nobody asked for, which can be lost like the others.

## Consequences
- A lost command can look carried out for up to three and a half minutes. The sensors show only what the hood reports.
- Limit accepted: a command that was never reported, then its opposite lost, then no complete state for 210 seconds. The old value of the cloud closes the wait as carried out, and the next complete state shows the truth without a notification.
- The timer is not in the complete state: a lost one is told only at the end of the wait.
