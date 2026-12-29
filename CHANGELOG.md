# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
adheres to [Semantic Versioning](https://semver.org/). A number such as BUG-001 is
the one of the corrected bug in the [known bugs](docs/releases/known-bugs.md).

## [2.0.0-beta.3] - 2026-12-29

### Changed

- The README files say to load the page of Home Assistant again after the installation:
  the icons of the settings appear only then

### Fixed

- An emptied field of the options goes back to its first value, instead of keeping the
  old one without a word (BUG-023)
- The hood starts also when a file of the settings dialog is missing (BUG-022)
- The flags appear in the list of the languages also when Home Assistant loads it late (BUG-021)
- The Portuguese texts name the menus as in European Portuguese (BUG-019)
- The Italian README gives the right name to the page of HACS for custom repositories (BUG-020)

## [2.0.0-beta.2] - 2026-12-28

Only on the `beta` branch, without a release.

### Added

- **Settings menu**: the options are in six pages with an icon each and a button
  back to the menu; a page saves only its own options
- **Language of the integration**: automatic, or one of the seven for names,
  states, messages and settings, whatever the language of Home Assistant
- The README files say at the top the minimum and the last checked version of Home Assistant

### Changed

- Security policy: fixes go to the latest version of `beta`, and from 2.0.0 on also
  to the latest stable release; version 1.0.0 receives none

### Fixed

- *Check for updates* of Home Assistant also asks GitHub about the integration (BUG-015)
- The option of the notice of new versions names the page where the notice is:
  Settings → System → Updates (BUG-016)
- The disclaimer says that GitHub sees the address of the home also after each
  restart and when you check for updates (BUG-018)

## [2.0.0-beta.1] - 2026-12-28

Only on the `beta` branch, without a release.

### Added

- Own client library for the Elica cloud; every file has been written again
- **Five fan speeds**: low, medium, high, intensive and boost
- Recognition of the functions by model for new installations (option
  *Recognize the functions by model* for the existing ones)
- **Discovery** of the first hood in the home network, by its DHCP name
- Categories and connectivity for the Marketplace
- **Connection** sensor, and optional sensors for the charcoal filter, the
  fault code, the speed timer and the speed in words
- **Last messages** of the hood in the diagnostics while discovery is on, with
  private data hidden (idea of [@aqualx](https://github.com/aqualx) in #1)
- **Reconfigure**: change the account without removing the hood
- **Discovery mode** in the options, with the names of the known codes
- Release channels `beta` and `stable`, compatibility page and known bugs
- **Notice of new versions** for those who copy the files by hand: once a day the
  integration asks GitHub, without an account. It installs nothing. On at first;
  with the Marketplace or HACS it does nothing, because they tell already
- Dutch and European Portuguese, in the interface and in every guide

### Changed

- **Licence:** free for noncommercial purposes, [PolyForm Noncommercial 1.0.0](LICENSE); commercial use needs the
  written permission of the author. Version 1.0.0 stays under MIT
- Disclaimer written again, clearer, with data, safety and the MQTT library
- The repository is now `ha-elica-connect-plus`; the old address still works
- New icon, original and without text
- Clearer names for some sensors in Italian, German and French; the IDs of
  existing installations stay
- **Breaking:** Home Assistant 2026.7 or later is required
- **Breaking:** fan percentages are now 20, 40, 60, 80 and 100 instead of 25,
  50, 75 and 100, and the `boost` preset is speed 5 instead of speed 4
- A failed command raises a translated Home Assistant error
- The reads stay frequent until the live messages really arrive
- Air quality and filter are *unknown*, not *unavailable*, while only their
  value is missing
- **Breaking:** the entities are unavailable while the hood is offline, except
  the connection sensor and the filter
- **Breaking:** the fan has the name of the hood; the entity IDs stay
- Commands to the fan, to the lights and to the timer are sent in order
- From Home Assistant 2026.12 a cloud out of reach is logged as information

### Removed

- Version 1.0.0 will be removed from the releases when 2.0.0 is published;
  existing installations keep working, without corrections
- Option *Minutes between two reads*: the complete read is every 5 minutes

### Fixed

- The switch-off timer uses the request of the vendor, because the old one was
  cancelled by the hood after a few minutes (BUG-010)
- `fan.turn_on` with a preset uses the preset (BUG-001)
- The fifth speed can be selected, and `boost` selects it (BUG-004)
- A hood that the cloud says is offline is no longer shown as available (BUG-003)
- A password changed while the integration runs asks to sign in at once (BUG-002)
- Automatic mode is recognized also while the motor runs at a boost speed (BUG-008)
- A light effect that does not exist raises an error instead of being ignored (BUG-012)
- The device page shows the real serial number (BUG-013)
- An unusable answer of the cloud no longer stops the other values
- The Alexa example for the skill set up by hand says the language of the Echo (BUG-014)
- The README explains the installation from the Marketplace of Home Assistant
  2026.11, and why it asks for a GitHub account
- The guides are complete in every language of the interface
- The README files no longer describe tests that are not in the repository (BUG-007)
- The options can be opened on every supported version of Home Assistant; on
  2024.11 they could not (BUG-006)

## [1.0.0] - 2026-07-11

First public version, derived from an earlier project by Benedetto Siddi.

[2.0.0-beta.3]: https://github.com/robertomarturano/ha-elica-connect-plus/releases/tag/v2.0.0-beta.3
[2.0.0-beta.2]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/b7b12a8
[2.0.0-beta.1]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/59d904d
[1.0.0]: https://github.com/robertomarturano/ha-elica-connect-plus/releases/tag/v1.0.0
