# Elica Connect Plus

Intégration Home Assistant pour les hottes **Elica Connect** d'[Elica](https://www.elica.com), c'est-à-dire celles que l'on commande avec l'application Elica Connect. Elle passe par le cloud Elica, au moyen de sa propre bibliothèque.

![](docs/images/flags/gb.svg) [English](README.md) · ![](docs/images/flags/it.svg) [Italiano](README.it.md) · ![](docs/images/flags/de.svg) [Deutsch](README.de.md) · ![](docs/images/flags/es.svg) [Español](README.es.md) · ![](docs/images/flags/nl.svg) [Nederlands](README.nl.md) · ![](docs/images/flags/pt.svg) [Português](README.pt.md)

> Testée sur : **Elica Illusion** (modèle 7, code produit PRF0172645B). La page [Compatibilité](docs/guides/compatibility.fr.md) indique ce qui a été vérifié avec cette version et ce qui ne l'a pas été.

<!-- index:start -->
**Sommaire**

1. [Versions de Home Assistant](#versions-de-home-assistant)
2. [Ce que vous pouvez faire](#ce-que-vous-pouvez-faire)
3. [Entités](#entités)
4. [Comment les données sont mises à jour](#comment-les-données-sont-mises-à-jour)
5. [Hottes](#hottes)
6. [Installation](#installation)
7. [Suppression](#suppression)
8. [Mise à jour depuis la 1.0](#mise-à-jour-depuis-la-10)
9. [Options](#options)
10. [Limites](#limites)
11. [Si quelque chose ne fonctionne pas](#si-quelque-chose-ne-fonctionne-pas)
12. [Guides](#guides)
13. [Développement](#développement)
14. [Licence](#licence)
15. [Remerciements](#remerciements)
16. [Avertissement](#avertissement)
<!-- index:end -->

## Versions de Home Assistant

| Version | Home Assistant |
|---|---|
| Minimale | **2026.7.0** |
| Testée jusqu'à la | **2026.12** |

Chaque version de l'intégration est testée avec toutes les versions mensuelles de Home Assistant comprises entre ces deux-là.

## Ce que vous pouvez faire

- Démarrer la hotte quand la plaque de cuisson est allumée et augmenter la vitesse quand l'air se dégrade
- L'arrêter automatiquement quelques minutes après la cuisson
- Recevoir une notification quand le filtre à graisse doit être lavé
- Utiliser l'éclairage de la hotte comme veilleuse le soir

## Entités

- **Ventilateur**, qui porte le nom de la hotte — vitesses prédéfinies (faible, moyenne, élevée, intensive, boost) et mode automatique
- **Éclairage** — luminosité, blanc réglable et cinq teintes nommées
- **Éclairage d'ambiance** — second éclairage, si la hotte en a un
- **Luminosité de l'éclairage** — pourcentage tant que l'éclairage est allumé ; lorsqu'il est éteint, la valeur est inconnue
- **Teinte de l'éclairage** — tant que l'éclairage est allumé, nom et température en kelvins, par exemple *Chaude (3650 K)* ; uniquement avec le blanc réglable
- **Minuterie** — nombre de minutes avant l'arrêt de la hotte
- **Fin de la minuterie** — heure à laquelle la minuterie arrête le moteur
- **Filtre** — efficacité du filtre à graisse
- **Qualité de l'air** — d'excellente à très mauvaise, uniquement pendant que la hotte la mesure
- **Durée de la vitesse intensive** — nombre de minutes avant que la hotte repasse d'une vitesse intensive à une vitesse inférieure
- **Vitesse** — nom de la vitesse, entité facultative pour les tableaux de bord et les annonces vocales
- **Connexion** — indique si la hotte est connectée au cloud ; après 5 minutes sans liaison, l'état passe à *Déconnecté* et les autres entités, sauf le filtre, deviennent indisponibles
- **Filtre à charbon, code de défaut** — entités de diagnostic, désactivées par défaut
- **Mise à jour d'Elica Connect Plus** — signale une nouvelle version si vous avez copié les fichiers à la main ; avec le Marketplace ou HACS, elle n'existe pas

L'état est mis à jour en temps réel. L'effet d'une commande s'affiche aussitôt ; si le cloud la refuse, l'état précédent est rétabli et un message explique pourquoi.

## Comment les données sont mises à jour

Le cloud Elica transmet les changements généralement en une vingtaine de secondes, parfois plus tard. L'intégration effectue aussi une lecture complète toutes les 5 minutes, ou toutes les 30 secondes lorsque les mises à jour en temps réel ne sont pas disponibles.

## Hottes

Lors d'une nouvelle installation, les fonctions des modèles 1 à 9 sont reconnues automatiquement. Seul le modèle 7 a été vérifié sur une vraie hotte ; pour les autres, l'intégration s'appuie sur la description du fabricant. Avec toute autre hotte, le ventilateur, l'éclairage et le filtre fonctionnent ; les autres fonctions s'activent avec les codes que vous trouverez en suivant [DISCOVERY.fr.md](custom_components/elica_connect_plus/DISCOVERY.fr.md).

Le purificateur d'air Snap, qui utilise d'autres codes, et les hottes qui ne fonctionnent pas avec l'application Elica Connect ne sont pas pris en charge.

## Installation

Avant de commencer, installez l'application Elica Connect, créez un compte et ajoutez-y la hotte. Celle-ci doit déjà fonctionner dans l'application.

Il se peut que Home Assistant détecte automatiquement la hotte sur le réseau domestique et la propose dans *Paramètres → Appareils et services*. Il ne vous reste alors qu'à saisir les identifiants du compte. Cela fonctionne pour la première hotte, si son nom sur le réseau commence par `elccore`, comme celui de l'Illusion.

1. À partir de Home Assistant 2026.11 : ouvrez *Paramètres → Marketplace → Ajouter grâce à un lien* et saisissez `https://github.com/robertomarturano/ha-elica-connect-plus`. Avant la version 2026.11 : ouvrez HACS → ⋮ → *Dépôts personnalisés* et ajoutez la même adresse comme **Intégration**
2. Installez **Elica Connect Plus**, redémarrez Home Assistant et rechargez la page
3. *Paramètres → Appareils et services → Ajouter une intégration* : choisissez **Elica Connect Plus**
4. **Adresse e-mail** : celle que vous utilisez dans l'application Elica Connect
5. **Mot de passe** : celui du même compte
6. **Hotte** : demandée uniquement si plusieurs hottes sont associées au compte ; ajoutez les autres une par une

[![Ajouter l'intégration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Sans Marketplace ni HACS, copiez `custom_components/elica_connect_plus` dans le dossier `custom_components` et redémarrez Home Assistant.

**Pourquoi un compte GitHub :** cette intégration s'ajoute à partir de son adresse ; Home Assistant demande donc à GitHub s'il existe une nouvelle version. Vous connectez votre compte gratuit une seule fois, et Home Assistant ne lit que des informations publiques. Si vous le déconnectez, l'intégration continue de fonctionner, mais vous ne recevez plus les notifications de mise à jour. Si vous copiez les fichiers à la main, aucun compte n'est nécessaire : l'intégration cherche elle-même une nouvelle version une fois par jour et chaque fois que vous recherchez des mises à jour, et vous pouvez désactiver cette vérification dans les [options](#options).

## Suppression

Supprimez l'entrée dans *Paramètres → Appareils et services*, puis l'intégration dans le Marketplace ou dans HACS, ou le dossier si vous l'avez copié à la main, et redémarrez Home Assistant. Il ne reste rien à nettoyer dans l'application ni sur la hotte.

## Mise à jour depuis la 1.0

**La version 1.0.0 sera retirée à la publication de la 2.0.0.** Il ne sera plus possible de la télécharger. Là où elle est déjà installée, elle continuera de fonctionner, mais ne recevra plus de corrections : passez à la 2.0.0 dès sa sortie.

Les entités et leurs ID ne changent pas ; le ventilateur porte maintenant le nom de la hotte. Sur les installations existantes, la reconnaissance d'après le modèle est désactivée ; vous pouvez l'activer dans les options. Les changements concernant les pourcentages du ventilateur sont décrits dans les [notes de version](docs/releases/2.0.0-beta.13.md) (en anglais).

## Options

Les options se trouvent dans *Paramètres → Appareils et services → Elica Connect Plus → Configurer*, réparties en six pages. Chaque page n'enregistre que ses propres options.

### Fonctions de la hotte

| Option | À quoi elle sert |
|---|---|
| Reconnaître les fonctions d'après le modèle | Utilise les vitesses et les fonctions prévues pour le modèle. De nouvelles entités peuvent apparaître et, sur les hottes à quatre vitesses, les pourcentages changent. Seul le modèle 7 (Illusion) a été vérifié. |
| Ajouter un capteur indiquant le nom de la vitesse | Utile pour les tableaux de bord et les annonces vocales. |

### Codes des fonctions

| Option | À quoi elle sert |
|---|---|
| Code de la qualité de l'air | Illusion : 112. |
| Valeur du code 64 en mode automatique | Ajoute le préréglage « Auto » au ventilateur. Illusion : 16. |
| Code de la teinte de l'éclairage | Permet de régler le blanc de l'éclairage principal, du plus chaud au plus froid. Illusion : 97. |
| Code de l'éclairage d'ambiance | Ajoute un second éclairage. Illusion : 100. |
| Code de la teinte de l'éclairage d'ambiance | Uniquement si le blanc de l'éclairage d'ambiance est réglable, ce qui n'est pas le cas sur l'Illusion. |
| Code de la minuterie d'arrêt | Illusion : 432. |
| Code de la durée de la vitesse intensive | Nombre de minutes au bout desquelles la hotte repasse automatiquement d'une vitesse intensive à une vitesse inférieure. Illusion : 69. |

### Connexion

| Option | À quoi elle sert |
|---|---|
| Serveur des mises à jour en temps réel | À modifier uniquement si Elica change de serveur. |
| Port des mises à jour en temps réel | Normalement 8883, toujours chiffré. |

### Langue

| Option | À quoi elle sert |
|---|---|
| Langue de l'intégration | Langue des noms, des états et des messages. |

### Nouvelles versions de l'intégration

| Option | À quoi elle sert |
|---|---|
| Vérifier les mises à jour automatiquement | Pour ceux qui ont copié les fichiers à la main : une fois par jour, et chaque fois que vous recherchez des mises à jour, Home Assistant demande à GitHub s'il existe une nouvelle version et l'affiche dans Paramètres → Système → Mises à jour. Rien n'est téléchargé ni installé. Avec le Marketplace ou HACS, qui préviennent déjà, cette option ne fait rien. |

### Assistance et discovery

Avec *Signaler un problème*, vous décrivez ce qui s'est passé, vous lisez et téléchargez un fichier contenant les données techniques, puis vous ouvrez sur GitHub le signalement déjà rempli. L'intégration n'envoie rien : c'est vous qui joignez le fichier et envoyez le signalement avec votre compte GitHub.

| Option | À quoi elle sert |
|---|---|
| Recherche des codes : les inscrire dans le journal | Chaque changement est inscrit dans le journal avec le préfixe 🔍 DISCOVERY. Désactivez cette option dès que vous avez terminé, car le journal grossit vite. |

## Limites

La hotte ne peut pas être commandée localement : sans internet ou sans le cloud Elica, il est impossible de connaître son état ou de la commander. La réinitialisation des filtres, les programmes prédéfinis de l'application et les statistiques ne sont pas disponibles. L'intégration et l'application Elica se connectent au cloud avec le même utilisateur : chacune pourrait interrompre un instant les mises à jour en temps réel de l'autre. Cela n'a toutefois pas été observé.

## Si quelque chose ne fonctionne pas

- **Les entités sont indisponibles.** Depuis 5 minutes, le cloud Elica ne répond pas ou la hotte n'y est plus connectée : consultez le capteur de connexion. Vérifiez que l'application fonctionne, puis patientez ; l'intégration réessaie automatiquement.
- **Home Assistant vous demande de vous reconnecter.** Le mot de passe a changé. Saisissez le nouveau dans la demande de reconnexion, ou utilisez *Reconfigurer*.
- **Le capteur de connexion indique *Déconnecté*.** La hotte n'est plus connectée au cloud. Vérifiez sa connexion Wi-Fi ; si elle ne se rétablit pas, coupez l'alimentation électrique de la hotte pendant une minute.
- **Après une commande, la hotte revient à son état précédent.** Le cloud l'a refusée ou la hotte ne l'a pas exécutée. En cas de refus, un message d'erreur en explique la raison. Sinon, Home Assistant affiche la valeur choisie jusqu'à ce que la hotte communique son état, pendant trois minutes et demie au maximum ; si la commande s'est perdue ou si la hotte n'a pas pu le signaler, l'état précédent réapparaît et une notification de Home Assistant vous prévient ; elle disparaît si la confirmation arrive plus tard. Si la hotte est en train de se reconnecter au cloud, la commande l'attend pendant 30 secondes au maximum ; si le cloud la refuse parce qu'il ne parvient pas à joindre la hotte, elle est renvoyée une seule fois au retour de la hotte. Une commande acceptée par le cloud n'est jamais répétée.
- **La qualité de l'air est inconnue.** La hotte ne la communique que pendant qu'elle la mesure, en général en mode automatique.
- **Le problème persiste.** Signalez-le dans *Paramètres → Appareils et services → Elica Connect Plus → Configurer → Assistance et discovery → Signaler un problème*.

## Guides

- [Tous les documents](docs/README.fr.md)
- [Automatisations](docs/guides/automations.fr.md)
- [Tableau de bord](docs/guides/dashboard.fr.md)
- [Alexa](docs/guides/alexa.fr.md)
- [Minuterie](docs/guides/timer.fr.md)
- [Compatibilité](docs/guides/compatibility.fr.md)
- [Problèmes connus](docs/releases/known-bugs.md)

## Développement

Les pull requests sont à ouvrir sur la branche `beta` : voir [CONTRIBUTING.md](CONTRIBUTING.md). GitHub exécute HACS, Hassfest et Ruff ; le mainteneur exécute les tests complets avant chaque publication.

## Licence

Utilisation gratuite à des fins non commerciales, y compris pour la modifier et la partager, selon la [PolyForm Noncommercial License 1.0.0](LICENSE). L'utilisation commerciale nécessite l'autorisation écrite de l'auteur, Roberto Marturano.

## Remerciements

Aux auteurs de [paho-mqtt](https://github.com/eclipse-paho/paho.mqtt.python) (licence EPL 2.0 ou BSD à 3 clauses), la bibliothèque avec laquelle cette intégration reçoit les mises à jour en temps réel. C'est un projet distinct : les problèmes de cette intégration se signalent ici, pas là-bas.

## Avertissement

**Elica Connect Plus est un projet personnel et non officiel. Il n'est ni affilié à Elica S.p.A., ni autorisé ou approuvé par elle**, ni par Home Assistant. Les noms et logos cités appartiennent à leurs propriétaires respectifs. L'intégration utilise une interface qu'Elica ne documente pas publiquement : elle peut changer ou cesser de fonctionner à tout moment.

Le logiciel est fourni « tel quel », sans garantie. Dans toute la mesure permise par la loi, l'auteur et les contributeurs ne répondent pas des dommages résultant de son utilisation.

Le texte complet se trouve dans [DISCLAIMER.md](DISCLAIMER.md), en sept langues.
