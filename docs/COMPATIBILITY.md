# Compatibility

The integration supports Home Assistant from the minimum in `hacs.json` (2026.1.0) to the current stable release ([ADR-0002](decisions/ADR-0002-compatibility.md), [ADR-0004](decisions/ADR-0004-minimum-2026-1.md)).

| Home Assistant | Evidence |
|---|---|
| 2026.1 | Complete test suite and import of every module |
| 2026.2 to 2026.9 | Import of every module |
| 2026.10 | Complete test suite and import of every module |
| 2026.11, 2026.12 | Import of every module |

Lines checked: 2026.1, 2026.2, 2026.3, 2026.4, 2026.5, 2026.6, 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Version 1.0.0 remains available for Home Assistant 2024.11 to 2025.12.

Importing a module does not prove that it works with a real hood. A build with the five speeds, earlier than 1.1.0-beta.1, is used every day with an Elica Illusion on Home Assistant 2026.12. Version 1.1.0-beta.1 itself has not been installed on a real system yet.
