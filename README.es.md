# Elica Connect Plus

Integración de Home Assistant para las campanas extractoras **Elica Connect** de [Elica](https://www.elica.com), es decir, las que se controlan con la aplicación Elica Connect. Funciona a través de la nube de Elica y usa una biblioteca de conexión propia.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Probada en: **Elica Illusion** (modelo 7, código de producto PRF0172645B). En [Compatibilidad](docs/guides/compatibility.es.md) se indica qué se ha verificado con esta versión y qué no.

<!-- index:start -->
**Índice**

1. [Versiones de Home Assistant](#versiones-de-home-assistant)
2. [Qué puedes hacer](#qué-puedes-hacer)
3. [Entidades](#entidades)
4. [Cómo llegan los datos](#cómo-llegan-los-datos)
5. [Campanas](#campanas)
6. [Instalación](#instalación)
7. [Eliminación](#eliminación)
8. [Actualizar desde la 1.0](#actualizar-desde-la-10)
9. [Opciones](#opciones)
10. [Limitaciones](#limitaciones)
11. [Si algo no funciona](#si-algo-no-funciona)
12. [Guías](#guías)
13. [Desarrollo](#desarrollo)
14. [Licencia](#licencia)
15. [Agradecimientos](#agradecimientos)
16. [Aviso legal](#aviso-legal)
<!-- index:end -->

## Versiones de Home Assistant

| Versión | Home Assistant |
|---|---|
| Mínima | **2026.7.0** |
| Probada hasta la | **2026.12** |

Cada versión de la integración se prueba con todas las versiones mensuales de Home Assistant comprendidas entre estas dos.

## Qué puedes hacer

- Encender la campana cuando la placa de cocina está en marcha y aumentar la velocidad según la calidad del aire
- Apagarla automáticamente unos minutos después de cocinar
- Recibir una notificación cuando haya que lavar el filtro de grasa
- Usar las luces de la campana como luces de cortesía por la noche

## Entidades

- **Ventilador**, con el nombre de la campana — velocidades predefinidas (baja, media, alta, intensiva y boost) y modo automático
- **Luz** — brillo, blanco regulable y cinco tonos predefinidos
- **Luz ambiental** — segunda luz, si la campana la tiene
- **Brillo de la luz** — porcentaje mientras la luz está encendida; con la luz apagada, el valor es desconocido
- **Tono de la luz** — mientras la luz está encendida, nombre y temperatura en kelvin, por ejemplo *Cálida (3650 K)*; solo con blanco regulable
- **Temporizador** — minutos que faltan para que la campana se apague
- **Fin del temporizador** — hora a la que el temporizador apaga el motor
- **Filtro** — eficiencia del filtro de grasa, en porcentaje
- **Calidad del aire** — de excelente a muy mala, mientras la campana la mide
- **Temporizador de velocidad** — minutos que faltan para que la campana baje de una velocidad intensiva
- **Velocidad** — nombre de la velocidad; es opcional y sirve para paneles de control y mensajes de voz
- **Conexión** — indica si la campana está conectada a la nube; tras 5 minutos sin conexión pasa a *Desconectado* y las demás entidades, salvo el filtro, dejan de estar disponibles
- **Filtro de carbón, código de avería** — entidades de diagnóstico, deshabilitadas de forma predeterminada
- **Actualización de Elica Connect Plus** — avisa de que hay una versión nueva si copiaste los archivos a mano; con el Marketplace o HACS no existe

El estado se actualiza en tiempo real. Cuando envías una orden, el cambio se muestra enseguida; si la nube la rechaza, se deshace y un mensaje explica el motivo.

## Cómo llegan los datos

Los cambios llegan desde la nube de Elica normalmente en unos 20 segundos, a veces más tarde. Además, se hace una lectura completa cada 5 minutos, o cada 30 segundos si no llegan las actualizaciones en tiempo real.

## Campanas

Las instalaciones nuevas detectan automáticamente las funciones de los modelos 1 a 9. Solo el modelo 7 se ha verificado en una campana real; para los demás se ha seguido la descripción del fabricante. En cualquier otra campana funcionan el ventilador, la luz y el filtro; el resto de las funciones se activa con los códigos que encontrarás siguiendo la guía [DISCOVERY.es.md](custom_components/elica_connect_plus/DISCOVERY.es.md).

No son compatibles las campanas que no funcionan con la aplicación Elica Connect ni el purificador de aire Snap, que usa otros códigos.

## Instalación

Antes de empezar, instala la aplicación Elica Connect, crea una cuenta y añade la campana. Comprueba que funciona en la aplicación antes de continuar.

Es posible que Home Assistant detecte automáticamente la campana en la red doméstica y la muestre en *Configuración → Dispositivos y servicios*. En ese caso, solo tendrás que introducir los datos de la cuenta. Esto funciona con la primera campana y siempre que su nombre de red empiece por `elccore`, como el de la Illusion.

1. Desde Home Assistant 2026.11: abre *Configuración → Marketplace → Añadir desde enlace* e introduce `https://github.com/robertomarturano/ha-elica-connect-plus`. Antes de 2026.11: abre HACS → ⋮ → *Repositorios personalizados* y añade la misma dirección como **Integración**
2. Instala **Elica Connect Plus**, reinicia Home Assistant y vuelve a cargar la página
3. *Configuración → Dispositivos y servicios → Añadir integración*: elige **Elica Connect Plus**
4. **Correo electrónico**: el que usas en la aplicación Elica Connect
5. **Contraseña**: la de la misma cuenta
6. **Campana**: solo se pide si la cuenta tiene más de una; añade las demás una a una

[![Añadir la integración](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Sin el Marketplace ni HACS, copia `custom_components/elica_connect_plus` en la carpeta `custom_components` y reinicia Home Assistant.

**Por qué una cuenta de GitHub:** esta integración se añade desde su dirección, así que Home Assistant pregunta a GitHub si hay una versión nueva. Conectas tu cuenta gratuita una sola vez y Home Assistant solo lee información pública. Si la desconectas, la integración sigue funcionando, pero dejas de recibir los avisos de actualización. Si copias los archivos a mano no hace falta una cuenta: la propia integración busca una versión nueva una vez al día y cada vez que buscas actualizaciones, y puedes desactivarlo en las [opciones](#opciones).

## Eliminación

Elimina la integración en *Configuración → Dispositivos y servicios*, elimínala después en el Marketplace o en HACS o, si copiaste la carpeta a mano, bórrala, y reinicia Home Assistant. No tienes que hacer nada más en la aplicación ni en la campana.

## Actualizar desde la 1.0

**La versión 1.0.0 se retirará cuando se publique la 2.0.0.** Ya no se podrá descargar. Donde ya esté instalada seguirá funcionando, pero no recibirá correcciones: actualiza en cuanto salga la 2.0.0.

Las entidades y sus ID no cambian, pero el ventilador lleva ahora el nombre de la campana. En las instalaciones existentes la detección según el modelo está desactivada; puedes activarla en las opciones. Los cambios en los porcentajes del ventilador se explican en las [notas de la versión](docs/releases/2.0.0-beta.13.md) (en inglés).

## Opciones

Las opciones están en *Configuración → Dispositivos y servicios → Elica Connect Plus → Configurar*, repartidas en seis páginas. Cada página guarda solo sus propias opciones.

### Funciones de la campana

| Opción | Para qué sirve |
|---|---|
| Detectar las funciones según el modelo | Usa las velocidades y las funciones propias del modelo. Pueden aparecer entidades nuevas y, en las campanas de cuatro velocidades, cambian los porcentajes. Solo se ha verificado el modelo 7 (Illusion). |
| Añadir un sensor con el nombre de la velocidad | Útil para paneles de control y mensajes de voz. |

### Códigos de las funciones

| Opción | Para qué sirve |
|---|---|
| Código de la calidad del aire | Illusion: 112. |
| Valor del código 64 para el modo automático | Añade el modo automático al ventilador. Illusion: 16. |
| Código del color de la luz | Permite regular el blanco de la luz principal, de cálido a frío. Illusion: 97. |
| Código de la luz ambiental | Añade una segunda luz. Illusion: 100. |
| Código del color de la luz ambiental | Solo si se puede regular el tono de blanco de la luz ambiental; en la Illusion no es posible. |
| Código del temporizador de apagado | Illusion: 432. |
| Código del temporizador de velocidad | Minutos que faltan para que la campana baje automáticamente de una velocidad intensiva. Illusion: 69. |

### Conexión

| Opción | Para qué sirve |
|---|---|
| Servidor de las actualizaciones en tiempo real | Cámbialo solo si Elica cambia de servidor. |
| Puerto de las actualizaciones en tiempo real | Normalmente es el 8883; la conexión siempre está cifrada. |

### Idioma

| Opción | Para qué sirve |
|---|---|
| Idioma de la integración | Idioma de los nombres, los estados y los mensajes. |

### Nuevas versiones de la integración

| Opción | Para qué sirve |
|---|---|
| Comprobar actualizaciones automáticamente | Para quienes han copiado los archivos a mano: una vez al día, y cada vez que buscas actualizaciones, Home Assistant pregunta a GitHub si hay una versión nueva y la muestra en Configuración → Sistema → Actualizaciones. No se descarga ni se instala nada. Con el Marketplace o HACS, que ya avisan, no hace nada. |

### Soporte y discovery

Con *Informar de un problema* describes lo ocurrido, lees y descargas un archivo con los datos técnicos y abres en GitHub el informe ya rellenado. La integración no envía nada: eres tú quien adjunta el archivo y envía el informe con su cuenta de GitHub.

| Opción | Para qué sirve |
|---|---|
| Búsqueda de códigos: anotar los cambios en el registro | Cada cambio se anota con el prefijo 🔍 DISCOVERY. Desactiva la opción cuando termines, porque el registro crece muy deprisa. |

## Limitaciones

La campana no se puede controlar de forma local: sin internet o sin la nube de Elica, no es posible conocer su estado ni enviarle órdenes. Tampoco se pueden restablecer los filtros, usar los programas predefinidos de la aplicación ni consultar las estadísticas. La integración y la aplicación Elica Connect comparten el mismo usuario de la nube, por lo que una podría interrumpir por un momento las actualizaciones en tiempo real de la otra, aunque no se ha observado.

## Si algo no funciona

- **Las entidades no están disponibles.** Desde hace al menos 5 minutos, la nube de Elica no responde o la campana no tiene conexión: consulta el sensor de conexión. Comprueba que la aplicación funciona y espera; la integración volverá a intentarlo automáticamente.
- **Home Assistant te pide que vuelvas a iniciar sesión.** La contraseña ha cambiado. Introduce la nueva cuando se te pida o usa *Reconfigurar*.
- **El sensor de conexión indica *Desconectado*.** La campana no está conectada a la nube. Comprueba su conexión Wi-Fi; si no se recupera, corta la corriente de la campana durante un minuto.
- **Un cambio se deshace al poco tiempo.** La nube ha rechazado la orden o la campana no la ha ejecutado. Si la orden se ha rechazado, un mensaje de error explica el motivo. En los demás casos Home Assistant muestra el valor que has elegido hasta que la campana comunica su estado, como máximo durante tres minutos y medio: si la orden se ha perdido, o la campana no ha podido comunicarlo, vuelve el estado anterior y te avisa una notificación de Home Assistant, que desaparece si la confirmación llega más tarde. Si la campana se está reconectando a la nube, la orden la espera durante 30 segundos como máximo y, si la nube la rechaza porque no llega a la campana, se envía de nuevo una sola vez cuando la campana vuelve. Una orden aceptada por la nube nunca se repite.
- **La calidad del aire aparece como *Desconocido*.** La campana solo comunica este dato mientras lo mide, normalmente en modo automático.
- **El problema continúa.** Informa de él en *Configuración → Dispositivos y servicios → Elica Connect Plus → Configurar → Soporte y discovery → Informar de un problema*.

## Guías

- [Todos los documentos](docs/README.es.md)
- [Automatizaciones](docs/guides/automations.es.md)
- [Panel de control](docs/guides/dashboard.es.md)
- [Alexa](docs/guides/alexa.es.md)
- [Temporizador](docs/guides/timer.es.md)
- [Compatibilidad](docs/guides/compatibility.es.md)
- [Errores conocidos](docs/releases/known-bugs.md)

## Desarrollo

Las pull requests se envían a la rama `beta`: consulta [CONTRIBUTING.md](CONTRIBUTING.md). GitHub ejecuta HACS, Hassfest y Ruff; el responsable ejecuta las pruebas completas antes de cada publicación.

## Licencia

Uso gratuito con fines no comerciales, también para modificarla y compartirla, según la [PolyForm Noncommercial License 1.0.0](LICENSE). Para el uso comercial hace falta el permiso por escrito del autor, Roberto Marturano.

## Agradecimientos

A los autores de [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (licencia EPL 2.0 o BSD de 3 cláusulas), la biblioteca con la que esta integración recibe las actualizaciones en tiempo real. Es un proyecto aparte: los problemas de esta integración se comunican aquí, no allí.

## Aviso legal

**Elica Connect Plus es un proyecto personal y no oficial. No está afiliado a Elica S.p.A. ni cuenta con su autorización o respaldo**; tampoco con los de Home Assistant. Los nombres y logotipos citados pertenecen a sus respectivos propietarios. La integración usa una interfaz que Elica no documenta públicamente: puede cambiar o dejar de funcionar en cualquier momento.

El software se proporciona «tal cual», sin garantías. En la máxima medida permitida por la ley, el autor y los colaboradores no responden de los daños derivados de su uso.

El texto completo está en [DISCLAIMER.md](DISCLAIMER.md), en siete idiomas.
