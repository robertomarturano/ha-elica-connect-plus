# ADR-0009 — Withdrawal of version 1.0.0

## Status
Accepted — 28 December 2026.

## Decision
The release 1.0.0 is removed when 2.0.0 is published on `stable`. Until then its notes, the README files and the changelog announce it. It is the only exception to the rule of [ADR-0001](ADR-0001-release-channels.md) on published tags.

## Consequences
Installed copies keep working, without corrections. The old code stays in the history of `stable`. The protection of the tags is suspended only for this removal, with the owner's approval, then restored.
