# Compatibility

🇮🇹 [Italiano](compatibility.it.md) · 🇩🇪 [Deutsch](compatibility.de.md) · 🇪🇸 [Español](compatibility.es.md) · 🇫🇷 [Français](compatibility.fr.md) · 🇳🇱 [Nederlands](compatibility.nl.md) · 🇵🇹 [Português](compatibility.pt.md)

The supported versions and models, and how they have been checked.

## Home Assistant

From 2026.1 to the current stable release. The minimum rises only with a [decision](../decisions/ADR-0004-minimum-2026-1.md).

| Home Assistant | Evidence |
|---|---|
| 2026.1 | Complete test suite and import of every module |
| 2026.2 to 2026.9 | Import of every module |
| 2026.10 | Complete test suite and import of every module |
| 2026.11 | Import of every module |
| 2026.12 | Complete test suite, strict types, import of every module, and a real hood |

Lines checked: 2026.1, 2026.2, 2026.3, 2026.4, 2026.5, 2026.6, 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

For Home Assistant from 2024.11 to 2025.12 version 1.0.0 remains available, but it no longer receives corrections.

## What has been tried on a real hood

An Elica Illusion with Home Assistant 2026.12.3, since 27 December 2026.

| Function | State |
|---|---|
| Sign-in, reads and live messages | verified |
| Commands with version 2.0.0-beta.1 | not tried yet |
| Switch-off timer with the new request | not tried yet |
| Discovery in the home network | not tried: the hood was already set up |

## Hoods

The number is the `index` under `model` in the diagnostics. Only model 7 has been verified; the others follow the description of the manufacturer.

| Model | Speeds | Adjustable white | Ambient light | Air quality | Automatic | Timer |
|---|---|---|---|---|---|---|
| 1 | 4 | yes | no | no | no | no |
| 2 | 5 | no | no | no | no | no |
| 3 | 5 | no | no | no | no | no |
| 4 | 5 | yes | yes | no | no | no |
| 5 | 5 | yes | yes | no | no | no |
| 6 | 5 | yes | no | no | no | no |
| **7**, Illusion | 5 | yes | yes | yes | yes | yes |
| 8 | 4 | no | no | no | no | no |
| 9 | 4 | no | no | no | no | no |

"No" means that the integration does not enable it by itself. If your hood has it, find the code with the [discovery guide](../../custom_components/elica_connect_plus/DISCOVERY.md), write it in the options and tell us.

Not supported: hoods that do not work with the Elica Connect app, and the Snap air purifier.

## With other devices and apps

| What | Notes |
|---|---|
| Elica Connect app | works at the same time. The two use the same cloud user: each could interrupt the live messages of the other for a moment, although this has not been observed |
| Remote control and buttons of the hood | always work, and their changes appear in Home Assistant |
| More than one hood | one entry for each; the second is added by hand |
| Alexa, dashboards, automations | see the [guides](../README.md) |

## Network

The hood needs the Wi-Fi and the internet: there is no local control. Home Assistant must reach `cloudprod.elica.com` on port 443 and `cloudprodmqtt.elica.com` on port 8883. If the second is blocked everything works, but the changes arrive within 30 seconds instead of at once.

## Languages

Interface, README and guides are in English, Italian, German, Spanish, French, Dutch and European Portuguese. German, Spanish, French, Dutch and Portuguese have not been checked by a native speaker: corrections are welcome.
