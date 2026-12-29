# Known bugs

Bugs known in every release. This page is generated.

## 2.0.0-beta.3

No known bugs.

## 2.0.0-beta.2

- **BUG-019** (low, corrected in 2.0.0-beta.3): The Portuguese texts name some menus of Home Assistant as in Brazilian Portuguese.
- **BUG-020** (low, corrected in 2.0.0-beta.3): The Italian README gives a wrong name to the page of the custom repositories in HACS.
- **BUG-021** (low, corrected in 2.0.0-beta.3): The flags may be missing in the list of the languages the first time it opens, on systems without colour flags.
- **BUG-022** (low, corrected in 2.0.0-beta.3): If a file of the settings dialog is missing, after an incomplete copy by hand, the hood does not start.
- **BUG-023** (low, corrected in 2.0.0-beta.3): An option emptied in the dialog keeps its old value without a word. Write 0 for a code, or the original address of the server.

## 2.0.0-beta.1

- **BUG-015** (low, corrected in 2.0.0-beta.2): Check for updates of Home Assistant does not ask GitHub about a new version of the integration.
- **BUG-016** (low, corrected in 2.0.0-beta.2): The option for the notice of new versions does not say the page where the notice is.
- **BUG-018** (low, corrected in 2.0.0-beta.2): The disclaimer does not say that GitHub sees the address of the home also after each restart.
- **BUG-019** (low, corrected in 2.0.0-beta.3): The Portuguese texts name some menus of Home Assistant as in Brazilian Portuguese.
- **BUG-020** (low, corrected in 2.0.0-beta.3): The Italian README gives a wrong name to the page of the custom repositories in HACS.
- **BUG-023** (low, corrected in 2.0.0-beta.3): An option emptied in the dialog keeps its old value without a word. Write 0 for a code, or the original address of the server.

## 1.0.0

- **BUG-001** (medium, corrected in 2.0.0-beta.1): Turning the fan on with a preset (`fan.turn_on` with `preset_mode`) ignores the preset and starts at speed 1. Use `fan.set_preset_mode`, which also turns the fan on.
- **BUG-002** (medium, corrected in 2.0.0-beta.1): If the Elica password changes while the integration is running, the entities become unavailable and the request to sign in again appears only after a reload or restart.
- **BUG-003** (low, corrected in 2.0.0-beta.1): Connection notices sent by the Elica cloud are discarded, so the hood can look available while it is offline.
- **BUG-004** (medium, corrected in 2.0.0-beta.1): The fifth fan speed cannot be selected, and `boost` selects speed 4.
- **BUG-006** (medium, corrected in 2.0.0-beta.1): On Home Assistant 2024.11 the options cannot be opened. Later versions are not affected.
- **BUG-007** (low, corrected in 2.0.0-beta.1): The README files describe a test suite that is not in the public repository and an old number of tests.
- **BUG-008** (low, corrected in 2.0.0-beta.1): While the hood runs automatically at a boost speed, the automatic mode is not shown.
- **BUG-010** (medium, corrected in 2.0.0-beta.1): The switch-off timer may return to 0 after a few minutes at most, without switching the hood off.
- **BUG-012** (low, corrected in 2.0.0-beta.1): A light effect that does not exist is ignored without an error: the light turns on with the old colour.
- **BUG-013** (low, corrected in 2.0.0-beta.1): The device page shows the cloud identifier as the serial number of the hood.
- **BUG-014** (low, corrected in 2.0.0-beta.1): The Alexa example for the skill set up by hand does not say the language: Home Assistant then uses American English.
- **BUG-023** (low, corrected in 2.0.0-beta.3): An option emptied in the dialog keeps its old value without a word. Write 0 for a code, or the original address of the server.
