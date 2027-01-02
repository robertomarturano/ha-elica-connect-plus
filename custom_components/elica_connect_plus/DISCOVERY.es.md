# Encontrar los códigos de una campana

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Cada función de una campana Elica se identifica con un número, el código, que tiene un valor. La integración ya conoce los modelos 1 a 9. Si tienes otra campana o quieres activar una función a mano, solo tienes que encontrar el código una vez y escribirlo en las opciones.

## Códigos conocidos

| Código | Significado | Valores |
|---|---|---|
| 5 | averías | 0–255 |
| 6 | averías del panel de mandos | 0–255 |
| 11 | tipo de placa de cocina | 0–3 |
| 45 | calibración del sensor | 0–255 |
| 48 | perfil del motor | 0–2 |
| 53 | actuador | 0–4 |
| 64 | modo del ventilador | 1 manual, 4, 5 y 8 boost, 16, 20 y 24 automático, 129 apagado retardado |
| 68 | primer temporizador del ventilador | minutos |
| 69 | temporizador de velocidad | minutos: 15 a la velocidad 4, 5 a la velocidad 5 |
| 70 | modo de la luz | 0 manual, 1 automático |
| 71 | orden a distancia | 0/1 |
| 72 | control remoto habilitado | 0/1 |
| 80 | estilo del panel de mandos, solo en el modelo 6 | sin describir |
| 96 | luz principal | 0–100 |
| 97 | tono de la luz principal | 0 cálido, 100 frío |
| 100 | luz ambiental | 0–100 |
| 101 | tono de la luz ambiental | 0–100 |
| 110 | velocidad del ventilador | 0–5 |
| 112 | calidad del aire | de 1 excelente a 5 muy mala |
| 128, 129, 130 | nivel de los filtros de grasa, de carbón y auxiliar | 0–100 |
| 131 | filtros en uso | 1 solo grasa, 3 grasa y carbón |
| 432 | temporizador de apagado | minutos que quedan |

Los códigos 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 y del 128 al 131, el significado del código 5 y los valores 5, 20, 24 y 129 del código 64 proceden de la descripción del fabricante y no se han verificado. Los demás se han verificado en una Illusion.

## Buscar los códigos en el registro

1. En *Configuración → Dispositivos y servicios → Elica Connect Plus → Configurar → Soporte y discovery → Búsqueda de códigos* activa **Búsqueda de códigos: anotar los cambios en el registro**. No hace falta reiniciar.
2. Abre *Configuración → Sistema → Registros*, elige *Mostrar registros sin procesar* en el menú ⋮ y busca `DISCOVERY`.
3. Cambia **una** sola cosa con la aplicación o con el mando a distancia. El registro muestra el código que ha cambiado, por ejemplo `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Los códigos de significado desconocido llevan la marca `[UNKNOWN]`.
4. Haz el cambio contrario para confirmarlo.
5. Escribe el código en las opciones y desactiva la búsqueda de códigos, porque el registro crece muy deprisa.

## Buscar los códigos sin el registro

Descarga los diagnósticos desde la página del dispositivo, cambia una cosa, vuelve a descargarlos y compara las secciones `state_cache`. Los datos personales están ocultos. Si la búsqueda de códigos está activada, `last_messages` contiene además los últimos 50 mensajes de la campana, en los que se ven los nombres y los números, pero no los textos ni los identificadores. Estos mensajes solo se guardan en la memoria, nunca en el historial, y se borran al reiniciar.

## Ten en cuenta

- La campana solo comunica la calidad del aire (112) mientras la mide, normalmente en modo automático. Hasta entonces, el sensor aparece como *Desconocido*.
- No envíes nunca códigos desconocidos para ver qué hacen: actúan sobre un aparato real.

¿Has encontrado un código o verificado un modelo? Abre una incidencia de tipo **Capability report**: será útil para todos.
