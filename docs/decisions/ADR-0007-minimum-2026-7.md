# ADR-0007 — Minimum Home Assistant 2026.7

## Status
Accepted — 28 December 2026. Replaces [ADR-0004](ADR-0004-minimum-2026-1.md); sets the minimum used by [ADR-0002](ADR-0002-compatibility.md).

## Decision
From version 2.0.0-beta.1 the integration requires Home Assistant 2026.7.0, the same as Levoit Eleva X by the same author: the two projects share modules. The complete tests run on every line from the minimum to the current stable release.

## Consequences
Python 3.14 is the only version to support. Systems from 2026.1 to 2026.6 must update Home Assistant before installing version 2.0.0.
