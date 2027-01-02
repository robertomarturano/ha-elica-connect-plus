# Timer

![](../images/flags/gb.svg) [English](timer.md) · ![](../images/flags/it.svg) [Italiano](timer.it.md) · ![](../images/flags/de.svg) [Deutsch](timer.de.md) · ![](../images/flags/es.svg) [Español](timer.es.md) · ![](../images/flags/fr.svg) [Français](timer.fr.md) · ![](../images/flags/pt.svg) [Português](timer.pt.md)

De timer schakelt de motor van de afzuigkap uit. De timer is niet afhankelijk van Home Assistant en loopt dus door als Home Assistant intussen opnieuw wordt gestart. Hij is alleen getest op een Illusion.

**Vertrouw niet alleen op de timer als je van huis gaat.** Heeft de afzuigkap geen netwerkverbinding op het moment dat de timer afloopt, dan stopt de motor mogelijk te laat of helemaal niet.

## Het timervenster

Open de timerentiteit op de pagina van de afzuigkap of op een dashboard. Kies uren en minuten, of een snelle keuze (10, 20 of 30 minuten, 1 of 2 uur), en druk op **Starten**. **Timer stoppen** annuleert de timer. Wil je een andere duur, stop de timer dan en start hem opnieuw.

- **De motor moet aanstaan.** Stel je de timer in terwijl de motor uitstaat, dan wist de afzuigkap hem zodra de motor start. Daarom weigert Home Assistant de timer, met een foutmelding.
- **Een andere snelheid wist de timer.** Wijzig je de snelheid in Home Assistant of kies je de automatische modus, dan wordt de timer opnieuw ingesteld met de resterende minuten. Lukt dat niet, dan krijg je een melding. Na een wijziging met de app of de afstandsbediening moet je de timer zelf opnieuw instellen.
- Het venster telt elke seconde af. De afzuigkap meldt alleen hele minuten: de weergegeven tijd wordt bij elk bericht bijgesteld en de motor kan tot een minuut eerder stoppen dan de gekozen duur.
- Na **Starten** of **Timer stoppen** kan “Wachten op bevestiging…” verschijnen. Bevestigt de afzuigkap de timer niet, dan lees je dat in het venster en in een melding van Home Assistant.
- Gaat het venster niet open, laad de pagina dan opnieuw (Ctrl+F5). Het gewone getalveld van Home Assistant blijft werken.

## In automatiseringen

Gebruik `number.set_value` voor de timerentiteit: 1 tot 240 minuten om de timer te starten, 0 om hem te annuleren. `sensor.afzuigkap_einde_timer` bevat het tijdstip waarop de motor stopt en is onbekend als er geen timer loopt. Zet eerst de motor aan en stel daarna de timer in:

```yaml
alias: Afzuigkap twintig minuten aan
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.afzuigkap
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.afzuigkap_timer
    data:
      value: 20
```
