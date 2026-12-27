# ADR-0005 — Own client library

## Status
Accepted — 27 December 2026.

## Decision
- The connection with the Elica cloud is a library of this project, in `elica_api`. It does not import Home Assistant and can become a separate package later.
- Every file of the integration has been written again for version 2.0.0 from the description of the protocol. The code of version 1.0.0, which came from an earlier project, is no longer used.
- Known models describe their own functions. An option written by the user always wins, and existing installations keep their behaviour until the user turns the recognition on.
- Unverified models are declared as such.

## Consequences
Entity identifiers and stored options do not change. The history and the changelog keep the origin of version 1.0.0.
