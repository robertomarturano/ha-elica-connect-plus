# Known bugs

Bugs known in every release. This page is generated.

## 2.0.0-beta.1

No known bugs.

## 1.0.0

- **E-001** (medium, open): Turning the fan on with a preset (`fan.turn_on` with `preset_mode`) ignores the preset and starts at speed 1. Use `fan.set_preset_mode`, which also turns the fan on.
- **E-002** (medium, open): If the Elica password changes while the integration is running, the entities become unavailable and the request to sign in again appears only after a reload or restart.
- **E-003** (low, open): Connection notices sent by the Elica cloud are discarded, so the hood can look available while it is offline.
- **E-004** (medium, open): The fifth fan speed cannot be selected, and `boost` selects speed 4.
- **E-006** (medium, open): On Home Assistant 2024.11 the options cannot be opened. Later versions are not affected.
- **E-007** (low, open): The README files describe a test suite that is not in the public repository and an old number of tests.
- **E-008** (low, open): While the hood runs automatically at a boost speed, the automatic mode is not shown.
- **E-010** (medium, open): The switch-off timer may return to 0 after a few minutes at most, without switching the hood off.
- **E-012** (low, open): A light effect that does not exist is ignored without an error: the light turns on with the old colour.
- **E-013** (low, open): The device page shows the cloud identifier as the serial number of the hood.
- **E-014** (low, open): The Alexa example for the skill set up by hand does not say the language: Home Assistant then uses American English.
