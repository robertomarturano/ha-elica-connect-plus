# Dashboard

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Kaarten voor de afzuigkap, van eenvoudig tot uitgebreid. Kies *Wijzig dashboard → Kaart toevoegen → Handmatig* en plak de YAML-code.

<!-- index:start -->
**Inhoud**

1. [Voordat je begint](#voordat-je-begint)
2. [Alles in één kaart](#alles-in-één-kaart)
3. [Wittinten](#wittinten)
4. [Timer](#timer)
   1. [Knoppen](#knoppen)
   2. [Resterende minuten](#resterende-minuten)
5. [Filter en luchtkwaliteit](#filter-en-luchtkwaliteit)
   1. [Filter als graadmeter](#filter-als-graadmeter)
   2. [De laatste twaalf uur](#de-laatste-twaalf-uur)
   3. [Badge boven aan de pagina](#badge-boven-aan-de-pagina)
6. [Problemen](#problemen)
   1. [Waarschuwing als de afzuigkap offline is](#waarschuwing-als-de-afzuigkap-offline-is)
   2. [Details](#details)
7. [Ronde knoppen die de actieve snelheid tonen](#ronde-knoppen-die-de-actieve-snelheid-tonen)
8. [Als een kaart niet werkt](#als-een-kaart-niet-werkt)
<!-- index:end -->

## Voordat je begint

De voorbeelden gaan uit van een afzuigkap met de naam “Afzuigkap” en een Home Assistant in het Nederlands. Bij jou kunnen de ID's anders zijn: je vindt ze op de apparaatpagina. Is de integratie vóór versie 2.0 geïnstalleerd, dan zijn alle ID's Engelstalig en eindigt die van de ventilator op `_fan`.

De namen op de knoppen kies je zelf. De waarden van `preset_mode` en `effect` liggen vast: je vindt ze bij [Automatiseringen](automations.nl.md#waarden-die-je-kunt-gebruiken).

## Alles in één kaart

Snelheden, licht, luchtkwaliteit en filter, met alleen de standaardkaarten van Home Assistant. Meet jouw afzuigkap de luchtkwaliteit niet, verwijder dan de tegel met de luchtkwaliteit.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.afzuigkap
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.afzuigkap_licht
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.afzuigkap_luchtkwaliteit
      - type: tile
        entity: sensor.afzuigkap_filter
```

Voor de sfeerverlichting kopieer je de tegel van het licht en vul je `light.afzuigkap_sfeerverlichting` in. Vanaf Home Assistant 2026.9 voegt de functie `light-effect` een menu met de wittinten toe.

## Wittinten

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Zeer warm
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.afzuigkap_licht
      data:
        effect: very_warm
  - type: button
    name: Warm
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.afzuigkap_licht
      data:
        effect: warm
  - type: button
    name: Neutraal
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.afzuigkap_licht
      data:
        effect: neutral
  - type: button
    name: Koel
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.afzuigkap_licht
      data:
        effect: cool
  - type: button
    name: Zeer koel
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.afzuigkap_licht
      data:
        effect: very_cool
```

## Timer

De motor moet al draaien. De timerentiteit opent ook een venster dat aftelt: zie [Timer](timer.nl.md).

### Knoppen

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
        entity_id: number.afzuigkap_timer
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.afzuigkap_timer
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.afzuigkap_timer
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.afzuigkap_timer
      data:
        value: 30
  - type: button
    name: Annuleren
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.afzuigkap_timer
      data:
        value: 0
```

### Resterende minuten

Deze kaart is alleen zichtbaar zolang de timer loopt. Je kunt er minuten mee toevoegen of aftrekken.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.afzuigkap_timer
    above: 0
card:
  type: tile
  entity: number.afzuigkap_timer
  name: Resterende minuten
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filter en luchtkwaliteit

### Filter als graadmeter

```yaml
type: gauge
entity: sensor.afzuigkap_filter
name: Vetfilter
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### De laatste twaalf uur

```yaml
type: history-graph
title: Afzuigkap en luchtkwaliteit
hours_to_show: 12
entities:
  - entity: fan.afzuigkap
  - entity: sensor.afzuigkap_luchtkwaliteit
```

### Badge boven aan de pagina

Kies *Wijzig dashboard → Badge toevoegen → Handmatig* en plak de YAML-code. De badge is alleen zichtbaar zolang de afzuigkap aanstaat.

```yaml
type: entity
entity: sensor.afzuigkap_luchtkwaliteit
visibility:
  - condition: state
    entity: fan.afzuigkap
    state: "on"
```

## Problemen

### Waarschuwing als de afzuigkap offline is

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.afzuigkap_verbinding
    state: "off"
card:
  type: markdown
  content: "De afzuigkap is **offline**. Controleer de wifiverbinding."
```

### Details

Sommige van deze entiteiten zijn standaard uitgeschakeld of bestaan alleen bij bepaalde afzuigkappen. Verwijder de regels die voor jouw afzuigkap niet gelden.

```yaml
type: entities
title: Details van de afzuigkap
entities:
  - entity: binary_sensor.afzuigkap_verbinding
  - entity: sensor.afzuigkap_snelheidstimer
  - entity: sensor.afzuigkap_snelheid
  - entity: sensor.afzuigkap_koolstoffilter
  - entity: sensor.afzuigkap_storingscode
```

## Ronde knoppen die de actieve snelheid tonen

Hiervoor heb je *button-card* uit HACS nodig. Dit voorbeeld bevat één knop. Kopieer die voor elke snelheid in een `horizontal-stack` en pas de naam, het pictogram en op beide plaatsen `boost` aan. Voor een wittint gebruik je `light.afzuigkap_licht`, `attributes.effect` en `light.turn_on` met `effect`.

```yaml
type: custom:button-card
entity: fan.afzuigkap
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.afzuigkap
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

## Als een kaart niet werkt

| Wat je ziet | Oorzaak |
|---|---|
| “Entiteit niet gevonden” | De ID is anders, of de entiteit is uitgeschakeld |
| Een snelheid ontbreekt | Afzuigkappen met vier snelheden hebben geen `intensive`. `auto` moet in de opties zijn ingeschakeld of aan het model worden herkend |
| De wittinten ontbreken | De afzuigkap heeft geen instelbare wittint, of de code is niet ingevuld bij de opties |
| De luchtkwaliteit is “Onbekend” | De afzuigkap meet de luchtkwaliteit op dit moment niet |
| Alles is “Niet beschikbaar” | De afzuigkap of de cloud is offline. Kijk bij de verbindingssensor |
