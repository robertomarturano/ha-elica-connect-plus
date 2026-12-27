# Elica Connect Plus

Intégration Home Assistant pour les hottes **Elica Connect**, celles pilotées avec l'application Elica Connect. Elle passe par le cloud Elica, avec sa propre bibliothèque de connexion.

🇬🇧 [English](README.md) · 🇮🇹 [Italiano](README.it.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md)

> Vérifiée sur : **Elica Illusion** (modèle 8, code produit PRF0172645B). Home Assistant 2026.1 ou ultérieur.

## Ce que vous pouvez faire

- Démarrer la hotte quand la plaque est allumée et augmenter la vitesse selon la qualité de l'air
- L'arrêter toute seule quelques minutes après la cuisson
- Recevoir un avis quand le filtre à graisse doit être lavé
- Utiliser les lumières de la hotte comme éclairage de courtoisie le soir

## Entités

- **Ventilateur** — vitesses nommées (basse, moyenne, haute, intensive, boost) et mode automatique
- **Lumière** — luminosité, blanc réglable et cinq teintes nommées
- **Lumière d'ambiance** — seconde lumière, si elle existe
- **Minuterie** — minutes avant l'arrêt de la hotte
- **Filtre** — efficacité du filtre à graisse
- **Qualité de l'air** — d'excellente à très mauvaise, pendant que la hotte la mesure
- **Minuterie de vitesse** — minutes avant que la hotte réduise une vitesse intensive
- **Vitesse en toutes lettres** — facultative, pour les tableaux de bord et la voix
- **Connexion** — si le cloud joint la hotte ; éteinte après 5 minutes d'absence
- **Filtre à charbon, code de défaut** — diagnostic, désactivés au départ

L'état arrive en direct. Une commande est visible aussitôt et retirée, avec une explication, si le cloud la refuse.

## Comment arrivent les données

Les changements arrivent en quelques secondes depuis le cloud Elica. Une lecture complète a lieu toutes les 5 minutes, ou toutes les 30 secondes quand les messages en direct manquent.

## Hottes

Les nouvelles installations reconnaissent seules les fonctions des modèles 2 à 10. Seul le modèle 8 a été vérifié sur une vraie hotte : les autres suivent la description du fabricant. Avec toute autre hotte, le ventilateur, la lumière et le filtre fonctionnent ; le reste s'active avec les codes trouvés grâce à [DISCOVERY.fr.md](custom_components/elica_connect_plus/DISCOVERY.fr.md).

## Installation

1. HACS → ⋮ → *Dépôts personnalisés* : ajoutez ce dépôt comme **Intégration**
2. Installez **Elica Connect Plus** et redémarrez Home Assistant
3. *Paramètres → Appareils et services → Ajouter une intégration* : choisissez **Elica Connect Plus**
4. Saisissez le compte de l'application Elica Connect

Sans HACS, copiez `custom_components/elica_connect_plus` dans le dossier `custom_components` et redémarrez. Pour la retirer, supprimez l'entrée dans *Appareils et services*, puis le dossier ou le téléchargement HACS.

## Mise à jour depuis la 1.0

Les entités, les noms et les options ne changent pas. La reconnaissance par modèle est désactivée pour les installations existantes : elle s'active dans les options. Les changements de pourcentages du ventilateur sont dans les [notes de version](docs/releases/2.0.0-beta.1.md) (en anglais).

## Options

| Option | À quoi elle sert |
|---|---|
| Reconnaître les fonctions selon le modèle | Utilise les vitesses et les fonctions du modèle. De nouvelles entités peuvent apparaître et les hottes à quatre vitesses changent de pourcentages. Seul le modèle 8 (Illusion) a été vérifié. |
| Discovery : écrire les codes dans le journal | Chaque changement est écrit avec le préfixe 🔍 DISCOVERY. Désactivez-le une fois terminé : le journal grossit vite. |
| Code de la qualité de l'air | Illusion : 112. |
| Valeur du code 64 en automatique | Ajoute le préréglage auto au ventilateur. Illusion : 16. |
| Code de la couleur de la lumière | Règle le blanc de la lumière principale, du chaud au froid. Illusion : 97. |
| Code de la lumière d'ambiance | Ajoute une seconde lumière. Illusion : 100. |
| Code de la couleur de la lumière d'ambiance | Seulement si la lumière d'ambiance peut changer de blanc ; Illusion ne le peut pas. |
| Code de la minuterie d'arrêt | Illusion : 432. |
| Code de la minuterie de vitesse | Minutes avant que la hotte réduise d'elle-même une vitesse intensive. Illusion : 69. |
| Ajouter un capteur avec la vitesse en toutes lettres | Utile pour les tableaux de bord et les messages vocaux. |
| Minutes entre deux lectures | De 1 à 60. Les messages en direct arrivent de toute façon : ce n'est qu'un contrôle. |
| Garder la hotte éveillée | À chaque lecture, répète la luminosité actuelle à la hotte. Seulement pour les hottes qui quittent le Wi-Fi. |
| Serveur des messages en direct | À changer seulement si Elica le déplace. |
| Port des messages en direct | Normalement 8883, toujours chiffré. |

## Limites

La hotte n'a pas de commande locale : sans internet, ou sans le cloud Elica, elle ne peut être ni lue ni commandée. La remise à zéro des filtres, les préréglages de l'application et les statistiques ne sont pas disponibles. L'intégration et l'application Elica utilisent le même utilisateur du cloud : elles pourraient se déconnecter mutuellement des messages en direct pendant un instant. Cela n'a pas été observé.

## Si quelque chose ne fonctionne pas

- **Les entités sont indisponibles.** Le cloud Elica ne répond pas. Vérifiez que l'application fonctionne, puis attendez : l'intégration réessaie toute seule.
- **Home Assistant demande de se reconnecter.** Le mot de passe a changé. Saisissez le nouveau dans l'avis, ou utilisez *Reconfigurer*.
- **Le capteur de connexion est éteint.** La hotte ne joint pas le cloud. Vérifiez son Wi-Fi ; si elle ne revient pas, coupez son alimentation une minute.
- **Une commande revient en arrière après un instant.** Le cloud l'a refusée ou la hotte ne l'a pas confirmée dans les 40 secondes. Le message explique la raison.
- **La qualité de l'air est indisponible.** La hotte ne la publie que pendant la mesure, en général en automatique.

## Guides

- [Automatisations](docs/automations.md)
- [Tableau de bord](docs/dashboard.md)
- [Alexa](docs/alexa.md)
- [Compatibilité](docs/COMPATIBILITY.md)
- [Défauts connus](docs/releases/KNOWN_BUGS.md)

## Développement

Les pull requests vont sur `beta` : voir [CONTRIBUTING.md](CONTRIBUTING.md). GitHub exécute HACS, Hassfest et Ruff ; le mainteneur exécute les tests complets avant chaque publication. Licence : [MIT](LICENSE).

## Avertissement

**Elica Connect Plus est un projet indépendant et non officiel. Il n'est ni
affilié, ni autorisé, ni approuvé par Elica S.p.A.**, fournisseur du système
Elica Connect et de son écosystème. « Elica », « Elica Connect » et tous les
noms, marques et logos associés sont des marques d'Elica S.p.A. ou de leurs
propriétaires respectifs, utilisés ici uniquement à des fins d'identification.
Cette intégration repose sur une interface obtenue par rétro-ingénierie et non
documentée, susceptible de changer ou de cesser de fonctionner à tout moment.

Le logiciel est fourni « tel quel », sans garantie d'aucune sorte. Les auteurs
et contributeurs déclinent **toute responsabilité** en cas de dommage aux
appareils ou aux biens, de dysfonctionnement, de perte de données,
d'interruption de service ou de problème de compte résultant de son
utilisation. **Vous l'utilisez entièrement à vos propres risques.**

Voir [DISCLAIMER.md](DISCLAIMER.md) pour le texte complet (disponible en
English, Italiano, Deutsch, Español et Français).
