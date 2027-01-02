# De codes van een afzuigkap vinden

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Elke functie van een Elica-afzuigkap heeft een nummer, de code, en een waarde. De integratie kent de modellen 1 tot en met 9. Heb je een andere afzuigkap of wil je een functie met de hand inschakelen, dan zoek je de code eenmalig op en vul je die in bij de opties.

## Bekende codes

| Code | Betekenis | Waarden |
|---|---|---|
| 5 | storingen | 0–255 |
| 6 | storingen van het bedieningspaneel | 0–255 |
| 11 | type kookplaat | 0–3 |
| 45 | kalibratie van de sensor | 0–255 |
| 48 | motorprofiel | 0–2 |
| 53 | actuator | 0–4 |
| 64 | ventilatormodus | 1 handmatig, 4, 5 en 8 boost, 16, 20 en 24 automatisch, 129 vertraagd uitschakelen |
| 68 | eerste ventilatortimer | minuten |
| 69 | snelheidstimer | minuten: 15 bij snelheid 4, 5 bij snelheid 5 |
| 70 | lichtmodus | 0 handmatig, 1 automatisch |
| 71 | opdracht op afstand | 0/1 |
| 72 | bediening op afstand ingeschakeld | 0/1 |
| 80 | stijl van het bedieningspaneel, alleen model 6 | niet beschreven |
| 96 | hoofdverlichting | 0–100 |
| 97 | wittint van de hoofdverlichting | 0 warm, 100 koel |
| 100 | sfeerverlichting | 0–100 |
| 101 | wittint van de sfeerverlichting | 0–100 |
| 110 | ventilatorsnelheid | 0–5 |
| 112 | luchtkwaliteit | van 1 (uitstekend) tot 5 (zeer slecht) |
| 128, 129, 130 | niveau van het vetfilter, het koolstoffilter en het hulpfilter | 0–100 |
| 131 | filters in gebruik | 1 vetfilter, 3 ook koolstoffilter |
| 432 | uitschakeltimer | resterende minuten |

De codes 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 en 128 tot en met 131, de betekenis van code 5 en de waarden 5, 20, 24 en 129 van code 64 komen uit de beschrijving van de fabrikant en zijn niet gecontroleerd. De andere zijn op een Illusion gecontroleerd.

## Codes zoeken via het logboek

1. Ga naar *Instellingen → Apparaten en diensten → Elica Connect Plus → Configureren → Ondersteuning en discovery → Codes zoeken* en schakel de optie **Codes zoeken: codes in het logboek schrijven** in. Herstarten is niet nodig.
2. Open *Instellingen → Systeem → Logboeken*, kies in het menu ⋮ *Toon volledig logboek* en zoek op `DISCOVERY`.
3. Wijzig **één** ding met de app of de afstandsbediening. In het logboek verschijnt de code waarvan de waarde is veranderd, bijvoorbeeld `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Bij een code waarvan de betekenis niet bekend is, staat `[UNKNOWN]`.
4. Maak de wijziging ter controle weer ongedaan en kijk of dezelfde code verschijnt.
5. Vul de code in bij de opties en schakel het zoeken naar codes weer uit, want het logboek groeit snel.

## Zonder logboek

Download de diagnostische gegevens op de apparaatpagina, wijzig één ding, download ze opnieuw en vergelijk de secties `state_cache`. Persoonlijke gegevens zijn onleesbaar gemaakt. Als het zoeken naar codes is ingeschakeld, bevat `last_messages` ook de laatste 50 berichten van de afzuigkap. Namen en getallen zijn daarin zichtbaar, teksten en identificatiegegevens niet. De berichten staan alleen in het werkgeheugen, komen nooit in de geschiedenis terecht en verdwijnen bij een herstart.

## Goed om te weten

- De luchtkwaliteit (112) komt alleen binnen zolang de afzuigkap die meet, meestal in de automatische modus. Tot die tijd toont de sensor *Onbekend*.
- Verstuur nooit onbekende codes om ze uit te proberen: ze sturen een echt apparaat aan.

Heb je een code gevonden of een model gecontroleerd? Open dan een issue van het type **Capability report**. Daar heeft iedereen iets aan.
