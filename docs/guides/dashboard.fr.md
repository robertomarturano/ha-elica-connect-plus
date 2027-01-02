# Tableau de bord

![](../images/flags/gb.svg) [English](dashboard.md) · ![](../images/flags/it.svg) [Italiano](dashboard.it.md) · ![](../images/flags/de.svg) [Deutsch](dashboard.de.md) · ![](../images/flags/es.svg) [Español](dashboard.es.md) · ![](../images/flags/nl.svg) [Nederlands](dashboard.nl.md) · ![](../images/flags/pt.svg) [Português](dashboard.pt.md)

Voici des cartes pour la hotte, de la plus simple à la plus complète. Pour les ajouter, choisissez *Modifier le tableau de bord → Ajouter une carte → Manuel*, puis collez le YAML.

<!-- index:start -->
**Sommaire**

1. [Avant de commencer](#avant-de-commencer)
2. [Tout dans une seule carte](#tout-dans-une-seule-carte)
3. [Teintes de l'éclairage](#teintes-de-léclairage)
4. [Minuterie](#minuterie)
   1. [Boutons](#boutons)
   2. [Minutes restantes](#minutes-restantes)
5. [Filtre et qualité de l'air](#filtre-et-qualité-de-lair)
   1. [Jauge du filtre](#jauge-du-filtre)
   2. [Douze dernières heures](#douze-dernières-heures)
   3. [Badge en haut de la page](#badge-en-haut-de-la-page)
6. [Problèmes](#problèmes)
   1. [Avertissement quand la hotte est hors ligne](#avertissement-quand-la-hotte-est-hors-ligne)
   2. [Détails](#détails)
7. [Boutons ronds qui indiquent la vitesse active](#boutons-ronds-qui-indiquent-la-vitesse-active)
8. [Si une carte ne fonctionne pas](#si-une-carte-ne-fonctionne-pas)
<!-- index:end -->

## Avant de commencer

Les exemples utilisent une hotte nommée « Hotte » et un Home Assistant en français. Vos ID sont différents ; vous les trouverez sur la page de l'appareil. Si l'intégration a été installée avant la version 2.0, l'ID du ventilateur se termine par `_ventilateur`.

Vous pouvez choisir librement le nom des boutons, mais pas les valeurs de `preset_mode` et de `effect`, dont la liste figure dans [Automatisations](automations.fr.md#valeurs-utilisables).

## Tout dans une seule carte

Cette carte réunit les vitesses, l'éclairage, la qualité de l'air et le filtre, uniquement avec des cartes fournies par Home Assistant. Si votre hotte ne mesure pas la qualité de l'air, supprimez la tuile correspondante.

```yaml
type: vertical-stack
cards:
  - type: tile
    entity: fan.hotte
    features_position: bottom
    features:
      - type: fan-preset-modes
        style: icons
      - type: fan-speed
  - type: tile
    entity: light.hotte_eclairage
    features_position: bottom
    features:
      - type: light-brightness
      - type: light-color-temp
  - type: horizontal-stack
    cards:
      - type: tile
        entity: sensor.hotte_qualite_de_l_air
      - type: tile
        entity: sensor.hotte_filtre
```

Pour le second éclairage, copiez la tuile de l'éclairage et indiquez-y `light.hotte_eclairage_d_ambiance`. À partir de Home Assistant 2026.9, la fonction `light-effect` ajoute un menu avec les teintes.

## Teintes de l'éclairage

```yaml
type: horizontal-stack
cards:
  - type: button
    name: Très chaude
    icon: mdi:weather-sunset
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hotte_eclairage
      data:
        effect: very_warm
  - type: button
    name: Chaude
    icon: mdi:white-balance-incandescent
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hotte_eclairage
      data:
        effect: warm
  - type: button
    name: Neutre
    icon: mdi:circle-half-full
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hotte_eclairage
      data:
        effect: neutral
  - type: button
    name: Froide
    icon: mdi:snowflake-melt
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hotte_eclairage
      data:
        effect: cool
  - type: button
    name: Très froide
    icon: mdi:snowflake
    tap_action:
      action: perform-action
      perform_action: light.turn_on
      target:
        entity_id: light.hotte_eclairage
      data:
        effect: very_cool
```

## Minuterie

Le moteur doit déjà tourner. L'entité de la minuterie ouvre aussi une fenêtre avec un compte à rebours : consultez [Minuterie](timer.fr.md).

### Boutons

```yaml
type: horizontal-stack
cards:
  - type: button
    name: 5 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hotte_minuterie
      data:
        value: 5
  - type: button
    name: 10 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hotte_minuterie
      data:
        value: 10
  - type: button
    name: 20 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hotte_minuterie
      data:
        value: 20
  - type: button
    name: 30 min
    icon: mdi:timer-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hotte_minuterie
      data:
        value: 30
  - type: button
    name: Annuler
    icon: mdi:timer-off-outline
    tap_action:
      action: perform-action
      perform_action: number.set_value
      target:
        entity_id: number.hotte_minuterie
      data:
        value: 0
```

### Minutes restantes

Cette carte n'apparaît que lorsque la minuterie est en cours et permet d'ajouter ou de retirer des minutes.

```yaml
type: conditional
conditions:
  - condition: numeric_state
    entity: number.hotte_minuterie
    above: 0
card:
  type: tile
  entity: number.hotte_minuterie
  name: Minutes restantes
  features_position: bottom
  features:
    - type: numeric-input
      style: buttons
```

## Filtre et qualité de l'air

### Jauge du filtre

```yaml
type: gauge
entity: sensor.hotte_filtre
name: Filtre à graisse
min: 0
max: 100
needle: true
severity:
  green: 40
  yellow: 20
  red: 0
```

### Douze dernières heures

```yaml
type: history-graph
title: Hotte et qualité de l'air
hours_to_show: 12
entities:
  - entity: fan.hotte
  - entity: sensor.hotte_qualite_de_l_air
```

### Badge en haut de la page

Choisissez *Modifier le tableau de bord → Ajouter un badge → Manuel* et collez le YAML. Le badge n'est visible que lorsque la hotte est allumée.

```yaml
type: entity
entity: sensor.hotte_qualite_de_l_air
visibility:
  - condition: state
    entity: fan.hotte
    state: "on"
```

## Problèmes

### Avertissement quand la hotte est hors ligne

```yaml
type: conditional
conditions:
  - condition: state
    entity: binary_sensor.hotte_connexion
    state: "off"
card:
  type: markdown
  content: "La hotte est **hors ligne** : vérifiez sa connexion Wi-Fi."
```

### Détails

Certaines de ces entités sont désactivées par défaut ou n'existent que sur certaines hottes : supprimez les lignes qui ne concernent pas la vôtre.

```yaml
type: entities
title: Détails de la hotte
entities:
  - entity: binary_sensor.hotte_connexion
  - entity: sensor.hotte_duree_de_la_vitesse_intensive
  - entity: sensor.hotte_vitesse
  - entity: sensor.hotte_filtre_a_charbon
  - entity: sensor.hotte_code_de_defaut
```

## Boutons ronds qui indiquent la vitesse active

Ces boutons nécessitent *button-card*, disponible dans HACS. Voici le code d'un bouton : copiez-le dans un `horizontal-stack` autant de fois que nécessaire, puis changez le nom, l'icône et la valeur `boost` aux deux endroits où elle figure. Pour une teinte de l'éclairage, utilisez `light.hotte_eclairage`, `attributes.effect` et `light.turn_on` avec `effect`.

```yaml
type: custom:button-card
entity: fan.hotte
name: Boost
icon: mdi:weather-windy
tap_action:
  action: perform-action
  perform_action: fan.set_preset_mode
  target:
    entity_id: fan.hotte
  data:
    preset_mode: boost
state:
  - operator: template
    value: "[[[ return entity.attributes.preset_mode === 'boost' ]]]"
    styles:
      card:
        - background-color: "#ff5722"
      icon:
        - color: white
styles:
  card:
    - border-radius: 50%
    - height: 90px
    - width: 90px
  icon:
    - width: 36px
  name:
    - font-size: 11px
```

## Si une carte ne fonctionne pas

| Ce que vous voyez | Pourquoi |
|---|---|
| « Entité non trouvée » | l'ID est différent, ou l'entité est désactivée |
| Il manque une vitesse | les hottes à quatre vitesses n'ont pas `intensive` ; `auto` doit être activé dans les options ou reconnu d'après le modèle |
| Les teintes n'apparaissent pas | la hotte n'a pas de blanc réglable, ou le code correspondant n'est pas indiqué dans les options |
| La qualité de l'air est « Inconnu » | la hotte ne la mesure pas en ce moment |
| Tout est « Indisponible » | la hotte ou le cloud est hors ligne : consultez le capteur de connexion |
