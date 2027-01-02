# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

Cómo controlar la campana con la voz y reproducir mensajes de voz en un Echo. Nada de esto forma parte de la integración: se configura en tu propio Home Assistant.

<!-- index:start -->
**Índice**

1. [Qué necesitas](#qué-necesitas)
2. [Exponer la campana](#exponer-la-campana)
   1. [Nombre](#nombre)
   2. [Con la skill configurada a mano](#con-la-skill-configurada-a-mano)
3. [Qué puedes decir](#qué-puedes-decir)
4. [Velocidades predefinidas, tonos y temporizador](#velocidades-predefinidas-tonos-y-temporizador)
5. [Mensajes de voz](#mensajes-de-voz)
   1. [Recordatorio para lavar el filtro](#recordatorio-para-lavar-el-filtro)
   2. [La campana sigue encendida](#la-campana-sigue-encendida)
6. [Si algo no funciona](#si-algo-no-funciona)
<!-- index:end -->

## Qué necesitas

| Para | Necesitas |
|---|---|
| Controlar la campana | la skill de Home Assistant para Alexa, ya sea con Home Assistant Link (la suscripción que antes se llamaba Cloud) o [configurada a mano](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Oír mensajes de voz en un Echo | una integración que los reproduzca. En los ejemplos se usa *Alexa Media Player*, disponible en HACS |

## Exponer la campana

1. Ve a *Configuración → Asistentes de voz* y activa **Alexa**
2. En *Exponer* añade `fan.campana` y las luces
3. En la aplicación Alexa vincula la skill *Home Assistant* y di «Alexa, busca dispositivos»

No expongas los sensores ni el temporizador: alargan la lista y apenas son útiles por voz.

### Nombre

Alexa usa un solo nombre para cada entidad. El ventilador lleva el nombre de la campana; si Alexa lo confunde con otro dispositivo, asígnale otro nombre en *Exponer* y vuelve a buscar los dispositivos.

### Con la skill configurada a mano

```yaml
alexa:
  smart_home:
    locale: es-ES
    filter:
      include_entities:
        - fan.campana
        - light.campana_luz
        - light.campana_luz_ambiental
        - script.hood_boost
    entity_config:
      fan.campana:
        name: Campana
```

`locale` es el idioma de tu Echo: si no lo indicas, Home Assistant usa `en-US`, es decir, inglés estadounidense. Si el archivo contiene este filtro, lo que elijas en la interfaz no se tiene en cuenta.

## Qué puedes decir

| Frase | Efecto |
|---|---|
| «Alexa, enciende la campana» | la enciende a la velocidad más baja |
| «Alexa, apaga la campana» | apaga el motor; la luz se queda como está |
| «Alexa, pon la campana al 60 por ciento» | selecciona la tercera velocidad |
| «Alexa, enciende la luz de la campana» | la enciende con el último brillo usado o con el máximo |
| «Alexa, pon la luz de la campana al 30 por ciento» | ajusta el brillo |
| «Alexa, pon la luz de la campana en blanco cálido» | cambia el tono en las campanas con blanco regulable |

## Velocidades predefinidas, tonos y temporizador

Alexa no reconoce las velocidades predefinidas, los tonos de la luz ni el temporizador. Crea un script para cada función, exponlo y di, por ejemplo, «Alexa, enciende campana al máximo». El script del temporizador solo funciona con el motor ya encendido: consulta [Temporizador](timer.es.md).

```yaml
script:
  hood_boost:
    alias: Campana al máximo
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.campana
        data:
          preset_mode: boost
  hood_automatic:
    alias: Campana en automático
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.campana
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Campana con luz cálida
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.campana_luz
        data:
          effect: very_warm
  hood_cold_light:
    alias: Campana con luz fría
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.campana_luz
        data:
          effect: very_cool
  hood_timer:
    alias: Campana diez minutos
    sequence:
      - action: number.set_value
        target:
          entity_id: number.campana_temporizador
        data:
          value: 10
```

También puedes usar los scripts en una rutina de la aplicación Alexa, por ejemplo con la frase que prefieras.

## Mensajes de voz

En estos ejemplos `notify.alexa_media_kitchen` es un Echo llamado «Kitchen». Cualquier [automatización](automations.es.md) que envíe una notificación puede reproducir un mensaje de voz: solo tienes que sustituir la última acción.

### Recordatorio para lavar el filtro

```yaml
alias: Campana - recordatorio para lavar el filtro
triggers:
  - trigger: numeric_state
    entity_id: sensor.campana_filtro
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "El filtro de grasa está al {{ states('sensor.campana_filtro') }} por ciento: hay que lavarlo."
      data:
        type: announce
```

### La campana sigue encendida

El mensaje solo se reproduce durante el día.

```yaml
alias: Campana - sigue encendida
triggers:
  - trigger: state
    entity_id: fan.campana
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: La campana lleva dos horas encendida.
      data:
        type: announce
```

## Si algo no funciona

| Problema | Qué hacer |
|---|---|
| Alexa no encuentra la campana | comprueba que esté expuesta y vuelve a buscar los dispositivos |
| «El dispositivo no responde» | la campana está desconectada o la nube de Elica no responde: consulta `binary_sensor.campana_conexion` |
| Alexa responde con otro dispositivo | hay dos nombres parecidos: cambia el de la campana |
| Alexa reconoce el nombre antiguo, pero no el nuevo | vuelve a buscar los dispositivos y elimina el antiguo en la aplicación |
| El porcentaje no es el que dijiste | la campana selecciona la velocidad inmediatamente superior: hay una cada 20 por ciento, o cada 25 en los modelos de cuatro velocidades |
| El Echo no habla | ejecuta solo esa acción desde el editor de automatizaciones; comprueba el volumen y que no esté activado el modo No molestar |
