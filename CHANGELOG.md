# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
adheres to [Semantic Versioning](https://semver.org/). A number such as BUG-001 is
the one of the corrected bug in the [known bugs](docs/releases/known-bugs.md).

## [2.0.0-beta.13] - 2027-01-02

Only on the `beta` branch, until its release.

### Added

- The README and the long guides, *Automations*, *Dashboard* and *Alexa*, begin with an index of their
  chapters

### Fixed

- On Windows the pages of the documentation show the flags of the languages, no longer two letters such
  as GB or IT (BUG-048)

## [2.0.0-beta.12] - 2027-01-02

Only on the `beta` branch, until its release.

### Changed

- The page *Finding the codes of a hood* lists every code that the integration knows, and says which
  ones have only been read in the description of the manufacturer
- The guide *Compatibility* tells the last complete tests on a real hood: the commands with 2.0.0-beta.8, the
  timer with 2.0.0-beta.9

### Fixed

- The diagnostics count also the disconnections of the hood of which the cloud tells only the end,
  about one in five (BUG-047)

## [2.0.0-beta.11] - 2026-12-31

First pre-release of version 2.

### Changed

- The last page of *Report a problem* has the same buttons as the others: back to the main menu, and
  *Finish*, which closes the window

### Fixed

- On the last page of *Report a problem*, Enter on a link only opens the link; the page with the
  steps stays (BUG-046)

## [2.0.0-beta.10] - 2026-12-31

Not published on its own: its changes arrive with 2.0.0-beta.11.

### Changed

- *Report a problem* has three pages: the description, the content of the file, then what to do on
  GitHub. The last page has no *Submit* button, which only closed the window and seemed to send the
  report. It says where the file goes, and the field on GitHub says it too

## [2.0.0-beta.9] - 2026-12-31

Not published on its own: its changes arrive with 2.0.0-beta.11.

### Added

- The diagnostics, and so the report of a problem, hold the last 500 events with their time, also
  without discovery: codes changed, disconnections of the hood, failed reads. Also the times of the
  start, of the last read and of the last message

### Changed

- A change of speed from Home Assistant no longer leaves the motor without its timer: the timer is
  cleared by the new speed, and the integration sets it again with the minutes left. It can end about a
  minute early. If it cannot be set, a notification tells it

### Fixed

- In the diagnostics a command for the automatic mode is no longer told as changed by others
  (BUG-045)
- The sensor of the tone stays also with a damaged file of the translations, with the temperature
  only

## [2.0.0-beta.8] - 2026-12-31

Only on the `beta` branch, until its release.

### Added

- Two sensors with the brightness and the tone of the light that is on. The tone has its name
  and the temperature, such as `Warm (3650 K)`; both are `unknown` while the light is off

## [2.0.0-beta.7] - 2026-12-30

Not published on its own: its changes arrive with 2.0.0-beta.8.

### Added

- *Report a problem*, in the settings under *Support and discovery*: describe what happened,
  read and download one file with the technical data, and open the report on GitHub already
  filled in. The integration sends nothing
- Diagnostics: the last 50 commands with the answers of the cloud and how they ended, and the
  last 200 lines of the log of the integration, without private data

### Changed

- *Support and discovery* is now a small menu; the discovery option is on its own page
- A fan, a light or a speed that the hood has never reported is `unknown`, no longer off.
  Check the automations that expect `off` just after a start

### Fixed

- When the cloud leaves out the state of the hood, the old values no longer stay without an
  end: after 5 minutes without news the entities that depend on them are unavailable (BUG-030)
- Filters described in an unexpected form no longer make every entity unavailable (BUG-034)
- The model of the hood is remembered: a start at which the cloud leaves it out no longer
  loses functions. A model told later restarts the integration once (BUG-035)
- On hoods that never report the mode of the fan, a speed that has changed is no longer told
  as a lost command (BUG-038)
- The diagnostics hide every text of the cloud that is not technical, whatever the name of its
  field, and an address of the live messages written by the user (BUG-044)

## [2.0.0-beta.6] - 2026-12-30

Only on the `beta` branch, until its release.

### Added

- Diagnostics: disconnections of the hood, losses of the live messages, failed reads and
  refused, repeated and lost commands, since the start and in the last 24 hours; answers of
  the cloud to the last 20 commands

### Changed

- A command given while the hood is reconnecting to the cloud waits for it, up to 30 seconds.
  If the cloud refuses it because it does not reach the hood, it is sent once more when the
  hood is back. A command that the cloud has accepted is never sent again

### Removed

- **Breaking:** the option that keeps the hood awake. It did not prevent the disconnections
  and sent a command every five minutes. The saved value is ignored

### Fixed

- A fault of the Elica cloud during the sign-in is no longer taken for a wrong password
  (BUG-041)
- The reads slow down when the cloud answers that the requests are too many (BUG-042)
- The state is read again as soon as the live messages are back after a loss (BUG-043)
- If the live messages cannot be received, the log says so once and the hood is read every 30
  seconds (BUG-033)

## [2.0.0-beta.5] - 2026-12-30

Only on the `beta` branch, until its release.

### Added

- Timer window, opened from the timer entity: hours and minutes, quick durations, a
  countdown every second
- Sensor with the time at which the timer switches the motor off

### Changed

- A timer is refused while the motor is off, and the message says why: the hood would clear
  it as soon as the motor starts (BUG-037)

### Fixed

- A command carried out by the hood but reported late is no longer shown as undone after 40
  seconds: the value asked for stays until the hood sends its complete state, for three and
  a half minutes at most. The notification appears if the hood reports the old state, or
  nothing in that time; without the live messages the wait is still 40 seconds (BUG-039)
- The timer no longer keeps its last value when the hood ends it and its message goes
  missing (BUG-040)

## [2.0.0-beta.4] - 2026-12-29

Only on the `beta` branch, without a release.

### Changed

- A command refused while the hood is disconnected from the cloud says so

### Fixed

- If the hood does not confirm a command in time, a notification of Home Assistant says
  so and disappears if the confirmation arrives later; the cloud is asked once more
  before (BUG-024)
- One failed read no longer makes the entities unavailable: the last values stay until the
  reads have failed for 5 minutes, the filter for an hour (BUG-025)
- A read that started before a command no longer undoes it on screen (BUG-026)
- The option that keeps the hood awake no longer sends an old brightness (BUG-027)
- The switch-off timer no longer goes back to the value of an older countdown (BUG-028)
- Without a proper answer of the cloud the message says that it is not known whether the
  command arrived (BUG-029)
- The 40 seconds of the confirmation start when the command is sent, not while it waits
  for another one (BUG-031)
- Two opposite commands close together no longer show the first again (BUG-032)
- The return to the old state after a refused command is no longer signed by the person
  who sent it, so an automation does not take it for a new command (BUG-036)

## [2.0.0-beta.3] - 2026-12-29

Only on the `beta` branch, without a release.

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

[2.0.0-beta.4]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/beta
[2.0.0-beta.3]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/f17f3c6
[2.0.0-beta.2]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/b7b12a8
[2.0.0-beta.1]: https://github.com/robertomarturano/ha-elica-connect-plus/tree/59d904d
[1.0.0]: https://github.com/robertomarturano/ha-elica-connect-plus/releases/tag/v1.0.0
