# Temporizador

🇬🇧 [English](timer.md) · 🇮🇹 [Italiano](timer.it.md) · 🇩🇪 [Deutsch](timer.de.md) · 🇫🇷 [Français](timer.fr.md) · 🇳🇱 [Nederlands](timer.nl.md) · 🇵🇹 [Português](timer.pt.md)

El temporizador apaga el motor de la campana. Lo gestiona la propia campana, así que funciona aunque Home Assistant se reinicie mientras tanto. Solo se ha probado en una Illusion.

## La ventana del temporizador

Abre la entidad del temporizador desde la página de la campana o desde un panel de control. Elige horas y minutos, o una duración rápida (10, 20 o 30 minutos, 1 o 2 horas), y pulsa **Iniciar**. **Detener temporizador** lo cancela. Para elegir otra duración, detén el temporizador e inícialo de nuevo.

- **El motor debe estar encendido.** Si programas el temporizador con el motor apagado, la campana lo borra en cuanto el motor arranca: por eso Home Assistant lo rechaza y te avisa.
- La ventana muestra la cuenta atrás segundo a segundo. La campana solo comunica minutos enteros: el tiempo mostrado se corrige con cada uno de sus mensajes y el motor puede pararse hasta un minuto antes de la duración elegida.
- Después de **Iniciar** o **Detener temporizador** puede aparecer «Esperando confirmación…». Si la campana no confirma el temporizador, te lo indican la ventana y una notificación de Home Assistant.
- Si la ventana no se abre, vuelve a cargar la página (Ctrl+F5). El control numérico habitual de Home Assistant sigue funcionando.

## En las automatizaciones

Usa `number.set_value` con la entidad del temporizador: de 1 a 240 minutos para iniciarlo, 0 para cancelarlo. `sensor.campana_fin_del_temporizador` contiene la hora a la que se para el motor y es desconocido si no hay temporizador. Primero enciende el motor y después programa el temporizador:

```yaml
alias: Campana encendida veinte minutos
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.campana
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.campana_temporizador
    data:
      value: 20
```
