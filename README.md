# Elica Connect Plus

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)
[![Validate](https://github.com/robertomarturano/elica-connect-plus/actions/workflows/validate.yml/badge.svg)](https://github.com/robertomarturano/elica-connect-plus/actions/workflows/validate.yml)
![Version](https://img.shields.io/badge/version-2.0.0--beta.1-blue.svg)
![HA min](https://img.shields.io/badge/Home%20Assistant-2026.1%2B-41BDF5.svg)

Home Assistant integration for **Elica Connect** range hoods, the ones controlled with the Elica Connect app. It works through the Elica cloud, with its own client library.

🇮🇹 [Italiano](README.it.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md)

> Verified on: **Elica Illusion** (model 8, product code PRF0172645B). Home Assistant 2026.1 or later.

## What you can do with it

- Start the hood when the hob is on, and raise the speed with the air quality
- Switch it off by itself some minutes after cooking
- Receive a notice when the grease filter must be washed
- Use the lights of the hood as courtesy lights in the evening

## Entities

- **Fan** — speeds with a name (low, medium, high, intensive, boost) and automatic mode
- **Light** — brightness, adjustable white and five named tones
- **Ambient light** — second light, where present
- **Timer** — minutes before the hood switches off
- **Filter** — efficiency of the grease filter
- **Air quality** — from excellent to very poor, while the hood measures it
- **Speed timer** — minutes before the hood lowers an intensive speed
- **Speed in words** — optional, for dashboards and voice
- **Connection** — whether the cloud reaches the hood; off after 5 minutes without it
- **Charcoal filter, fault code** — diagnostics, disabled at first

The state arrives live. A command is shown at once and taken back, with an explanation, if the cloud refuses it.

## How the data arrives

Changes arrive within a couple of seconds from the Elica cloud. A complete read is made every 5 minutes, or every 30 seconds while the live messages are missing.

## Hoods

New installations recognize the functions of models 2 to 10 by themselves. Only model 8 has been verified on a real hood: the others follow the description of the manufacturer. For any other hood the fan, the light and the filter work, and the rest is enabled with the codes found with [DISCOVERY.md](custom_components/elica_connect_plus/DISCOVERY.md).

## Installation

1. HACS → ⋮ → *Custom repositories*: add this repository as **Integration**
2. Install **Elica Connect Plus** and restart Home Assistant
3. *Settings → Devices & services → Add integration*: choose **Elica Connect Plus**
4. Enter the account of the Elica Connect app

Without HACS, copy `custom_components/elica_connect_plus` into the `custom_components` folder and restart. To remove it, delete the entry in *Devices & services*, then the folder or the HACS download.

## Updating from 1.0

Entities, names and options stay the same. The recognition by model is off for existing installations: turn it on in the options. Read the [release notes](docs/releases/2.0.0-beta.1.md) for the changes to the percentages of the fan.

## Options

| Option | What it does |
|---|---|
| Recognize the functions by model | Uses the speeds and the functions of the model. New entities may appear and hoods with four speeds change their percentages. Only model 8 (Illusion) has been verified. |
| Discovery: write the codes in the log | Every change is written with the prefix 🔍 DISCOVERY. Turn it off when you have finished: the log grows quickly. |
| Code of the air quality | Illusion: 112. |
| Value of code 64 in automatic mode | Adds the auto preset to the fan. Illusion: 16. |
| Code of the light colour | Adjusts the white of the main light, warm to cold. Illusion: 97. |
| Code of the ambient light | Adds a second light. Illusion: 100. |
| Code of the ambient light colour | Only if the ambient light can change its white; Illusion cannot. |
| Code of the switch-off timer | Illusion: 432. |
| Code of the speed timer | Minutes before the hood lowers an intensive speed by itself. Illusion: 69. |
| Add a sensor with the speed in words | Useful for dashboards and spoken messages. |
| Minutes between two reads | From 1 to 60. Live messages arrive anyway: this is only a check. |
| Keep the hood awake | At every read, repeats the current brightness to the hood. Only for hoods that leave the Wi-Fi. |
| Server of the live messages | Change it only if Elica moves it. |
| Port of the live messages | Normally 8883, always encrypted. |

## Limits

The hood has no local control: without internet, or without the Elica cloud, it cannot be read or commanded. Resetting the filters, the presets of the app and the statistics are not available. The integration and the Elica app use the same cloud user: they may disconnect each other from the live messages for a moment. It has not been observed.

## If something does not work

- **The entities are unavailable.** The Elica cloud does not answer. Check that the app works, then wait: the integration tries again by itself.
- **Home Assistant asks to sign in again.** The password has changed. Enter the new one in the notice, or use *Reconfigure*.
- **The connection sensor is off.** The hood is not reaching the cloud. Check its Wi-Fi; if it does not come back, disconnect it from the power for a minute.
- **A command comes back after a moment.** The cloud refused it or the hood did not confirm it within 40 seconds. The message explains the reason.
- **The air quality is unavailable.** The hood publishes it only while it measures it, usually in automatic mode.

## Guides

- [Automations](docs/automations.md)
- [Dashboard](docs/dashboard.md)
- [Alexa](docs/alexa.md)
- [Compatibility](docs/COMPATIBILITY.md)
- [Known bugs](docs/releases/KNOWN_BUGS.md)

## Development

Pull requests go to `beta`: see [CONTRIBUTING.md](CONTRIBUTING.md). GitHub runs HACS, Hassfest and Ruff; the maintainer runs the complete tests before every publication. License: [MIT](LICENSE).

## Disclaimer

**Elica Connect Plus is an independent, unofficial project. It is not
affiliated with, authorized by, or endorsed by Elica S.p.A.**, provider of
the Elica Connect system and its ecosystem. "Elica", "Elica Connect" and all
related names, marks and logos are trademarks of Elica S.p.A. or their
respective owners, used here for identification purposes only. This
integration relies on a reverse-engineered, undocumented interface that may
change or stop working at any time.

The software is provided "as is", without warranty of any kind. The authors
and contributors accept **no liability** for any damage to appliances or
property, malfunction, data loss, service disruption or account issues
arising from its use. **You use it entirely at your own risk.**

See [DISCLAIMER.md](DISCLAIMER.md) for the full text (available in English,
Italiano, Deutsch, Español and Français).
