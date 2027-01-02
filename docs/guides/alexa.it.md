# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

Questa guida spiega come comandare la cappa a voce e come far parlare un Echo. Nulla di quanto descritto fa parte dell'integrazione: si tratta di configurare il tuo Home Assistant.

<!-- index:start -->
**Indice**

1. [Cosa serve](#cosa-serve)
2. [Esporre la cappa](#esporre-la-cappa)
   1. [Nome](#nome)
   2. [Con la skill configurata a mano](#con-la-skill-configurata-a-mano)
3. [Cosa puoi dire](#cosa-puoi-dire)
4. [Velocità predefinite, tonalità e timer](#velocità-predefinite-tonalità-e-timer)
5. [Annunci vocali](#annunci-vocali)
   1. [Filtro da lavare](#filtro-da-lavare)
   2. [Cappa rimasta accesa](#cappa-rimasta-accesa)
6. [Se qualcosa non funziona](#se-qualcosa-non-funziona)
<!-- index:end -->

## Cosa serve

| Per fare questo | Ti serve |
|---|---|
| Comandare la cappa | la skill Alexa di Home Assistant: tramite Home Assistant Link, l'abbonamento che prima si chiamava Cloud, oppure [configurata a mano](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Ascoltare gli annunci su un Echo | un'integrazione che lo faccia parlare. Gli esempi usano *Alexa Media Player*, da HACS |

## Esporre la cappa

1. Vai in *Impostazioni → Assistenti vocali* e attiva **Alexa**
2. In *Esponi* aggiungi `fan.cappa` e le luci
3. Nell'app Alexa collega la skill *Home Assistant*, poi di' «Alexa, trova i dispositivi»

Non esporre i sensori e il timer: allungano l'elenco e sono poco utili con i comandi vocali.

### Nome

Alexa usa un solo nome per ogni entità. La ventola ha il nome della cappa. Se Alexa la confonde con un altro dispositivo, assegnale un nome diverso in *Esponi*, poi avvia di nuovo la ricerca dei dispositivi.

### Con la skill configurata a mano

```yaml
alexa:
  smart_home:
    locale: it-IT
    filter:
      include_entities:
        - fan.cappa
        - light.cappa_luce
        - light.cappa_luce_ambiente
        - script.hood_boost
    entity_config:
      fan.cappa:
        name: Cappa
```

`locale` è la lingua impostata sul tuo Echo: se manca, Home Assistant usa `en-US`, cioè l'inglese americano. Se nel file c'è questo filtro, le scelte fatte nell'interfaccia non hanno più effetto.

## Cosa puoi dire

| Frase | Effetto |
|---|---|
| «Alexa, accendi la cappa» | si accende alla velocità più bassa |
| «Alexa, spegni la cappa» | il motore si spegne, la luce resta com'è |
| «Alexa, imposta la cappa al 60 per cento» | passa alla terza velocità |
| «Alexa, accendi la luce della cappa» | la luce si accende con l'ultima luminosità usata, oppure al massimo |
| «Alexa, imposta la luce della cappa al 30 per cento» | cambia la luminosità |
| «Alexa, imposta la luce della cappa su bianco caldo» | cambia la tonalità, sulle cappe con il bianco regolabile |

## Velocità predefinite, tonalità e timer

Alexa non riconosce le velocità predefinite della ventola, le tonalità della luce e il timer. Crea uno script per ogni funzione che ti serve, esponilo e di', per esempio, «Alexa, accendi cappa al massimo». Lo script del timer funziona solo a motore già acceso: vedi [Timer](timer.it.md).

```yaml
script:
  hood_boost:
    alias: Cappa al massimo
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.cappa
        data:
          preset_mode: boost
  hood_automatic:
    alias: Cappa automatica
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.cappa
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Cappa luce calda
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.cappa_luce
        data:
          effect: very_warm
  hood_cold_light:
    alias: Cappa luce fredda
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.cappa_luce
        data:
          effect: very_cool
  hood_timer:
    alias: Cappa dieci minuti
    sequence:
      - action: number.set_value
        target:
          entity_id: number.cappa_timer
        data:
          value: 10
```

Uno script si può usare anche in una routine dell'app Alexa, per esempio con una frase scelta da te.

## Annunci vocali

In questi esempi `notify.alexa_media_kitchen` è un Echo chiamato «Kitchen». Puoi trasformare in annuncio vocale la notifica di qualsiasi [automazione](automations.it.md): basta sostituire l'ultima azione.

### Filtro da lavare

```yaml
alias: Cappa - di' che il filtro va lavato
triggers:
  - trigger: numeric_state
    entity_id: sensor.cappa_filtro
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "Il filtro antigrasso è al {{ states('sensor.cappa_filtro') }} per cento: è ora di lavarlo."
      data:
        type: announce
```

### Cappa rimasta accesa

L'annuncio viene fatto solo di giorno.

```yaml
alias: Cappa - rimasta accesa
triggers:
  - trigger: state
    entity_id: fan.cappa
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: La cappa è accesa da due ore.
      data:
        type: announce
```

## Se qualcosa non funziona

| Problema | Cosa fare |
|---|---|
| Alexa non trova la cappa | controlla che sia esposta, poi avvia di nuovo la ricerca dei dispositivi |
| «Il dispositivo non risponde» | la cappa è fuori rete o il cloud Elica non risponde: controlla `binary_sensor.cappa_collegamento` |
| Alexa comanda un altro dispositivo | i due nomi sono troppo simili: cambia quello della cappa |
| Funziona ancora il vecchio nome, ma non quello nuovo | avvia di nuovo la ricerca dei dispositivi ed elimina il vecchio dispositivo nell'app |
| La percentuale è diversa da quella richiesta | la cappa passa alla velocità immediatamente superiore: ce n'è una ogni 20 per cento, oppure ogni 25 sui modelli a quattro velocità |
| L'Echo non parla | esegui solo quell'azione dall'editor dell'automazione; controlla il volume e che la modalità Non disturbare non sia attiva |
