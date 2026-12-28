# Elica Connect Plus

Home-Assistant-Integration für **Elica-Connect**-Dunstabzugshauben von [Elica](https://www.elica.com), also für alle Hauben, die sich mit der Elica-Connect-App steuern lassen. Die Integration nutzt die Elica-Cloud und eine eigene Client-Bibliothek.

🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇳🇱 [Nederlands](README.nl.md) · 🇵🇹 [Português](README.pt.md)

> Getestet mit der **Elica Illusion** (Modell 7, Produktcode PRF0172645B). Was mit dieser Version bereits geprüft wurde und was nicht, steht unter [Kompatibilität](docs/guides/compatibility.de.md). Erforderlich ist Home Assistant 2026.1 oder neuer.

## Was du damit machen kannst

- Die Haube einschalten, sobald das Kochfeld in Betrieb ist, und die Stufe erhöhen, wenn die Luft schlechter wird
- Die Haube einige Minuten nach dem Kochen automatisch ausschalten
- Eine Benachrichtigung erhalten, wenn der Fettfilter gereinigt werden muss
- Die Beleuchtung der Haube abends als Orientierungslicht nutzen

## Entitäten

- **Lüfter** (trägt den Namen der Haube) — feste Stufen (niedrig, mittel, hoch, intensiv, Boost) und Automatikbetrieb
- **Licht** — Helligkeit, einstellbarer Weißton und fünf feste Weißtöne
- **Ambientelicht** — zweites Licht, falls vorhanden
- **Timer** — Minuten, bis sich die Haube ausschaltet
- **Filter** — Zustand des Fettfilters in Prozent
- **Luftqualität** — von ausgezeichnet bis sehr schlecht, solange die Haube sie misst
- **Stufentimer** — Minuten, bis die Haube von einer Intensivstufe zurückschaltet
- **Lüfterstufe** — Name der aktuellen Stufe, optional, für Dashboards und Ansagen
- **Verbindung** — zeigt, ob die Haube mit der Cloud verbunden ist; nach 5 Minuten ohne Verbindung wechselt der Sensor auf *Getrennt*, und die anderen Entitäten sind nicht verfügbar
- **Kohlefilter, Fehlercode** — Diagnose, standardmäßig deaktiviert

Zustandsänderungen erscheinen in Echtzeit. Nach einem Befehl wird der neue Zustand sofort angezeigt. Lehnt die Cloud ihn ab, erscheint wieder der vorherige Zustand, und eine Meldung nennt den Grund.

## So kommen die Daten an

Änderungen treffen innerhalb weniger Sekunden aus der Elica-Cloud ein. Zusätzlich fragt die Integration alle 5 Minuten den vollständigen Zustand ab, bei fehlenden Live-Aktualisierungen alle 30 Sekunden.

## Hauben

Bei neuen Installationen werden die Funktionen der Modelle 1 bis 9 automatisch erkannt. An einer echten Haube wurde nur Modell 7 geprüft, die Angaben zu den anderen Modellen stammen aus der Beschreibung des Herstellers. Bei allen übrigen Hauben funktionieren Lüfter, Licht und Filter. Weitere Funktionen aktivierst du mit den passenden Codes. Wie du sie findest, steht in [DISCOVERY.de.md](custom_components/elica_connect_plus/DISCOVERY.de.md).

Nicht unterstützt werden Hauben, die nicht mit der Elica-Connect-App funktionieren, und der Luftreiniger Snap, der andere Codes verwendet.

## Installation

Installiere zuerst die Elica-Connect-App, lege ein Konto an und füge die Haube dort hinzu. Sie muss in der App bereits funktionieren.

Unter Umständen findet Home Assistant die Haube automatisch im Heimnetz und schlägt sie unter *Einstellungen → Geräte & Dienste* vor. Dann musst du nur noch die Kontodaten eingeben. Das klappt bei der ersten Haube, sofern ihr Netzwerkname wie bei der Illusion mit `elccore` beginnt.

1. HACS → ⋮ → *Benutzerdefinierte Repositories*: Füge dieses Repository als **Integration** hinzu
2. Installiere **Elica Connect Plus** und starte Home Assistant neu
3. *Einstellungen → Geräte & Dienste → Integration hinzufügen*: Wähle **Elica Connect Plus**
4. **E-Mail-Adresse**: Gib die Adresse ein, die du in der Elica-Connect-App verwendest
5. **Passwort**: Gib das Passwort desselben Kontos ein
6. **Haube**: Wähle eine Haube aus, falls mehrere mit dem Konto verknüpft sind; die übrigen fügst du später einzeln hinzu

[![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Ohne HACS kopierst du `custom_components/elica_connect_plus` in den Ordner `custom_components` und startest Home Assistant neu.

## Entfernen

Lösche den Eintrag unter *Einstellungen → Geräte & Dienste*. Entferne danach den Download in HACS oder, falls du die Dateien von Hand kopiert hast, den Ordner und starte Home Assistant neu. In der App und an der Haube bleibt nichts zurück.

## Aktualisieren von 1.0

Die Entitäten und ihre IDs bleiben gleich, nur der Lüfter trägt jetzt den Namen der Haube. Bei bestehenden Installationen ist die Erkennung anhand des Modells deaktiviert. Du kannst sie in den Optionen aktivieren. Was sich an den Prozentwerten des Lüfters ändert, steht in den [Versionshinweisen](docs/releases/2.0.0-beta.1.md) (auf Englisch).

## Optionen

| Option | Wirkung |
|---|---|
| Funktionen anhand des Modells erkennen | Verwendet die Stufen und Funktionen des Modells. Dadurch können neue Entitäten hinzukommen, und bei Hauben mit vier Stufen ändern sich die Prozentwerte. Geprüft wurde nur Modell 7 (Illusion). |
| Codesuche: Codes ins Protokoll schreiben | Jede Änderung wird mit dem Präfix 🔍 DISCOVERY ins Protokoll geschrieben. Deaktiviere die Option nach der Suche wieder, denn das Protokoll wächst schnell. |
| Code für die Luftqualität | Illusion: 112. |
| Wert von Code 64 im Automatikbetrieb | Fügt dem Lüfter die Voreinstellung Auto hinzu. Illusion: 16. |
| Code für den Weißton des Hauptlichts | Damit lässt sich das Weiß des Hauptlichts von warm bis kalt einstellen. Illusion: 97. |
| Code für das Ambientelicht | Fügt ein zweites Licht hinzu. Illusion: 100. |
| Code für den Weißton des Ambientelichts | Nur nötig, wenn sich der Weißton des Ambientelichts einstellen lässt. Bei der Illusion ist das nicht möglich. |
| Code für den Ausschalttimer | Illusion: 432. |
| Code für den Stufentimer | Minuten, bis die Haube automatisch von einer Intensivstufe zurückschaltet. Illusion: 69. |
| Sensor mit dem Namen der Stufe hinzufügen | Nützlich für Dashboards und Ansagen. |
| WLAN-Verbindung der Haube aktiv halten | Sendet der Haube bei jeder Abfrage erneut die aktuelle Helligkeit. Nur für Hauben, die die WLAN-Verbindung verlieren. |
| Server für Live-Aktualisierungen | Nur ändern, wenn Elica die Serveradresse ändert. |
| Port für Live-Aktualisierungen | Normalerweise 8883, immer verschlüsselt. |

## Einschränkungen

Die Haube lässt sich nicht lokal steuern. Ohne Internet oder ohne die Elica-Cloud kann die Integration weder ihren Zustand abrufen noch Befehle senden. Das Zurücksetzen der Filter, die fertigen Programme der App und ihre Statistiken stehen nicht zur Verfügung. Da die Integration und die Elica-App denselben Cloud-Benutzer verwenden, könnten sie sich gegenseitig kurz die Live-Aktualisierungen unterbrechen. Beobachtet wurde das bisher nicht.

## Wenn etwas nicht funktioniert

- **Die Entitäten sind nicht verfügbar.** Entweder antwortet die Elica-Cloud nicht, oder die Haube ist seit 5 Minuten nicht mit ihr verbunden. Welcher Fall vorliegt, siehst du am Verbindungssensor. Prüfe, ob die App funktioniert, und warte dann ab. Die Integration versucht es automatisch erneut.
- **Home Assistant verlangt eine neue Anmeldung.** Das Passwort hat sich geändert. Gib das neue in der Aufforderung zur erneuten Anmeldung ein oder wähle *Neu konfigurieren*.
- **Der Verbindungssensor zeigt *Getrennt*.** Die Haube ist nicht mit der Cloud verbunden. Prüfe ihre WLAN-Verbindung. Hilft das nicht, trenne die Haube eine Minute lang vom Strom.
- **Nach einem Befehl kehrt die Haube in den vorherigen Zustand zurück.** Die Cloud hat den Befehl abgelehnt, oder die Haube hat ihn nicht innerhalb von 40 Sekunden bestätigt. Die Meldung nennt den Grund.
- **Die Luftqualität ist unbekannt.** Die Haube übermittelt sie nur, während sie misst, also meist im Automatikbetrieb.

## Anleitungen

- [Alle Dokumente](docs/README.de.md)
- [Automationen](docs/guides/automations.de.md)
- [Dashboard](docs/guides/dashboard.de.md)
- [Alexa](docs/guides/alexa.de.md)
- [Kompatibilität](docs/guides/compatibility.de.md)
- [Bekannte Fehler](docs/releases/known-bugs.md)

## Entwicklung

Pull Requests stellst du gegen den Branch `beta`, Näheres steht in [CONTRIBUTING.md](CONTRIBUTING.md) (auf Englisch). GitHub führt HACS, Hassfest und Ruff aus, der Maintainer vor jeder Veröffentlichung die vollständigen Tests. Lizenz: [MIT](LICENSE).

## Haftungsausschluss

**Elica Connect Plus ist ein unabhängiges, inoffizielles Projekt. Es steht in
keiner Verbindung zu Elica S.p.A.**, dem Anbieter des Elica-Connect-Systems und
des zugehörigen Ökosystems, **und wird von diesem Unternehmen weder autorisiert
noch unterstützt.** „Elica“, „Elica Connect“ und alle zugehörigen Namen, Marken
und Logos sind Marken von Elica S.p.A. bzw. ihrer jeweiligen Eigentümer und
werden hier nur zu Identifikationszwecken verwendet. Diese Integration nutzt
eine nicht dokumentierte, per Reverse Engineering ermittelte Schnittstelle, die
sich jederzeit ändern oder ausfallen kann.

Die Software wird „wie besehen“ und ohne jegliche Gewährleistung bereitgestellt.
Die Autoren und Mitwirkenden übernehmen **keine Haftung** für Schäden an
Geräten oder Eigentum, Fehlfunktionen, Datenverlust, Dienstunterbrechungen
oder Kontoprobleme, die aus der Nutzung entstehen. **Die Nutzung erfolgt
vollständig auf eigenes Risiko.**

Den vollständigen Text findest du in [DISCLAIMER.md](DISCLAIMER.md) (auf
Englisch, Italienisch, Deutsch, Spanisch, Französisch, Niederländisch und
Portugiesisch).
