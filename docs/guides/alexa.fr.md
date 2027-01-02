# Alexa

![](../images/flags/gb.svg) [English](alexa.md) · ![](../images/flags/it.svg) [Italiano](alexa.it.md) · ![](../images/flags/de.svg) [Deutsch](alexa.de.md) · ![](../images/flags/es.svg) [Español](alexa.es.md) · ![](../images/flags/nl.svg) [Nederlands](alexa.nl.md) · ![](../images/flags/pt.svg) [Português](alexa.pt.md)

Cette page explique comment commander la hotte à la voix et comment diffuser des annonces sur un Echo. Rien de tout cela ne fait partie de l'intégration : il s'agit de la configuration de votre Home Assistant.

<!-- index:start -->
**Sommaire**

1. [Ce qu'il faut](#ce-quil-faut)
2. [Exposer la hotte](#exposer-la-hotte)
   1. [Nom](#nom)
   2. [Avec la skill configurée manuellement](#avec-la-skill-configurée-manuellement)
3. [Ce que vous pouvez dire](#ce-que-vous-pouvez-dire)
4. [Vitesses prédéfinies, teintes et minuterie](#vitesses-prédéfinies-teintes-et-minuterie)
5. [Annonces vocales](#annonces-vocales)
   1. [Filtre à laver](#filtre-à-laver)
   2. [Hotte restée allumée](#hotte-restée-allumée)
6. [Si quelque chose ne fonctionne pas](#si-quelque-chose-ne-fonctionne-pas)
<!-- index:end -->

## Ce qu'il faut

| Pour | Il faut |
|---|---|
| Commander la hotte | la skill Alexa de Home Assistant, soit avec Home Assistant Link, l'abonnement autrefois appelé Cloud, soit [configurée manuellement](https://www.home-assistant.io/integrations/alexa.smart_home/) |
| Entendre des annonces sur un Echo | une intégration capable de le faire parler. Les exemples utilisent *Alexa Media Player*, disponible dans HACS |

## Exposer la hotte

1. Allez dans *Paramètres → Assistants vocaux* et activez **Alexa**
2. Dans *Exposer*, ajoutez `fan.hotte` et les éclairages
3. Dans l'application Alexa, associez la skill *Home Assistant*, puis dites « Alexa, recherche mes appareils »

N'exposez ni les capteurs ni la minuterie : ils encombrent la liste et sont peu utiles à la voix.

### Nom

Alexa utilise un seul nom par entité. Le ventilateur porte le nom de la hotte : si Alexa le confond avec autre chose, donnez-lui un autre nom dans *Exposer*, puis relancez la recherche des appareils.

### Avec la skill configurée manuellement

```yaml
alexa:
  smart_home:
    locale: fr-FR
    filter:
      include_entities:
        - fan.hotte
        - light.hotte_eclairage
        - light.hotte_eclairage_d_ambiance
        - script.hood_boost
    entity_config:
      fan.hotte:
        name: Hotte
```

`locale` correspond à la langue de votre Echo : sans cette ligne, Home Assistant utilise `en-US`, c'est-à-dire l'anglais américain. Avec ce filtre dans le fichier, les choix faits dans l'interface ne sont plus pris en compte.

## Ce que vous pouvez dire

| Phrase | Effet |
|---|---|
| « Alexa, allume la hotte » | vitesse la plus faible |
| « Alexa, éteins la hotte » | le moteur s'arrête, l'éclairage ne change pas |
| « Alexa, règle la hotte à 60 pour cent » | troisième vitesse |
| « Alexa, allume l'éclairage de la hotte » | dernière luminosité utilisée ou luminosité maximale |
| « Alexa, règle l'éclairage de la hotte à 30 pour cent » | luminosité |
| « Alexa, règle l'éclairage de la hotte sur blanc chaud » | teinte, sur les hottes à blanc réglable |

## Vitesses prédéfinies, teintes et minuterie

Alexa ne connaît ni les vitesses prédéfinies du ventilateur, ni les teintes de l'éclairage, ni la minuterie. Écrivez un script pour chacune, exposez-le et dites « Alexa, allume la hotte au maximum ». Le script de la minuterie ne fonctionne que si le moteur tourne déjà : consultez [Minuterie](timer.fr.md).

```yaml
script:
  hood_boost:
    alias: Hotte au maximum
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.hotte
        data:
          preset_mode: boost
  hood_automatic:
    alias: Hotte en mode automatique
    sequence:
      - action: fan.set_preset_mode
        target:
          entity_id: fan.hotte
        data:
          preset_mode: auto
  hood_warm_light:
    alias: Hotte en blanc chaud
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.hotte_eclairage
        data:
          effect: very_warm
  hood_cold_light:
    alias: Hotte en blanc froid
    sequence:
      - action: light.turn_on
        target:
          entity_id: light.hotte_eclairage
        data:
          effect: very_cool
  hood_timer:
    alias: Hotte pendant dix minutes
    sequence:
      - action: number.set_value
        target:
          entity_id: number.hotte_minuterie
        data:
          value: 10
```

Un script peut aussi servir dans une routine de l'application Alexa, par exemple avec une phrase de votre choix.

## Annonces vocales

Dans ces exemples, `notify.alexa_media_kitchen` est un Echo nommé « Kitchen ». Toute [automatisation](automations.fr.md) qui envoie une notification peut aussi diffuser une annonce : il suffit de remplacer sa dernière action.

### Filtre à laver

```yaml
alias: Hotte - annoncer que le filtre doit être lavé
triggers:
  - trigger: numeric_state
    entity_id: sensor.hotte_filtre
    below: 20
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: "Le filtre à graisse est à {{ states('sensor.hotte_filtre') }} pour cent : il faut le laver."
      data:
        type: announce
```

### Hotte restée allumée

Cette annonce n'est diffusée qu'en journée.

```yaml
alias: Hotte - restée allumée
triggers:
  - trigger: state
    entity_id: fan.hotte
    to: "on"
    for: "02:00:00"
conditions:
  - condition: time
    after: "07:00:00"
    before: "22:00:00"
actions:
  - action: notify.alexa_media_kitchen
    data:
      message: La hotte est allumée depuis deux heures.
      data:
        type: announce
```

## Si quelque chose ne fonctionne pas

| Problème | Que faire |
|---|---|
| Alexa ne trouve pas la hotte | vérifiez qu'elle est exposée, puis relancez la recherche des appareils |
| « L'appareil ne répond pas » | la hotte ou le cloud Elica est hors ligne : consultez `binary_sensor.hotte_connexion` |
| Alexa répond avec un autre appareil | deux noms se ressemblent : changez celui de la hotte |
| L'ancien nom fonctionne encore, mais pas le nouveau | relancez la recherche et supprimez l'ancien appareil dans l'application Alexa |
| Le pourcentage n'est pas celui demandé | la hotte passe à la vitesse immédiatement supérieure : il y en a une tous les 20 pour cent, ou tous les 25 pour cent sur les modèles à quatre vitesses |
| L'Echo ne parle pas | exécutez uniquement cette action depuis l'éditeur d'automatisation ; vérifiez le volume et assurez-vous que le mode « Ne pas déranger » est désactivé |
