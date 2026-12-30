# Minuterie

🇬🇧 [English](timer.md) · 🇮🇹 [Italiano](timer.it.md) · 🇩🇪 [Deutsch](timer.de.md) · 🇪🇸 [Español](timer.es.md) · 🇳🇱 [Nederlands](timer.nl.md) · 🇵🇹 [Português](timer.pt.md)

La minuterie arrête le moteur de la hotte. C'est la hotte qui la gère : elle fonctionne donc même si Home Assistant redémarre entre-temps. Elle n'a été essayée que sur une Illusion.

## La fenêtre de la minuterie

Ouvrez l'entité de la minuterie depuis la page de la hotte ou un tableau de bord. Choisissez les heures et les minutes, ou une durée rapide (10, 20 ou 30 minutes, 1 ou 2 heures), puis appuyez sur **Démarrer**. **Arrêter la minuterie** l'annule. Pour choisir une autre durée, arrêtez la minuterie et démarrez-la de nouveau.

- **Le moteur doit être allumé.** Si vous réglez la minuterie moteur éteint, la hotte l'annule dès que le moteur démarre : c'est pourquoi Home Assistant la refuse et vous le signale.
- La fenêtre décompte chaque seconde. La hotte ne communique que des minutes entières : le temps affiché est corrigé à chacun de ses messages, et le moteur peut s'arrêter jusqu'à une minute avant la durée choisie.
- Après **Démarrer** ou **Arrêter la minuterie**, « En attente de confirmation… » peut s'afficher. Si la hotte ne confirme pas la minuterie, la fenêtre et une notification de Home Assistant vous le signalent.
- Si la fenêtre ne s'ouvre pas, rechargez la page (Ctrl+F5). Le contrôle numérique habituel de Home Assistant continue de fonctionner.

## Dans les automatisations

Utilisez `number.set_value` sur l'entité de la minuterie : de 1 à 240 minutes pour la démarrer, 0 pour l'annuler. `sensor.hotte_fin_de_la_minuterie` contient l'heure à laquelle le moteur s'arrête, et est inconnu sans minuterie. Allumez d'abord le moteur, puis réglez la minuterie :

```yaml
alias: Hotte allumée pendant vingt minutes
sequence:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hotte
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.hotte_minuterie
    data:
      value: 20
```
