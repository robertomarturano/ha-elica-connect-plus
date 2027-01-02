# Compatibilité

![](../images/flags/gb.svg) [English](compatibility.md) · ![](../images/flags/it.svg) [Italiano](compatibility.it.md) · ![](../images/flags/de.svg) [Deutsch](compatibility.de.md) · ![](../images/flags/es.svg) [Español](compatibility.es.md) · ![](../images/flags/nl.svg) [Nederlands](compatibility.nl.md) · ![](../images/flags/pt.svg) [Português](compatibility.pt.md)

Cette page indique avec quoi l'intégration fonctionne et comment cela a été vérifié.

## Home Assistant

L'intégration fonctionne de la version 2026.7 à la version stable actuelle. La version minimale n'est relevée que par une [décision documentée](../decisions/ADR-0007-minimum-2026-7.md) (en anglais).

| Home Assistant | Vérification |
|---|---|
| De 2026.7 à 2026.11 | Tous les tests et importation de chaque module |
| 2026.12 | Tous les tests, vérification stricte des types, importation de chaque module et essai sur une vraie hotte |

Versions vérifiées : 2026.7, 2026.8, 2026.9, 2026.10, 2026.11, 2026.12.

Pour Home Assistant de 2024.11 à 2026.6, il existe la version 1.0.0, sans corrections, jusqu'à la publication de la 2.0.0 : elle sera alors retirée.

## Ce qui a été essayé sur une vraie hotte

Les essais se font sur une Elica Illusion avec Home Assistant 2026.12.3, depuis le 27 décembre 2026.

| Fonction | État |
|---|---|
| Connexion au compte, lectures périodiques et mises à jour en temps réel | vérifiées |
| Commandes, dernier essai complet avec la version 2.0.0-beta.8 | vitesses, mode automatique, éclairage et teintes exécutés et confirmés par la hotte, en général en 10 à 45 secondes, parfois au bout de plus de deux minutes ; une commande envoyée pendant que la hotte se reconnecte peut être perdue ou refusée, et Home Assistant le signale |
| Minuterie d'arrêt | fonctionne si le moteur tourne déjà et peut se terminer environ une minute plus tôt ; elle reste active lorsqu'une nouvelle vitesse est choisie depuis Home Assistant. La hotte annule au démarrage du moteur une minuterie réglée moteur éteint, c'est pourquoi l'intégration la refuse |
| Détection sur le réseau domestique | pas essayée : la hotte était déjà configurée |

## Hottes

Le numéro du modèle figure dans les diagnostics, dans le champ `index` de `model`. Seul le modèle 7 a été vérifié ; pour les autres, l'intégration s'appuie sur la description du fabricant.

| Modèle | Vitesses | Blanc réglable | Éclairage d'ambiance | Qualité de l'air | Mode automatique | Minuterie |
|---|---|---|---|---|---|---|
| 1 | 4 | oui | non | non | non | non |
| 2 | 5 | non | non | non | non | non |
| 3 | 5 | non | non | non | non | non |
| 4 | 5 | oui | oui | non | non | non |
| 5 | 5 | oui | oui | non | non | non |
| 6 | 5 | oui | non | non | non | non |
| **7**, Illusion | 5 | oui | oui | oui | oui | oui |
| 8 | 4 | non | non | non | non | non |
| 9 | 4 | non | non | non | non | non |

« Non » signifie que l'intégration n'active pas la fonction automatiquement. Si votre hotte en dispose, trouvez le code avec le [guide de recherche des codes](../../custom_components/elica_connect_plus/DISCOVERY.fr.md), saisissez-le dans les options et signalez-le-nous.

Le purificateur d'air Snap et les hottes qui ne fonctionnent pas avec l'application Elica Connect ne sont pas pris en charge.

## Utilisation avec d'autres appareils et applications

| Élément | Remarques |
|---|---|
| Application Elica Connect | fonctionne en même temps que l'intégration. Les deux se connectent au cloud avec le même utilisateur : chacune pourrait interrompre un instant les mises à jour en temps réel de l'autre, mais cela n'a pas été observé |
| Télécommande et touches de la hotte | fonctionnent toujours, et les changements effectués apparaissent dans Home Assistant |
| Plusieurs hottes | il faut une entrée par hotte ; la deuxième s'ajoute manuellement |
| Alexa, tableaux de bord, automatisations | voir les [guides](../README.fr.md) |

## Réseau

La hotte a besoin du Wi-Fi et d'internet, car elle ne peut pas être commandée localement. Home Assistant doit pouvoir joindre `cloudprod.elica.com` sur le port 443 et `cloudprodmqtt.elica.com` sur le port 8883. Si le second est bloqué, tout fonctionne, mais Home Assistant ne relève les changements que toutes les 30 secondes.

## Langues

L'interface, le README et les guides sont en anglais, italien, allemand, espagnol, français, néerlandais et portugais européen. L'allemand, l'espagnol, le français, le néerlandais et le portugais n'ont pas été relus par un locuteur natif : les corrections sont bienvenues.
