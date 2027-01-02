# Compatibiliteit

![](../images/flags/gb.svg) [English](compatibility.md) · ![](../images/flags/it.svg) [Italiano](compatibility.it.md) · ![](../images/flags/de.svg) [Deutsch](compatibility.de.md) · ![](../images/flags/es.svg) [Español](compatibility.es.md) · ![](../images/flags/fr.svg) [Français](compatibility.fr.md) · ![](../images/flags/pt.svg) [Português](compatibility.pt.md)

Op deze pagina zie je welke versies en modellen worden ondersteund en hoe ze zijn gecontroleerd.

## Home Assistant

Ondersteund worden alle versies van 2026.7 tot en met de huidige stabiele versie. De minimale versie gaat alleen omhoog na een vastgelegde [beslissing](../decisions/ADR-0007-minimum-2026-7.md) (in het Engels).

| Home Assistant | Controle |
|---|---|
| 2026.7 tot en met 2026.11 | Alle tests en import van elke module |
| 2026.12 | Alle tests, strikte typecontrole, import van elke module en gebruik met een echte afzuigkap |

Gecontroleerde versies: 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Voor Home Assistant 2024.11 tot en met 2026.6 is er versie 1.0.0, zonder correcties, totdat 2.0.0 is gepubliceerd: dan wordt ze verwijderd.

## Wat op een echte afzuigkap is getest

Sinds 27 december 2026 wordt er getest met een Elica Illusion en Home Assistant 2026.12.3.

| Functie | Stand van zaken |
|---|---|
| Aanmelden, uitlezen en live-updates | gecontroleerd |
| Opdrachten, voor het laatst volledig getest met versie 2.0.0-beta.8 | snelheden, automatische modus, licht en wittinten door de afzuigkap uitgevoerd en bevestigd, meestal binnen 10 tot 45 seconden, soms pas na meer dan twee minuten; een opdracht die je verstuurt terwijl de afzuigkap opnieuw verbinding maakt, kan verloren gaan of geweigerd worden, en Home Assistant meldt dat |
| Uitschakeltimer | werkt als de motor al draait en kan ongeveer een minuut eerder aflopen; de timer blijft actief als je in Home Assistant een andere snelheid kiest. Een timer die bij uitgeschakelde motor is ingesteld, wist de afzuigkap zodra de motor start, daarom weigert de integratie die |
| Automatisch vinden in het thuisnetwerk | niet getest: de afzuigkap was al ingesteld |

## Afzuigkappen

Het modelnummer staat in de diagnostische gegevens onder `model`, bij `index`. Alleen model 7 is gecontroleerd. De gegevens van de andere modellen komen uit de beschrijving van de fabrikant.

| Model | Snelheden | Instelbare wittint | Sfeerverlichting | Luchtkwaliteit | Automatische modus | Timer |
|---|---|---|---|---|---|---|
| 1 | 4 | ja | nee | nee | nee | nee |
| 2 | 5 | nee | nee | nee | nee | nee |
| 3 | 5 | nee | nee | nee | nee | nee |
| 4 | 5 | ja | ja | nee | nee | nee |
| 5 | 5 | ja | ja | nee | nee | nee |
| 6 | 5 | ja | nee | nee | nee | nee |
| **7**, Illusion | 5 | ja | ja | ja | ja | ja |
| 8 | 4 | nee | nee | nee | nee | nee |
| 9 | 4 | nee | nee | nee | nee | nee |

“Nee” betekent dat de integratie de functie niet automatisch inschakelt. Heeft jouw afzuigkap die functie wel, zoek de code dan op met de [handleiding voor het zoeken van codes](../../custom_components/elica_connect_plus/DISCOVERY.nl.md), vul die in bij de opties en laat het ons weten.

Niet ondersteund: afzuigkappen die niet met de Elica Connect-app werken, en de luchtreiniger Snap.

## Met andere apparaten en apps

| Apparaat of app | Opmerkingen |
|---|---|
| Elica Connect-app | Je kunt de app tegelijk met de integratie gebruiken. Omdat ze zich met dezelfde gebruiker bij de cloud aanmelden, zouden ze elkaars live-updates even kunnen onderbreken, al is dat nog niet waargenomen |
| Afstandsbediening en knoppen van de afzuigkap | Die werken altijd, en de wijzigingen verschijnen in Home Assistant |
| Meerdere afzuigkappen | Elke afzuigkap voeg je apart toe. Vanaf de tweede doe je dat met de hand |
| Alexa, dashboards, automatiseringen | Zie de [handleidingen](../README.nl.md) |

## Netwerk

De afzuigkap heeft wifi en internet nodig: lokale bediening is er niet. Home Assistant moet `cloudprod.elica.com` kunnen bereiken op poort 443 en `cloudprodmqtt.elica.com` op poort 8883. Is die tweede verbinding geblokkeerd, dan werkt alles nog steeds, maar haalt Home Assistant wijzigingen slechts om de 30 seconden op.

## Talen

De gebruikersinterface, de README en de handleidingen zijn er in het Engels, Italiaans, Duits, Spaans, Frans, Nederlands en Europees Portugees. De Duitse, Spaanse, Franse, Nederlandse en Portugese teksten zijn niet door een moedertaalspreker nagelezen. Verbeteringen zijn welkom.
