# Panel de control

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/fr.svg) [Français](dashboard.fr.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Tarjetas para la campana, de la más sencilla a la más completa. Para añadirlas, elige *Editar panel de control → Añadir tarjeta → Manual* y pega el YAML.

<!-- index:start -->
**Índice**

1. [Antes de empezar](#antes-de-empezar)
2. [Todo en una tarjeta](#todo-en-una-tarjeta)
3. [Tonos de la luz](#tonos-de-la-luz)
4. [Temporizador](#temporizador)
   1. [Botones](#botones)
   2. [Minutos restantes](#minutos-restantes)
5. [Filtro y calidad del aire](#filtro-y-calidad-del-aire)
   1. [Estado del filtro en un indicador](#estado-del-filtro-en-un-indicador)
   2. [Últimas doce horas](#últimas-doce-horas)
   3. [Insignia en la parte superior de la página](#insignia-en-la-parte-superior-de-la-página)
6. [Problemas](#problemas)
   1. [Aviso cuando la campana está desconectada](#aviso-cuando-la-campana-está-desconectada)
   2. [Detalles](#detalles)
7. [Botones redondos que muestran la velocidad activa](#botones-redondos-que-muestran-la-velocidad-activa)
8. [Si una tarjeta no funciona](#si-una-tarjeta-no-funciona)
<!-- index:end -->

## Antes de empezar

Los ejemplos parten de una campana llamada «Campana» y de un Home Assistant en español. Tus ID serán distintos: los encontrarás en la página del dispositivo. Si instalaste la integración antes de la versión 2.0, el ID del ventilador termina en `_ventilador`.

Puedes cambiar los nombres de los botones, pero no los valores de `preset_mode` y `effect`, que se indican en [Automatizaciones](automations.es.md#valores-que-puedes-usar).

## Todo en una tarjeta

Reúne las velocidades, la luz, la calidad del aire y el filtro, y solo usa tarjetas de Home Assistant. Si tu campana no mide la calidad del aire, borra la tarjeta correspondiente.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.campana
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.campana_luz
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.campana_calidad_del_aire
      - type: tile
        entity: sensor.campana_filtro
```

Para la segunda luz, copia la tarjeta Mosaico de la luz y usa `light.campana_luz_ambiental`. A partir de Home Assistant 2026.9, la función `light-effect` añade un menú con los tonos.

## Tonos de la luz

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Muy cálida
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.campana_luz
      data:
        effect: very_warm
  - type: button
    name: Cálida
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.campana_luz
      data:
        effect: warm
  - type: button
    name: Neutra
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.campana_luz
      data:
        effect: neutral
  - type: button
    name: Fría
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.campana_luz
      data:
        effect: cool
  - type: button
    name: Muy fría
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.campana_luz
      data:
        effect: very_cool
```

## Temporizador

El motor ya debe estar encendido. La entidad del temporizador también abre una ventana con la cuenta atrás: consulta [Temporizador](timer.es.md).

### Botones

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
        entity_id: number.campana_temporizador
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.campana_temporizador
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.campana_temporizador
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.campana_temporizador
      data:
        value: 30
  - type: button
    name: Cancelar
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.campana_temporizador
      data:
        value: 0
```

### Minutos restantes

Esta tarjeta solo aparece mientras el temporizador está en marcha y permite añadir o quitar minutos.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.campana_temporizador
    above: 0
card:
  type: tile
  entity: number.campana_temporizador
  name: Minutos restantes
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filtro y calidad del aire

### Estado del filtro en un indicador

```yaml
type: gauge
entity: sensor.campana_filtro
name: Filtro de grasa
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Últimas doce horas

```yaml
type: history-graph
title: Campana y calidad del aire
hours_to_show: 12
entities:
  - entity: fan.campana
  - entity: sensor.campana_calidad_del_aire
```

### Insignia en la parte superior de la página

Elige *Editar panel de control → Añadir insignia → Manual* y pega el YAML. La insignia solo se ve con la campana encendida.

```yaml
type: entity
entity: sensor.campana_calidad_del_aire
visibility:
  - condition: state
    entity: fan.campana
    state: "on"
```

## Problemas

### Aviso cuando la campana está desconectada

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.campana_conexion
    state: "off"
card:
  type: markdown
  content: "La campana está **desconectada**: comprueba su conexión Wi-Fi."
```

### Detalles

Algunas de estas entidades están deshabilitadas de forma predeterminada o solo existen en ciertas campanas: borra las líneas de las que no tengas.

```yaml
type: entities
title: Detalles de la campana
entities:
  - entity: binary_sensor.campana_conexion
  - entity: sensor.campana_temporizador_de_velocidad
  - entity: sensor.campana_velocidad
  - entity: sensor.campana_filtro_de_carbon
  - entity: sensor.campana_codigo_de_averia
```

## Botones redondos que muestran la velocidad activa

Necesitan *button-card*, disponible en HACS. El ejemplo contiene un solo botón: cópialo dentro de un `horizontal-stack` tantas veces como necesites y cambia el nombre, el icono y `boost` en los dos sitios. Para seleccionar un tono de la luz, usa `light.campana_luz`, `attributes.effect` y `light.turn_on` con `effect`.

```yaml
type: custom:button-card
entity: fan.campana
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.campana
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

## Si una tarjeta no funciona

| Qué ves | Por qué |
|---|---|
| «Entidad no encontrada» | el ID es distinto, o la entidad está deshabilitada |
| Falta una velocidad | las campanas de cuatro velocidades no tienen `intensive`; `auto` debe activarse en las opciones o detectarse según el modelo |
| Faltan los tonos | la campana no tiene blanco regulable, o su código no está en las opciones |
| La calidad del aire aparece como «Desconocido» | la campana no la está midiendo en este momento |
| Todo aparece como «No disponible» | la campana está desconectada o la nube no responde: consulta el sensor de conexión |
