# Elica Connect Plus

Intégration Home Assistant pour les hottes **Elica Connect** d'[Elica](https://www.elica.com), c'est-à-dire celles que l'on commande avec l'application Elica Connect. Elle passe par le cloud Elica, au moyen de sa propre bibliothèque.

🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇳🇱 [Nederlands](README.nl.md) · 🇵🇹 [Português](README.pt.md)

> Testée sur : **Elica Illusion** (modèle 7, code produit PRF0172645B). La page [Compatibilité](docs/guides/compatibility.fr.md) indique ce qui a été vérifié avec cette version et ce qui ne l'a pas été. Home Assistant 2026.1 ou ultérieur.

## Ce que vous pouvez faire

- Démarrer la hotte quand la plaque de cuisson est allumée et augmenter la vitesse quand l'air se dégrade
- L'arrêter automatiquement quelques minutes après la cuisson
- Recevoir une notification quand le filtre à graisse doit être lavé
- Utiliser l'éclairage de la hotte comme veilleuse le soir

## Entités

- **Ventilateur**, qui porte le nom de la hotte — vitesses prédéfinies (faible, moyenne, élevée, intensive, boost) et mode automatique
- **Éclairage** — luminosité, blanc réglable et cinq teintes nommées
- **Éclairage d'ambiance** — second éclairage, si la hotte en a un
- **Minuterie** — nombre de minutes avant l'arrêt de la hotte
- **Filtre** — efficacité du filtre à graisse
- **Qualité de l'air** — d'excellente à très mauvaise, uniquement pendant que la hotte la mesure
- **Durée de la vitesse intensive** — nombre de minutes avant que la hotte repasse d'une vitesse intensive à une vitesse inférieure
- **Vitesse** — nom de la vitesse, entité facultative pour les tableaux de bord et les annonces vocales
- **Connexion** — indique si la hotte est connectée au cloud ; après 5 minutes sans liaison, l'état passe à *Déconnecté* et les autres entités deviennent indisponibles
- **Filtre à charbon, code de défaut** — entités de diagnostic, désactivées par défaut

L'état est mis à jour en temps réel. L'effet d'une commande s'affiche aussitôt ; si le cloud la refuse, l'état précédent est rétabli et un message explique pourquoi.

## Comment les données sont mises à jour

Le cloud Elica transmet les changements en quelques secondes. L'intégration effectue aussi une lecture complète toutes les 5 minutes, ou toutes les 30 secondes lorsque les mises à jour en temps réel ne sont pas disponibles.

## Hottes

Lors d'une nouvelle installation, les fonctions des modèles 1 à 9 sont reconnues automatiquement. Seul le modèle 7 a été vérifié sur une vraie hotte ; pour les autres, l'intégration s'appuie sur la description du fabricant. Avec toute autre hotte, le ventilateur, l'éclairage et le filtre fonctionnent ; les autres fonctions s'activent avec les codes que vous trouverez en suivant [DISCOVERY.fr.md](custom_components/elica_connect_plus/DISCOVERY.fr.md).

Le purificateur d'air Snap, qui utilise d'autres codes, et les hottes qui ne fonctionnent pas avec l'application Elica Connect ne sont pas pris en charge.

## Installation

Avant de commencer, installez l'application Elica Connect, créez un compte et ajoutez-y la hotte. Celle-ci doit déjà fonctionner dans l'application.

Il se peut que Home Assistant détecte automatiquement la hotte sur le réseau domestique et la propose dans *Paramètres → Appareils et services*. Il ne vous reste alors qu'à saisir les identifiants du compte. Cela fonctionne pour la première hotte, si son nom sur le réseau commence par `elccore`, comme celui de l'Illusion.

1. HACS → ⋮ → *Dépôts personnalisés* : ajoutez ce dépôt comme **Intégration**
2. Installez **Elica Connect Plus** et redémarrez Home Assistant
3. *Paramètres → Appareils et services → Ajouter une intégration* : choisissez **Elica Connect Plus**
4. **Adresse e-mail** : celle que vous utilisez dans l'application Elica Connect
5. **Mot de passe** : celui du même compte
6. **Hotte** : demandée uniquement si plusieurs hottes sont associées au compte ; ajoutez les autres une par une

[![Ajouter l'intégration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=elica_connect_plus)

Sans HACS, copiez `custom_components/elica_connect_plus` dans le dossier `custom_components` et redémarrez Home Assistant.

## Suppression

Supprimez l'entrée dans *Paramètres → Appareils et services*, puis le téléchargement dans HACS, ou le dossier si vous l'avez copié à la main, et redémarrez Home Assistant. Il ne reste rien à nettoyer dans l'application ni sur la hotte.

## Mise à jour depuis la 1.0

Les entités et leurs ID ne changent pas ; le ventilateur porte maintenant le nom de la hotte. Sur les installations existantes, la reconnaissance d'après le modèle est désactivée ; vous pouvez l'activer dans les options. Les changements concernant les pourcentages du ventilateur sont décrits dans les [notes de version](docs/releases/2.0.0-beta.1.md) (en anglais).

## Options

| Option | À quoi elle sert |
|---|---|
| Reconnaître les fonctions d'après le modèle | Utilise les vitesses et les fonctions prévues pour le modèle. De nouvelles entités peuvent apparaître et, sur les hottes à quatre vitesses, les pourcentages changent. Seul le modèle 7 (Illusion) a été vérifié. |
| Recherche des codes : les inscrire dans le journal | Chaque changement est inscrit dans le journal avec le préfixe 🔍 DISCOVERY. Désactivez cette option dès que vous avez terminé, car le journal grossit vite. |
| Code de la qualité de l'air | Illusion : 112. |
| Valeur du code 64 en mode automatique | Ajoute le préréglage « Auto » au ventilateur. Illusion : 16. |
| Code de la teinte de l'éclairage | Permet de régler le blanc de l'éclairage principal, du plus chaud au plus froid. Illusion : 97. |
| Code de l'éclairage d'ambiance | Ajoute un second éclairage. Illusion : 100. |
| Code de la teinte de l'éclairage d'ambiance | Uniquement si le blanc de l'éclairage d'ambiance est réglable, ce qui n'est pas le cas sur l'Illusion. |
| Code de la minuterie d'arrêt | Illusion : 432. |
| Code de la durée de la vitesse intensive | Nombre de minutes au bout desquelles la hotte repasse automatiquement d'une vitesse intensive à une vitesse inférieure. Illusion : 69. |
| Ajouter un capteur indiquant le nom de la vitesse | Utile pour les tableaux de bord et les annonces vocales. |
| Maintenir la hotte connectée | À chaque lecture périodique, renvoie à la hotte sa luminosité actuelle. À réserver aux hottes qui perdent la connexion Wi-Fi. |
| Serveur des mises à jour en temps réel | À modifier uniquement si Elica change de serveur. |
| Port des mises à jour en temps réel | Normalement 8883, toujours chiffré. |

## Limites

La hotte ne peut pas être commandée localement : sans internet ou sans le cloud Elica, il est impossible de connaître son état ou de la commander. La réinitialisation des filtres, les programmes prédéfinis de l'application et les statistiques ne sont pas disponibles. L'intégration et l'application Elica se connectent au cloud avec le même utilisateur : chacune pourrait interrompre un instant les mises à jour en temps réel de l'autre. Cela n'a toutefois pas été observé.

## Si quelque chose ne fonctionne pas

- **Les entités sont indisponibles.** Le cloud Elica ne répond pas, ou la hotte n'y est plus connectée depuis 5 minutes : consultez le capteur de connexion. Vérifiez que l'application fonctionne, puis patientez ; l'intégration réessaie automatiquement.
- **Home Assistant vous demande de vous reconnecter.** Le mot de passe a changé. Saisissez le nouveau dans la demande de reconnexion, ou utilisez *Reconfigurer*.
- **Le capteur de connexion indique *Déconnecté*.** La hotte n'est plus connectée au cloud. Vérifiez sa connexion Wi-Fi ; si elle ne se rétablit pas, coupez l'alimentation électrique de la hotte pendant une minute.
- **Après une commande, la hotte revient à son état précédent.** Le cloud l'a refusée ou la hotte ne l'a pas confirmée dans les 40 secondes. Le message explique la raison.
- **La qualité de l'air est inconnue.** La hotte ne la communique que pendant qu'elle la mesure, en général en mode automatique.

## Guides

- [Tous les documents](docs/README.fr.md)
- [Automatisations](docs/guides/automations.fr.md)
- [Tableau de bord](docs/guides/dashboard.fr.md)
- [Alexa](docs/guides/alexa.fr.md)
- [Compatibilité](docs/guides/compatibility.fr.md)
- [Problèmes connus](docs/releases/known-bugs.md)

## Développement

Les pull requests sont à ouvrir sur la branche `beta` : voir [CONTRIBUTING.md](CONTRIBUTING.md). GitHub exécute HACS, Hassfest et Ruff ; le mainteneur exécute les tests complets avant chaque publication. Licence : [MIT](LICENSE).

## Avertissement

**Elica Connect Plus est un projet indépendant et non officiel. Il n'est ni
affilié, ni autorisé, ni approuvé par Elica S.p.A.**, fournisseur du système
Elica Connect et de son écosystème. « Elica », « Elica Connect » et tous les
noms, marques et logos associés sont des marques d'Elica S.p.A. ou de leurs
propriétaires respectifs, utilisés ici uniquement à des fins d'identification.
Cette intégration repose sur une interface obtenue par rétro-ingénierie et non
documentée, susceptible de changer ou de cesser de fonctionner à tout moment.

Le logiciel est fourni « tel quel », sans garantie d'aucune sorte. Les auteurs
et contributeurs déclinent **toute responsabilité** en cas de dommage aux
appareils ou aux biens, de dysfonctionnement, de perte de données,
d'interruption de service ou de problème de compte résultant de son
utilisation. **Vous l'utilisez entièrement à vos propres risques.**

Voir [DISCLAIMER.md](DISCLAIMER.md) pour le texte complet (disponible en
anglais, italien, allemand, espagnol, français, néerlandais et portugais).
