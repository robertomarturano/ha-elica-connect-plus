# Trouver les codes d'une hotte

🇬🇧 [English](DISCOVERY.md) · 🇮🇹 [Italiano](DISCOVERY.it.md) · 🇩🇪 [Deutsch](DISCOVERY.de.md) · 🇪🇸 [Español](DISCOVERY.es.md)

Chaque fonction d'une hotte Elica est un nombre, le code, avec une valeur. L'intégration connaît les modèles 2 à 10. Pour une autre hotte, ou pour activer une fonction à la main, trouvez son code une seule fois et écrivez-le dans les options.

## Codes connus

| Code | Signification | Valeurs |
|---|---|---|
| 5 | défauts | 0–255 |
| 11 | type de plaque | 0–3 |
| 64 | mode du ventilateur | 1 manuel, 4 et 8 boost, 16, 20 et 24 auto, 129 arrêt différé |
| 69 | minuterie de vitesse | minutes : 15 à la vitesse 4, 5 à la vitesse 5 |
| 72 | commandes à distance activées | 0/1 |
| 96 | lumière principale | 0–100 |
| 97 | couleur de la lumière principale | 0 chaude, 100 froide |
| 100 | lumière d'ambiance | 0–100 |
| 110 | vitesse du ventilateur | 0–5 |
| 112 | qualité de l'air | de 1 excellente à 5 très mauvaise |
| 128, 129 | niveau des filtres à graisse et à charbon | 0–100 |
| 131 | filtres utilisés | 1 graisse, 3 aussi charbon |
| 432 | minuterie d'arrêt | minutes restantes |

Les codes 11, 72, 128, 129 et 131 et la signification du 5 viennent de la description du fabricant ; de même les valeurs 20, 24 et 129 du code 64. Les autres ont été vérifiés sur une Illusion.

## Chercher avec le mode discovery

1. Dans *Paramètres → Appareils et services → Elica Connect Plus → Configurer*, activez **Discovery**. Aucun redémarrage n'est nécessaire.
2. Ouvrez *Paramètres → Système → Journaux* affichez le journal complet (menu ⋮) et cherchez `DISCOVERY`.
3. Changez **une** seule chose avec l'application ou la télécommande. Le journal montre le code qui a bougé, par exemple `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Un code sans signification connue porte la marque `[UNKNOWN]`.
4. Refaites le changement en sens inverse, pour être sûr.
5. Écrivez le code dans les options et désactivez discovery : le journal grossit vite.

## Sans le journal

Téléchargez les diagnostics depuis la page de l'appareil, changez une chose, téléchargez-les de nouveau et comparez les sections `state_cache`. Les données personnelles sont masquées. Avec discovery activé, `last_messages` contient aussi les 50 derniers messages de la hotte : on voit les noms et les nombres, pas les textes ni les identifiants. Ils restent en mémoire, jamais dans l'historique, et disparaissent au redémarrage.

## À savoir

- La qualité de l'air (112) n'arrive que pendant que la hotte la mesure, en général en automatique : d'ici là le capteur est indisponible.
- N'envoyez jamais de codes inconnus pour les essayer : ils agissent sur un vrai appareil.

Vous avez trouvé un code ou vérifié un modèle ? Ouvrez un ticket **Capability report** : il aide tout le monde.
