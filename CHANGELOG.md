# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
adheres to [Semantic Versioning](https://semver.org/).

## [2.0.0-beta.1] - Unreleased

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
  cancelled by the hood after a few minutes
- `fan.turn_on` with a preset uses the preset
- A password changed while the integration runs asks to sign in at once
- Automatic mode is recognized also while the motor runs at a boost speed
- A light effect that does not exist raises an error instead of being ignored
- The device page shows the real serial number
- An unusable answer of the cloud no longer stops the other values
- The Alexa example for the skill set up by hand says the language of the Echo
- The README explains the installation from the Marketplace of Home Assistant
  2026.11, and why it asks for a GitHub account
- The guides are complete in every language of the interface

## [1.0.0] - 2026-07-11

First public version, derived from an earlier project by Benedetto Siddi.

[2.0.0-beta.1]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/beta
[1.0.0]: https://github.com/robertomarturano/ha-elica-connect-plus/releases/tag/v1.0.0
