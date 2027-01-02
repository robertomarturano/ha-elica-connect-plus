# Automatisations

![](../images/flags/gb.svg) [English](automations.md) · ![](../images/flags/it.svg) [Italiano](automations.it.md) · ![](../images/flags/de.svg) [Deutsch](automations.de.md) · ![](../images/flags/es.svg) [Español](automations.es.md) · ![](../images/flags/nl.svg) [Nederlands](automations.nl.md) · ![](../images/flags/pt.svg) [Português](automations.pt.md)

Voici treize exemples à copier-coller, un par bloc. Pour les ajouter, ouvrez *Paramètres → Automatisations et scènes → Créer une automatisation → Créer une nouvelle automatisation → ⋮ → Modifier en YAML*.

<!-- index:start -->
**Sommaire**

1. [Avant de commencer](#avant-de-commencer)
2. [Valeurs utilisables](#valeurs-utilisables)
3. [Cuisson](#cuisson)
   1. [Démarrer la hotte pendant la cuisson](#démarrer-la-hotte-pendant-la-cuisson)
   2. [Suivre la plaque](#suivre-la-plaque)
   3. [Arrêter après la cuisson](#arrêter-après-la-cuisson)
   4. [Dix minutes de plus, avec la minuterie de la hotte](#dix-minutes-de-plus-avec-la-minuterie-de-la-hotte)
4. [Air](#air)
   1. [Passer en mode automatique quand l'air se dégrade](#passer-en-mode-automatique-quand-lair-se-dégrade)
   2. [Notification quand l'air reste très mauvais](#notification-quand-lair-reste-très-mauvais)
5. [Éclairage](#éclairage)
   1. [Allumer l'éclairage avec le ventilateur](#allumer-léclairage-avec-le-ventilateur)
   2. [Veilleuse la nuit](#veilleuse-la-nuit)
6. [Filtre](#filtre)
   1. [Rappel pour laver le filtre](#rappel-pour-laver-le-filtre)
7. [Sécurité et défauts](#sécurité-et-défauts)
   1. [Hotte restée allumée](#hotte-restée-allumée)
   2. [Tout éteindre quand il n'y a personne](#tout-éteindre-quand-il-ny-a-personne)
   3. [Hotte hors ligne](#hotte-hors-ligne)
   4. [Défaut](#défaut)
8. [Bon à savoir](#bon-à-savoir)
<!-- index:end -->

## Avant de commencer

Les exemples utilisent une hotte nommée « Hotte » et un Home Assistant en français. Vos ID sont différents ; vous les trouverez sur la page de l'appareil. Si l'intégration a été installée avant la version 2.0, l'ID du ventilateur se termine par `_ventilateur`.

| Dans les exemples | Ce que c'est | D'où cela vient |
|---|---|---|
| `fan.hotte` | la hotte : vitesses et mode automatique | toujours présent |
| `light.hotte_eclairage` | éclairage principal | toujours présent |
| `number.hotte_minuterie` | nombre de minutes avant l'arrêt de la hotte | hottes équipées de la minuterie |
| `sensor.hotte_qualite_de_l_air` | qualité de l'air, sous forme de mot | hottes équipées du capteur |
| `sensor.hotte_filtre` | efficacité du filtre à graisse ; 100 signifie propre | toujours présent |
| `binary_sensor.hotte_connexion` | indique si la hotte est connectée au cloud | toujours présent |
| `sensor.hotte_code_de_defaut` | code de défaut ; 0 signifie aucun défaut | désactivé par défaut, à activer |
| `sensor.induction_hob_power` | puissance de la plaque de cuisson, en watts | votre propre capteur |
| `binary_sensor.kitchen_motion` | mouvement dans la cuisine | votre propre capteur |
| `notify.mobile_app_your_phone` | notifications sur le téléphone | l'application Home Assistant |

## Valeurs utilisables

| Fonction | Valeurs |
|---|---|
| Vitesses prédéfinies | `low`, `medium`, `high`, `intensive`, `boost` ; `auto` si la hotte dispose du mode automatique. Les hottes à quatre vitesses n'ont pas `intensive` |
| Pourcentage | 20, 40, 60, 80, 100 ; avec quatre vitesses, 25, 50, 75, 100. Les autres valeurs sont arrondies à la vitesse supérieure |
| Teintes de l'éclairage | `very_warm`, `warm`, `neutral`, `cool`, `very_cool`, ou une température de couleur de 2700 à 6500 K |
| Qualité de l'air | `excellent`, `good`, `fair`, `poor`, `very_poor` ; l'attribut `level` va de 1 à 5 |
| Minuterie | minutes de 0 à 240 ; 0 annule |

## Cuisson

### Démarrer la hotte pendant la cuisson

```yaml
alias: Hotte - démarrer pendant la cuisson
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    above: 300
    for: "00:00:30"
conditions:
  - condition: state
    entity_id: fan.hotte
    state: "off"
actions:
  - action: fan.set_percentage
    target:
      entity_id: fan.hotte
    data:
      percentage: 40
```

### Suivre la plaque

La hotte passe à la vitesse maximale lorsque la plaque chauffe fort, puis revient à la vitesse moyenne quand la puissance baisse.

```yaml
alias: Hotte - suivre la plaque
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
    entity_id: fan.hotte
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hotte
    data:
      preset_mode: "{{ 'boost' if trigger.id == 'strong' else 'medium' }}"
```

### Arrêter après la cuisson

```yaml
alias: Hotte - arrêter après la cuisson
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:10:00"
conditions:
  - condition: state
    entity_id: fan.hotte
    state: "on"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.hotte
```

### Dix minutes de plus, avec la minuterie de la hotte

La minuterie ne dépend pas de Home Assistant : elle continue même si Home Assistant redémarre entre-temps. Ne l'utilisez pas en même temps que l'exemple précédent. Le moteur doit déjà tourner lorsque vous réglez la minuterie : consultez [Minuterie](timer.fr.md).

```yaml
alias: Hotte - dix minutes de plus après la cuisson
triggers:
  - trigger: numeric_state
    entity_id: sensor.induction_hob_power
    below: 50
    for: "00:01:00"
conditions:
  - condition: state
    entity_id: fan.hotte
    state: "on"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hotte
    data:
      preset_mode: medium
  - action: number.set_value
    target:
      entity_id: number.hotte_minuterie
    data:
      value: 10
```

## Air

### Passer en mode automatique quand l'air se dégrade

La hotte doit disposer du mode automatique. Beaucoup de hottes ne communiquent la qualité de l'air que pendant qu'elles la mesurent. Quand le ventilateur est arrêté, la valeur peut donc être inconnue et cette automatisation ne se déclenche pas.

```yaml
alias: Hotte - mode automatique si l'air est mauvais
triggers:
  - trigger: state
    entity_id: sensor.hotte_qualite_de_l_air
    to:
      - poor
      - very_poor
    for: "00:02:00"
conditions:
  - condition: state
    entity_id: fan.hotte
    state: "off"
actions:
  - action: fan.set_preset_mode
    target:
      entity_id: fan.hotte
    data:
      preset_mode: auto
```

### Notification quand l'air reste très mauvais

La qualité de l'air est exprimée par un mot. Pour la comparer à un nombre, utilisez l'attribut `level`.

```yaml
alias: Hotte - l'air reste très mauvais
triggers:
  - trigger: numeric_state
    entity_id: sensor.hotte_qualite_de_l_air
    attribute: level
    above: 4
    for: "00:10:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hotte
      message: L'air de la cuisine est très mauvais depuis dix minutes. Ouvrez une fenêtre.
```

## Éclairage

### Allumer l'éclairage avec le ventilateur

```yaml
alias: Hotte - éclairage avec le ventilateur
triggers:
  - trigger: state
    entity_id: fan.hotte
    from: "off"
    to: "on"
    id: started
  - trigger: state
    entity_id: fan.hotte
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
          entity_id: light.hotte_eclairage
        data:
          brightness_pct: 100
          effect: neutral
    else:
      - action: light.turn_off
        target:
          entity_id: light.hotte_eclairage
```

### Veilleuse la nuit

```yaml
alias: Hotte - veilleuse la nuit
triggers:
  - trigger: state
    entity_id: binary_sensor.kitchen_motion
    to: "on"
conditions:
  - condition: time
    after: "23:00:00"
    before: "06:30:00"
  - condition: state
    entity_id: light.hotte_eclairage
    state: "off"
actions:
  - action: light.turn_on
    target:
      entity_id: light.hotte_eclairage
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
      entity_id: light.hotte_eclairage
```

## Filtre

### Rappel pour laver le filtre

Le rappel est envoyé chaque samedi, uniquement tant que le filtre a besoin d'être lavé. Après le lavage, réinitialisez le filtre dans l'application Elica ou avec la télécommande.

```yaml
alias: Hotte - laver le filtre
triggers:
  - trigger: time
    at: "10:00:00"
conditions:
  - condition: time
    weekday:
      - sat
  - condition: numeric_state
    entity_id: sensor.hotte_filtre
    below: 20
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hotte
      message: "Le filtre à graisse est à {{ states('sensor.hotte_filtre') }} pour cent : il faut le laver."
```

## Sécurité et défauts

### Hotte restée allumée

```yaml
alias: Hotte - restée allumée
triggers:
  - trigger: state
    entity_id: fan.hotte
    to: "on"
    for: "02:00:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hotte
      message: La hotte est allumée depuis deux heures.
```

### Tout éteindre quand il n'y a personne

```yaml
alias: Hotte - éteindre quand il n'y a personne
triggers:
  - trigger: numeric_state
    entity_id: zone.home
    below: 1
    for: "00:05:00"
actions:
  - action: fan.turn_off
    target:
      entity_id: fan.hotte
  - action: light.turn_off
    target:
      entity_id: light.hotte_eclairage
```

### Hotte hors ligne

Le capteur de connexion permet de distinguer deux cas : soit la hotte est déconnectée, soit le cloud ne répond pas.

```yaml
alias: Hotte - hors ligne
triggers:
  - trigger: state
    entity_id: fan.hotte
    to: unavailable
    for: "00:15:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hotte
      message: >-
        {% if is_state('binary_sensor.hotte_connexion', 'off') %}La hotte a perdu la connexion Wi-Fi ou n'est plus alimentée.
        {% else %}Le cloud Elica ne répond pas.{% endif %}
```

### Défaut

La signification des codes n'est pas publiée : consultez l'afficheur de la hotte ou l'application.

```yaml
alias: Hotte - défaut
triggers:
  - trigger: numeric_state
    entity_id: sensor.hotte_code_de_defaut
    above: 0
    for: "00:01:00"
actions:
  - action: notify.mobile_app_your_phone
    data:
      title: Hotte
      message: "La hotte signale le code de défaut {{ states('sensor.hotte_code_de_defaut') }}."
```

## Bon à savoir

- **Cheminées et chaudières.** Dans une pièce équipée d'une cheminée, d'un poêle ou d'une chaudière à gaz, une hotte qui évacue l'air vers l'extérieur peut faire refluer dans la pièce les gaz de combustion, qui sont toxiques. Dans ce cas, n'automatisez son démarrage que si l'automatisation vérifie d'abord qu'une fenêtre est ouverte.
- **Hotte hors ligne.** Tant que les entités sont indisponibles, Home Assistant ignore les commandes sans signaler d'erreur. Lorsque la hotte redevient disponible, cela compte aussi comme un changement d'état : utilisez `from` et `to` pour éviter un déclenchement intempestif, comme dans l'exemple de l'éclairage.
- **Commandes rapprochées.** Elles sont transmises à la hotte une par une, dans l'ordre.
- **Les vitesses intensives ne durent pas.** La hotte repasse automatiquement à une vitesse inférieure après quelques minutes : `sensor.hotte_duree_de_la_vitesse_intensive` indique le nombre de minutes restantes.
- **Télécommande et application.** Elles modifient les mêmes entités : une automatisation ne peut pas savoir d'où vient la commande.
