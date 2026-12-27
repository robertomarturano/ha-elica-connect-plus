# Elica Connect Plus

Home-Assistant-Integration für **Elica-Connect**-Dunstabzugshauben, die mit der Elica-Connect-App gesteuert werden. Sie arbeitet über die Elica-Cloud und mit einer eigenen Client-Bibliothek.

🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md)

> Geprüft mit: **Elica Illusion** (Modell 8, Produktcode PRF0172645B). Home Assistant 2026.1 oder neuer.

## Was du damit machen kannst

- Die Haube starten, wenn das Kochfeld an ist, und die Stufe nach der Luftqualität erhöhen
- Sie einige Minuten nach dem Kochen selbst ausschalten lassen
- Einen Hinweis erhalten, wenn der Fettfilter gewaschen werden muss
- Die Lichter der Haube abends als Orientierungslicht verwenden

## Entitäten

- **Lüfter** — benannte Stufen (niedrig, mittel, hoch, intensiv, Boost) und Automatik
- **Licht** — Helligkeit, einstellbares Weiß und fünf benannte Töne
- **Ambientelicht** — zweites Licht, falls vorhanden
- **Timer** — Minuten bis zum Ausschalten der Haube
- **Filter** — Wirkungsgrad des Fettfilters
- **Luftqualität** — von ausgezeichnet bis sehr schlecht, solange die Haube misst
- **Stufentimer** — Minuten, bis die Haube eine Intensivstufe reduziert
- **Stufe in Worten** — optional, für Dashboards und Sprache
- **Verbindung** — ob die Cloud die Haube erreicht; aus nach 5 Minuten ohne sie
- **Kohlefilter, Fehlercode** — Diagnose, anfangs deaktiviert

Der Zustand kommt live an. Ein Befehl ist sofort sichtbar und wird mit einer Erklärung zurückgenommen, wenn die Cloud ihn ablehnt.

## Wie die Daten ankommen

Änderungen kommen innerhalb weniger Sekunden aus der Elica-Cloud. Eine vollständige Abfrage erfolgt alle 5 Minuten, oder alle 30 Sekunden, solange die Live-Nachrichten fehlen.

## Hauben

Neue Installationen erkennen die Funktionen der Modelle 2 bis 10 selbst. Nur Modell 8 wurde an einer echten Haube geprüft: Die anderen folgen der Beschreibung des Herstellers. Bei jeder anderen Haube funktionieren Lüfter, Licht und Filter; der Rest wird mit den Codes aktiviert, die man mit [DISCOVERY.de.md](custom_components/elica_connect_plus/DISCOVERY.de.md) findet.

## Installation

1. HACS → ⋮ → *Benutzerdefinierte Repositories*: dieses Repository als **Integration** hinzufügen
2. **Elica Connect Plus** installieren und Home Assistant neu starten
3. *Einstellungen → Geräte & Dienste → Integration hinzufügen*: **Elica Connect Plus** wählen
4. Das Konto der Elica-Connect-App eingeben

Ohne HACS `custom_components/elica_connect_plus` in den Ordner `custom_components` kopieren und neu starten. Zum Entfernen den Eintrag in *Geräte & Dienste* löschen, danach den Ordner oder den HACS-Download.

## Aktualisieren von 1.0

Entitäten, Namen und Optionen bleiben gleich. Die Erkennung am Modell ist bei bestehenden Installationen aus und lässt sich in den Optionen einschalten. Die Änderungen an den Prozentwerten des Lüfters stehen in den [Versionshinweisen](docs/releases/2.0.0-beta.1.md) (auf Englisch).

## Optionen

| Option | Wirkung |
|---|---|
| Funktionen am Modell erkennen | Verwendet Stufen und Funktionen des Modells. Neue Entitäten können erscheinen, und Hauben mit vier Stufen ändern ihre Prozentwerte. Nur Modell 8 (Illusion) wurde geprüft. |
| Discovery: Codes ins Protokoll schreiben | Jede Änderung wird mit dem Präfix 🔍 DISCOVERY geschrieben. Danach ausschalten: Das Protokoll wächst schnell. |
| Code der Luftqualität | Illusion: 112. |
| Wert von Code 64 im Automatikbetrieb | Fügt dem Lüfter die Voreinstellung Auto hinzu. Illusion: 16. |
| Code der Lichtfarbe | Stellt das Weiß des Hauptlichts ein, von warm bis kalt. Illusion: 97. |
| Code des Ambientelichts | Fügt ein zweites Licht hinzu. Illusion: 100. |
| Code der Farbe des Ambientelichts | Nur wenn das Ambientelicht sein Weiß ändern kann; Illusion kann es nicht. |
| Code des Ausschalttimers | Illusion: 432. |
| Code des Stufentimers | Minuten, bis die Haube eine Intensivstufe selbst reduziert. Illusion: 69. |
| Sensor mit der Stufe in Worten hinzufügen | Nützlich für Dashboards und Ansagen. |
| Minuten zwischen zwei Abfragen | Von 1 bis 60. Live-Nachrichten kommen trotzdem an: Dies ist nur eine Kontrolle. |
| Haube wach halten | Wiederholt bei jeder Abfrage die aktuelle Helligkeit. Nur für Hauben, die das WLAN verlassen. |
| Server der Live-Nachrichten | Nur ändern, wenn Elica ihn verlegt. |
| Port der Live-Nachrichten | Normalerweise 8883, immer verschlüsselt. |

## Grenzen

Die Haube hat keine lokale Steuerung: Ohne Internet oder ohne die Elica-Cloud kann sie weder gelesen noch gesteuert werden. Das Zurücksetzen der Filter, die Voreinstellungen der App und die Statistiken sind nicht verfügbar. Die Integration und die Elica-App verwenden denselben Cloud-Benutzer: Sie könnten sich kurz gegenseitig von den Live-Nachrichten trennen. Beobachtet wurde das nicht.

## Wenn etwas nicht funktioniert

- **Die Entitäten sind nicht verfügbar.** Die Elica-Cloud antwortet nicht. Prüfe, ob die App funktioniert, und warte dann: Die Integration versucht es selbst erneut.
- **Home Assistant verlangt eine neue Anmeldung.** Das Passwort hat sich geändert. Gib das neue im Hinweis ein oder verwende *Neu konfigurieren*.
- **Der Verbindungssensor ist aus.** Die Haube erreicht die Cloud nicht. Prüfe ihr WLAN; kommt sie nicht zurück, trenne sie eine Minute vom Strom.
- **Ein Befehl springt nach kurzer Zeit zurück.** Die Cloud hat ihn abgelehnt oder die Haube hat ihn nicht innerhalb von 40 Sekunden bestätigt. Die Meldung nennt den Grund.
- **Die Luftqualität ist nicht verfügbar.** Die Haube veröffentlicht sie nur, solange sie misst, meist im Automatikbetrieb.

## Anleitungen

- [Automatisierungen](docs/automations.md)
- [Dashboard](docs/dashboard.md)
- [Alexa](docs/alexa.md)
- [Kompatibilität](docs/COMPATIBILITY.md)
- [Bekannte Fehler](docs/releases/KNOWN_BUGS.md)

## Entwicklung

Pull Requests gehen an `beta`: siehe [CONTRIBUTING.md](CONTRIBUTING.md). GitHub führt HACS, Hassfest und Ruff aus; der Maintainer führt vor jeder Veröffentlichung die vollständigen Tests aus. Lizenz: [MIT](LICENSE).

## Haftungsausschluss

**Elica Connect Plus ist ein unabhängiges, inoffizielles Projekt. Es ist
nicht mit Elica S.p.A. verbunden, von dieser autorisiert oder unterstützt**,
dem Anbieter des Elica-Connect-Systems und seines Ökosystems. „Elica",
„Elica Connect" und alle zugehörigen Namen, Marken und Logos sind Marken von
Elica S.p.A. bzw. ihrer jeweiligen Eigentümer und werden hier nur zu
Identifikationszwecken verwendet. Diese Integration beruht auf einer per
Reverse Engineering ermittelten, nicht dokumentierten Schnittstelle, die sich
jederzeit ändern oder den Betrieb einstellen kann.

Die Software wird „wie besehen" ohne jegliche Gewährleistung bereitgestellt.
Die Autoren und Mitwirkenden übernehmen **keine Haftung** für Schäden an
Geräten oder Eigentum, Fehlfunktionen, Datenverlust, Dienstunterbrechungen
oder Kontoprobleme, die aus der Nutzung entstehen. **Die Nutzung erfolgt
vollständig auf eigenes Risiko.**

Siehe [DISCLAIMER.md](DISCLAIMER.md) für den vollständigen Text (verfügbar in
English, Italiano, Deutsch, Español und Français).
