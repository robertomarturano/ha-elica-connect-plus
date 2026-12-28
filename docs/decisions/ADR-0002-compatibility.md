# ADR-0002 — Compatibility up to the current Home Assistant release

## Status
Accepted — 27 December 2026.

## Decision
- Support extends from the minimum in `hacs.json` to the current stable Home Assistant release, including future years.
- Validation tools are not pinned: every run uses the latest stable version.
- Exception, 28 December 2026: the GitHub actions of the workflows are pinned to a commit, for security. Dependabot proposes the new ones every month. HACS, Hassfest and Ruff keep running at their latest version.
- The minimum does not rise without a decision recorded here.
- [Compatibility](../guides/compatibility.md) states only the level of evidence obtained.

## Consequences
A new Home Assistant or tool release can make validation fail without a change in the repository. The finding is corrected, not suppressed.
