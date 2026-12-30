# ADR-0013 — A command waits for a hood that is reconnecting

## Status
Accepted — 30 December 2026. It changes one point of [ADR-0011](ADR-0011-confirmation-of-the-commands.md), "the integration never sends a command again"; the rest holds, with [ADR-0012](ADR-0012-complete-state-of-the-hood.md).

## Context
The Wi-Fi module of the observed hood starts again up to 28 times an hour. In those seconds the cloud refuses a command with HTTP 422, and the owner or an automation has to repeat it. A refused command has had no effect: repeating it cannot act twice.

## Decision
- If the cloud has said that the hood is away for less than 30 seconds, a command waits for its return: a notice or any message of the hood. After 30 seconds from the loss it is sent all the same, because the notice can be wrong.
- After HTTP 422 the command waits for the return, and is sent once more. All its waits end 30 seconds after it was asked, also in a queue. Never a third time.
- No other failure is repeated: after a network error, a limit or a fault of the cloud the hood may have received the command. An accepted command is never sent again.
- There is no wait without the live messages, when the hood has been away for longer, or when the entry is closed. A refused command is not repeated when a newer one asks something for the same codes; before the first request, instead, both go in their order.
- If in the meantime the hood reports the value asked for, nothing is sent, unless an older command without an answer may still change it. The check of the timer with the motor off is made again before the second request.
- The option that keeps the hood awake is withdrawn. Its value stays in the saved options, ignored, so that the version before still finds it.

## Alternatives
- Only wait, without repeating: fewer commands recovered, because the notice of the loss often comes after the refusal.
- Repeat also the accepted commands that were lost: a late command would act twice.

## Consequences
- An action can last up to 30 seconds more, and the other commands of the same hood wait for their turn.
- A command accepted by the cloud and lost by the hood is still possible: the notice of the loss comes late. A notification tells it.
- After a restart a waiting command is forgotten, never sent.
