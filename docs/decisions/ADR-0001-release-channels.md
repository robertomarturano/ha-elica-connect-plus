# ADR-0001 — Beta and stable release channels

## Status
Accepted — 27 December 2026.

## Decision
- `beta` receives every change and the pre-releases. Their tags have a suffix, for example `v1.1.0-beta.1`.
- `stable` receives only stable releases. Their tags have no suffix, for example `v1.1.0`. It starts from the published version 1.0.0.
- The release workflow refuses a tag whose commit is not on the branch of its channel or whose number differs from the manifest.
- The public repository contains the integration, its documentation and the workflows. Development tools, tests and work notes are kept by the maintainer, who runs the complete validation before every publication. HACS, Hassfest and Ruff run on GitHub.

## Consequences
Pull requests go to `beta`. Published tags are not moved: a correction gets a new version.
