# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/fr.svg) [Français](alexa.fr.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

So steuerst du die Haube per Sprache und lässt einen Echo Ansagen machen. Das alles gehört nicht zur Integration, sondern zur Konfiguration deines Home Assistant.

<!-- index:start -->
**Inhalt**

1. [Was du brauchst](#was-du-brauchst)
2. [Die Haube verfügbar machen](#die-haube-verfügbar-machen)
   1. [Name](#name)
   2. [Mit dem von Hand eingerichteten Skill](#mit-dem-von-hand-eingerichteten-skill)
3. [Was du sagen kannst](#was-du-sagen-kannst)
4. [Feste Stufen, Weißtöne und Timer](#feste-stufen-weißtöne-und-timer)
5. [Ansagen](#ansagen)
   1. [Filter reinigen](#filter-reinigen)
   2. [Haube noch an](#haube-noch-an)
6. [Wenn etwas nicht funktioniert](#wenn-etwas-nicht-funktioniert)
<!-- index:end -->

## Was du brauchst

| Was du möchtest | Was du dafür brauchst |
|---|---|
| Die Haube steuern | den Alexa-Skill von Home Assistant, entweder über Home Assistant Link (das Abonnement, das früher Cloud hieß) oder [von Hand eingerichtet](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Ansagen über einen Echo hören | eine Integration, die Text auf dem Echo ausgibt. Die Beispiele verwenden *Alexa Media Player* aus HACS |

## Die Haube verfügbar machen

1. Öffne *Einstellungen → Sprachassistenten* und aktiviere **Alexa**
2. Füge unter *Verfügbarkeit* `fan.haube` und die Lichter hinzu
3. Verknüpfe in der Alexa-App den Skill *Home Assistant* und sage dann „Alexa, suche neue Geräte“

Die Sensoren und den Timer machst du besser nicht verfügbar. Sie verlängern nur die Liste und sind per Sprache kaum nützlich.

### Name

Alexa verwendet für jede Entität einen Namen. Der Lüfter trägt den Namen der Haube. Verwechselt Alexa ihn mit einem anderen Gerät, gib ihm unter *Verfügbarkeit* einen anderen Namen und starte die Gerätesuche erneut.

### Mit dem von Hand eingerichteten Skill

```yaml
alexa:
  smart_home:
    locale: de-DE
    filter:
      include_entities:
        - fan.haube
        - light.haube_licht
        - light.haube_ambientelicht
        - script.hood_boost
    entity_config:
      fan.haube:
        name: Haube
```

`locale` ist die Sprache deines Echo. Fehlt die Angabe, verwendet Home Assistant `en-US`, also amerikanisches Englisch. Sobald dieser Filter in der Datei steht, gilt die Auswahl in der Benutzeroberfläche nicht mehr.

## Was du sagen kannst

| Satz | Wirkung |
|---|---|
| „Alexa, schalte die Haube ein“ | Haube läuft auf der niedrigsten Stufe |
| „Alexa, schalte die Haube aus“ | Motor schaltet sich aus, das Licht bleibt unverändert |
| „Alexa, stelle die Haube auf 60 Prozent“ | Haube läuft auf der dritten Stufe |
| „Alexa, schalte das Haubenlicht ein“ | Licht leuchtet mit der letzten oder mit voller Helligkeit |
| „Alexa, stelle das Haubenlicht auf 30 Prozent“ | Helligkeit ändert sich auf 30 Prozent |
| „Alexa, stelle das Haubenlicht auf Warmweiß“ | Weißton ändert sich, sofern er bei deiner Haube einstellbar ist |

## Feste Stufen, Weißtöne und Timer

Alexa kennt weder die festen Stufen des Lüfters noch die festen Weißtöne oder den Timer. Erstelle für jede dieser Funktionen ein Skript, mache es verfügbar und sage zum Beispiel „Alexa, schalte Haube Boost ein“. Das Skript für den Timer funktioniert nur bei laufendem Motor: siehe [Timer](timer.de.md).

```yaml
script:
  hood_boost:
    alias: Haube Boost
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.haube
        data:
          preset_mode: boost
  hood_automatic:
    alias: Haube Automatik
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.haube
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Haube warmes Licht
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.haube_licht
        data:
          effect: very_warm
  hood_cold_light:
    alias: Haube kaltes Licht
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.haube_licht
        data:
          effect: very_cool
  hood_timer:
    alias: Haube zehn Minuten
    sequence:
      - action: number.set_value
        target:
          entity_id: number.haube_timer
        data:
          value: 10
```

Ein Skript kannst du auch in einer Routine der Alexa-App verwenden, zum Beispiel mit einem selbst gewählten Satz.

## Ansagen

In diesen Beispielen ist `notify.alexa_media_kitchen` ein Echo mit dem Namen „Kitchen“. Aus jeder [Automation](automations.de.md) mit einer Benachrichtigung lässt sich eine Ansage machen, indem du die letzte Aktion ersetzt.

### Filter reinigen

```yaml
alias: Haube - Ansage zur Filterreinigung
triggers:
  - trigger: numeric_state
    entity_id: sensor.haube_filter
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "Der Fettfilter ist nur noch bei {{ states('sensor.haube_filter') }} Prozent und muss gereinigt werden."
      data:
        type: announce
```

### Haube noch an

Diese Ansage kommt nur tagsüber.

```yaml
alias: Haube - noch an
triggers:
  - trigger: state
    entity_id: fan.haube
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: Die Haube läuft seit zwei Stunden.
      data:
        type: announce
```

## Wenn etwas nicht funktioniert

| Problem | Was zu tun ist |
|---|---|
| Alexa findet die Haube nicht | Prüfe, ob du sie verfügbar gemacht hast, und starte die Gerätesuche erneut |
| „Das Gerät reagiert nicht“ | Die Haube oder die Elica-Cloud ist offline. Sieh dir `binary_sensor.haube_verbindung` an |
| Alexa steuert ein anderes Gerät | Zwei Namen sind sich zu ähnlich. Ändere den der Haube |
| Der alte Name funktioniert noch, der neue nicht | Starte die Gerätesuche erneut und lösche das alte Gerät in der App |
| Der Prozentwert weicht vom gesagten ab | Das ist normal. Die Haube wählt die nächsthöhere Stufe. Die Stufen liegen 20 Prozent auseinander, bei Modellen mit vier Stufen 25 Prozent |
| Der Echo spricht nicht | Führe nur diese Aktion im Automationseditor aus. Prüfe die Lautstärke und „Bitte nicht stören“ |
