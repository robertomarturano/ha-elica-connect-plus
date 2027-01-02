# Plancia

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Qui trovi le schede per la cappa, dalla più semplice alla più completa. Per aggiungerne una scegli *Modifica plancia → Aggiungi scheda → Manuale* e incolla il codice YAML.

<!-- index:start -->
**Indice**

1. [Prima di iniziare](#prima-di-iniziare)
2. [Tutto in una scheda](#tutto-in-una-scheda)
3. [Tonalità della luce](#tonalità-della-luce)
4. [Timer](#timer)
   1. [Pulsanti](#pulsanti)
   2. [Minuti che mancano](#minuti-che-mancano)
5. [Filtro e qualità dell'aria](#filtro-e-qualità-dellaria)
   1. [Efficienza del filtro con la scheda Indicatore](#efficienza-del-filtro-con-la-scheda-indicatore)
   2. [Ultime dodici ore](#ultime-dodici-ore)
   3. [Distintivo in cima alla pagina](#distintivo-in-cima-alla-pagina)
6. [Problemi](#problemi)
   1. [Avviso quando la cappa è fuori rete](#avviso-quando-la-cappa-è-fuori-rete)
   2. [Dettagli](#dettagli)
7. [Pulsanti rotondi che mostrano la velocità attiva](#pulsanti-rotondi-che-mostrano-la-velocità-attiva)
8. [Se una scheda non funziona](#se-una-scheda-non-funziona)
<!-- index:end -->

## Prima di iniziare

Gli esempi presuppongono una cappa chiamata «Cappa» e Home Assistant in italiano. Nella tua installazione gli ID sono diversi: li trovi nella pagina del dispositivo. Se hai installato l'integrazione prima della versione 2.0, l'ID della ventola termina con `_ventola`.

Puoi cambiare a piacere i nomi dei pulsanti, ma non i valori di `preset_mode` ed `effect`, che sono elencati in [Automazioni](automations.it.md#valori-che-puoi-usare).

## Tutto in una scheda

Questa scheda riunisce velocità, luce, qualità dell'aria e filtro, e usa solo schede incluse in Home Assistant. Se la tua cappa non misura la qualità dell'aria, elimina la scheda Mosaico corrispondente.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.cappa
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.cappa_luce
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.cappa_qualita_dell_aria
      - type: tile
        entity: sensor.cappa_filtro
```

Per la seconda luce duplica la scheda Mosaico della luce e usa `light.cappa_luce_ambiente`. Da Home Assistant 2026.9 la funzionalità `light-effect` aggiunge un menu con le tonalità.

## Tonalità della luce

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Molto calda
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.cappa_luce
      data:
        effect: very_warm
  - type: button
    name: Calda
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.cappa_luce
      data:
        effect: warm
  - type: button
    name: Neutra
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.cappa_luce
      data:
        effect: neutral
  - type: button
    name: Fredda
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.cappa_luce
      data:
        effect: cool
  - type: button
    name: Molto fredda
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.cappa_luce
      data:
        effect: very_cool
```

## Timer

Il motore deve essere già acceso. L'entità del timer apre anche una finestra con il conto alla rovescia: vedi [Timer](timer.it.md).

### Pulsanti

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
        entity_id: number.cappa_timer
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.cappa_timer
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.cappa_timer
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.cappa_timer
      data:
        value: 30
  - type: button
    name: Annulla
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.cappa_timer
      data:
        value: 0
```

### Minuti che mancano

Questa scheda compare solo mentre il timer è attivo e permette di aggiungere o togliere minuti.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.cappa_timer
    above: 0
card:
  type: tile
  entity: number.cappa_timer
  name: Minuti allo spegnimento
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filtro e qualità dell'aria

### Efficienza del filtro con la scheda Indicatore

```yaml
type: gauge
entity: sensor.cappa_filtro
name: Filtro antigrasso
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Ultime dodici ore

```yaml
type: history-graph
title: Cappa e qualità dell'aria
hours_to_show: 12
entities:
  - entity: fan.cappa
  - entity: sensor.cappa_qualita_dell_aria
```

### Distintivo in cima alla pagina

Scegli *Modifica plancia → Aggiungi distintivo → Manuale* e incolla lo YAML. Il distintivo compare solo quando la cappa è accesa.

```yaml
type: entity
entity: sensor.cappa_qualita_dell_aria
visibility:
  - condition: state
    entity: fan.cappa
    state: "on"
```

## Problemi

### Avviso quando la cappa è fuori rete

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.cappa_collegamento
    state: "off"
card:
  type: markdown
  content: "La cappa è **fuori rete**: controlla la connessione Wi-Fi."
```

### Dettagli

Alcune di queste entità sono disabilitate per impostazione predefinita o esistono solo su certe cappe: elimina le righe delle entità che non hai.

```yaml
type: entities
title: Dettagli della cappa
entities:
  - entity: binary_sensor.cappa_collegamento
  - entity: sensor.cappa_timer_della_velocita
  - entity: sensor.cappa_velocita
  - entity: sensor.cappa_filtro_al_carbone
  - entity: sensor.cappa_codice_di_guasto
```

## Pulsanti rotondi che mostrano la velocità attiva

Per questi pulsanti serve *button-card*, che si installa da HACS. Il codice crea un solo pulsante: copialo più volte in un `horizontal-stack` e in ogni copia cambia il nome, l'icona e il valore `boost`, che compare in due punti. Per una tonalità della luce usa `light.cappa_luce`, `attributes.effect` e `light.turn_on` con `effect`.

```yaml
type: custom:button-card
entity: fan.cappa
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.cappa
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

## Se una scheda non funziona

| Cosa vedi | Motivo |
|---|---|
| «Entità non trovata» | l'ID è diverso, oppure l'entità è disabilitata |
| Manca una velocità | le cappe a quattro velocità non hanno `intensive`; `auto` va attivato nelle opzioni, se non viene riconosciuto in base al modello |
| Mancano le tonalità | la cappa non ha il bianco regolabile, oppure il codice non è impostato nelle opzioni |
| La qualità dell'aria indica «Sconosciuto» | in questo momento la cappa non la sta misurando |
| Tutto è «Non disponibile» | la cappa è fuori rete o il cloud non risponde: controlla il sensore di collegamento |
