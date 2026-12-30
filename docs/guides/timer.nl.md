# Timer

🇬🇧 [English](timer.md) · 🇮🇹 [Italiano](timer.it.md) · 🇩🇪 [Deutsch](timer.de.md) · 🇪🇸 [Español](timer.es.md) · 🇫🇷 [Français](timer.fr.md) · 🇵🇹 [Português](timer.pt.md)

De timer schakelt de motor van de afzuigkap uit. De timer loopt in de afzuigkap zelf en werkt dus ook als Home Assistant intussen opnieuw wordt gestart. Hij is alleen getest op een Illusion.

## Het timervenster

Open de timerentiteit op de pagina van de afzuigkap of op een dashboard. Kies uren en minuten, of een snelle keuze (10, 20 of 30 minuten, 1 of 2 uur), en druk op **Starten**. **Timer stoppen** annuleert de timer. Wil je een andere duur, stop de timer dan en start hem opnieuw.

- **De motor moet aanstaan.** Stel je de timer in terwijl de motor uitstaat, dan wist de afzuigkap hem zodra de motor start. Daarom weigert Home Assistant de timer, met een foutmelding.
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
