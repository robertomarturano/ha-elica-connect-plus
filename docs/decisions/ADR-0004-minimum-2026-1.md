# ADR-0004 — Minimum Home Assistant 2026.1

## Status
Accepted — 27 December 2026. Replaced by [ADR-0007](ADR-0007-minimum-2026-7.md) on 28 December 2026, before any release. Sets the minimum used by [ADR-0002](ADR-0002-compatibility.md).

## Decision
From version 2.0.0-beta.1 the integration requires Home Assistant 2026.1.0. The code that supported older versions is removed.

## Consequences
HACS does not offer the new versions to older systems. Version 1.0.0 stays available for them without corrections.
