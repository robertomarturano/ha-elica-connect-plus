# Compatibilidad

![](../images/flags/gb.svg) [English](compatibility.md) · ![](../images/flags/it.svg) [Italiano](compatibility.it.md) · ![](../images/flags/de.svg) [Deutsch](compatibility.de.md) · ![](../images/flags/fr.svg) [Français](compatibility.fr.md) · ![](../images/flags/nl.svg) [Nederlands](compatibility.nl.md) · ![](../images/flags/pt.svg) [Português](compatibility.pt.md)

Con qué versiones y modelos funciona la integración, y cómo se ha comprobado.

## Home Assistant

La integración funciona desde la versión 2026.7 hasta la versión estable actual. La versión mínima solo se aumenta mediante una [decisión documentada](../decisions/ADR-0007-minimum-2026-7.md) (en inglés).

| Home Assistant | Comprobación |
|---|---|
| De 2026.7 a 2026.11 | Todas las pruebas e importación de cada módulo |
| 2026.12 | Todas las pruebas, comprobación estricta de tipos, importación de cada módulo y uso con una campana real |

Versiones comprobadas: 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Para Home Assistant de la 2024.11 a la 2026.6 está la versión 1.0.0, sin correcciones, hasta que se publique la 2.0.0: entonces se retirará.

## Qué se ha probado en una campana real

Las pruebas se hacen desde el 27 de diciembre de 2026 con una Elica Illusion y Home Assistant 2026.12.3.

| Función | Estado |
|---|---|
| Inicio de sesión, lecturas periódicas y actualizaciones en tiempo real | verificados |
| Órdenes, última prueba completa con la versión 2.0.0-beta.8 | velocidades, modo automático, luz y tonos ejecutados y confirmados por la campana, normalmente en 10-45 segundos, a veces al cabo de más de dos minutos; una orden enviada mientras la campana se reconecta puede perderse o rechazarse, y Home Assistant lo avisa |
| Temporizador de apagado | funciona si el motor ya está encendido y puede terminar alrededor de un minuto antes; se mantiene cuando se elige otra velocidad desde Home Assistant. La campana borra al arrancar el motor un temporizador programado con el motor apagado, por eso la integración lo rechaza |
| Detección en la red doméstica | no se ha probado, porque la campana ya estaba configurada |

## Campanas

El número del modelo es el valor `index` que aparece en `model` en los diagnósticos. Solo se ha verificado el modelo 7; para los demás se ha seguido la descripción del fabricante.

| Modelo | Velocidades | Blanco regulable | Luz ambiental | Calidad del aire | Modo automático | Temporizador |
|---|---|---|---|---|---|---|
| 1 | 4 | sí | no | no | no | no |
| 2 | 5 | no | no | no | no | no |
| 3 | 5 | no | no | no | no | no |
| 4 | 5 | sí | sí | no | no | no |
| 5 | 5 | sí | sí | no | no | no |
| 6 | 5 | sí | no | no | no | no |
| **7**, Illusion | 5 | sí | sí | sí | sí | sí |
| 8 | 4 | no | no | no | no | no |
| 9 | 4 | no | no | no | no | no |

«No» significa que la integración no activa esa función automáticamente. Si tu campana la tiene, busca el código con la [guía para encontrar los códigos](../../custom_components/elica_connect_plus/DISCOVERY.es.md), escríbelo en las opciones y cuéntanoslo.

No son compatibles las campanas que no funcionan con la aplicación Elica Connect ni el purificador de aire Snap.

## Uso con otros controles y servicios

| Elemento | Notas |
|---|---|
| Aplicación Elica Connect | se puede usar a la vez que la integración. Las dos comparten el mismo usuario de la nube, por lo que una podría interrumpir por un momento las actualizaciones en tiempo real de la otra, aunque no se ha observado |
| Mando a distancia y botones de la campana | funcionan siempre, y sus cambios aparecen en Home Assistant |
| Más de una campana | cada una se configura por separado; la segunda se añade a mano |
| Alexa, paneles de control y automatizaciones | consulta las [guías](../README.es.md) |

## Red

La campana necesita Wi-Fi e internet, ya que no se puede controlar de forma local. Home Assistant debe poder conectarse a `cloudprod.elica.com` por el puerto 443 y a `cloudprodmqtt.elica.com` por el puerto 8883. Si la segunda conexión está bloqueada, todo sigue funcionando, pero Home Assistant solo consulta los cambios cada 30 segundos.

## Idiomas

La interfaz, el README y las guías están en inglés, italiano, alemán, español, francés, neerlandés y portugués europeo. Ningún hablante nativo ha revisado los textos en alemán, español, francés, neerlandés y portugués; las correcciones son bienvenidas.
