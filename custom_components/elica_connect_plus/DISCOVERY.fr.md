# Trouver les codes d'une hotte

![](../../docs/images/flags/gb.svg) [English](DISCOVERY.md) · ![](../../docs/images/flags/it.svg) [Italiano](DISCOVERY.it.md) · ![](../../docs/images/flags/de.svg) [Deutsch](DISCOVERY.de.md) · ![](../../docs/images/flags/es.svg) [Español](DISCOVERY.es.md) · ![](../../docs/images/flags/nl.svg) [Nederlands](DISCOVERY.nl.md) · ![](../../docs/images/flags/pt.svg) [Português](DISCOVERY.pt.md)

Chaque fonction d'une hotte Elica est identifiée par un numéro, le code, auquel correspond une valeur. L'intégration connaît les modèles 1 à 9. Pour une autre hotte, ou pour activer une fonction manuellement, il suffit de trouver son code une fois et de le saisir dans les options.

## Codes connus

| Code | Signification | Valeurs |
|---|---|---|
| 5 | défauts | 0–255 |
| 6 | défauts du panneau de commande | 0–255 |
| 11 | type de plaque de cuisson | 0–3 |
| 45 | étalonnage du capteur | 0–255 |
| 48 | profil du moteur | 0–2 |
| 53 | actionneur | 0–4 |
| 64 | mode du ventilateur | 1 manuel, 4, 5 et 8 boost, 16, 20 et 24 automatique, 129 arrêt différé |
| 68 | première temporisation du ventilateur | durée en minutes |
| 69 | durée de la vitesse intensive | durée en minutes : 15 à la vitesse 4, 5 à la vitesse 5 |
| 70 | mode de l'éclairage | 0 manuel, 1 automatique |
| 71 | commande à distance | 0/1 |
| 72 | commandes à distance activées | 0/1 |
| 80 | style du panneau de commande, modèle 6 uniquement | non décrites |
| 96 | éclairage principal | 0–100 |
| 97 | teinte de l'éclairage principal | 0 chaude, 100 froide |
| 100 | éclairage d'ambiance | 0–100 |
| 101 | teinte de l'éclairage d'ambiance | 0–100 |
| 110 | vitesse du ventilateur | 0–5 |
| 112 | qualité de l'air | de 1 excellente à 5 très mauvaise |
| 128, 129, 130 | niveau du filtre à graisse, du filtre à charbon et du filtre auxiliaire | 0–100 |
| 131 | filtres installés | 1 filtre à graisse, 3 filtre à graisse et filtre à charbon |
| 432 | minuterie d'arrêt | minutes restantes |

Les codes 6, 11, 45, 48, 53, 68, 70, 71, 72, 80, 101 et 128 à 131, la signification du code 5 et les valeurs 5, 20, 24 et 129 du code 64 proviennent de la description du fabricant et n'ont pas été vérifiés. Les autres ont été vérifiés sur une Illusion.

## Avec la recherche des codes

1. Dans *Paramètres → Appareils et services → Elica Connect Plus → Configurer → Assistance et discovery → Recherche des codes*, activez l'option **Recherche des codes : les inscrire dans le journal**. Il n'est pas nécessaire de redémarrer.
2. Ouvrez *Paramètres → Système → Journaux*, choisissez *Afficher les journaux bruts* dans le menu ⋮ et cherchez `DISCOVERY`.
3. Modifiez **un seul** réglage avec l'application ou la télécommande. Le journal indique le code qui a changé, par exemple `🔍 DISCOVERY | changes: 97 (light_color): 50→0`. Un code dont la signification est inconnue porte la mention `[UNKNOWN]`.
4. Faites le changement inverse, pour en être sûr.
5. Saisissez le code dans les options et désactivez la recherche des codes, car le journal grossit vite.

## Sans le journal

Téléchargez les diagnostics depuis la page de l'appareil, modifiez un réglage, téléchargez-les de nouveau et comparez les sections `state_cache`. Les données personnelles sont masquées. Lorsque la recherche des codes est activée, `last_messages` contient aussi les 50 derniers messages de la hotte. Les noms et les nombres y sont visibles, mais pas les textes ni les identifiants. Ces messages sont conservés uniquement en mémoire, jamais dans l'historique, et disparaissent au redémarrage.

## À savoir

- La qualité de l'air (112) n'est transmise que pendant que la hotte la mesure, en général en mode automatique. Le reste du temps, le capteur indique *Inconnu*.
- N'envoyez jamais de codes inconnus à titre d'essai : ils agissent sur un appareil bien réel.

Vous avez trouvé un code ou vérifié un modèle ? Ouvrez un ticket **Capability report** : tout le monde en profitera.
