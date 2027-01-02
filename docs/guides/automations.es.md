# Automatizaciones

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Trece ejemplos listos para pegar, uno en cada bloque. Para añadirlos, ve a *Configuración → Automatizaciones y escenas → Crear automatización → Crear nueva automatización → ⋮ → Editar en YAML*.

<!-- index:start -->
**Índice**

1. [Antes de empezar](#antes-de-empezar)
2. [Valores que puedes usar](#valores-que-puedes-usar)
3. [Cocinar](#cocinar)
   1. [Encender la campana al cocinar](#encender-la-campana-al-cocinar)
   2. [Adaptar la velocidad a la placa](#adaptar-la-velocidad-a-la-placa)
   3. [Apagar después de cocinar](#apagar-después-de-cocinar)
   4. [Diez minutos más, con el temporizador de la campana](#diez-minutos-más-con-el-temporizador-de-la-campana)
4. [Calidad del aire](#calidad-del-aire)
   1. [Modo automático cuando empeora la calidad del aire](#modo-automático-cuando-empeora-la-calidad-del-aire)
   2. [Notificación si la calidad del aire sigue siendo muy mala](#notificación-si-la-calidad-del-aire-sigue-siendo-muy-mala)
5. [Luz](#luz)
   1. [Encender y apagar la luz con el ventilador](#encender-y-apagar-la-luz-con-el-ventilador)
   2. [Luz de cortesía por la noche](#luz-de-cortesía-por-la-noche)
6. [Filtro](#filtro)
   1. [Recordatorio para lavar el filtro](#recordatorio-para-lavar-el-filtro)
7. [Seguridad y averías](#seguridad-y-averías)
   1. [La campana sigue encendida](#la-campana-sigue-encendida)
   2. [Apagar todo cuando no hay nadie](#apagar-todo-cuando-no-hay-nadie)
   3. [Campana desconectada](#campana-desconectada)
   4. [Avería](#avería)
8. [Ten en cuenta](#ten-en-cuenta)
<!-- index:end -->

## Antes de empezar

Los ejemplos parten de una campana llamada «Campana» y de un Home Assistant en español. Tus ID serán distintos: los encontrarás en la página del dispositivo. Si instalaste la integración antes de la versión 2.0, el ID del ventilador termina en `_ventilador`.

| En los ejemplos | Qué es | De dónde viene |
|---|---|---|
| `fan.campana` | la campana, con sus velocidades y el modo automático | siempre presente |
| `light.campana_luz` | luz principal | siempre presente |
| `number.campana_temporizador` | minutos que faltan para que la campana se apague | campanas con temporizador |
| `sensor.campana_calidad_del_aire` | nivel de calidad del aire (excelente, buena…) | campanas con este sensor |
| `sensor.campana_filtro` | eficiencia del filtro de grasa; 100 significa que está limpio | siempre presente |
| `binary_sensor.campana_conexion` | indica si la campana está conectada a la nube | siempre presente |
| `sensor.campana_codigo_de_averia` | código de avería; 0 significa que no hay ninguna | sensor deshabilitado de forma predeterminada: hay que habilitarlo |
| `sensor.induction_hob_power` | potencia de la placa de cocina, en vatios | un sensor tuyo |
| `binary_sensor.kitchen_motion` | movimiento en la cocina | un sensor tuyo |
| `notify.mobile_app_your_phone` | notificaciones en el teléfono | la aplicación de Home Assistant |

## Valores que puedes usar

| Función | Valores |
|---|---|
| Velocidades predefinidas | `low`, `medium`, `high`, `intensive`, `boost`; también `auto` si la campana tiene modo automático. Las campanas de cuatro velocidades no tienen `intensive` |
| Porcentaje | 20, 40, 60, 80, 100; con cuatro velocidades, 25, 50, 75, 100. Con cualquier otro valor se selecciona la velocidad inmediatamente superior |
| Tonos de la luz | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, o una temperatura de color de 2700 a 6500 K |
| Calidad del aire | `excellent`, `good`, `fair`, `poor`, `very_poor`; el atributo `level` va de 1 a 5 |
| Temporizador | de 0 a 240 minutos; el 0 lo cancela |

## Cocinar

### Encender la campana al cocinar

```yaml
alias: Campana - encender al cocinar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.campana
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.campana
    data:
      percentage: 40
```

### Adaptar la velocidad a la placa

La campana pasa a la velocidad máxima cuando la placa funciona a alta potencia y vuelve a la media cuando la potencia baja.

```yaml
alias: Campana - adaptar la velocidad a la placa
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
    entity_id: fan.campana
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.campana
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Apagar después de cocinar

```yaml
alias: Campana - apagar después de cocinar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.campana
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.campana
```

### Diez minutos más, con el temporizador de la campana

El temporizador no depende de Home Assistant: sigue en marcha aunque Home Assistant se reinicie mientras tanto. No uses este ejemplo junto con el anterior. Al programar el temporizador, el motor ya debe estar encendido: consulta [Temporizador](timer.es.md).

```yaml
alias: Campana - diez minutos más después de cocinar
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.campana
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.campana
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.campana_temporizador
    data:
      value: 10
```

## Calidad del aire

### Modo automático cuando empeora la calidad del aire

La campana debe tener modo automático. Muchas campanas solo comunican la calidad del aire mientras la miden; con el ventilador apagado, el valor puede ser desconocido y esta automatización no se dispara.

```yaml
alias: Campana - modo automático si empeora la calidad del aire
triggers:
  - trigger: state
    entity_id: sensor.campana_calidad_del_aire
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.campana
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.campana
    data:
      preset_mode: auto
```

### Notificación si la calidad del aire sigue siendo muy mala

El estado del sensor de calidad del aire es un texto. Para compararlo con un número, usa el atributo `level`.

```yaml
alias: Campana - la calidad del aire sigue siendo muy mala
triggers:
  - trigger: numeric_state
    entity_id: sensor.campana_calidad_del_aire
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Campana
      message: La calidad del aire de la cocina es muy mala desde hace diez minutos. Abre una ventana.
```

## Luz

### Encender y apagar la luz con el ventilador

```yaml
alias: Campana - luz con el ventilador
triggers:
  - trigger: state
    entity_id: fan.campana
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.campana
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
          entity_id: light.campana_luz
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.campana_luz
```

### Luz de cortesía por la noche

```yaml
alias: Campana - luz de cortesía por la noche
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.campana_luz
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.campana_luz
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
      entity_id: light.campana_luz
```

## Filtro

### Recordatorio para lavar el filtro

La notificación llega cada sábado, pero solo si hay que lavar el filtro. Después de lavarlo, restablece el filtro en la aplicación Elica Connect o con el mando a distancia.

```yaml
alias: Campana - lavar el filtro
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.campana_filtro
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Campana
      message: "El filtro de grasa está al {{ states('sensor.campana_filtro') }} por ciento: hay que lavarlo."
```

## Seguridad y averías

### La campana sigue encendida

```yaml
alias: Campana - sigue encendida
triggers:
  - trigger: state
    entity_id: fan.campana
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Campana
      message: La campana lleva dos horas encendida.
```

### Apagar todo cuando no hay nadie

```yaml
alias: Campana - apagar cuando no hay nadie
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.campana
  - action: light.turn_off
    target:
      entity_id: light.campana_luz
```

### Campana desconectada

El sensor de conexión permite distinguir los dos casos posibles: la campana está desconectada o la nube no responde.

```yaml
alias: Campana - desconectada
triggers:
  - trigger: state
    entity_id: fan.campana
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Campana
      message: >-
        {% if is_state('binary_sensor.campana_conexion', 'off') %}La campana se ha quedado sin Wi-Fi o sin corriente.
        {% else %}La nube de Elica no responde.{% endif %}
```

### Avería

El fabricante no ha publicado el significado de los códigos: consulta la pantalla de la campana o la aplicación.

```yaml
alias: Campana - avería
triggers:
  - trigger: numeric_state
    entity_id: sensor.campana_codigo_de_averia
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Campana
      message: "La campana indica el código de avería {{ states('sensor.campana_codigo_de_averia') }}."
```

## Ten en cuenta

- **Chimeneas y calderas.** Una campana que expulsa el aire al exterior, en una habitación con chimenea, estufa o caldera de gas, puede hacer que los gases de la combustión, que son tóxicos, vuelvan a entrar en la habitación. En ese caso, automatiza el encendido solo si la automatización comprueba antes que hay una ventana abierta.
- **Campana desconectada.** Mientras las entidades no están disponibles, Home Assistant omite las órdenes sin mostrar ningún error. Cuando vuelven a estar disponibles, su estado también cambia: usa `from` y `to` para que la automatización no se dispare por error, como en el ejemplo de la luz.
- **Varias órdenes seguidas** llegan a la campana de una en una y en el orden en que se enviaron.
- **Las velocidades intensivas duran poco.** La propia campana baja la velocidad al cabo de unos minutos; `sensor.campana_temporizador_de_velocidad` indica cuántos quedan.
- **El mando a distancia y la aplicación** modifican las mismas entidades, por lo que una automatización no puede saber de dónde procede la orden.
