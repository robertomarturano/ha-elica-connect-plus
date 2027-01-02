# Automations

![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Thirteen examples ready to paste, one for each block: *Settings → Automations & scenes → Create automation → Create new automation → ⋮ → Edit in YAML*.

<!-- index:start -->
**Contents**

1. [Before you start](#before-you-start)
2. [Values you can use](#values-you-can-use)
3. [Cooking](#cooking)
   1. [Start the hood while cooking](#start-the-hood-while-cooking)
   2. [Follow the hob](#follow-the-hob)
   3. [Switch off after cooking](#switch-off-after-cooking)
   4. [Ten more minutes, with the timer of the hood](#ten-more-minutes-with-the-timer-of-the-hood)
4. [Air](#air)
   1. [Automatic mode when the air gets worse](#automatic-mode-when-the-air-gets-worse)
   2. [Notice when the air stays very poor](#notice-when-the-air-stays-very-poor)
5. [Light](#light)
   1. [Light together with the fan](#light-together-with-the-fan)
   2. [Courtesy light at night](#courtesy-light-at-night)
6. [Filter](#filter)
   1. [Remember to wash it](#remember-to-wash-it)
7. [Safety and faults](#safety-and-faults)
   1. [Hood left on](#hood-left-on)
   2. [Switch everything off when nobody is home](#switch-everything-off-when-nobody-is-home)
   3. [Hood offline](#hood-offline)
   4. [Fault](#fault)
8. [Good to know](#good-to-know)
<!-- index:end -->

## Before you start

The examples use a hood named "Hood" and an English Home Assistant. Yours has other IDs: they are on the page of the device. If the integration was installed before version 2.0, the ID of the fan ends with `_fan`.

| In the examples | What it is | Where it comes from |
|---|---|---|
| `fan.hood` | the hood: speeds and automatic mode | always present |
| `light.hood_light` | main light | always present |
| `number.hood_timer` | minutes before the hood switches off | hoods with the timer |
| `sensor.hood_air_quality` | air quality in words | hoods with the sensor |
| `sensor.hood_filter` | efficiency of the grease filter, 100 is clean | always present |
| `binary_sensor.hood_connection` | whether the cloud reaches the hood | always present |
| `sensor.hood_fault_code` | fault code, 0 is no fault | disabled at first: enable it |
| `sensor.induction_hob_power` | power of the hob, in watts | yours |
| `binary_sensor.kitchen_motion` | motion in the kitchen | yours |
| `notify.mobile_app_your_phone` | notices on the phone | the Home Assistant app |

## Values you can use

| Function | Values |
|---|---|
| Named speeds | `low`, `medium`, `high`, `intensive`, `boost`; `auto` where present. Hoods with four speeds have no `intensive` |
| Percentage | 20, 40, 60, 80, 100; with four speeds 25, 50, 75, 100. Others go up to the next speed |
| Tones of the light | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, or a colour temperature from 2700 to 6500 K |
| Air quality | `excellent`, `good`, `fair`, `poor`, `very_poor`; the `level` attribute goes from 1 to 5 |
| Timer | minutes from 0 to 240; 0 cancels |

## Cooking

### Start the hood while cooking

```yaml
alias: Hood - start while cooking
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.hood
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.hood
    data:
      percentage: 40
```

### Follow the hob

Full speed on heavy cooking, medium again when the power goes down.

```yaml
alias: Hood - follow the hob
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 2000
    for: "00:01:00"
    id: strong
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 1500
    for: "00:02:00"
    id: normal
conditions:
  - condition: state
    entity_id: fan.hood
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hood
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Switch off after cooking

```yaml
alias: Hood - off after cooking
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.hood
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.hood
```

### Ten more minutes, with the timer of the hood

The timer does not depend on Home Assistant: it goes on even if Home Assistant is restarted in the meantime. Do not use it together with the previous one. The motor must already be on when the timer is set: see [Timer](timer.md).

```yaml
alias: Hood - ten more minutes after cooking
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.hood
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hood
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.hood_timer
    data:
      value: 10
```

## Air

### Automatic mode when the air gets worse

It needs the automatic mode. Many hoods publish the air quality only while they measure it: with the fan off the value may be unknown, and then this automation does not start.

```yaml
alias: Hood - automatic on poor air
triggers:
  - trigger: state
    entity_id: sensor.hood_air_quality
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.hood
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hood
    data:
      preset_mode: auto
```

### Notice when the air stays very poor

Air quality is a word: to compare it with a number use the `level` attribute.

```yaml
alias: Hood - the air stays very poor
triggers:
  - trigger: numeric_state
    entity_id: sensor.hood_air_quality
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hood
      message: The air in the kitchen has been very poor for ten minutes. Open a window.
```

## Light

### Light together with the fan

```yaml
alias: Hood - light with the fan
triggers:
  - trigger: state
    entity_id: fan.hood
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.hood
    from: "on"
    to: "off"
    id: stopped
actions:
  - if:
      - condition: trigger
        id: started
    then:
      - action: light.turn_on
        target:
          entity_id: light.hood_light
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.hood_light
```

### Courtesy light at night

```yaml
alias: Hood - courtesy light at night
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.hood_light
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.hood_light
    data:
      brightness_pct: 30
      effect: very_warm
  - wait_for_trigger:
      - trigger: state
        entity_id: binary_sensor.kitchen_motion
        to: "off"
        for: "00:03:00"
    timeout: "00:30:00"
  - action: light.turn_off
    target:
      entity_id: light.hood_light
```

## Filter

### Remember to wash it

Every Saturday, only while the filter needs it. After washing it, reset the filter in the Elica app or with the remote control.

```yaml
alias: Hood - wash the filter
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.hood_filter
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hood
      message: "The grease filter is at {{ states('sensor.hood_filter') }} percent: time to wash it."
```

## Safety and faults

### Hood left on

```yaml
alias: Hood - left on
triggers:
  - trigger: state
    entity_id: fan.hood
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hood
      message: The hood has been on for two hours.
```

### Switch everything off when nobody is home

```yaml
alias: Hood - off when nobody is home
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.hood
  - action: light.turn_off
    target:
      entity_id: light.hood_light
```

### Hood offline

The connection sensor tells the two cases apart: the hood is missing, or the cloud does not answer.

```yaml
alias: Hood - offline
triggers:
  - trigger: state
    entity_id: fan.hood
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hood
      message: >-
        {% if is_state('binary_sensor.hood_connection', 'off') %}The hood has lost the Wi-Fi or the power.
        {% else %}The Elica cloud does not answer.{% endif %}
```

### Fault

The meaning of the codes is not published: look at the display of the hood or in the app.

```yaml
alias: Hood - fault
triggers:
  - trigger: numeric_state
    entity_id: sensor.hood_fault_code
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hood
      message: "The hood reports the fault code {{ states('sensor.hood_fault_code') }}."
```

## Good to know

- **Fireplaces and boilers.** A hood that sends the air outside, in a room with a fireplace, a stove or a gas boiler, can draw the exhaust fumes, which are poisonous, back into the room. There, start it automatically only if the automation first checks that a window is open.
- **Offline hood.** While the entities are unavailable Home Assistant skips the commands without an error. The state after an absence is a change too: use `from` and `to` to avoid a false start, as in the example of the light.
- **Commands in a row** reach the hood one at a time, in order.
- **Intensive speeds do not last.** The hood itself lowers them after some minutes: `sensor.hood_speed_timer` shows how many are left.
- **Remote control and app** change the same entities: an automation cannot tell who gave the command.
