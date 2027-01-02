# Known bugs

Bugs known in every release. This page is generated.

## 2.0.0-beta.13

No known bugs.

## 2.0.0-beta.12

- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.11

- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.10

- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.9

- **BUG-046** (low, corrected in 2.0.0-beta.11): On the last page of the report of a problem, Enter pressed on a link opens it but also sends the page: "Options saved" takes the place of the steps, and the description has to be written again. The options do not change.
- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.8

- **BUG-045** (low, corrected in 2.0.0-beta.9): In the diagnostics a command for the automatic mode is told as changed by others when the hood reports the mode and its speed together. The hood and the entities are right.
- **BUG-046** (low, corrected in 2.0.0-beta.11): On the last page of the report of a problem, Enter pressed on a link opens it but also sends the page: "Options saved" takes the place of the steps, and the description has to be written again. The options do not change.
- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.7

- **BUG-045** (low, corrected in 2.0.0-beta.9): In the diagnostics a command for the automatic mode is told as changed by others when the hood reports the mode and its speed together. The hood and the entities are right.
- **BUG-046** (low, corrected in 2.0.0-beta.11): On the last page of the report of a problem, Enter pressed on a link opens it but also sends the page: "Options saved" takes the place of the steps, and the description has to be written again. The options do not change.
- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.6

- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-038** (low, corrected in 2.0.0-beta.7): On a hood that never reports the mode of the fan, the notification of a command not confirmed can appear, or stay, although the speed has changed. Not seen on a real hood; the Illusion reports it.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-047** (low, corrected in 2.0.0-beta.12): In the diagnostics the counter of the disconnections of the hood is too low: a disconnection of which the cloud tells only the return is not counted, about one in five. The entities are right.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.5

- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-033** (low, corrected in 2.0.0-beta.6): If the live messages cannot be received, nothing says so, and the state can be up to five minutes old.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-038** (low, corrected in 2.0.0-beta.7): On a hood that never reports the mode of the fan, the notification of a command not confirmed can appear, or stay, although the speed has changed. Not seen on a real hood; the Illusion reports it.
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.4

- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-033** (low, corrected in 2.0.0-beta.6): If the live messages cannot be received, nothing says so, and the state can be up to five minutes old.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-037** (medium, corrected in 2.0.0-beta.5): The switch-off timer goes back to 0 when the motor is turned on after the timer: the hood itself clears it. With the motor already on, the timer works. Seen on a real hood, the Illusion.
- **BUG-038** (low, corrected in 2.0.0-beta.7): On a hood that never reports the mode of the fan, the notification of a command not confirmed can appear, or stay, although the speed has changed. Not seen on a real hood; the Illusion reports it.
- **BUG-039** (medium, corrected in 2.0.0-beta.5): A command carried out by the hood but reported after two minutes is shown as undone after 40 seconds, with a notification.
- **BUG-040** (low, corrected in 2.0.0-beta.5): If the hood ends or clears a timer and its message goes missing, the timer keeps its last value. Not seen on a real hood.
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.3

- **BUG-024** (medium, corrected in 2.0.0-beta.4): If the hood does not confirm a command within 40 seconds, Home Assistant goes back to the old state without a message, although the README promises one.
- **BUG-025** (medium, corrected in 2.0.0-beta.4): One failed read of the cloud makes every entity unavailable, even while the live messages arrive. It can last up to five minutes.
- **BUG-026** (medium, corrected in 2.0.0-beta.4): A read that started before a command can undo it on screen, for up to five minutes, although the hood confirmed it.
- **BUG-027** (medium, corrected in 2.0.0-beta.4): The option that keeps the hood awake can switch off a light just turned on. Turn the option off.
- **BUG-028** (medium, corrected in 2.0.0-beta.4): The switch-off timer can go back to an old value on screen after it is changed or cancelled.
- **BUG-029** (low, corrected in 2.0.0-beta.4): When the cloud does not answer in time, the message says that the command did not arrive, but the hood may have done it.
- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-031** (low, corrected in 2.0.0-beta.4): If the cloud is slow, a command that waits for another one can look undone before it is sent.
- **BUG-032** (low, corrected in 2.0.0-beta.4): Two opposite commands close together: the control can jump back to the first for a moment.
- **BUG-033** (low, corrected in 2.0.0-beta.6): If the live messages cannot be received, nothing says so, and the state can be up to five minutes old.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-036** (medium, corrected in 2.0.0-beta.4): After a refused command, the return to the old state looks like a new command of the same person: an automation that watches the hood can repeat an old command.
- **BUG-037** (medium, corrected in 2.0.0-beta.5): The switch-off timer goes back to 0 when the motor is turned on after the timer: the hood itself clears it. With the motor already on, the timer works. Seen on a real hood, the Illusion.
- **BUG-039** (medium, corrected in 2.0.0-beta.5): A command carried out by the hood but reported after two minutes is shown as undone after 40 seconds, with a notification.
- **BUG-040** (low, corrected in 2.0.0-beta.5): If the hood ends or clears a timer and its message goes missing, the timer keeps its last value. Not seen on a real hood.
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.2

- **BUG-019** (low, corrected in 2.0.0-beta.3): The Portuguese texts name some menus of Home Assistant as in Brazilian Portuguese.
- **BUG-020** (low, corrected in 2.0.0-beta.3): The Italian README gives a wrong name to the page of the custom repositories in HACS.
- **BUG-021** (low, corrected in 2.0.0-beta.3): The flags may be missing in the list of the languages the first time it opens, on systems without colour flags.
- **BUG-022** (low, corrected in 2.0.0-beta.3): If a file of the settings dialog is missing, after an incomplete copy by hand, the hood does not start.
- **BUG-023** (low, corrected in 2.0.0-beta.3): An option emptied in the dialog keeps its old value without a word. Write 0 for a code, or the original address of the server.
- **BUG-024** (medium, corrected in 2.0.0-beta.4): If the hood does not confirm a command within 40 seconds, Home Assistant goes back to the old state without a message, although the README promises one.
- **BUG-025** (medium, corrected in 2.0.0-beta.4): One failed read of the cloud makes every entity unavailable, even while the live messages arrive. It can last up to five minutes.
- **BUG-026** (medium, corrected in 2.0.0-beta.4): A read that started before a command can undo it on screen, for up to five minutes, although the hood confirmed it.
- **BUG-027** (medium, corrected in 2.0.0-beta.4): The option that keeps the hood awake can switch off a light just turned on. Turn the option off.
- **BUG-028** (medium, corrected in 2.0.0-beta.4): The switch-off timer can go back to an old value on screen after it is changed or cancelled.
- **BUG-029** (low, corrected in 2.0.0-beta.4): When the cloud does not answer in time, the message says that the command did not arrive, but the hood may have done it.
- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-031** (low, corrected in 2.0.0-beta.4): If the cloud is slow, a command that waits for another one can look undone before it is sent.
- **BUG-032** (low, corrected in 2.0.0-beta.4): Two opposite commands close together: the control can jump back to the first for a moment.
- **BUG-033** (low, corrected in 2.0.0-beta.6): If the live messages cannot be received, nothing says so, and the state can be up to five minutes old.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-036** (medium, corrected in 2.0.0-beta.4): After a refused command, the return to the old state looks like a new command of the same person: an automation that watches the hood can repeat an old command.
- **BUG-037** (medium, corrected in 2.0.0-beta.5): The switch-off timer goes back to 0 when the motor is turned on after the timer: the hood itself clears it. With the motor already on, the timer works. Seen on a real hood, the Illusion.
- **BUG-039** (medium, corrected in 2.0.0-beta.5): A command carried out by the hood but reported after two minutes is shown as undone after 40 seconds, with a notification.
- **BUG-040** (low, corrected in 2.0.0-beta.5): If the hood ends or clears a timer and its message goes missing, the timer keeps its last value. Not seen on a real hood.
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

## 2.0.0-beta.1

- **BUG-015** (low, corrected in 2.0.0-beta.2): Check for updates of Home Assistant does not ask GitHub about a new version of the integration.
- **BUG-016** (low, corrected in 2.0.0-beta.2): The option for the notice of new versions does not say the page where the notice is.
- **BUG-018** (low, corrected in 2.0.0-beta.2): The disclaimer does not say that GitHub sees the address of the home also after each restart.
- **BUG-019** (low, corrected in 2.0.0-beta.3): The Portuguese texts name some menus of Home Assistant as in Brazilian Portuguese.
- **BUG-020** (low, corrected in 2.0.0-beta.3): The Italian README gives a wrong name to the page of the custom repositories in HACS.
- **BUG-023** (low, corrected in 2.0.0-beta.3): An option emptied in the dialog keeps its old value without a word. Write 0 for a code, or the original address of the server.
- **BUG-024** (medium, corrected in 2.0.0-beta.4): If the hood does not confirm a command within 40 seconds, Home Assistant goes back to the old state without a message, although the README promises one.
- **BUG-025** (medium, corrected in 2.0.0-beta.4): One failed read of the cloud makes every entity unavailable, even while the live messages arrive. It can last up to five minutes.
- **BUG-026** (medium, corrected in 2.0.0-beta.4): A read that started before a command can undo it on screen, for up to five minutes, although the hood confirmed it.
- **BUG-027** (medium, corrected in 2.0.0-beta.4): The option that keeps the hood awake can switch off a light just turned on. Turn the option off.
- **BUG-028** (medium, corrected in 2.0.0-beta.4): The switch-off timer can go back to an old value on screen after it is changed or cancelled.
- **BUG-029** (low, corrected in 2.0.0-beta.4): When the cloud does not answer in time, the message says that the command did not arrive, but the hood may have done it.
- **BUG-030** (medium, corrected in 2.0.0-beta.7): When the cloud leaves out the state of the hood, the old values stay without an end; at the first read the fan and the lights look off instead of unknown.
- **BUG-031** (low, corrected in 2.0.0-beta.4): If the cloud is slow, a command that waits for another one can look undone before it is sent.
- **BUG-032** (low, corrected in 2.0.0-beta.4): Two opposite commands close together: the control can jump back to the first for a moment.
- **BUG-033** (low, corrected in 2.0.0-beta.6): If the live messages cannot be received, nothing says so, and the state can be up to five minutes old.
- **BUG-034** (low, corrected in 2.0.0-beta.7): If the cloud sends the filters in an unexpected form, every entity is unavailable.
- **BUG-035** (low, corrected in 2.0.0-beta.7): If the first read does not have the model of the hood, some functions are missing until the integration is reloaded.
- **BUG-036** (medium, corrected in 2.0.0-beta.4): After a refused command, the return to the old state looks like a new command of the same person: an automation that watches the hood can repeat an old command.
- **BUG-037** (medium, corrected in 2.0.0-beta.5): The switch-off timer goes back to 0 when the motor is turned on after the timer: the hood itself clears it. With the motor already on, the timer works. Seen on a real hood, the Illusion.
- **BUG-039** (medium, corrected in 2.0.0-beta.5): A command carried out by the hood but reported after two minutes is shown as undone after 40 seconds, with a notification.
- **BUG-040** (low, corrected in 2.0.0-beta.5): If the hood ends or clears a timer and its message goes missing, the timer keeps its last value. Not seen on a real hood.
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-044** (medium, corrected in 2.0.0-beta.7): The downloaded diagnostics can hold the name of the hood, or other texts of the cloud, when they arrive under an unexpected name, and the address of a live message server written by the user.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.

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
- **BUG-041** (medium, corrected in 2.0.0-beta.6): Some faults of the Elica cloud during the sign-in are taken for a wrong password, and Home Assistant asks to sign in again.
- **BUG-042** (low, corrected in 2.0.0-beta.6): When the Elica cloud answers that the requests are too many, the reads go on at the same pace.
- **BUG-043** (low, corrected in 2.0.0-beta.6): After a short loss of the live messages the state can stay old for up to five minutes.
- **BUG-048** (low, corrected in 2.0.0-beta.13): On Windows the pages of the documentation show two letters, such as GB or IT, in place of the flags of the languages. The names and the links are right.
