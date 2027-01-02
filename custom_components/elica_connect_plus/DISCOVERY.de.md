# Die Codes einer Haube finden

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/fr.svg) [Français](DISCOVERY.fr.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Jede Funktion einer Elica-Haube hat eine Nummer, den Code, und einen Wert. Die Integration kennt die Modelle 1 bis 9. Hast du eine andere Haube oder möchtest du eine Funktion von Hand aktivieren, suchst du den Code einmal und trägst ihn in die Optionen ein.

## Bekannte Codes

| Code | Bedeutung | Werte |
|---|---|---|
| 5 | Störung | 0–255 |
| 6 | Störung des Bedienfelds | 0–255 |
| 11 | Kochfeldtyp | 0–3 |
| 45 | Kalibrierung des Sensors | 0–255 |
| 48 | Motorprofil | 0–2 |
| 53 | Stellantrieb | 0–4 |
| 64 | Lüftermodus | 1 manuell, 4, 5 und 8 Boost, 16, 20 und 24 Automatikbetrieb, 129 verzögertes Ausschalten |
| 68 | Erster Lüftertimer | Minuten |
| 69 | Stufentimer | Minuten: 15 bei Stufe 4, 5 bei Stufe 5 |
| 70 | Lichtmodus | 0 manuell, 1 automatisch |
| 71 | Fernsteuerbefehl | 0/1 |
| 72 | Fernsteuerung aktiviert | 0/1 |
| 80 | Stil des Bedienfelds, nur Modell 6 | nicht beschrieben |
| 96 | Hauptlicht | 0–100 |
| 97 | Weißton des Hauptlichts | 0 warm, 100 kalt |
| 100 | Ambientelicht | 0–100 |
| 101 | Weißton des Ambientelichts | 0–100 |
| 110 | Lüfterstufe | 0–5 |
| 112 | Luftqualität | 1 ausgezeichnet bis 5 sehr schlecht |
| 128, 129, 130 | Stand von Fett-, Kohle- und Zusatzfilter | 0–100 |
| 131 | Verwendete Filter | 1 nur Fettfilter, 3 auch Kohlefilter |
| 432 | Ausschalttimer | verbleibende Minuten |

Die Codes 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 und 128 bis 131, die Bedeutung von Code 5 und die Werte 5, 20, 24 und 129 von Code 64 stammen aus der Beschreibung des Herstellers und wurden nicht geprüft. Alle anderen Angaben wurden an einer Illusion geprüft.

## Codes mit der Codesuche finden

1. Aktiviere unter *Einstellungen → Geräte & Dienste → Elica Connect Plus → Konfigurieren → Support und Discovery → Codesuche* die Option **Codesuche: Codes ins Protokoll schreiben**. Ein Neustart ist nicht nötig.
2. Öffne *Einstellungen → System → Protokolle*, wähle im Menü ⋮ *Unveränderte Protokolle anzeigen* und suche nach `DISCOVERY`.
3. Ändere mit der App oder der Fernbedienung nur **eine** Einstellung. Im Protokoll erscheint der Code, dessen Wert sich geändert hat, zum Beispiel `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Codes mit unbekannter Bedeutung sind mit `[UNKNOWN]` gekennzeichnet.
4. Mach die Änderung zur Kontrolle wieder rückgängig und prüfe, ob derselbe Code erscheint.
5. Trage den Code in die Optionen ein und deaktiviere die Codesuche wieder, denn das Protokoll wächst schnell.

## Ohne Protokoll

Lade auf der Geräteseite die Diagnosedaten herunter, ändere eine Einstellung, lade die Daten erneut herunter und vergleiche die Abschnitte `state_cache`. Persönliche Daten sind unkenntlich gemacht. Bei aktivierter Codesuche enthält `last_messages` außerdem die letzten 50 Nachrichten der Haube. Namen und Zahlen sind darin sichtbar, Texte und Kennungen nicht. Die Nachrichten liegen nur im Arbeitsspeicher, gelangen nie in den Verlauf und werden bei einem Neustart gelöscht.

## Gut zu wissen

- Die Luftqualität (112) wird nur übermittelt, während die Haube sie misst, also meist im Automatikbetrieb. Bis dahin zeigt der Sensor *Unbekannt*.
- Sende niemals unbekannte Codes, um sie auszuprobieren. Sie wirken sich auf ein echtes Gerät aus.

Hast du einen Code gefunden oder ein Modell geprüft? Dann erstelle ein Issue vom Typ **Capability report**. Davon profitieren alle.
