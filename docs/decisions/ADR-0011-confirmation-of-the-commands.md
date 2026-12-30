# ADR-0011 — Confirmation of the commands and age of the values

## Status
Accepted — 29 December 2026. [ADR-0013](ADR-0013-a-hood-that-is-reconnecting.md) lets a refused command be sent once more and withdraws the option that keeps the hood awake.

## Context
The observed hood joins the network again very often: about two hundred requests of an address in one day. A command sent in those seconds can be lost, although the cloud accepted it, or is confirmed late.

## Decision
- A command is shown at once and waits 40 seconds from the answer of the cloud. Only a message that holds its code confirms it; a read or a message about something else does not.
- When the time ends the cloud is read once more. If the value is not the one asked for, the last reported state is shown again and a notification of Home Assistant says it: one for each hood, removed when the confirmation arrives, when a new command replaces it or when something else moves the hood.
- The integration never sends a command again: the hood may already have carried it out.
- Only the controls show a value not confirmed yet. The sensors always show what the hood reports.
- A read never replaces a value that changed after its start.
- When a read fails, the last values stay for 5 minutes from the first failed read, or from the last live message if it is newer. With reads five minutes apart one failure changes nothing, and a value can be about ten minutes old. The filter, which only the reads bring, stays for one hour from the last good read.
- A command replaces an older one only when the cloud accepts it. If it is refused, the older one is on screen again and is still awaited. After a lost answer nobody knows what the hood received: the reported state is shown.
- The option that keeps the hood awake repeats a brightness only if it is certain: not after a command that the hood has not confirmed, until a message, a read with the value asked for, or a read ten minutes later.

## Alternatives
- Wait for the confirmation inside the action: a clear error, but every automation would stop for up to 40 seconds.
- Send the command again: refused, because a late command would then act twice.

## Consequences
- One more read of the cloud for each command not confirmed, also for one that seems to change nothing: the hood could have been moved while it was away.
- A command that seems to change nothing is withdrawn without a notification if the hood reports another value before the end: it cannot be told whether somebody moved the hood afterwards, or it was already so. The reported value is shown.
- With two opposite commands close together, a control can still show the first for a moment if the hood reports them in the wrong order. With on, off and on again within a few seconds the confirmation of the first counts for the third: if the third is lost, nothing tells it, but the control shows what the hood reports.
