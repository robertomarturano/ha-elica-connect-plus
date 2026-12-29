# Kompatibilität

🇬🇧 [English](compatibility.md) · 🇮🇹 [Italiano](compatibility.it.md) · 🇪🇸 [Español](compatibility.es.md) · 🇫🇷 [Français](compatibility.fr.md) · 🇳🇱 [Nederlands](compatibility.nl.md) · 🇵🇹 [Português](compatibility.pt.md)

Diese Seite zeigt, welche Versionen und Modelle unterstützt werden und wie sie geprüft wurden.

## Home Assistant

Unterstützt werden alle Versionen von 2026.7 bis zur aktuellen stabilen Version. Die Mindestversion wird nur nach einer dokumentierten [Entscheidung](../decisions/ADR-0007-minimum-2026-7.md) (auf Englisch) angehoben.

| Home Assistant | Prüfung |
|---|---|
| 2026.7 bis 2026.11 | Alle Tests und Import jedes Moduls |
| 2026.12 | Alle Tests, strikte Typprüfung, Import jedes Moduls und Betrieb mit einer echten Haube |

Geprüfte Versionen: 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Für Home Assistant 2024.11 bis 2026.6 gibt es Version 1.0.0, ohne Korrekturen, bis 2.0.0 veröffentlicht wird: Dann wird sie entfernt.

## Was an einer echten Haube geprüft wurde

Geprüft wird seit dem 27. Dezember 2026 mit einer Elica Illusion und Home Assistant 2026.12.3.

| Funktion | Stand |
|---|---|
| Anmeldung, Abfragen und Live-Aktualisierungen | geprüft |
| Befehle mit Version 2.0.0-beta.3 | Stufen, Automatik, Licht und Weißtöne nach 7 bis 21 Sekunden von der Haube bestätigt; Befehle, die während einer Neuverbindung der Haube gesendet werden, können verloren gehen |
| Ausschalttimer mit dem neuen Befehl | einmal geprüft: angenommen, nach 10 Sekunden wieder auf 0; wird untersucht |
| Erkennung im Heimnetz | nicht geprüft, da die Haube bereits eingerichtet war |

## Hauben

Die Modellnummer steht in den Diagnosedaten unter `model` als `index`. Geprüft wurde nur Modell 7, die Angaben zu den anderen Modellen stammen aus der Beschreibung des Herstellers.

| Modell | Stufen | Einstellbarer Weißton | Ambientelicht | Luftqualität | Automatikbetrieb | Timer |
|---|---|---|---|---|---|---|
| 1 | 4 | ja | nein | nein | nein | nein |
| 2 | 5 | nein | nein | nein | nein | nein |
| 3 | 5 | nein | nein | nein | nein | nein |
| 4 | 5 | ja | ja | nein | nein | nein |
| 5 | 5 | ja | ja | nein | nein | nein |
| 6 | 5 | ja | nein | nein | nein | nein |
| **7**, Illusion | 5 | ja | ja | ja | ja | ja |
| 8 | 4 | nein | nein | nein | nein | nein |
| 9 | 4 | nein | nein | nein | nein | nein |

„Nein“ bedeutet, dass die Integration die Funktion nicht automatisch aktiviert. Hat deine Haube sie trotzdem, suche den Code mit der [Anleitung zur Codesuche](../../custom_components/elica_connect_plus/DISCOVERY.de.md), trage ihn in die Optionen ein und sag uns Bescheid.

Nicht unterstützt werden Hauben, die nicht mit der Elica-Connect-App funktionieren, und der Luftreiniger Snap.

## Zusammenspiel mit anderen Geräten und Apps

| Gerät oder App | Hinweise |
|---|---|
| Elica-Connect-App | lässt sich gleichzeitig verwenden. Da beide denselben Cloud-Benutzer nutzen, könnten sie sich gegenseitig kurz die Live-Aktualisierungen unterbrechen. Beobachtet wurde das bisher nicht |
| Fernbedienung und Tasten der Haube | funktionieren immer, und die Änderungen erscheinen in Home Assistant |
| Mehrere Hauben | Jede Haube hat einen eigenen Eintrag. Ab der zweiten fügst du sie von Hand hinzu |
| Alexa, Dashboards, Automationen | siehe [Anleitungen](../README.de.md) |

## Netzwerk

Die Haube braucht WLAN und eine Internetverbindung, denn sie lässt sich nicht lokal steuern. Home Assistant muss `cloudprod.elica.com` über Port 443 und `cloudprodmqtt.elica.com` über Port 8883 erreichen. Ist die zweite Verbindung gesperrt, funktioniert trotzdem alles, aber Änderungen erscheinen erst innerhalb von 30 Sekunden statt sofort.

## Sprachen

Benutzeroberfläche, README und Anleitungen gibt es auf Englisch, Italienisch, Deutsch, Spanisch, Französisch, Niederländisch und europäischem Portugiesisch. Die deutschen, spanischen, französischen, niederländischen und portugiesischen Texte wurden nicht von Muttersprachlern geprüft. Korrekturen sind willkommen.
