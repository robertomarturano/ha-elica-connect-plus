# Die Codes einer Haube finden

🇬🇧 [English](DISCOVERY.md) · 🇮🇹 [Italiano](DISCOVERY.it.md) · 🇪🇸 [Español](DISCOVERY.es.md) · 🇫🇷 [Français](DISCOVERY.fr.md)

Jede Funktion einer Elica-Haube ist eine Zahl, der Code, mit einem Wert. Die Integration kennt die Modelle 2 bis 10. Für eine andere Haube, oder um eine Funktion von Hand zu aktivieren, muss der Code nur einmal gefunden und in die Optionen eingetragen werden.

## Bekannte Codes

| Code | Bedeutung | Werte |
|---|---|---|
| 5 | Störungen | 0–255 |
| 11 | Kochfeldtyp | 0–3 |
| 64 | Lüftermodus | 1 manuell, 4 und 8 Boost, 16, 20 und 24 Auto, 129 verzögertes Ausschalten |
| 69 | Stufentimer | Minuten: 15 bei Stufe 4, 5 bei Stufe 5 |
| 72 | Fernbefehle aktiviert | 0/1 |
| 96 | Hauptlicht | 0–100 |
| 97 | Farbe des Hauptlichts | 0 warm, 100 kalt |
| 100 | Ambientelicht | 0–100 |
| 110 | Lüfterstufe | 0–5 |
| 112 | Luftqualität | 1 ausgezeichnet bis 5 sehr schlecht |
| 128, 129 | Stand von Fett- und Kohlefilter | 0–100 |
| 131 | verwendete Filter | 1 Fett, 3 auch Kohle |
| 432 | Ausschalttimer | verbleibende Minuten |

Die Codes 11, 72, 128, 129 und 131 und die Bedeutung von 5 stammen aus der Beschreibung des Herstellers; ebenso die Werte 20, 24 und 129 von Code 64. Die anderen wurden an einer Illusion geprüft.

## Suche mit dem Discovery-Modus

1. In *Einstellungen → Geräte & Dienste → Elica Connect Plus → Konfigurieren* **Discovery** einschalten. Ein Neustart ist nicht nötig.
2. *Einstellungen → System → Protokolle* öffnen, das vollständige Protokoll anzeigen (Menü ⋮) und nach `DISCOVERY` suchen.
3. **Eine** Sache mit der App oder der Fernbedienung ändern. Das Protokoll zeigt den Code, der sich bewegt hat, zum Beispiel `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Ein Code ohne bekannte Bedeutung trägt die Markierung `[UNKNOWN]`.
4. Die Änderung zur Sicherheit in der Gegenrichtung wiederholen.
5. Den Code in die Optionen eintragen und Discovery ausschalten: Das Protokoll wächst schnell.

## Ohne Protokoll

Die Diagnosedaten auf der Geräteseite herunterladen, eine Sache ändern, erneut herunterladen und die Abschnitte `state_cache` vergleichen. Persönliche Daten sind verborgen. Bei eingeschaltetem Discovery enthält `last_messages` auch die letzten 50 Nachrichten der Haube: Namen und Zahlen sind sichtbar, Texte und Kennungen nicht. Sie bleiben im Speicher, nie im Verlauf, und verschwinden beim Neustart.

## Gut zu wissen

- Die Luftqualität (112) kommt nur an, solange die Haube misst, meist im Automatikbetrieb: Bis dahin ist der Sensor nicht verfügbar.
- Niemals unbekannte Codes zum Ausprobieren senden: Sie wirken auf ein echtes Gerät.

Einen Code gefunden oder ein Modell geprüft? Öffne ein Issue **Capability report**: Es hilft allen.
