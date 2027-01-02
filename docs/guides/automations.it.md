# Automazioni

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Qui trovi tredici esempi pronti da incollare; ogni blocco è un'automazione completa. Per usarne uno apri *Impostazioni → Automazioni e scenari → Crea automazione → Crea una nuova automazione → ⋮ → Modifica in YAML* e incolla il blocco.

<!-- index:start -->
**Indice**

1. [Prima di iniziare](#prima-di-iniziare)
2. [Valori che puoi usare](#valori-che-puoi-usare)
3. [Cottura](#cottura)
   1. [Accendere la cappa mentre si cucina](#accendere-la-cappa-mentre-si-cucina)
   2. [Seguire il piano cottura](#seguire-il-piano-cottura)
   3. [Spegnere dopo la cottura](#spegnere-dopo-la-cottura)
   4. [Altri dieci minuti, con il timer della cappa](#altri-dieci-minuti-con-il-timer-della-cappa)
4. [Qualità dell'aria](#qualità-dellaria)
   1. [Modalità automatica quando la qualità dell'aria peggiora](#modalità-automatica-quando-la-qualità-dellaria-peggiora)
   2. [Notifica quando la qualità dell'aria resta pessima](#notifica-quando-la-qualità-dellaria-resta-pessima)
5. [Luce](#luce)
   1. [Luce insieme alla ventola](#luce-insieme-alla-ventola)
   2. [Luce di cortesia di notte](#luce-di-cortesia-di-notte)
6. [Filtro](#filtro)
   1. [Promemoria per il lavaggio](#promemoria-per-il-lavaggio)
7. [Sicurezza e guasti](#sicurezza-e-guasti)
   1. [Cappa rimasta accesa](#cappa-rimasta-accesa)
   2. [Spegnere tutto quando non c'è nessuno](#spegnere-tutto-quando-non-cè-nessuno)
   3. [Cappa fuori rete](#cappa-fuori-rete)
   4. [Guasto](#guasto)
8. [Da sapere](#da-sapere)
<!-- index:end -->

## Prima di iniziare

Gli esempi presuppongono una cappa chiamata «Cappa» e Home Assistant in italiano. Nella tua installazione gli ID sono diversi: li trovi nella pagina del dispositivo. Se hai installato l'integrazione prima della versione 2.0, l'ID della ventola termina con `_ventola`.

| Negli esempi | Cos'è | Da dove viene |
|---|---|---|
| `fan.cappa` | la cappa: velocità e modalità automatica | sempre presente |
| `light.cappa_luce` | luce principale | sempre presente |
| `number.cappa_timer` | minuti che mancano allo spegnimento della cappa | cappe con il timer |
| `sensor.cappa_qualita_dell_aria` | livello della qualità dell'aria, espresso con una parola | cappe con il sensore |
| `sensor.cappa_filtro` | efficienza del filtro antigrasso; 100 significa pulito | sempre presente |
| `binary_sensor.cappa_collegamento` | indica se la cappa è connessa al cloud | sempre presente |
| `sensor.cappa_codice_di_guasto` | codice di guasto; 0 significa nessun guasto | disabilitato per impostazione predefinita: va abilitato |
| `sensor.induction_hob_power` | potenza assorbita dal piano cottura, in watt | un tuo sensore |
| `binary_sensor.kitchen_motion` | movimento in cucina | un tuo sensore |
| `notify.mobile_app_your_phone` | notifiche sul telefono | l'app Home Assistant |

## Valori che puoi usare

| Funzione | Valori |
|---|---|
| Velocità predefinite | `low`, `medium`, `high`, `intensive`, `boost`; `auto` sulle cappe con la modalità automatica. Le cappe a quattro velocità non hanno `intensive` |
| Percentuale | 20, 40, 60, 80, 100; sulle cappe a quattro velocità 25, 50, 75, 100. Con gli altri valori la cappa passa alla velocità immediatamente superiore |
| Tonalità della luce | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, oppure una temperatura di colore da 2700 a 6500 K |
| Qualità dell'aria | `excellent`, `good`, `fair`, `poor`, `very_poor`; l'attributo `level` va da 1 a 5 |
| Timer | minuti da 0 a 240; con 0 il timer si annulla |

## Cottura

### Accendere la cappa mentre si cucina

```yaml
alias: Cappa - accendi mentre si cucina
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.cappa
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.cappa
    data:
      percentage: 40
```

### Seguire il piano cottura

La cappa passa alla velocità massima quando il piano cottura lavora ad alta potenza e torna alla velocità media quando la potenza scende.

```yaml
alias: Cappa - segui il piano cottura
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
    entity_id: fan.cappa
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.cappa
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Spegnere dopo la cottura

```yaml
alias: Cappa - spegni dopo la cottura
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.cappa
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.cappa
```

### Altri dieci minuti, con il timer della cappa

Il timer non dipende da Home Assistant: continua anche se nel frattempo Home Assistant viene riavviato. Non usare questo esempio insieme al precedente. Quando si imposta il timer il motore deve essere già acceso: vedi [Timer](timer.it.md).

```yaml
alias: Cappa - altri dieci minuti dopo la cottura
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.cappa
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.cappa
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.cappa_timer
    data:
      value: 10
```

## Qualità dell'aria

### Modalità automatica quando la qualità dell'aria peggiora

Funziona solo sulle cappe con la modalità automatica. Molte cappe comunicano la qualità dell'aria solo mentre la misurano: a ventola spenta il valore può essere sconosciuto e, in tal caso, l'automazione non si attiva.

```yaml
alias: Cappa - modalità automatica con qualità dell'aria scarsa
triggers:
  - trigger: state
    entity_id: sensor.cappa_qualita_dell_aria
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.cappa
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.cappa
    data:
      preset_mode: auto
```

### Notifica quando la qualità dell'aria resta pessima

Il sensore esprime la qualità dell'aria con una parola. Per confrontarla con un numero usa l'attributo `level`.

```yaml
alias: Cappa - la qualità dell'aria resta pessima
triggers:
  - trigger: numeric_state
    entity_id: sensor.cappa_qualita_dell_aria
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Cappa
      message: La qualità dell'aria in cucina è pessima da dieci minuti. Apri una finestra.
```

## Luce

### Luce insieme alla ventola

```yaml
alias: Cappa - luce insieme alla ventola
triggers:
  - trigger: state
    entity_id: fan.cappa
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.cappa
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
          entity_id: light.cappa_luce
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.cappa_luce
```

### Luce di cortesia di notte

```yaml
alias: Cappa - luce di cortesia di notte
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.cappa_luce
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.cappa_luce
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
      entity_id: light.cappa_luce
```

## Filtro

### Promemoria per il lavaggio

La notifica arriva ogni sabato, ma solo se il filtro va lavato. Dopo il lavaggio azzera il filtro nell'app Elica o con il telecomando.

```yaml
alias: Cappa - lava il filtro
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.cappa_filtro
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Cappa
      message: "Il filtro antigrasso è al {{ states('sensor.cappa_filtro') }} per cento: è ora di lavarlo."
```

## Sicurezza e guasti

### Cappa rimasta accesa

```yaml
alias: Cappa - rimasta accesa
triggers:
  - trigger: state
    entity_id: fan.cappa
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Cappa
      message: La cappa è accesa da due ore.
```

### Spegnere tutto quando non c'è nessuno

```yaml
alias: Cappa - spegni quando non c'è nessuno
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.cappa
  - action: light.turn_off
    target:
      entity_id: light.cappa_luce
```

### Cappa fuori rete

Il sensore di collegamento permette di distinguere due casi: la cappa non è connessa, oppure il cloud non risponde.

```yaml
alias: Cappa - fuori rete
triggers:
  - trigger: state
    entity_id: fan.cappa
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Cappa
      message: >-
        {% if is_state('binary_sensor.cappa_collegamento', 'off') %}La cappa è senza Wi-Fi o senza corrente.
        {% else %}Il cloud Elica non risponde.{% endif %}
```

### Guasto

Il significato dei codici non è pubblico: controlla il display della cappa o l'app.

```yaml
alias: Cappa - guasto
triggers:
  - trigger: numeric_state
    entity_id: sensor.cappa_codice_di_guasto
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Cappa
      message: "La cappa segnala il codice di guasto {{ states('sensor.cappa_codice_di_guasto') }}."
```

## Da sapere

- **Camini e caldaie.** Se la cappa scarica l'aria all'esterno e nella stanza c'è un camino, una stufa o una caldaia a gas, i fumi di scarico, che sono velenosi, possono essere risucchiati all'interno della stanza. In questo caso automatizza l'accensione solo se l'automazione verifica prima che una finestra sia aperta.
- **Cappa fuori rete.** Quando le entità non sono disponibili, Home Assistant ignora i comandi senza segnalare errori. Anche il ritorno in rete è un cambiamento di stato: per evitare attivazioni indesiderate usa `from` e `to`, come nell'esempio della luce.
- **Comandi ravvicinati.** Arrivano alla cappa uno alla volta, nell'ordine in cui li hai inviati.
- **Le velocità intensive non durano.** La cappa le riduce automaticamente dopo qualche minuto; `sensor.cappa_timer_della_velocita` indica quanti minuti mancano.
- **Telecomando e app.** Agiscono sulle stesse entità, perciò un'automazione non può sapere da dove è arrivato il comando.
