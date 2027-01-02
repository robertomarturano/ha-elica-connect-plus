# Alexa

![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

How to command the hood by voice and how to make an Echo speak. Nothing here is part of the integration: it is the configuration of your Home Assistant.

<!-- index:start -->
**Contents**

1. [What you need](#what-you-need)
2. [Expose the hood](#expose-the-hood)
   1. [Name](#name)
   2. [With the skill set up by hand](#with-the-skill-set-up-by-hand)
3. [What you can say](#what-you-can-say)
4. [Speeds with a name, tones and timer](#speeds-with-a-name-tones-and-timer)
5. [Spoken messages](#spoken-messages)
   1. [Filter to be washed](#filter-to-be-washed)
   2. [Hood left on](#hood-left-on)
6. [If something does not work](#if-something-does-not-work)
<!-- index:end -->

## What you need

| To | You need |
|---|---|
| Command the hood | the Alexa skill of Home Assistant: with Home Assistant Link, the subscription once called Cloud, or [set up by hand](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Hear messages from an Echo | an integration that speaks on it. The examples use *Alexa Media Player*, from HACS |

## Expose the hood

1. Go to *Settings → Voice assistants* and turn on **Alexa**
2. In *Expose* add `fan.hood` and the lights
3. In the Alexa app link the *Home Assistant* skill, then say "Alexa, discover devices"

Do not expose the sensors and the timer: they fill the list and are of little use by voice.

### Name

Alexa uses one name for each entity. The fan has the name of the hood: if Alexa confuses it with something else, give it another name in *Expose*, then discover the devices again.

### With the skill set up by hand

```yaml
alexa:
  smart_home:
    locale: en-US
    filter:
      include_entities:
        - fan.hood
        - light.hood_light
        - light.hood_ambient_light
        - script.hood_boost
    entity_config:
      fan.hood:
        name: Hood
```

`locale` is the language of your Echo, for example `en-GB`: without it, Home Assistant uses `en-US`. With this filter in the file, the choices made in the interface no longer count.

## What you can say

| Sentence | Effect |
|---|---|
| "Alexa, turn on the hood" | lowest speed |
| "Alexa, turn off the hood" | motor off, the light stays as it is |
| "Alexa, set the hood to 60 percent" | third speed |
| "Alexa, turn on the hood light" | last brightness, or full |
| "Alexa, set the hood light to 30 percent" | brightness |
| "Alexa, set the hood light to warm white" | tone, on hoods with adjustable white |

## Speeds with a name, tones and timer

Alexa does not know the presets of a fan, the tones with a name or the timer. Write a script for each one, expose it and say "Alexa, turn on hood boost". The timer script works only with the motor already on: see [Timer](timer.md).

```yaml
script:
  hood_boost:
    alias: Hood boost
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.hood
        data:
          preset_mode: boost
  hood_automatic:
    alias: Hood automatic
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.hood
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Hood warm light
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.hood_light
        data:
          effect: very_warm
  hood_cold_light:
    alias: Hood cold light
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.hood_light
        data:
          effect: very_cool
  hood_timer:
    alias: Hood ten minutes
    sequence:
      - action: number.set_value
        target:
          entity_id: number.hood_timer
        data:
          value: 10
```

A script can also be used in a routine of the Alexa app, for example with a sentence of your choice.

## Spoken messages

In these examples `notify.alexa_media_kitchen` is an Echo named "Kitchen". Every [automation](automations.md) with a notice can speak: replace its last action.

### Filter to be washed

```yaml
alias: Hood - say that the filter must be washed
triggers:
  - trigger: numeric_state
    entity_id: sensor.hood_filter
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "The grease filter is at {{ states('sensor.hood_filter') }} percent: time to wash it."
      data:
        type: announce
```

### Hood left on

Only during the day.

```yaml
alias: Hood - left on
triggers:
  - trigger: state
    entity_id: fan.hood
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: The hood has been on for two hours.
      data:
        type: announce
```

## If something does not work

| Problem | What to do |
|---|---|
| Alexa does not find the hood | check that it is exposed, then discover the devices again |
| "The device is not responding" | the hood or the Elica cloud is offline: see `binary_sensor.hood_connection` |
| Alexa answers with another device | two similar names: change the one of the hood |
| The old name still works, the new one does not | discover the devices again and delete the old one in the app |
| The percentage is not the one you said | the hood goes up to its next speed: there is one every 20 percent, or every 25 on models with four speeds |
| The Echo does not speak | run only that action from the automation editor; check volume and Do Not Disturb |
