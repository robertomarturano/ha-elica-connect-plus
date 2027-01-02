# Automatiseringen

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Dertien kant-en-klare voorbeelden, elk in een eigen blok. Kopieer een voorbeeld, ga naar *Instellingen → Automatiseringen en scènes → Automatisering aanmaken → Nieuwe automatisering aanmaken → ⋮ → Bewerken in YAML* en plak het daar.

<!-- index:start -->
**Inhoud**

1. [Voordat je begint](#voordat-je-begint)
2. [Waarden die je kunt gebruiken](#waarden-die-je-kunt-gebruiken)
3. [Koken](#koken)
   1. [De afzuigkap inschakelen tijdens het koken](#de-afzuigkap-inschakelen-tijdens-het-koken)
   2. [De snelheid aanpassen aan de kookplaat](#de-snelheid-aanpassen-aan-de-kookplaat)
   3. [Uitschakelen na het koken](#uitschakelen-na-het-koken)
   4. [Tien minuten nadraaien met de timer van de afzuigkap](#tien-minuten-nadraaien-met-de-timer-van-de-afzuigkap)
4. [Luchtkwaliteit](#luchtkwaliteit)
   1. [Automatische modus als de lucht slechter wordt](#automatische-modus-als-de-lucht-slechter-wordt)
   2. [Melding als de lucht zeer slecht blijft](#melding-als-de-lucht-zeer-slecht-blijft)
5. [Licht](#licht)
   1. [Licht samen met de ventilator](#licht-samen-met-de-ventilator)
   2. [Oriëntatieverlichting 's nachts](#oriëntatieverlichting-s-nachts)
6. [Filter](#filter)
   1. [Herinnering om het filter te reinigen](#herinnering-om-het-filter-te-reinigen)
7. [Veiligheid en storingen](#veiligheid-en-storingen)
   1. [Afzuigkap staat nog aan](#afzuigkap-staat-nog-aan)
   2. [Alles uitschakelen als er niemand thuis is](#alles-uitschakelen-als-er-niemand-thuis-is)
   3. [Afzuigkap offline](#afzuigkap-offline)
   4. [Storing](#storing)
8. [Goed om te weten](#goed-om-te-weten)
<!-- index:end -->

## Voordat je begint

De voorbeelden gaan uit van een afzuigkap met de naam “Afzuigkap” en een Home Assistant in het Nederlands. Bij jou kunnen de ID's anders zijn: je vindt ze op de apparaatpagina. Is de integratie vóór versie 2.0 geïnstalleerd, dan zijn alle ID's Engelstalig en eindigt die van de ventilator op `_fan`.

| In de voorbeelden | Wat het is | Waar het vandaan komt |
|---|---|---|
| `fan.afzuigkap` | de afzuigkap: snelheden en automatische modus | altijd aanwezig |
| `light.afzuigkap_licht` | hoofdverlichting | altijd aanwezig |
| `number.afzuigkap_timer` | aantal minuten tot de afzuigkap uitschakelt | afzuigkappen met timer |
| `sensor.afzuigkap_luchtkwaliteit` | luchtkwaliteit als woord | afzuigkappen met luchtsensor |
| `sensor.afzuigkap_filter` | efficiëntie van het vetfilter, 100 betekent schoon | altijd aanwezig |
| `binary_sensor.afzuigkap_verbinding` | of de afzuigkap met de cloud is verbonden | altijd aanwezig |
| `sensor.afzuigkap_storingscode` | storingscode, 0 betekent geen storing | standaard uitgeschakeld: schakel de entiteit zelf in |
| `sensor.induction_hob_power` | vermogen van de kookplaat in watt | je eigen sensor |
| `binary_sensor.kitchen_motion` | beweging in de keuken | je eigen sensor |
| `notify.mobile_app_your_phone` | meldingen op je telefoon | de Home Assistant-app |

## Waarden die je kunt gebruiken

| Functie | Waarden |
|---|---|
| Vaste snelheden | `low`, `medium`, `high`, `intensive`, `boost`; `auto` indien aanwezig. Afzuigkappen met vier snelheden hebben geen `intensive` |
| Percentage | 20, 40, 60, 80, 100; bij vier snelheden 25, 50, 75, 100. Bij andere waarden kiest de afzuigkap de eerstvolgende hogere snelheid |
| Wittinten | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, of een kleurtemperatuur van 2700 tot 6500 K |
| Luchtkwaliteit | `excellent`, `good`, `fair`, `poor`, `very_poor`; het attribuut `level` loopt van 1 tot 5 |
| Timer | 0 tot 240 minuten; met 0 annuleer je de timer |

## Koken

### De afzuigkap inschakelen tijdens het koken

```yaml
alias: Afzuigkap - inschakelen tijdens het koken
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.afzuigkap
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.afzuigkap
    data:
      percentage: 40
```

### De snelheid aanpassen aan de kookplaat

Kook je op hoog vermogen, dan draait de afzuigkap op de hoogste snelheid. Daalt het vermogen, dan gaat hij terug naar de gemiddelde snelheid.

```yaml
alias: Afzuigkap - snelheid aanpassen aan de kookplaat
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
    entity_id: fan.afzuigkap
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.afzuigkap
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Uitschakelen na het koken

```yaml
alias: Afzuigkap - uit na het koken
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.afzuigkap
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.afzuigkap
```

### Tien minuten nadraaien met de timer van de afzuigkap

De timer is niet afhankelijk van Home Assistant: hij loopt door als Home Assistant intussen opnieuw wordt gestart. Gebruik dit voorbeeld niet samen met het vorige. Bij het instellen van de timer moet de motor al draaien: zie [Timer](timer.nl.md).

```yaml
alias: Afzuigkap - tien minuten nadraaien na het koken
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.afzuigkap
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.afzuigkap
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.afzuigkap_timer
    data:
      value: 10
```

## Luchtkwaliteit

### Automatische modus als de lucht slechter wordt

Je afzuigkap moet hiervoor een automatische modus hebben. Veel afzuigkappen geven de luchtkwaliteit alleen door zolang ze die meten. Als de ventilator uitstaat, kan de waarde dus onbekend zijn en wordt deze automatisering niet geactiveerd.

```yaml
alias: Afzuigkap - automatische modus bij slechte lucht
triggers:
  - trigger: state
    entity_id: sensor.afzuigkap_luchtkwaliteit
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.afzuigkap
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.afzuigkap
    data:
      preset_mode: auto
```

### Melding als de lucht zeer slecht blijft

De sensor geeft de luchtkwaliteit als woord weer. Wil je die met een getal vergelijken, gebruik dan het attribuut `level`.

```yaml
alias: Afzuigkap - de lucht blijft zeer slecht
triggers:
  - trigger: numeric_state
    entity_id: sensor.afzuigkap_luchtkwaliteit
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Afzuigkap
      message: De lucht in de keuken is al tien minuten zeer slecht. Zet een raam open.
```

## Licht

### Licht samen met de ventilator

```yaml
alias: Afzuigkap - licht samen met de ventilator
triggers:
  - trigger: state
    entity_id: fan.afzuigkap
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.afzuigkap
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
          entity_id: light.afzuigkap_licht
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.afzuigkap_licht
```

### Oriëntatieverlichting 's nachts

```yaml
alias: Afzuigkap - oriëntatieverlichting 's nachts
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.afzuigkap_licht
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.afzuigkap_licht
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
      entity_id: light.afzuigkap_licht
```

## Filter

### Herinnering om het filter te reinigen

Je krijgt de herinnering elke zaterdag, maar alleen zolang het filter gereinigd moet worden. Reset het filter na het reinigen in de Elica-app of met de afstandsbediening.

```yaml
alias: Afzuigkap - filter reinigen
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.afzuigkap_filter
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Afzuigkap
      message: "Het vetfilter staat op {{ states('sensor.afzuigkap_filter') }} procent en moet worden gereinigd."
```

## Veiligheid en storingen

### Afzuigkap staat nog aan

```yaml
alias: Afzuigkap - staat nog aan
triggers:
  - trigger: state
    entity_id: fan.afzuigkap
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Afzuigkap
      message: De afzuigkap staat al twee uur aan.
```

### Alles uitschakelen als er niemand thuis is

```yaml
alias: Afzuigkap - uit als er niemand thuis is
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.afzuigkap
  - action: light.turn_off
    target:
      entity_id: light.afzuigkap_licht
```

### Afzuigkap offline

Aan de verbindingssensor ziet de automatisering welk van de twee gevallen zich voordoet: de afzuigkap is niet verbonden, of de cloud reageert niet.

```yaml
alias: Afzuigkap - offline
triggers:
  - trigger: state
    entity_id: fan.afzuigkap
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Afzuigkap
      message: >-
        {% if is_state('binary_sensor.afzuigkap_verbinding', 'off') %}De afzuigkap heeft geen wifi of geen stroom meer.
        {% else %}De Elica-cloud reageert niet.{% endif %}
```

### Storing

De betekenis van de codes is niet openbaar gemaakt. Kijk op het display van de afzuigkap of in de app.

```yaml
alias: Afzuigkap - storing
triggers:
  - trigger: numeric_state
    entity_id: sensor.afzuigkap_storingscode
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Afzuigkap
      message: "De afzuigkap meldt storingscode {{ states('sensor.afzuigkap_storingscode') }}."
```

## Goed om te weten

- **Open haarden, kachels en gasketels.** Voert de afzuigkap de lucht naar buiten af en staat er in dezelfde ruimte een open haard, een kachel of een gasketel, dan kan de afzuigkap giftige verbrandingsgassen terug de ruimte in zuigen. Schakel de afzuigkap daar alleen automatisch in als er een raam openstaat, en laat de automatisering dat altijd eerst controleren.
- **Afzuigkap offline.** Zolang de entiteiten niet beschikbaar zijn, slaat Home Assistant de opdrachten over zonder foutmelding. Ook als een entiteit weer beschikbaar wordt, geldt dat als een toestandsverandering. Gebruik `from` en `to` om te voorkomen dat de automatisering dan onbedoeld wordt geactiveerd, zoals in het voorbeeld met het licht.
- **Opdrachten kort na elkaar** komen een voor een en in de juiste volgorde bij de afzuigkap aan.
- **Intensieve snelheden zijn tijdelijk.** Na enkele minuten verlaagt de afzuigkap de snelheid automatisch. `sensor.afzuigkap_snelheidstimer` toont hoeveel minuten er nog over zijn.
- **Afstandsbediening en app** wijzigen dezelfde entiteiten. Een automatisering kan daardoor niet zien waar een opdracht vandaan komt.
