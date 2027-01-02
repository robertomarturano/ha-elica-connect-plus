# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

Zo bedien je de afzuigkap met je stem en laat je een Echo berichten uitspreken. Dit alles hoort niet bij de integratie, maar bij de configuratie van je eigen Home Assistant.

<!-- index:start -->
**Inhoud**

1. [Wat je nodig hebt](#wat-je-nodig-hebt)
2. [De afzuigkap beschikbaar maken](#de-afzuigkap-beschikbaar-maken)
   1. [Naam](#naam)
   2. [Met de skill die je met de hand hebt ingesteld](#met-de-skill-die-je-met-de-hand-hebt-ingesteld)
3. [Wat je kunt zeggen](#wat-je-kunt-zeggen)
4. [Vaste snelheden, wittinten en timer](#vaste-snelheden-wittinten-en-timer)
5. [Gesproken berichten](#gesproken-berichten)
   1. [Filter reinigen](#filter-reinigen)
   2. [Afzuigkap staat nog aan](#afzuigkap-staat-nog-aan)
6. [Als iets niet werkt](#als-iets-niet-werkt)
<!-- index:end -->

## Wat je nodig hebt

| Wat je wilt | Wat je daarvoor nodig hebt |
|---|---|
| De afzuigkap bedienen | de Alexa-skill van Home Assistant: via Home Assistant Link, het abonnement dat vroeger Cloud heette, of [met de hand ingesteld](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Berichten horen via een Echo | een integratie die de Echo laat spreken. De voorbeelden gebruiken *Alexa Media Player* uit HACS |

## De afzuigkap beschikbaar maken

1. Ga naar *Instellingen → Spraakassistenten* en schakel **Alexa** in
2. Voeg onder *Beschikbaar maken* `fan.afzuigkap` en de lampen toe
3. Koppel in de Alexa-app de skill *Home Assistant* en zeg daarna “Alexa, zoek nieuwe apparaten”

Maak de sensoren en de timer niet beschikbaar: ze maken de lijst alleen maar langer en met je stem heb je er weinig aan.

### Naam

Alexa gebruikt één naam per entiteit. De ventilator heeft de naam van de afzuigkap. Verwart Alexa hem met iets anders, geef hem dan onder *Beschikbaar maken* een andere naam en laat Alexa opnieuw naar apparaten zoeken.

### Met de skill die je met de hand hebt ingesteld

```yaml
alexa:
  smart_home:
    locale: nl-NL
    filter:
      include_entities:
        - fan.afzuigkap
        - light.afzuigkap_licht
        - light.afzuigkap_sfeerverlichting
        - script.hood_boost
    entity_config:
      fan.afzuigkap:
        name: Afzuigkap
```

`locale` is de taal van je Echo. Ontbreekt deze regel, dan gebruikt Home Assistant `en-US`, oftewel Amerikaans Engels. Zodra dit filter in het bestand staat, tellen de keuzes in de gebruikersinterface niet meer mee.

## Wat je kunt zeggen

| Zin | Resultaat |
|---|---|
| “Alexa, zet de afzuigkap aan” | de afzuigkap draait op de laagste snelheid |
| “Alexa, zet de afzuigkap uit” | de motor stopt, het licht blijft zoals het is |
| “Alexa, zet de afzuigkap op 60 procent” | de afzuigkap draait op de derde snelheid |
| “Alexa, zet het afzuigkaplicht aan” | het licht gaat aan met de laatst gebruikte helderheid, of anders op volle sterkte |
| “Alexa, zet het afzuigkaplicht op 30 procent” | de helderheid verandert |
| “Alexa, zet het afzuigkaplicht op warm wit” | de wittint verandert, bij afzuigkappen met instelbare wittint |

## Vaste snelheden, wittinten en timer

Alexa kent de vaste snelheden van een ventilator, de vaste wittinten en de timer niet. Maak voor elke functie een script, maak dat beschikbaar en zeg bijvoorbeeld “Alexa, zet afzuigkap boost aan”. Het script voor de timer werkt alleen als de motor al draait: zie [Timer](timer.nl.md).

```yaml
script:
  hood_boost:
    alias: Afzuigkap boost
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.afzuigkap
        data:
          preset_mode: boost
  hood_automatic:
    alias: Afzuigkap automatisch
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.afzuigkap
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Afzuigkap warm licht
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.afzuigkap_licht
        data:
          effect: very_warm
  hood_cold_light:
    alias: Afzuigkap koel licht
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.afzuigkap_licht
        data:
          effect: very_cool
  hood_timer:
    alias: Afzuigkap tien minuten
    sequence:
      - action: number.set_value
        target:
          entity_id: number.afzuigkap_timer
        data:
          value: 10
```

Je kunt een script ook in een routine van de Alexa-app gebruiken, bijvoorbeeld met een zin die je zelf kiest.

## Gesproken berichten

In deze voorbeelden is `notify.alexa_media_kitchen` een Echo met de naam “Kitchen”. Elke [automatisering](automations.nl.md) met een melding kan ook een gesproken bericht geven: vervang daarvoor de laatste actie.

### Filter reinigen

```yaml
alias: Afzuigkap - gesproken bericht om het filter te reinigen
triggers:
  - trigger: numeric_state
    entity_id: sensor.afzuigkap_filter
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "Het vetfilter staat op {{ states('sensor.afzuigkap_filter') }} procent en moet worden gereinigd."
      data:
        type: announce
```

### Afzuigkap staat nog aan

Dit bericht hoor je alleen overdag.

```yaml
alias: Afzuigkap - staat nog aan
triggers:
  - trigger: state
    entity_id: fan.afzuigkap
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: De afzuigkap staat al twee uur aan.
      data:
        type: announce
```

## Als iets niet werkt

| Probleem | Wat je kunt doen |
|---|---|
| Alexa vindt de afzuigkap niet | Controleer of je hem beschikbaar hebt gemaakt en laat Alexa opnieuw naar apparaten zoeken |
| Alexa zegt dat het apparaat niet reageert | De afzuigkap of de Elica-cloud is offline. Kijk bij `binary_sensor.afzuigkap_verbinding` |
| Alexa bedient een ander apparaat | Twee namen lijken te veel op elkaar. Geef de afzuigkap een andere naam |
| De oude naam werkt nog, de nieuwe niet | Laat Alexa opnieuw naar apparaten zoeken en verwijder het oude apparaat in de app |
| Het percentage is anders dan je hebt gevraagd | Dat is normaal: de afzuigkap kiest de eerstvolgende hogere snelheid. Er is er een per 20 procent, of per 25 procent bij modellen met vier snelheden |
| De Echo zegt niets | Voer alleen die actie uit in de automatiseringseditor. Controleer ook het volume en of Niet storen aanstaat |
