# Dashboard

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Hier findest du Karten für die Haube, von einfach bis umfangreich. Wähle *Dashboard bearbeiten → Karte hinzufügen → Manuell* und füge das YAML ein.

<!-- index:start -->
**Inhalt**

1. [Bevor du beginnst](#bevor-du-beginnst)
2. [Alles in einer Karte](#alles-in-einer-karte)
3. [Weißtöne](#weißtöne)
4. [Timer](#timer)
   1. [Tasten](#tasten)
   2. [Verbleibende Minuten](#verbleibende-minuten)
5. [Filter und Luftqualität](#filter-und-luftqualität)
   1. [Filter als Analoganzeige](#filter-als-analoganzeige)
   2. [Letzte zwölf Stunden](#letzte-zwölf-stunden)
   3. [Badge oben auf der Seite](#badge-oben-auf-der-seite)
6. [Probleme](#probleme)
   1. [Warnung, wenn die Haube offline ist](#warnung-wenn-die-haube-offline-ist)
   2. [Details](#details)
7. [Runde Tasten mit Anzeige der aktiven Stufe](#runde-tasten-mit-anzeige-der-aktiven-stufe)
8. [Wenn eine Karte nicht funktioniert](#wenn-eine-karte-nicht-funktioniert)
<!-- index:end -->

## Bevor du beginnst

Die Beispiele gehen von einer Haube mit dem Namen „Haube“ und einem Home Assistant auf Deutsch aus. Deine IDs können anders lauten. Du findest sie auf der Geräteseite. Wurde die Integration vor Version 2.0 installiert, endet die ID des Lüfters auf `_lufter`.

Die Beschriftung der Tasten kannst du frei wählen, die Werte von `preset_mode` und `effect` dagegen nicht. Alle möglichen Werte stehen unter [Automationen](automations.de.md#mögliche-werte).

## Alles in einer Karte

Diese Karte zeigt Stufen, Licht, Luftqualität und Filter und kommt mit den Standardkarten von Home Assistant aus. Misst deine Haube die Luftqualität nicht, lösche die entsprechende Kachel.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.haube
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.haube_licht
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.haube_luftqualitat
      - type: tile
        entity: sensor.haube_filter
```

Für das Ambientelicht kopierst du die Kachel des Lichts und trägst `light.haube_ambientelicht` ein. Ab Home Assistant 2026.9 blendet die Funktion `light-effect` ein Menü mit den Weißtönen ein.

## Weißtöne

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Sehr warm
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.haube_licht
      data:
        effect: very_warm
  - type: button
    name: Warm
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.haube_licht
      data:
        effect: warm
  - type: button
    name: Neutral
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.haube_licht
      data:
        effect: neutral
  - type: button
    name: Kalt
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.haube_licht
      data:
        effect: cool
  - type: button
    name: Sehr kalt
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.haube_licht
      data:
        effect: very_cool
```

## Timer

Der Motor muss bereits laufen. Die Timer-Entität öffnet außerdem ein Fenster mit Countdown: siehe [Timer](timer.de.md).

### Tasten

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
        entity_id: number.haube_timer
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.haube_timer
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.haube_timer
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.haube_timer
      data:
        value: 30
  - type: button
    name: Abbrechen
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.haube_timer
      data:
        value: 0
```

### Verbleibende Minuten

Diese Karte erscheint nur, solange der Timer läuft. Damit kannst du die Zeit verlängern oder verkürzen.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.haube_timer
    above: 0
card:
  type: tile
  entity: number.haube_timer
  name: Verbleibende Minuten
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filter und Luftqualität

### Filter als Analoganzeige

```yaml
type: gauge
entity: sensor.haube_filter
name: Fettfilter
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Letzte zwölf Stunden

```yaml
type: history-graph
title: Haube und Luftqualität
hours_to_show: 12
entities:
  - entity: fan.haube
  - entity: sensor.haube_luftqualitat
```

### Badge oben auf der Seite

Wähle *Dashboard bearbeiten → Badge hinzufügen → Manuell* und füge das YAML ein. Das Badge ist nur sichtbar, solange die Haube läuft.

```yaml
type: entity
entity: sensor.haube_luftqualitat
visibility:
  - condition: state
    entity: fan.haube
    state: "on"
```

## Probleme

### Warnung, wenn die Haube offline ist

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.haube_verbindung
    state: "off"
card:
  type: markdown
  content: "Die Haube ist **offline**. Prüfe ihre WLAN-Verbindung."
```

### Details

Einige dieser Entitäten sind standardmäßig deaktiviert, andere gibt es nur bei manchen Hauben. Entferne die Zeilen, die auf deine Haube nicht zutreffen.

```yaml
type: entities
title: Details der Haube
entities:
  - entity: binary_sensor.haube_verbindung
  - entity: sensor.haube_stufentimer
  - entity: sensor.haube_lufterstufe
  - entity: sensor.haube_kohlefilter
  - entity: sensor.haube_fehlercode
```

## Runde Tasten mit Anzeige der aktiven Stufe

Dafür brauchst du *button-card* aus HACS. Das Beispiel enthält eine einzelne Taste. Kopiere sie für jede Stufe in einen `horizontal-stack` und ändere den Namen, das Symbol und an beiden Stellen `boost`. Für einen Weißton verwendest du `light.haube_licht`, `attributes.effect` und `light.turn_on` mit `effect`.

```yaml
type: custom:button-card
entity: fan.haube
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.haube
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

## Wenn eine Karte nicht funktioniert

| Was du siehst | Ursache |
|---|---|
| „Entität nicht gefunden“ | Die ID lautet anders, oder die Entität ist deaktiviert |
| Eine Stufe fehlt | Bei Hauben mit vier Stufen gibt es kein `intensive`. `auto` muss in den Optionen aktiviert sein oder anhand des Modells erkannt werden |
| Die Weißtöne fehlen | Der Weißton ist bei deiner Haube nicht einstellbar, oder der Code fehlt in den Optionen |
| Die Luftqualität ist „Unbekannt“ | Die Haube misst sie gerade nicht |
| Alles ist „Nicht verfügbar“ | Die Haube oder die Cloud ist offline. Mehr zeigt der Verbindungssensor |
