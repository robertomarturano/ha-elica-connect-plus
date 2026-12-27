# Elica Connect Plus

Integración de Home Assistant para las campanas **Elica Connect**, las que se controlan con la aplicación Elica Connect. Funciona a través de la nube de Elica, con su propia biblioteca de conexión.

🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇩🇪 [Deutsch](README.de.md) · 🇫🇷 [Français](README.fr.md)

> Verificada en: **Elica Illusion** (modelo 8, código de producto PRF0172645B). Home Assistant 2026.1 o posterior.

## Qué puedes hacer

- Encender la campana cuando la placa está encendida y subir la velocidad según la calidad del aire
- Apagarla sola unos minutos después de cocinar
- Recibir un aviso cuando haya que lavar el filtro de grasa
- Usar las luces de la campana como luces de cortesía por la noche

## Entidades

- **Ventilador** — velocidades con nombre (baja, media, alta, intensiva, boost) y modo automático
- **Luz** — brillo, blanco regulable y cinco tonos con nombre
- **Luz ambiental** — segunda luz, si existe
- **Temporizador** — minutos antes de que la campana se apague
- **Filtro** — eficiencia del filtro de grasa
- **Calidad del aire** — de excelente a muy mala, mientras la campana la mide
- **Temporizador de velocidad** — minutos antes de que la campana reduzca una velocidad intensiva
- **Velocidad en palabras** — opcional, para paneles y voz
- **Conexión** — si la nube alcanza la campana; apagada tras 5 minutos de ausencia
- **Filtro de carbón, código de avería** — diagnóstico, desactivados al principio

El estado llega en directo. Una orden se ve enseguida y se retira, con una explicación, si la nube la rechaza.

## Cómo llegan los datos

Los cambios llegan en un par de segundos desde la nube de Elica. Se hace una lectura completa cada 5 minutos, o cada 30 segundos mientras faltan los mensajes en directo.

## Campanas

Las instalaciones nuevas reconocen solas las funciones de los modelos 2 a 10. Solo el modelo 8 se ha verificado en una campana real: los demás siguen la descripción del fabricante. En cualquier otra campana funcionan el ventilador, la luz y el filtro; el resto se activa con los códigos encontrados con [DISCOVERY.es.md](custom_components/elica_connect_plus/DISCOVERY.es.md).

## Instalación

1. HACS → ⋮ → *Repositorios personalizados*: añade este repositorio como **Integración**
2. Instala **Elica Connect Plus** y reinicia Home Assistant
3. *Ajustes → Dispositivos y servicios → Añadir integración*: elige **Elica Connect Plus**
4. Introduce la cuenta de la aplicación Elica Connect

Sin HACS, copia `custom_components/elica_connect_plus` en la carpeta `custom_components` y reinicia. Para quitarla, elimina la entrada en *Dispositivos y servicios* y después la carpeta o la descarga de HACS.

## Actualizar desde la 1.0

Entidades, nombres y opciones no cambian. El reconocimiento por modelo está desactivado en las instalaciones existentes: se activa en las opciones. Los cambios en los porcentajes del ventilador están en las [notas de la versión](docs/releases/2.0.0-beta.1.md) (en inglés).

## Opciones

| Opción | Para qué sirve |
|---|---|
| Reconocer las funciones por el modelo | Usa las velocidades y funciones del modelo. Pueden aparecer entidades nuevas y las campanas de cuatro velocidades cambian de porcentajes. Solo se ha verificado el modelo 8 (Illusion). |
| Discovery: escribir los códigos en el registro | Cada cambio se escribe con el prefijo 🔍 DISCOVERY. Desactívalo al terminar: el registro crece deprisa. |
| Código de la calidad del aire | Illusion: 112. |
| Valor del código 64 en automático | Añade el modo auto al ventilador. Illusion: 16. |
| Código del color de la luz | Ajusta el blanco de la luz principal, de cálido a frío. Illusion: 97. |
| Código de la luz ambiental | Añade una segunda luz. Illusion: 100. |
| Código del color de la luz ambiental | Solo si la luz ambiental puede cambiar de blanco; Illusion no puede. |
| Código del temporizador de apagado | Illusion: 432. |
| Código del temporizador de velocidad | Minutos antes de que la campana reduzca sola una velocidad intensiva. Illusion: 69. |
| Añadir un sensor con la velocidad en palabras | Útil para paneles y mensajes de voz. |
| Minutos entre dos lecturas | De 1 a 60. Los mensajes en directo llegan igualmente: esto es solo un control. |
| Mantener despierta la campana | En cada lectura repite a la campana el brillo actual. Solo para campanas que abandonan el Wi-Fi. |
| Servidor de los mensajes en directo | Cámbialo solo si Elica lo traslada. |
| Puerto de los mensajes en directo | Normalmente 8883, siempre cifrado. |

## Límites

La campana no tiene control local: sin internet, o sin la nube de Elica, no se puede leer ni controlar. No están disponibles el restablecimiento de los filtros, los ajustes de la aplicación ni las estadísticas. La integración y la aplicación Elica usan el mismo usuario de la nube: podrían desconectarse mutuamente de los mensajes en directo por un momento. No se ha observado.

## Si algo no funciona

- **Las entidades no están disponibles.** La nube de Elica no responde. Comprueba que la aplicación funciona y espera: la integración lo intenta de nuevo sola.
- **Home Assistant pide iniciar sesión otra vez.** La contraseña ha cambiado. Introduce la nueva en el aviso o usa *Reconfigurar*.
- **El sensor de conexión está apagado.** La campana no llega a la nube. Comprueba su Wi-Fi; si no vuelve, desconéctala de la corriente un minuto.
- **Una orden vuelve atrás al poco tiempo.** La nube la rechazó o la campana no la confirmó en 40 segundos. El mensaje explica el motivo.
- **La calidad del aire no está disponible.** La campana solo la publica mientras la mide, normalmente en automático.

## Guías

- [Automatizaciones](docs/automations.md)
- [Panel](docs/dashboard.md)
- [Alexa](docs/alexa.md)
- [Compatibilidad](docs/COMPATIBILITY.md)
- [Errores conocidos](docs/releases/KNOWN_BUGS.md)

## Desarrollo

Las pull requests van a `beta`: consulta [CONTRIBUTING.md](CONTRIBUTING.md). GitHub ejecuta HACS, Hassfest y Ruff; el responsable ejecuta las pruebas completas antes de cada publicación. Licencia: [MIT](LICENSE).

## Aviso legal

**Elica Connect Plus es un proyecto independiente y no oficial. No está
afiliado, autorizado ni respaldado por Elica S.p.A.**, proveedora del sistema
Elica Connect y su ecosistema. «Elica», «Elica Connect» y todos los nombres,
marcas y logotipos relacionados son marcas de Elica S.p.A. o de sus
respectivos propietarios, utilizados aquí solo con fines identificativos.
Esta integración se basa en una interfaz obtenida por ingeniería inversa y no
documentada, que puede cambiar o dejar de funcionar en cualquier momento.

El software se proporciona «tal cual», sin garantía de ningún tipo. Los
autores y colaboradores no asumen **ninguna responsabilidad** por daños a
electrodomésticos o bienes, fallos de funcionamiento, pérdida de datos,
interrupciones del servicio o problemas con la cuenta derivados de su uso.
**El uso es enteramente bajo tu propia responsabilidad.**

Consulta [DISCLAIMER.md](DISCLAIMER.md) para el texto completo (disponible en
English, Italiano, Deutsch, Español y Français).
