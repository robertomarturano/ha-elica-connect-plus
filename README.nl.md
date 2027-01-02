# Elica Connect Plus

Home Assistant-integratie voor **Elica Connect**-afzuigkappen van [Elica](https://www.elica.com): de modellen die je met de Elica Connect-app bedient. De integratie werkt via de Elica-cloud en gebruikt een eigen clientbibliotheek.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Getest met de **Elica Illusion** (model 7, productcode PRF0172645B). Op de pagina [Compatibiliteit](docs/guides/compatibility.nl.md) lees je wat er met deze versie is gecontroleerd en wat nog niet.

<!-- index:start -->
**Inhoud**

1. [Versies van Home Assistant](#versies-van-home-assistant)
2. [Wat je ermee kunt doen](#wat-je-ermee-kunt-doen)
3. [Entiteiten](#entiteiten)
4. [Hoe de gegevens binnenkomen](#hoe-de-gegevens-binnenkomen)
5. [Afzuigkappen](#afzuigkappen)
6. [Installatie](#installatie)
7. [Verwijderen](#verwijderen)
8. [Bijwerken vanaf 1.0](#bijwerken-vanaf-10)
9. [Opties](#opties)
10. [Beperkingen](#beperkingen)
11. [Als iets niet werkt](#als-iets-niet-werkt)
12. [Handleidingen](#handleidingen)
13. [Ontwikkeling](#ontwikkeling)
14. [Licentie](#licentie)
15. [Met dank aan](#met-dank-aan)
16. [Disclaimer](#disclaimer)
<!-- index:end -->

## Versies van Home Assistant

| Versie | Home Assistant |
|---|---|
| Minimaal | **2026.7.0** |
| Gecontroleerd tot en met | **2026.12** |

Elke versie van de integratie wordt gecontroleerd met alle maandelijkse versies van Home Assistant tussen deze twee.

## Wat je ermee kunt doen

- De afzuigkap inschakelen zodra de kookplaat aanstaat, en de snelheid verhogen als de lucht slechter wordt
- De afzuigkap enkele minuten na het koken automatisch uitschakelen
- Een melding krijgen als het vetfilter gereinigd moet worden
- De verlichting van de afzuigkap 's avonds als oriëntatieverlichting gebruiken

## Entiteiten

- **Ventilator** (heeft de naam van de afzuigkap) — vaste snelheden (laag, gemiddeld, hoog, intensief, boost) en automatische modus
- **Licht** — helderheid, instelbare wittint en vijf vaste wittinten
- **Sfeerverlichting** — tweede lamp, indien aanwezig
- **Helderheid van het licht** — percentage zolang het licht aan is; als het licht uit is, is de waarde onbekend
- **Wittint van het licht** — zolang het licht aan is, naam en kleurtemperatuur in kelvin, bijvoorbeeld *Warm (3650 K)*; alleen bij een instelbare wittint
- **Timer** — aantal minuten tot de afzuigkap uitschakelt
- **Einde timer** — tijdstip waarop de timer de motor uitschakelt
- **Filter** — efficiëntie van het vetfilter
- **Luchtkwaliteit** — van uitstekend tot zeer slecht, zolang de afzuigkap die meet
- **Snelheidstimer** — aantal minuten tot de afzuigkap een intensieve snelheid verlaagt
- **Snelheid** — naam van de huidige snelheid, optioneel, voor dashboards en gesproken berichten
- **Verbinding** — geeft aan of de afzuigkap met de cloud is verbonden. Na 5 minuten zonder contact toont de sensor *Verbroken* en zijn de andere entiteiten, behalve het filter, niet meer beschikbaar
- **Koolstoffilter, storingscode** — diagnostische gegevens, standaard uitgeschakeld
- **Update van Elica Connect Plus** — meldt een nieuwe versie als je de bestanden met de hand hebt gekopieerd; met de Marketplace of HACS bestaat deze entiteit niet

Wijzigingen verschijnen live. Na een opdracht zie je de nieuwe toestand meteen. Als de cloud de opdracht weigert, komt de vorige toestand terug en lees je in een melding waarom.

## Hoe de gegevens binnenkomen

De Elica-cloud geeft wijzigingen meestal binnen ongeveer 20 seconden door, soms later. Daarnaast leest de integratie elke 5 minuten de volledige toestand uit, of elke 30 seconden zolang er geen live-updates binnenkomen.

## Afzuigkappen

Bij nieuwe installaties worden de functies van de modellen 1 tot en met 9 automatisch herkend. Alleen model 7 is op een echte afzuigkap gecontroleerd. Voor de andere modellen volgt de integratie de beschrijving van de fabrikant. Bij elke andere afzuigkap werken de ventilator, het licht en het filter. De overige functies schakel je in met de codes die je met behulp van [DISCOVERY.nl.md](custom_components/elica_connect_plus/DISCOVERY.nl.md) vindt.

Niet ondersteund: afzuigkappen die niet met de Elica Connect-app werken, en de luchtreiniger Snap, die andere codes gebruikt.

## Installatie

Installeer eerst de Elica Connect-app, maak een account aan en voeg de afzuigkap daar toe. Hij moet al in de app werken.

Soms vindt Home Assistant de afzuigkap automatisch in het thuisnetwerk en verschijnt hij als voorstel onder *Instellingen → Apparaten en diensten*. Je hoeft dan alleen nog de accountgegevens in te vullen. Dit werkt voor de eerste afzuigkap, mits de netwerknaam met `elccore` begint, zoals bij de Illusion.

1. Vanaf Home Assistant 2026.11: open *Instellingen → Marketplace → Via link toevoegen* en vul `https://github.com/robertomarturano/ha-elica-connect-plus` in. Vóór 2026.11: open HACS → ⋮ → *Aangepaste repositories* en voeg hetzelfde adres toe als **Integratie**
2. Installeer **Elica Connect Plus**, herstart Home Assistant en laad de pagina opnieuw
3. *Instellingen → Apparaten en diensten → Integratie toevoegen*: kies **Elica Connect Plus**
4. **E-mailadres**: vul het adres in dat je in de Elica Connect-app gebruikt
5. **Wachtwoord**: vul het wachtwoord van hetzelfde account in
6. **Afzuigkap**: deze stap verschijnt alleen als er meerdere afzuigkappen aan het account zijn gekoppeld. Kies er één en voeg de andere daarna een voor een toe

[![Integratie toevoegen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Gebruik je geen Marketplace of HACS, kopieer dan `custom_components/elica_connect_plus` naar de map `custom_components` en herstart Home Assistant.

**Waarom een GitHub-account:** deze integratie wordt via haar adres toegevoegd, dus vraagt Home Assistant aan GitHub of er een nieuwe versie is. Je verbindt je eigen gratis account maar één keer, en Home Assistant leest alleen openbare informatie. Als je de verbinding verbreekt, blijft de integratie werken, maar krijg je geen updatemeldingen meer. Kopieer je de bestanden met de hand, dan is geen account nodig: de integratie zoekt zelf naar een nieuwe versie, één keer per dag en telkens als je naar updates zoekt. Je kunt dit uitschakelen bij de [opties](#opties).

## Verwijderen

Verwijder de integratie onder *Instellingen → Apparaten en diensten*. Verwijder haar daarna ook uit de Marketplace of uit HACS, of de map als je die met de hand hebt gekopieerd, en herstart Home Assistant. In de app en op de afzuigkap blijft niets achter.

## Bijwerken vanaf 1.0

**Versie 1.0.0 wordt verwijderd zodra 2.0.0 is gepubliceerd.** Je kunt haar dan niet meer downloaden. Waar ze al is geïnstalleerd, blijft ze werken, maar ze krijgt geen correcties meer: werk bij zodra 2.0.0 uitkomt.

De entiteiten en hun ID's blijven gelijk. Alleen de weergegeven naam van de ventilator verandert: die is nu gelijk aan de naam van de afzuigkap. Bij bestaande installaties staat de optie *Functies herkennen aan het model* uit. Schakel die zelf in als je de functies van het model wilt gebruiken. In de [release-opmerkingen](docs/releases/2.0.0-beta.13.md) (in het Engels) lees je wat er aan de percentages van de ventilator verandert.

## Opties

Je vindt de opties in *Instellingen → Apparaten en diensten → Elica Connect Plus → Configureren*, verdeeld over zes pagina's. Elke pagina slaat alleen haar eigen opties op.

### Functies van de afzuigkap

| Optie | Wat de optie doet |
|---|---|
| Functies herkennen aan het model | Gebruikt de snelheden en functies van het model. Er kunnen nieuwe entiteiten bij komen en bij afzuigkappen met vier snelheden veranderen de percentages. Alleen model 7 (Illusion) is gecontroleerd. |
| Sensor met de naam van de snelheid toevoegen | Handig voor dashboards en gesproken berichten. |

### Codes van de functies

| Optie | Wat de optie doet |
|---|---|
| Code voor de luchtkwaliteit | Illusion: 112. |
| Waarde van code 64 in de automatische modus | Voegt de automatische modus toe aan de ventilator. Illusion: 16. |
| Code voor de wittint van de hoofdverlichting | Hiermee stel je de wittint van de hoofdverlichting in, van warm tot koel. Illusion: 97. |
| Code voor de sfeerverlichting | Voegt een tweede lamp toe. Illusion: 100. |
| Code voor de wittint van de sfeerverlichting | Alleen nodig als de wittint van de sfeerverlichting instelbaar is. Bij de Illusion is dat niet zo. |
| Code voor de uitschakeltimer | Illusion: 432. |
| Code voor de snelheidstimer | Aantal minuten tot de afzuigkap een intensieve snelheid automatisch verlaagt. Illusion: 69. |

### Verbinding

| Optie | Wat de optie doet |
|---|---|
| Server voor live-updates | Wijzig dit alleen als Elica het serveradres verandert. |
| Poort voor live-updates | Normaal 8883, altijd versleuteld. |

### Taal

| Optie | Wat de optie doet |
|---|---|
| Taal van de integratie | Taal van namen, statussen en meldingen. |

### Nieuwe versies van de integratie

| Optie | Wat de optie doet |
|---|---|
| Automatisch op updates controleren | Voor wie de bestanden met de hand heeft gekopieerd: één keer per dag, en telkens als je naar updates zoekt, vraagt Home Assistant aan GitHub of er een nieuwe versie is en toont die in Instellingen → Systeem → Updates. Er wordt niets gedownload of geïnstalleerd. Met de Marketplace of HACS, die al een melding geven, doet deze optie niets. |

### Ondersteuning en discovery

Met *Een probleem melden* beschrijf je wat er is gebeurd, lees en download je een bestand met de technische gegevens en open je op GitHub de melding, die al is ingevuld. De integratie verzendt niets: je voegt het bestand zelf toe en verzendt de melding met je eigen GitHub-account.

| Optie | Wat de optie doet |
|---|---|
| Codes zoeken: codes in het logboek schrijven | Elke wijziging komt met het voorvoegsel 🔍 DISCOVERY in het logboek te staan. Schakel deze optie na het zoeken weer uit, want het logboek groeit snel. |

## Beperkingen

De afzuigkap heeft geen lokale bediening. Zonder internet of zonder de Elica-cloud kan de integratie hem niet uitlezen of bedienen. Je kunt met de integratie geen filters resetten. Ook de vooraf ingestelde programma's en de statistieken van de app zijn niet beschikbaar. De integratie en de Elica-app melden zich met dezelfde gebruiker aan bij de cloud. Daardoor zouden ze elkaars live-updates even kunnen onderbreken, al is dat nog niet waargenomen.

## Als iets niet werkt

- **De entiteiten zijn niet beschikbaar.** De Elica-cloud reageert al 5 minuten niet, of de afzuigkap is al 5 minuten niet met de cloud verbonden. De verbindingssensor laat zien wat er aan de hand is. Controleer of de app werkt en wacht daarna even: de integratie probeert het automatisch opnieuw.
- **Home Assistant vraagt je om je opnieuw aan te melden.** Het wachtwoord is gewijzigd. Vul het nieuwe wachtwoord in bij het verzoek om je opnieuw aan te melden, of kies *Opnieuw configureren*.
- **De verbindingssensor toont *Verbroken*.** De afzuigkap heeft geen verbinding met de cloud. Controleer de wifiverbinding. Komt de verbinding niet terug, haal de afzuigkap dan een minuut van de stroom.
- **Na een opdracht keert de afzuigkap terug naar de vorige toestand.** De cloud heeft de opdracht geweigerd of de afzuigkap heeft die niet uitgevoerd. Bij een weigering lees je de reden in een foutmelding. In de andere gevallen toont Home Assistant de gekozen waarde tot de afzuigkap haar toestand meldt, hooguit drieënhalve minuut. Is de opdracht verloren gegaan of kon de afzuigkap dat niet melden, dan verschijnt de vorige toestand weer en krijg je een melding in Home Assistant. Die verdwijnt als de bevestiging later alsnog binnenkomt. Maakt de afzuigkap net opnieuw verbinding met de cloud, dan wacht de opdracht daar hooguit 30 seconden op. Weigert de cloud de opdracht omdat de afzuigkap niet bereikbaar is, dan wordt die één keer opnieuw verzonden zodra de afzuigkap terug is. Een opdracht die de cloud heeft geaccepteerd, wordt nooit herhaald.
- **De luchtkwaliteit is onbekend.** De afzuigkap geeft de luchtkwaliteit alleen door zolang hij die meet, meestal in de automatische modus.
- **Het probleem blijft bestaan.** Meld het via *Instellingen → Apparaten en diensten → Elica Connect Plus → Configureren → Ondersteuning en discovery → Een probleem melden*.

## Handleidingen

- [Alle documenten](docs/README.nl.md)
- [Automatiseringen](docs/guides/automations.nl.md)
- [Dashboard](docs/guides/dashboard.nl.md)
- [Alexa](docs/guides/alexa.nl.md)
- [Timer](docs/guides/timer.nl.md)
- [Compatibiliteit](docs/guides/compatibility.nl.md)
- [Bekende fouten](docs/releases/known-bugs.md) (in het Engels)

## Ontwikkeling

Pull requests dien je in op de branch `beta`: zie [CONTRIBUTING.md](CONTRIBUTING.md) (in het Engels). GitHub voert de controles van HACS, Hassfest en Ruff uit. De beheerder voert vóór elke publicatie alle tests uit.

## Licentie

Gratis gebruik voor niet-commerciële doeleinden, ook om aan te passen en te delen, volgens de [PolyForm Noncommercial License 1.0.0](LICENSE). Voor commercieel gebruik is schriftelijke toestemming van de auteur, Roberto Marturano, nodig.

## Met dank aan

De auteurs van [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (EPL 2.0 of BSD-licentie met 3 clausules), de bibliotheek waarmee deze integratie de live-updates ontvangt. Het is een apart project: problemen met deze integratie meld je hier, niet daar.

## Disclaimer

**Elica Connect Plus is een persoonlijk, niet-officieel project. Het is niet gelieerd aan Elica S.p.A. en is niet door dit bedrijf** of door Home Assistant **geautoriseerd of goedgekeurd.** De genoemde namen en logo's zijn van hun respectieve eigenaren. De integratie gebruikt een interface die Elica niet openbaar documenteert: die kan op elk moment veranderen of niet meer werken.

De software wordt geleverd in de huidige staat (“as is”), zonder garantie. Voor zover de wet dat toestaat, zijn de auteur en de bijdragers niet aansprakelijk voor schade door het gebruik ervan.

De volledige tekst staat in zeven talen in [DISCLAIMER.md](DISCLAIMER.md).
