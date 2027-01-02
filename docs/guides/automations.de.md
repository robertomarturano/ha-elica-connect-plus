# Automationen

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/fr.svg) [Français](automations.fr.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Hier findest du dreizehn fertige Beispiele, eines pro Block. Zum Einfügen öffnest du *Einstellungen → Automationen & Szenen → Automation erstellen → Neue Automation erstellen → ⋮ → In YAML bearbeiten*.

<!-- index:start -->
**Inhalt**

1. [Bevor du beginnst](#bevor-du-beginnst)
2. [Mögliche Werte](#mögliche-werte)
3. [Kochen](#kochen)
   1. [Die Haube beim Kochen einschalten](#die-haube-beim-kochen-einschalten)
   2. [Die Stufe an das Kochfeld anpassen](#die-stufe-an-das-kochfeld-anpassen)
   3. [Nach dem Kochen ausschalten](#nach-dem-kochen-ausschalten)
   4. [Zehn Minuten Nachlauf mit dem Timer der Haube](#zehn-minuten-nachlauf-mit-dem-timer-der-haube)
4. [Luftqualität](#luftqualität)
   1. [Automatikbetrieb, wenn die Luft schlechter wird](#automatikbetrieb-wenn-die-luft-schlechter-wird)
   2. [Benachrichtigung, wenn die Luft sehr schlecht bleibt](#benachrichtigung-wenn-die-luft-sehr-schlecht-bleibt)
5. [Licht](#licht)
   1. [Licht zusammen mit dem Lüfter](#licht-zusammen-mit-dem-lüfter)
   2. [Orientierungslicht bei Nacht](#orientierungslicht-bei-nacht)
6. [Filter](#filter)
   1. [An die Filterreinigung erinnern](#an-die-filterreinigung-erinnern)
7. [Sicherheit und Störungen](#sicherheit-und-störungen)
   1. [Haube noch an](#haube-noch-an)
   2. [Alles ausschalten, wenn niemand zu Hause ist](#alles-ausschalten-wenn-niemand-zu-hause-ist)
   3. [Haube offline](#haube-offline)
   4. [Störung](#störung)
8. [Gut zu wissen](#gut-zu-wissen)
<!-- index:end -->

## Bevor du beginnst

Die Beispiele gehen von einer Haube mit dem Namen „Haube“ und einem Home Assistant auf Deutsch aus. Deine IDs können anders lauten. Du findest sie auf der Geräteseite. Wurde die Integration vor Version 2.0 installiert, endet die ID des Lüfters auf `_lufter`.

| In den Beispielen | Bedeutung | Verfügbarkeit |
|---|---|---|
| `fan.haube` | die Haube mit Stufen und Automatikbetrieb | immer vorhanden |
| `light.haube_licht` | Hauptlicht | immer vorhanden |
| `number.haube_timer` | Minuten, bis sich die Haube ausschaltet | bei Hauben mit Timer |
| `sensor.haube_luftqualitat` | Luftqualität als Wort | bei Hauben mit Luftsensor |
| `sensor.haube_filter` | Zustand des Fettfilters, 100 bedeutet sauber | immer vorhanden |
| `binary_sensor.haube_verbindung` | ob die Haube mit der Cloud verbunden ist | immer vorhanden |
| `sensor.haube_fehlercode` | Fehlercode, 0 bedeutet keine Störung | standardmäßig deaktiviert, muss aktiviert werden |
| `sensor.induction_hob_power` | Leistung des Kochfelds in Watt | dein eigener Sensor |
| `binary_sensor.kitchen_motion` | Bewegung in der Küche | dein eigener Sensor |
| `notify.mobile_app_your_phone` | Benachrichtigungen auf dem Smartphone | über die Home-Assistant-App |

## Mögliche Werte

| Funktion | Werte |
|---|---|
| Feste Stufen | `low`, `medium`, `high`, `intensive`, `boost`; `auto`, falls vorhanden. Bei Hauben mit vier Stufen gibt es kein `intensive` |
| Prozentwert | 20, 40, 60, 80, 100; bei vier Stufen 25, 50, 75, 100. Andere Werte werden auf die nächsthöhere Stufe aufgerundet |
| Weißtöne | `very_warm`, `warm`, `neutral`, `cool`, `very_cool` oder eine Farbtemperatur von 2700 bis 6500 K |
| Luftqualität | `excellent`, `good`, `fair`, `poor`, `very_poor`; das Attribut `level` reicht von 1 bis 5 |
| Timer | Minuten von 0 bis 240; 0 bricht den Timer ab |

## Kochen

### Die Haube beim Kochen einschalten

```yaml
alias: Haube - beim Kochen einschalten
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.haube
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.haube
    data:
      percentage: 40
```

### Die Stufe an das Kochfeld anpassen

Bei hoher Kochleistung läuft die Haube auf der höchsten Stufe. Sinkt die Leistung, schaltet die Haube auf die mittlere Stufe zurück.

```yaml
alias: Haube - Stufe an das Kochfeld anpassen
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 2000
    for: "00:01:00"
    id: strong
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 1500
    for: "00:02:00"
    id: normal
conditions:
  - condition: state
    entity_id: fan.haube
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.haube
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Nach dem Kochen ausschalten

```yaml
alias: Haube - nach dem Kochen aus
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.haube
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.haube
```

### Zehn Minuten Nachlauf mit dem Timer der Haube

Der Timer hängt nicht von Home Assistant ab: Er läuft auch weiter, wenn Home Assistant in der Zwischenzeit neu startet. Verwende dieses Beispiel nicht zusammen mit dem vorigen. Beim Einstellen des Timers muss der Motor bereits laufen: siehe [Timer](timer.de.md).

```yaml
alias: Haube - zehn Minuten Nachlauf
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.haube
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.haube
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.haube_timer
    data:
      value: 10
```

## Luftqualität

### Automatikbetrieb, wenn die Luft schlechter wird

Deine Haube muss dafür einen Automatikbetrieb haben. Viele Hauben übermitteln die Luftqualität nur, während sie messen. Bei ausgeschaltetem Lüfter kann der Wert daher unbekannt sein, und die Automation wird nicht ausgelöst.

```yaml
alias: Haube - Automatikbetrieb bei schlechter Luft
triggers:
  - trigger: state
    entity_id: sensor.haube_luftqualitat
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.haube
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.haube
    data:
      preset_mode: auto
```

### Benachrichtigung, wenn die Luft sehr schlecht bleibt

Der Sensor gibt die Luftqualität als Wort aus. Für Zahlenvergleiche verwendest du das Attribut `level`.

```yaml
alias: Haube - Luft bleibt sehr schlecht
triggers:
  - trigger: numeric_state
    entity_id: sensor.haube_luftqualitat
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Haube
      message: Die Luft in der Küche ist seit zehn Minuten sehr schlecht. Öffne ein Fenster.
```

## Licht

### Licht zusammen mit dem Lüfter

```yaml
alias: Haube - Licht mit dem Lüfter
triggers:
  - trigger: state
    entity_id: fan.haube
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.haube
    from: "on"
    to: "off"
    id: stopped
actions:
  - if:
      - condition: trigger
        id: started
    then:
      - action: light.turn_on
        target:
          entity_id: light.haube_licht
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.haube_licht
```

### Orientierungslicht bei Nacht

```yaml
alias: Haube - Orientierungslicht nachts
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.haube_licht
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.haube_licht
    data:
      brightness_pct: 30
      effect: very_warm
  - wait_for_trigger:
      - trigger: state
        entity_id: binary_sensor.kitchen_motion
        to: "off"
        for: "00:03:00"
    timeout: "00:30:00"
  - action: light.turn_off
    target:
      entity_id: light.haube_licht
```

## Filter

### An die Filterreinigung erinnern

Die Erinnerung kommt jeden Samstag, solange der Filter gereinigt werden muss. Setze ihn nach der Reinigung in der Elica-App oder mit der Fernbedienung zurück.

```yaml
alias: Haube - Filter reinigen
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.haube_filter
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Haube
      message: "Der Fettfilter ist nur noch bei {{ states('sensor.haube_filter') }} Prozent und muss gereinigt werden."
```

## Sicherheit und Störungen

### Haube noch an

```yaml
alias: Haube - noch an
triggers:
  - trigger: state
    entity_id: fan.haube
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Haube
      message: Die Haube läuft seit zwei Stunden.
```

### Alles ausschalten, wenn niemand zu Hause ist

```yaml
alias: Haube - aus, wenn niemand zu Hause ist
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.haube
  - action: light.turn_off
    target:
      entity_id: light.haube_licht
```

### Haube offline

Am Verbindungssensor erkennt die Automation, ob die Haube nicht verbunden ist oder ob die Cloud nicht antwortet.

```yaml
alias: Haube - offline
triggers:
  - trigger: state
    entity_id: fan.haube
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Haube
      message: >-
        {% if is_state('binary_sensor.haube_verbindung', 'off') %}Die Haube hat keine WLAN-Verbindung oder keinen Strom.
        {% else %}Die Elica-Cloud antwortet nicht.{% endif %}
```

### Störung

Die Bedeutung der Codes ist nicht veröffentlicht. Schau auf das Display der Haube oder in die App.

```yaml
alias: Haube - Störung
triggers:
  - trigger: numeric_state
    entity_id: sensor.haube_fehlercode
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Haube
      message: "Die Haube meldet den Fehlercode {{ states('sensor.haube_fehlercode') }}."
```

## Gut zu wissen

- **Kamine, Öfen und Gasthermen.** Leitet die Haube die Abluft ins Freie und steht im selben Raum ein Kamin, ein Ofen oder eine Gastherme, können giftige Abgase in den Raum zurückgesaugt werden. Dort darf sich die Haube nur dann automatisch einschalten, wenn die Automation vorher sicherstellt, dass ein Fenster offen ist.
- **Haube offline.** Solange die Entitäten nicht verfügbar sind, überspringt Home Assistant die Befehle ohne Fehlermeldung. Auch die Rückkehr aus dem Zustand „Nicht verfügbar“ gilt als Zustandsänderung. Damit die Automation dann nicht ungewollt ausgelöst wird, gibst du wie im Beispiel mit dem Licht `from` und `to` an.
- **Mehrere Befehle kurz nacheinander** werden einzeln und der Reihe nach an die Haube gesendet.
- **Intensivstufen sind zeitlich begrenzt.** Nach einigen Minuten schaltet die Haube automatisch zurück. Die verbleibenden Minuten zeigt `sensor.haube_stufentimer`.
- **Fernbedienung und App** ändern dieselben Entitäten. Eine Automation kann daher nicht erkennen, woher ein Befehl kam.
