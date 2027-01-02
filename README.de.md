# Elica Connect Plus

Home-Assistant-Integration für **Elica-Connect**-Dunstabzugshauben von [Elica](https://www.elica.com), also für alle Hauben, die sich mit der Elica-Connect-App steuern lassen. Die Integration nutzt die Elica-Cloud und eine eigene Client-Bibliothek.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/fr.svg) [Français](README.fr.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Getestet mit der **Elica Illusion** (Modell 7, Produktcode PRF0172645B). Was mit dieser Version bereits geprüft wurde und was nicht, steht unter [Kompatibilität](docs/guides/compatibility.de.md).

<!-- index:start -->
**Inhalt**

1. [Versionen von Home Assistant](#versionen-von-home-assistant)
2. [Was du damit machen kannst](#was-du-damit-machen-kannst)
3. [Entitäten](#entitäten)
4. [So kommen die Daten an](#so-kommen-die-daten-an)
5. [Hauben](#hauben)
6. [Installation](#installation)
7. [Entfernen](#entfernen)
8. [Aktualisieren von 1.0](#aktualisieren-von-10)
9. [Optionen](#optionen)
10. [Einschränkungen](#einschränkungen)
11. [Wenn etwas nicht funktioniert](#wenn-etwas-nicht-funktioniert)
12. [Anleitungen](#anleitungen)
13. [Entwicklung](#entwicklung)
14. [Lizenz](#lizenz)
15. [Danksagung](#danksagung)
16. [Haftungsausschluss](#haftungsausschluss)
<!-- index:end -->

## Versionen von Home Assistant

| Version | Home Assistant |
|---|---|
| Mindestens | **2026.7.0** |
| Geprüft bis | **2026.12** |

Jede Version der Integration wird mit allen monatlichen Versionen von Home Assistant zwischen diesen beiden geprüft.

## Was du damit machen kannst

- Die Haube einschalten, sobald das Kochfeld in Betrieb ist, und die Stufe erhöhen, wenn die Luft schlechter wird
- Die Haube einige Minuten nach dem Kochen automatisch ausschalten
- Eine Benachrichtigung erhalten, wenn der Fettfilter gereinigt werden muss
- Die Beleuchtung der Haube abends als Orientierungslicht nutzen

## Entitäten

- **Lüfter** (trägt den Namen der Haube) — feste Stufen (niedrig, mittel, hoch, intensiv, Boost) und Automatikbetrieb
- **Licht** — Helligkeit, einstellbarer Weißton und fünf feste Weißtöne
- **Ambientelicht** — zweites Licht, falls vorhanden
- **Helligkeit des Lichts** — Prozentwert, solange das Licht eingeschaltet ist; bei ausgeschaltetem Licht ist der Wert unbekannt
- **Weißton des Lichts** — solange das Licht eingeschaltet ist, Name und Farbtemperatur in Kelvin, zum Beispiel *Warm (3650 K)*; nur bei einstellbarem Weißton
- **Timer** — Minuten, bis sich die Haube ausschaltet
- **Timer-Ende** — Uhrzeit, zu der der Timer den Motor ausschaltet
- **Filter** — Zustand des Fettfilters in Prozent
- **Luftqualität** — von ausgezeichnet bis sehr schlecht, solange die Haube sie misst
- **Stufentimer** — Minuten, bis die Haube von einer Intensivstufe zurückschaltet
- **Lüfterstufe** — Name der aktuellen Stufe, optional, für Dashboards und Ansagen
- **Verbindung** — zeigt, ob die Haube mit der Cloud verbunden ist; nach 5 Minuten ohne Verbindung wechselt der Sensor auf *Getrennt*, und die anderen Entitäten sind mit Ausnahme des Filters nicht verfügbar
- **Kohlefilter, Fehlercode** — Diagnose, standardmäßig deaktiviert
- **Update für Elica Connect Plus** — meldet eine neue Version, wenn du die Dateien von Hand kopiert hast; mit dem Marketplace oder HACS gibt es diese Entität nicht

Zustandsänderungen erscheinen in Echtzeit. Nach einem Befehl wird der neue Zustand sofort angezeigt. Lehnt die Cloud ihn ab, erscheint wieder der vorherige Zustand, und eine Meldung nennt den Grund.

## So kommen die Daten an

Änderungen treffen meist innerhalb von etwa 20 Sekunden aus der Elica-Cloud ein, manchmal später. Zusätzlich fragt die Integration alle 5 Minuten den vollständigen Zustand ab, bei fehlenden Live-Aktualisierungen alle 30 Sekunden.

## Hauben

Bei neuen Installationen werden die Funktionen der Modelle 1 bis 9 automatisch erkannt. An einer echten Haube wurde nur Modell 7 geprüft, die Angaben zu den anderen Modellen stammen aus der Beschreibung des Herstellers. Bei allen übrigen Hauben funktionieren Lüfter, Licht und Filter. Weitere Funktionen aktivierst du mit den passenden Codes. Wie du sie findest, steht in [DISCOVERY.de.md](custom_components/elica_connect_plus/DISCOVERY.de.md).

Nicht unterstützt werden Hauben, die nicht mit der Elica-Connect-App funktionieren, und der Luftreiniger Snap, der andere Codes verwendet.

## Installation

Installiere zuerst die Elica-Connect-App, lege ein Konto an und füge die Haube dort hinzu. Sie muss in der App bereits funktionieren.

Unter Umständen findet Home Assistant die Haube automatisch im Heimnetz und schlägt sie unter *Einstellungen → Geräte & Dienste* vor. Dann musst du nur noch die Kontodaten eingeben. Das klappt bei der ersten Haube, sofern ihr Netzwerkname wie bei der Illusion mit `elccore` beginnt.

1. Ab Home Assistant 2026.11: Öffne *Einstellungen → Marketplace → Über Link hinzufügen* und gib `https://github.com/robertomarturano/ha-elica-connect-plus` ein. Vor 2026.11: Öffne HACS → ⋮ → *Benutzerdefinierte Repositories* und füge dieselbe Adresse als **Integration** hinzu
2. Installiere **Elica Connect Plus**, starte Home Assistant neu und lade die Seite neu
3. *Einstellungen → Geräte & Dienste → Integration hinzufügen*: Wähle **Elica Connect Plus**
4. **E-Mail-Adresse**: Gib die Adresse ein, die du in der Elica-Connect-App verwendest
5. **Passwort**: Gib das Passwort desselben Kontos ein
6. **Haube**: Wähle eine Haube aus, falls mehrere mit dem Konto verknüpft sind; die übrigen fügst du später einzeln hinzu

[![Integration hinzufügen](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Ohne Marketplace und HACS kopierst du `custom_components/elica_connect_plus` in den Ordner `custom_components` und startest Home Assistant neu.

**Warum ein GitHub-Konto:** Diese Integration wird über ihre Adresse hinzugefügt, deshalb fragt Home Assistant bei GitHub nach, ob es eine neue Version gibt. Du verbindest dein kostenloses Konto nur einmal, und Home Assistant liest nur öffentliche Informationen. Wenn du die Verbindung trennst, funktioniert die Integration weiter, aber du erhältst keine Hinweise auf Updates mehr. Kopierst du die Dateien von Hand, ist kein Konto nötig: Die Integration sucht selbst nach einer neuen Version, einmal am Tag und jedes Mal, wenn du nach Updates suchst. In den [Optionen](#optionen) kannst du das deaktivieren.

## Entfernen

Lösche den Eintrag unter *Einstellungen → Geräte & Dienste*. Entferne die Integration danach im Marketplace oder in HACS oder lösche, falls du die Dateien von Hand kopiert hast, den Ordner und starte Home Assistant neu. In der App und an der Haube bleibt nichts zurück.

## Aktualisieren von 1.0

**Die Version 1.0.0 wird mit der Veröffentlichung von 2.0.0 entfernt.** Sie lässt sich dann nicht mehr herunterladen. Wo sie bereits installiert ist, funktioniert sie weiter, erhält aber keine Korrekturen mehr: Aktualisiere, sobald 2.0.0 erscheint.

Die Entitäten und ihre IDs bleiben gleich, nur der Lüfter trägt jetzt den Namen der Haube. Bei bestehenden Installationen ist die Erkennung anhand des Modells deaktiviert. Du kannst sie in den Optionen aktivieren. Was sich an den Prozentwerten des Lüfters ändert, steht in den [Versionshinweisen](docs/releases/2.0.0-beta.13.md) (auf Englisch).

## Optionen

Du findest die Optionen unter *Einstellungen → Geräte & Dienste → Elica Connect Plus → Konfigurieren*. Sie sind auf sechs Seiten verteilt, und jede Seite speichert nur ihre eigenen Optionen.

### Funktionen der Haube

| Option | Wirkung |
|---|---|
| Funktionen anhand des Modells erkennen | Verwendet die Stufen und Funktionen des Modells. Dadurch können neue Entitäten hinzukommen, und bei Hauben mit vier Stufen ändern sich die Prozentwerte. Geprüft wurde nur Modell 7 (Illusion). |
| Sensor mit dem Namen der Stufe hinzufügen | Nützlich für Dashboards und Ansagen. |

### Codes der Funktionen

| Option | Wirkung |
|---|---|
| Code für die Luftqualität | Illusion: 112. |
| Wert von Code 64 im Automatikbetrieb | Fügt dem Lüfter die Voreinstellung Auto hinzu. Illusion: 16. |
| Code für den Weißton des Hauptlichts | Damit lässt sich das Weiß des Hauptlichts von warm bis kalt einstellen. Illusion: 97. |
| Code für das Ambientelicht | Fügt ein zweites Licht hinzu. Illusion: 100. |
| Code für den Weißton des Ambientelichts | Nur nötig, wenn sich der Weißton des Ambientelichts einstellen lässt. Bei der Illusion ist das nicht möglich. |
| Code für den Ausschalttimer | Illusion: 432. |
| Code für den Stufentimer | Minuten, bis die Haube automatisch von einer Intensivstufe zurückschaltet. Illusion: 69. |

### Verbindung

| Option | Wirkung |
|---|---|
| Server für Live-Aktualisierungen | Nur ändern, wenn Elica die Serveradresse ändert. |
| Port für Live-Aktualisierungen | Normalerweise 8883, immer verschlüsselt. |

### Sprache

| Option | Wirkung |
|---|---|
| Sprache der Integration | Sprache der Namen, Zustände und Meldungen. |

### Neue Versionen der Integration

| Option | Wirkung |
|---|---|
| Automatisch nach Updates suchen | Für alle, die die Dateien von Hand kopiert haben: Einmal am Tag und jedes Mal, wenn du nach Updates suchst, fragt Home Assistant bei GitHub nach, ob es eine neue Version gibt, und zeigt sie unter Einstellungen → System → Updates an. Es wird nichts heruntergeladen oder installiert. Mit dem Marketplace oder HACS, die bereits Bescheid geben, hat die Option keine Wirkung. |

### Support und Discovery

Unter *Problem melden* beschreibst du, was passiert ist, liest eine Datei mit den technischen Daten und lädst sie herunter. Dann öffnest du auf GitHub die bereits ausgefüllte Meldung. Die Integration sendet nichts: Du hängst die Datei selbst an und schickst die Meldung mit deinem GitHub-Konto ab.

| Option | Wirkung |
|---|---|
| Codesuche: Codes ins Protokoll schreiben | Jede Änderung wird mit dem Präfix 🔍 DISCOVERY ins Protokoll geschrieben. Deaktiviere die Option nach der Suche wieder, denn das Protokoll wächst schnell. |

## Einschränkungen

Die Haube lässt sich nicht lokal steuern. Ohne Internet oder ohne die Elica-Cloud kann die Integration weder ihren Zustand abrufen noch Befehle senden. Das Zurücksetzen der Filter, die fertigen Programme der App und ihre Statistiken stehen nicht zur Verfügung. Da die Integration und die Elica-App denselben Cloud-Benutzer verwenden, könnten sie sich gegenseitig kurz die Live-Aktualisierungen unterbrechen. Beobachtet wurde das bisher nicht.

## Wenn etwas nicht funktioniert

- **Die Entitäten sind nicht verfügbar.** Seit 5 Minuten antwortet entweder die Elica-Cloud nicht, oder die Haube ist nicht mit ihr verbunden. Welcher Fall vorliegt, siehst du am Verbindungssensor. Prüfe, ob die App funktioniert, und warte dann ab. Die Integration versucht es automatisch erneut.
- **Home Assistant verlangt eine neue Anmeldung.** Das Passwort hat sich geändert. Gib das neue in der Aufforderung zur erneuten Anmeldung ein oder wähle *Neu konfigurieren*.
- **Der Verbindungssensor zeigt *Getrennt*.** Die Haube ist nicht mit der Cloud verbunden. Prüfe ihre WLAN-Verbindung. Hilft das nicht, trenne die Haube eine Minute lang vom Strom.
- **Nach einem Befehl kehrt die Haube in den vorherigen Zustand zurück.** Die Cloud hat den Befehl abgelehnt, oder die Haube hat ihn nicht ausgeführt. Bei einer Ablehnung nennt eine Fehlermeldung den Grund. Andernfalls zeigt Home Assistant den gewählten Wert an, bis die Haube ihren Zustand meldet, höchstens dreieinhalb Minuten lang. Ist der Befehl verloren gegangen oder konnte die Haube es nicht melden, erscheint wieder der vorherige Zustand, und eine Benachrichtigung in Home Assistant weist dich darauf hin. Sie verschwindet, wenn die Bestätigung später eintrifft. Während die Haube sich wieder mit der Cloud verbindet, wartet ein Befehl bis zu 30 Sekunden auf sie. Lehnt die Cloud ihn ab, weil sie die Haube nicht erreicht, sendet ihn die Integration ein einziges Mal erneut, sobald die Haube wieder da ist. Ein von der Cloud angenommener Befehl wird nie wiederholt.
- **Die Luftqualität ist unbekannt.** Die Haube übermittelt sie nur, während sie misst, also meist im Automatikbetrieb.
- **Das Problem besteht weiter.** Melde es unter *Einstellungen → Geräte & Dienste → Elica Connect Plus → Konfigurieren → Support und Discovery → Problem melden*.

## Anleitungen

- [Alle Dokumente](docs/README.de.md)
- [Automationen](docs/guides/automations.de.md)
- [Dashboard](docs/guides/dashboard.de.md)
- [Alexa](docs/guides/alexa.de.md)
- [Timer](docs/guides/timer.de.md)
- [Kompatibilität](docs/guides/compatibility.de.md)
- [Bekannte Fehler](docs/releases/known-bugs.md)

## Entwicklung

Pull Requests stellst du gegen den Branch `beta`, Näheres steht in [CONTRIBUTING.md](CONTRIBUTING.md) (auf Englisch). GitHub führt HACS, Hassfest und Ruff aus, der Maintainer vor jeder Veröffentlichung die vollständigen Tests.

## Lizenz

Kostenlose Nutzung für nicht kommerzielle Zwecke, auch zum Ändern und Weitergeben, gemäß der [PolyForm Noncommercial License 1.0.0](LICENSE). Für die kommerzielle Nutzung ist die schriftliche Genehmigung des Autors, Roberto Marturano, erforderlich.

## Danksagung

An die Autoren von [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (EPL 2.0 oder 3-Klausel-BSD-Lizenz), der Bibliothek, über die diese Integration die Live-Aktualisierungen empfängt. Es ist ein eigenes Projekt: Probleme dieser Integration werden hier gemeldet, nicht dort.

## Haftungsausschluss

**Elica Connect Plus ist ein persönliches, inoffizielles Projekt. Es ist weder mit Elica S.p.A. verbunden noch von diesem Unternehmen** oder von Home Assistant **autorisiert oder unterstützt.** Die genannten Namen und Logos gehören ihren jeweiligen Inhabern. Die Integration verwendet eine Schnittstelle, die Elica nicht öffentlich dokumentiert. Sie kann sich jederzeit ändern oder ausfallen.

Die Software wird „wie besehen“ und ohne Gewährleistung bereitgestellt. Soweit gesetzlich zulässig, haften der Autor und die Mitwirkenden nicht für Schäden, die aus der Nutzung entstehen.

Den vollständigen Text findest du in sieben Sprachen in [DISCLAIMER.md](DISCLAIMER.md).
