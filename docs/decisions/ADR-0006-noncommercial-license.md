# ADR-0006 — Noncommercial licence

## Status
Accepted — 28 December 2026.

## Decision
- From version 2.0.0 the licence is the PolyForm Noncommercial License 1.0.0, official text unchanged. Commercial use needs the written permission of the author.
- Every code file starts with four lines: copyright, licence, commercial use, SPDX name. The licence file is also inside the integration, because it is the part that users install.
- Contributors keep their copyright and allow the author to distribute their work with the project, also under another licence.

## Consequences
- Version 1.0.0 and the copies of the `beta` branch taken before this decision stay under MIT.
- The project is not open source as OSI defines it, and cannot enter the default catalog of HACS and of the Marketplace. It is installed as a custom repository.
- The HACS check of the workflow leaves out the licence, and nothing else.
