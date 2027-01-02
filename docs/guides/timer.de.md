# Timer

![](../images/flags/gb.svg) [English](timer.md) · ![](../images/flags/it.svg) [Italiano](timer.it.md) · ![](../images/flags/es.svg) [Español](timer.es.md) · ![](../images/flags/fr.svg) [Français](timer.fr.md) · ![](../images/flags/nl.svg) [Nederlands](timer.nl.md) · ![](../images/flags/pt.svg) [Português](timer.pt.md)

Der Timer schaltet den Motor der Haube aus. Er hängt nicht von Home Assistant ab und läuft deshalb auch weiter, wenn Home Assistant in der Zwischenzeit neu startet. Geprüft wurde er nur an einer Illusion.

**Verlass dich nicht allein auf den Timer, wenn du aus dem Haus gehst.** Ist die Haube beim Ablauf des Timers nicht mit dem Netz verbunden, stoppt der Motor möglicherweise verspätet oder gar nicht.

## Das Timer-Fenster

Öffne die Timer-Entität auf der Seite der Haube oder in einem Dashboard. Wähle Stunden und Minuten oder eine Schnellauswahl (10, 20 oder 30 Minuten, 1 oder 2 Stunden) und drücke **Starten**. **Timer stoppen** bricht ihn ab. Für eine andere Dauer stoppst du den Timer und startest ihn neu.

- **Der Motor muss laufen.** Stellst du den Timer bei ausgeschaltetem Motor ein, löscht ihn die Haube, sobald der Motor startet. Deshalb lehnt Home Assistant ihn ab und weist dich darauf hin.
- **Ein Wechsel der Stufe löscht den Timer.** Wechselst du die Stufe in Home Assistant oder wählst du den Automatikbetrieb, wird der Timer mit den restlichen Minuten neu eingestellt. Gelingt das nicht, weist dich eine Benachrichtigung darauf hin. Nach einem Wechsel über die App oder die Fernbedienung musst du ihn selbst neu einstellen.
- Das Fenster zählt jede Sekunde herunter. Die Haube meldet nur ganze Minuten: Die angezeigte Zeit wird bei jeder ihrer Meldungen korrigiert, und der Motor kann bis zu eine Minute vor Ablauf der gewählten Dauer stoppen.
- Nach **Starten** oder **Timer stoppen** kann „Warten auf die Bestätigung…“ erscheinen. Bestätigt die Haube den Timer nicht, sagen es dir das Fenster und eine Benachrichtigung in Home Assistant.
- Öffnet sich das Fenster nicht, lade die Seite neu (Strg+F5). Das übliche Zahlenfeld von Home Assistant funktioniert weiterhin.

## In Automationen

Verwende `number.set_value` für die Timer-Entität: 1 bis 240 Minuten starten den Timer, 0 bricht ihn ab. `sensor.haube_timer_ende` enthält die Uhrzeit, zu der der Motor stoppt, und ist ohne Timer unbekannt. Schalte zuerst den Motor ein und stelle dann den Timer:

```yaml
alias: Haube zwanzig Minuten einschalten
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.haube
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.haube_timer
    data:
      value: 20
```
