# Dashboard

![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Cards for the hood, from the simplest to the most complete. Add them with *Edit dashboard → Add card → Manual*, then paste the YAML.

<!-- index:start -->
**Contents**

1. [Before you start](#before-you-start)
2. [Everything in one card](#everything-in-one-card)
3. [Tones of the light](#tones-of-the-light)
4. [Timer](#timer)
   1. [Buttons](#buttons)
   2. [Minutes left](#minutes-left)
5. [Filter and air](#filter-and-air)
   1. [Filter as a gauge](#filter-as-a-gauge)
   2. [Last twelve hours](#last-twelve-hours)
   3. [Badge at the top of the page](#badge-at-the-top-of-the-page)
6. [Problems](#problems)
   1. [Warning when the hood is offline](#warning-when-the-hood-is-offline)
   2. [Details](#details)
7. [Round buttons that show the active speed](#round-buttons-that-show-the-active-speed)
8. [If a card does not work](#if-a-card-does-not-work)
<!-- index:end -->

## Before you start

The examples use a hood named "Hood" and an English Home Assistant. Yours has other IDs: they are on the page of the device. If the integration was installed before version 2.0, the ID of the fan ends with `_fan`.

The names on the buttons are free. The values of `preset_mode` and `effect` are not: they are listed in [Automations](automations.md#values-you-can-use).

## Everything in one card

Speeds, light, air and filter, only with cards of Home Assistant. If your hood does not measure the air quality, delete that tile.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.hood
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.hood_light
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.hood_air_quality
      - type: tile
        entity: sensor.hood_filter
```

For the second light repeat the tile of the light with `light.hood_ambient_light`. From Home Assistant 2026.9 the feature `light-effect` adds a menu with the tones.

## Tones of the light

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Very warm
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hood_light
      data:
        effect: very_warm
  - type: button
    name: Warm
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hood_light
      data:
        effect: warm
  - type: button
    name: Neutral
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hood_light
      data:
        effect: neutral
  - type: button
    name: Cool
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hood_light
      data:
        effect: cool
  - type: button
    name: Very cool
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hood_light
      data:
        effect: very_cool
```

## Timer

The motor must already be on. The timer entity also opens a window with a countdown: see [Timer](timer.md).

### Buttons

```yaml
type: horizontal-stack
cards:
  - type: button
    name: 5 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hood_timer
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hood_timer
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hood_timer
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hood_timer
      data:
        value: 30
  - type: button
    name: Cancel
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hood_timer
      data:
        value: 0
```

### Minutes left

This card appears only while the timer runs, and lets you add or remove minutes.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.hood_timer
    above: 0
card:
  type: tile
  entity: number.hood_timer
  name: Minutes left
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filter and air

### Filter as a gauge

```yaml
type: gauge
entity: sensor.hood_filter
name: Grease filter
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Last twelve hours

```yaml
type: history-graph
title: Hood and air
hours_to_show: 12
entities:
  - entity: fan.hood
  - entity: sensor.hood_air_quality
```

### Badge at the top of the page

Choose *Edit dashboard → Add badge → Manual* and paste the YAML. The badge is visible only while the hood is on.

```yaml
type: entity
entity: sensor.hood_air_quality
visibility:
  - condition: state
    entity: fan.hood
    state: "on"
```

## Problems

### Warning when the hood is offline

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.hood_connection
    state: "off"
card:
  type: markdown
  content: "The hood is **offline**: check its Wi-Fi."
```

### Details

Some of these entities are disabled at first or exist only on some hoods: remove the lines you do not have.

```yaml
type: entities
title: Hood details
entities:
  - entity: binary_sensor.hood_connection
  - entity: sensor.hood_speed_timer
  - entity: sensor.hood_speed
  - entity: sensor.hood_charcoal_filter
  - entity: sensor.hood_fault_code
```

## Round buttons that show the active speed

They need *button-card*, from HACS. This is one button: copy it into a `horizontal-stack`, then change the name, the icon and `boost` in both places. For a tone of the light use `light.hood_light`, `attributes.effect` and `light.turn_on` with `effect`.

```yaml
type: custom:button-card
entity: fan.hood
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.hood
  data:
    preset_mode: boost
state:
  - operator: template
    value: "[[[ return entity.attributes.preset_mode === 'boost' ]]]"
    styles:
      card:
        - background-color: "#ff5722"
      icon:
        - color: white
styles:
  card:
    - border-radius: 50%
    - height: 90px
    - width: 90px
  icon:
    - width: 36px
  name:
    - font-size: 11px
```

## If a card does not work

| What you see | Why |
|---|---|
| "Entity not found" | the ID is different, or the entity is disabled |
| A speed is missing | hoods with four speeds have no `intensive`; `auto` must be enabled in the options or recognized from the model |
| The tones are missing | the hood has no adjustable white, or its code is not set in the options |
| The air is "Unknown" | the hood is not measuring it now |
| Everything is "Unavailable" | the hood or the cloud is offline: see the connection sensor |
