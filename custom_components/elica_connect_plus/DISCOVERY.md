# Finding the codes of a hood

![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Every function of an Elica hood is a number, the code, with a value. The integration knows the models 1 to 9. For another hood, or to enable a function by hand, find its code once and write it in the options.

## Known codes

| Code | Meaning | Values |
|---|---|---|
| 5 | faults | 0–255 |
| 6 | faults of the control panel | 0–255 |
| 11 | type of hob | 0–3 |
| 45 | sensor calibration | 0–255 |
| 48 | motor profile | 0–2 |
| 53 | actuator | 0–4 |
| 64 | fan mode | 1 manual, 4, 5 and 8 boost, 16, 20 and 24 auto, 129 delayed off |
| 68 | first fan timer | minutes |
| 69 | speed timer | minutes: 15 at speed 4, 5 at speed 5 |
| 70 | light mode | 0 manual, 1 automatic |
| 71 | remote command | 0/1 |
| 72 | remote commands enabled | 0/1 |
| 80 | style of the control panel, model 6 only | not described |
| 96 | main light | 0–100 |
| 97 | main light colour | 0 warm, 100 cold |
| 100 | ambient light | 0–100 |
| 101 | ambient light colour | 0–100 |
| 110 | fan speed | 0–5 |
| 112 | air quality | 1 excellent to 5 very poor |
| 128, 129, 130 | level of the grease, charcoal and auxiliary filters | 0–100 |
| 131 | filters in use | 1 grease, 3 also charcoal |
| 432 | switch-off timer | minutes left |

Codes 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 and 128 to 131 and the meaning of 5 come from the description of the manufacturer and have not been verified; the same is true of the values 5, 20, 24 and 129 of code 64. The others have been verified on an Illusion.

## Search with discovery mode

1. In *Settings → Devices & services → Elica Connect Plus → Configure → Support and discovery → Discovery of the codes* turn on **Discovery: write the codes in the log**. No restart is needed.
2. Open *Settings → System → Logs*, choose *Show full logs* (menu ⋮) and search for `DISCOVERY`.
3. Change **one** thing with the app or the remote control. The log shows the code that moved, for example `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. A code without a known meaning has the mark `[UNKNOWN]`.
4. Repeat the change in the other direction, to be sure.
5. Write the code in the options and turn discovery off: the log grows quickly.

## Without the log

Download the diagnostics from the device page, change one thing, download them again and compare the `state_cache` sections. Personal data is hidden. With discovery on, `last_messages` also holds the last 50 messages of the hood: names and numbers are visible, texts and identifiers are not. They stay in memory, never in the history, and disappear at a restart.

## Good to know

- Air quality (112) arrives only while the hood measures it, usually in automatic mode: until then the sensor is unknown.
- Never send unknown codes to try them: they act on a real appliance.

Found a code or verified a model? Open a **Capability report** issue: it helps everybody.
