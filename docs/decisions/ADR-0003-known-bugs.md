# ADR-0003 — Defect register and public known bugs

## Status
Accepted — 27 December 2026.

## Decision
- One register holds every defect: number, severity, status, affected releases, release with the correction, tests. A number is never reused.
- A defect is `OPEN`, `FIXED` (corrected and covered by a test or check) or `VERIFIED` (also observed on a real hood).
- Every release lists its known bugs in its notes and in [Known bugs](../releases/known-bugs.md).
- The changelog names, with its number, every bug that a version corrects (28 December 2026). A bug born and corrected before any version had it is not named.
- An uncorrected vulnerability is not described in public before its correction.

## Consequences
Publishing a version requires a dated review of its known bugs, even when there are none.
