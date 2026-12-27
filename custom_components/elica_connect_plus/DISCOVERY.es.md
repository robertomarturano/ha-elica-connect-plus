# Encontrar los códigos de una campana

🇬🇧 [English](DISCOVERY.md) · 🇮🇹 [Italiano](DISCOVERY.it.md) · 🇩🇪 [Deutsch](DISCOVERY.de.md) · 🇫🇷 [Français](DISCOVERY.fr.md)

Cada función de una campana Elica es un número, el código, con un valor. La integración conoce los modelos 2 a 10. Para otra campana, o para activar una función a mano, encuentra su código una sola vez y escríbelo en las opciones.

## Códigos conocidos

| Código | Significado | Valores |
|---|---|---|
| 5 | averías | 0–255 |
| 11 | tipo de placa | 0–3 |
| 64 | modo del ventilador | 1 manual, 4 y 8 boost, 16, 20 y 24 auto, 129 apagado retardado |
| 69 | temporizador de velocidad | minutos: 15 a velocidad 4, 5 a velocidad 5 |
| 72 | órdenes remotas activadas | 0/1 |
| 96 | luz principal | 0–100 |
| 97 | color de la luz principal | 0 cálida, 100 fría |
| 100 | luz ambiental | 0–100 |
| 110 | velocidad del ventilador | 0–5 |
| 112 | calidad del aire | de 1 excelente a 5 muy mala |
| 128, 129 | nivel de los filtros de grasa y carbón | 0–100 |
| 131 | filtros en uso | 1 grasa, 3 también carbón |
| 432 | temporizador de apagado | minutos restantes |

Los códigos 11, 72, 128, 129 y 131 y el significado del 5 proceden de la descripción del fabricante; también los valores 20, 24 y 129 del código 64. Los demás se han verificado en una Illusion.

## Buscar con el modo discovery

1. En *Ajustes → Dispositivos y servicios → Elica Connect Plus → Configurar* activa **Discovery**. No hace falta reiniciar.
2. Abre *Ajustes → Sistema → Registros* muestra el registro completo (menú ⋮) y busca `DISCOVERY`.
3. Cambia **una** sola cosa con la aplicación o el mando. El registro muestra el código que se ha movido, por ejemplo `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Un código sin significado conocido lleva la marca `[UNKNOWN]`.
4. Repite el cambio en sentido contrario, para estar seguro.
5. Escribe el código en las opciones y desactiva discovery: el registro crece deprisa.

## Sin el registro

Descarga los diagnósticos desde la página del dispositivo, cambia una cosa, descárgalos otra vez y compara las secciones `state_cache`. Los datos personales están ocultos. Con discovery activado, `last_messages` contiene también los últimos 50 mensajes de la campana: se ven nombres y números, no textos ni identificadores. Se quedan en memoria, nunca en el historial, y desaparecen al reiniciar.

## Conviene saber

- La calidad del aire (112) solo llega mientras la campana la mide, normalmente en automático: hasta entonces el sensor no está disponible.
- No envíes nunca códigos desconocidos para probarlos: actúan sobre un aparato real.

¿Has encontrado un código o verificado un modelo? Abre una incidencia **Capability report**: ayuda a todos.
