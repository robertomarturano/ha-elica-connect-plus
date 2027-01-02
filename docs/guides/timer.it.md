# Timer

![](../images/flags/gb.svg) [English](timer.md) · ![](../images/flags/de.svg) [Deutsch](timer.de.md) · ![](../images/flags/es.svg) [Español](timer.es.md) · ![](../images/flags/fr.svg) [Français](timer.fr.md) · ![](../images/flags/nl.svg) [Nederlands](timer.nl.md) · ![](../images/flags/pt.svg) [Português](timer.pt.md)

Il timer spegne il motore della cappa. Non dipende da Home Assistant, quindi continua anche se nel frattempo Home Assistant viene riavviato. È stato provato solo su una Illusion.

**Non affidarti solo al timer quando esci di casa.** Se la cappa è scollegata dalla rete nel momento in cui il timer finisce, il motore potrebbe fermarsi in ritardo o non fermarsi affatto.

## La finestra del timer

Apri l'entità del timer dalla pagina della cappa o da una plancia. Scegli ore e minuti, oppure una durata rapida (10, 20 o 30 minuti, 1 o 2 ore), poi premi **Avvia**. **Ferma timer** lo annulla. Per scegliere un'altra durata, ferma il timer e avvialo di nuovo.

- **Il motore deve essere acceso.** Se imposti il timer a motore spento, la cappa lo azzera appena il motore parte: per questo Home Assistant lo rifiuta e ti avvisa.
- **Un cambio di velocità annulla il timer.** Se cambi velocità da Home Assistant, o scegli la modalità automatica, il timer viene reimpostato con i minuti rimasti. Se non è possibile, te lo dice una notifica. Dopo un cambio dall'app o dal telecomando devi reimpostarlo tu.
- La finestra conta alla rovescia ogni secondo. La cappa comunica solo minuti interi: il tempo mostrato si corregge a ogni suo messaggio e il motore può fermarsi fino a un minuto prima della durata scelta.
- Dopo **Avvia** o **Ferma timer** può comparire «In attesa di conferma…». Se la cappa non conferma il timer, te lo dicono la finestra e una notifica di Home Assistant.
- Se la finestra non si apre, ricarica la pagina (Ctrl+F5). Il normale controllo numerico di Home Assistant continua a funzionare.

## Nelle automazioni

Usa `number.set_value` sull'entità del timer: da 1 a 240 minuti per avviarlo, 0 per annullarlo. `sensor.cappa_fine_timer` contiene l'ora in cui il motore si ferma ed è sconosciuto senza un timer. Prima accendi il motore, poi imposta il timer:

```yaml
alias: Cappa accesa per venti minuti
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.cappa
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.cappa_timer
    data:
      value: 20
```
