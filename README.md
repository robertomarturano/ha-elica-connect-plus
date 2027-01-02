# Elica Connect Plus

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)
[![Validate](https://github.com/robertomarturano/ha-elica-connect-plus/actions/workflows/validate.yml/badge.svg)](https://github.com/robertomarturano/ha-elica-connect-plus/actions/workflows/validate.yml)
![Version](https://img.shields.io/badge/version-2.0.0--beta.13-blue.svg)
![HA min](https://img.shields.io/badge/Home%20Assistant-2026.7%2B-41BDF5.svg)

Home Assistant integration for **Elica Connect** range hoods made by [Elica](https://www.elica.com), the ones controlled with the Elica Connect app. It works through the Elica cloud, with its own client library.

![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Tried on: **Elica Illusion** (model 7, product code PRF0172645B). [Compatibility](docs/guides/compatibility.md) says what has been verified with this version and what has not.

<!-- index:start -->
**Contents**

1. [Home Assistant versions](#home-assistant-versions)
2. [What you can do with it](#what-you-can-do-with-it)
3. [Entities](#entities)
4. [How the data arrives](#how-the-data-arrives)
5. [Hoods](#hoods)
6. [Installation](#installation)
7. [Removal](#removal)
8. [Updating from 1.0](#updating-from-10)
9. [Options](#options)
10. [Limits](#limits)
11. [If something does not work](#if-something-does-not-work)
12. [Guides](#guides)
13. [Development](#development)
14. [Licence](#licence)
15. [Thanks](#thanks)
16. [Disclaimer](#disclaimer)
<!-- index:end -->

## Home Assistant versions

| Version | Home Assistant |
|---|---|
| Minimum | **2026.7.0** |
| Checked up to | **2026.12** |

Every version of the integration is checked on all the monthly releases of Home Assistant between these two.

## What you can do with it

- Start the hood when the hob is on, and raise the speed when the air gets worse
- Switch it off by itself some minutes after cooking
- Receive a notice when the grease filter must be washed
- Use the lights of the hood as courtesy lights in the evening

## Entities

- **Fan**, with the name of the hood — speeds with a name (low, medium, high, intensive, boost) and automatic mode
- **Light** — brightness, adjustable white and five named tones
- **Ambient light** — second light, where present
- **Light brightness** — while the light is on, in percent; unknown when it is off
- **Light tone** — while the light is on, name and temperature in kelvin, such as *Warm (3650 K)*; only with adjustable white
- **Timer** — minutes before the hood switches off
- **Timer end** — time at which the timer switches the motor off
- **Filter** — efficiency of the grease filter
- **Air quality** — from excellent to very poor, while the hood measures it
- **Speed timer** — minutes before the hood lowers an intensive speed
- **Speed** — in words, optional, for dashboards and voice
- **Connection** — whether the cloud reaches the hood. After 5 minutes without contact it shows *Disconnected*, and the other entities, except the filter, become unavailable
- **Charcoal filter, fault code** — diagnostics, disabled at first
- **Elica Connect Plus update** — tells you that a new version is out, if you copied the files by hand; with the Marketplace or HACS it does not exist

The state arrives live. A command is shown at once; if the cloud refuses it, the previous state returns and a message explains why.

## How the data arrives

Changes arrive from the Elica cloud usually within about 20 seconds, at times later. A complete read is made every 5 minutes, or every 30 seconds while the live messages are missing.

## Hoods

New installations recognize the functions of models 1 to 9 automatically. Only model 7 has been verified on a real hood: the others follow the description of the manufacturer. For any other hood the fan, the light and the filter work, and the rest is enabled with the codes found with [DISCOVERY.md](custom_components/elica_connect_plus/DISCOVERY.md).

Not supported: hoods that do not work with the Elica Connect app, and the Snap air purifier, which uses other codes.

## Installation

Before you start, install the Elica Connect app, create an account and add the hood there: it must already work in the app.

Home Assistant may find the hood in the home network by itself and propose it under *Settings → Devices & services*: then only the account is needed. This works for the first hood, if its network name begins with `elccore`, as on the Illusion.

1. From Home Assistant 2026.11: *Settings → Marketplace → Add from link*, then enter `https://github.com/robertomarturano/ha-elica-connect-plus`. Before 2026.11: HACS → ⋮ → *Custom repositories*, add the same address as **Integration**
2. Install **Elica Connect Plus**, restart Home Assistant and load its page again
3. *Settings → Devices & services → Add integration*: choose **Elica Connect Plus**
4. **Email address**: the one you use in the Elica Connect app
5. **Password**: the one of the same account
6. **Hood**: asked only if the account has more than one; add the others one at a time

[![Add the integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Without the Marketplace or HACS, copy `custom_components/elica_connect_plus` into the `custom_components` folder and restart.

**Why a GitHub account:** this integration is added from its address, so Home Assistant asks GitHub whether there is a new version. You connect your own free account only once, and Home Assistant reads only public information. If you disconnect it, the integration keeps working but you no longer get update notices. With the files copied by hand no account is needed: the integration itself looks for a new version once a day and whenever you check for updates, and you can turn this off in the [options](#options).

## Removal

Delete the entry in *Settings → Devices & services*. Then remove it in the Marketplace or in HACS, or delete the folder if you copied it by hand, and restart. Nothing remains to clean up in the app or on the hood.

## Updating from 1.0

**Version 1.0.0 will be removed when 2.0.0 is published.** It will no longer be possible to download it. Where it is already installed it keeps working, but it will not receive corrections: update as soon as 2.0.0 is out.

The entities and their IDs stay the same; the fan now has the name of the hood. The recognition by model is off for existing installations: turn it on in the options. Read the [release notes](docs/releases/2.0.0-beta.13.md) for the changes to the percentages of the fan.

## Options

They are in *Settings → Devices & services → Elica Connect Plus → Configure*, in six pages. Each page saves only its own options.

### Functions of the hood

| Option | What it does |
|---|---|
| Recognize the functions by model | Uses the speeds and the functions of the model. New entities may appear and hoods with four speeds change their percentages. Only model 7 (Illusion) has been verified. |
| Add a sensor with the speed in words | Useful for dashboards and spoken messages. |

### Codes of the functions

| Option | What it does |
|---|---|
| Code of the air quality | Illusion: 112. |
| Value of code 64 in automatic mode | Adds the auto preset to the fan. Illusion: 16. |
| Code of the light colour | Adjusts the white of the main light, warm to cold. Illusion: 97. |
| Code of the ambient light | Adds a second light. Illusion: 100. |
| Code of the ambient light colour | Only if the ambient light can change its white; Illusion cannot. |
| Code of the switch-off timer | Illusion: 432. |
| Code of the speed timer | Minutes before the hood lowers an intensive speed by itself. Illusion: 69. |

### Connection

| Option | What it does |
|---|---|
| Server of the live messages | Change it only if Elica moves it. |
| Port of the live messages | Normally 8883, always encrypted. |

### Language

| Option | What it does |
|---|---|
| Language of the integration | Language of names, states and messages. |

### New versions of the integration

| Option | What it does |
|---|---|
| Check for updates automatically | For those who copied the files by hand: once a day, and whenever you check for updates, Home Assistant asks GitHub whether there is a new version and shows it in Settings → System → Updates. Nothing is downloaded or installed. With the Marketplace or HACS, which tell you already, it does nothing. |

### Support and discovery

With *Report a problem* you describe what happened, read and download a file with the technical data, and open the report on GitHub already filled in. The integration sends nothing: you attach the file and send the report, with your GitHub account.

| Option | What it does |
|---|---|
| Discovery: write the codes in the log | Every change is written with the prefix 🔍 DISCOVERY. Turn it off when you have finished: the log grows quickly. |

## Limits

The hood has no local control: without internet, or without the Elica cloud, it cannot be read or commanded. Resetting the filters, the ready-made programs of the app and its statistics are not available. The integration and the Elica app use the same cloud user: each could interrupt the live messages of the other for a moment, although this has not been observed.

## If something does not work

- **The entities are unavailable.** For 5 minutes the Elica cloud has not answered, or it has not reached the hood: look at the connection sensor. Check that the app works, then wait: the integration tries again by itself.
- **Home Assistant asks to sign in again.** The password has changed. Enter the new one in the request to sign in again, or use *Reconfigure*.
- **The connection sensor shows *Disconnected*.** The hood is not reaching the cloud. Check its Wi-Fi; if it does not come back, disconnect it from the power for a minute.
- **After a command the hood returns to its previous state.** The cloud refused it or the hood did not carry it out. An error message explains a refusal. Otherwise Home Assistant shows the value you chose until the hood reports its state, for three and a half minutes at most: if the command was lost, or the hood could not report it, the previous state comes back and a notification of Home Assistant tells you; it disappears if the confirmation arrives later. If the hood is reconnecting to the cloud, a command waits for it for up to 30 seconds, and if the cloud refuses it because it does not reach the hood, it is sent once more when the hood is back. A command that the cloud has accepted is never sent again.
- **The air quality is unknown.** The hood publishes it only while it measures it, usually in automatic mode.
- **The problem remains.** Report it from *Settings → Devices & services → Elica Connect Plus → Configure → Support and discovery → Report a problem*.

## Guides

- [All the documents](docs/README.md)
- [Automations](docs/guides/automations.md)
- [Dashboard](docs/guides/dashboard.md)
- [Alexa](docs/guides/alexa.md)
- [Timer](docs/guides/timer.md)
- [Compatibility](docs/guides/compatibility.md)
- [Known bugs](docs/releases/known-bugs.md)

## Development

Pull requests go to `beta`: see [CONTRIBUTING.md](CONTRIBUTING.md). GitHub runs HACS, Hassfest and Ruff; the maintainer runs the complete tests before every publication.

## Licence

Free for noncommercial purposes, also to change and share, under the [PolyForm Noncommercial License 1.0.0](LICENSE). Commercial use needs the written permission of the author, Roberto Marturano.

## Thanks

To the authors of [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (EPL 2.0 or 3-clause BSD licence), the library this integration uses to receive live updates. It is a separate project: problems of this integration are reported here, not there.

## Disclaimer

**Elica Connect Plus is a personal, unofficial project. It is not affiliated with, authorized or endorsed by Elica S.p.A.**, nor by Home Assistant. The names and logos mentioned belong to their respective owners. The integration uses an interface that Elica does not document publicly: it may change or stop working at any time.

The software is provided "as is", without warranty. To the maximum extent permitted by law, the author and the contributors are not liable for damages arising from its use.

The full text is in [DISCLAIMER.md](DISCLAIMER.md), in seven languages.
