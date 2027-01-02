# Timer

![](../images/flags/it.svg) [Italiano](timer.it.md) · ![](../images/flags/de.svg) [Deutsch](timer.de.md) · ![](../images/flags/es.svg) [Español](timer.es.md) · ![](../images/flags/fr.svg) [Français](timer.fr.md) · ![](../images/flags/nl.svg) [Nederlands](timer.nl.md) · ![](../images/flags/pt.svg) [Português](timer.pt.md)

The timer switches the motor of the hood off. Home Assistant does not run it, so it goes on even if Home Assistant is restarted in the meantime. It has been tried only on an Illusion.

**Do not rely only on the timer when you leave the house.** If the hood is disconnected from the network when the timer ends, the motor may stop late, or not stop at all.

## The timer window

Open the timer entity from the page of the hood or from a dashboard. Choose hours and minutes, or a quick duration (10, 20 or 30 minutes, 1 or 2 hours), then press **Start**. **Stop timer** cancels it. To choose another duration, stop the timer and start it again.

- **The motor must be on.** If the timer is set with the motor off, the hood clears it as soon as the motor starts: for this reason Home Assistant refuses it and says so.
- **A new speed clears the timer.** If you change the speed from Home Assistant, or choose the automatic mode, the timer is set again with the minutes left. If this fails, a notification tells you. After a change from the app or the remote control, set it again yourself.
- The window counts down every second. The hood reports only whole minutes: the time shown is corrected at each of its messages, and the motor can stop up to a minute earlier than the duration chosen.
- After **Start** or **Stop timer** you may read “Waiting for confirmation…”. If the hood does not confirm the timer, the window and a notification of Home Assistant tell you.
- If the window does not open, load the page again (Ctrl+F5). The usual number of Home Assistant keeps working.

## In automations

Use `number.set_value` on the timer entity: from 1 to 240 minutes to start it, 0 to cancel it. `sensor.hood_timer_end` holds the time at which the motor stops, and is unknown without a timer. First turn the motor on, then set the timer:

```yaml
alias: Hood on for twenty minutes
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hood
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.hood_timer
    data:
      value: 20
```
