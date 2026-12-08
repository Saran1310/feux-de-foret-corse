# Plan d'attribution

- **Rédigé par :** Saran DIABAGATE (cheffe de projet) pour les parties communes. Chaque membre complète la section de sa question.
- **Date :** 2026-12-07
- **Ticket :** #132
- **État :** squelette. Chaque propriétaire écrit les sections marquées « À compléter » dans la pull request de sa fiche d'indicateurs.

## 1. Ce que contient ce plan

Ce plan décrit comment on saura, après la saison 2027, si le changement d'un indicateur vient de la recommandation ou d'une autre cause. Il est écrit avant toute action et ne contient aucun résultat. On pourra le lire avec les données du SDIS 2A pour 2027, car la BDIFF ne publiera 2027 qu'en 2028.

Certains indicateurs ne s'attribuent pas : quand un indicateur compare sans qu'une action soit évaluée (la Q4), la section de sa question le dit.

## 2. La recommandation évaluée, question par question

| Question | Action recommandée au SDIS 2A | Indicateur d'effet | Propriétaire |
|---|---|---|---|
| Q1 | Concentrer le dispositif sur une liste de communes prioritaires arrêtée avant la saison 2027 | I1 de la Q1 (`kpi/fiche-indicateurs-ahmed-philippe.md`) | Ahmed PHILIPPE |
| Q2 | Déclencher le renfort à partir d'un niveau d'alerte | I1 de la Q2 (`kpi/fiche-indicateurs-arouna-toure.md`) | Arouna TOURE |
| Q3 | Choisir le seuil de déclenchement du dispositif | I1 de la Q3 (`kpi/fiche-indicateurs-biolohf-tchatchoua.md`) | Biolohf TCHATCHOUA |
| Q4 | S'appuyer sur la comparaison avec les autres départements pour fixer le seuil du 2A | I1 de la Q4 (`kpi/fiche-indicateurs-saran-diabagate.md`) | Saran DIABAGATE |

Le détail de chaque action est dans la fiche de la question. Chaque propriétaire corrige sa ligne si elle ne correspond pas à sa fiche.

## 3. Territoire traité

La Corse-du-Sud (département 2A), où le SDIS 2A applique ses décisions.

## 4. Groupe de comparaison

Le groupe de comparaison réunit des territoires que la recommandation ne concerne pas, mais qui ont la même météo et la même tendance que la Corse-du-Sud.

La règle de choix est la même pour toutes les questions :
1. On choisit le groupe avant de regarder les résultats de 2027.
2. On vérifie sur l'historique que le groupe et le territoire traité évoluaient dans le même sens avant l'action : tendance, niveau et variations d'une année à l'autre.
3. On écrit pourquoi le groupe est comparable et ce qui pourrait le rendre moins comparable.

Chaque question propose son groupe dans sa section, et le choix est consigné dans `docs/decisions.md`.

## 5. Période

- **Avant :** les saisons déjà observées. Les indicateurs qui n'utilisent que la BDIFF ont un historique depuis 2006. Ceux qui utilisent la Météo des forêts n'ont que 2024 et 2025.
- **Après :** la saison 2027.
- **Mêmes règles des deux côtés :** la même saison des feux (D-009), la même définition d'un feu (type F de la BDIFF, sans seuil de surface, la question Q-3 restant ouverte) et les mêmes sources.

## 6. Règle de lecture

L'effet attribuable à la recommandation est la variation de l'indicateur dans le territoire traité, moins sa variation dans le groupe de comparaison.

- On conclut à un effet seulement si cet écart dépasse le seuil d'alerte de l'indicateur, c'est-à-dire la plus forte variation habituelle d'une année à l'autre, écrite dans la fiche.
- Si l'écart reste dans le bruit, on écrit « pas de conclusion », ce qui ne veut pas dire « pas d'effet ».
- Si le seuil d'alerte n'est pas estimable, on le dit et on lit le résultat comme un repère, sans chiffre de conclusion.

## 7. Ce qui peut fausser la lecture

- **Le contexte change.** La météo de 2027 peut être plus humide ou plus sèche que celle de 2024 et 2025. Le groupe de comparaison sert à corriger cet effet.
- **L'action modifie ce qu'on compte.** Un renfort qui éteint un feu tôt peut le faire sortir des données ou le rendre plus petit.
- **La mesure change.** Trois causes sont possibles : la définition d'un feu (Q-3), les alertes simultanées (règle R1, 5,4 % en 2024 et 4,3 % en 2025, au-dessus du seuil de 2,0 %) et la complétude des données du SDIS 2A pour 2027 par rapport à la BDIFF.
- **Les nombres sont petits.** Avec peu de feux et peu de jours de déclenchement, les pourcentages sont instables.

## 8. Calendrier des données

| Donnée | Disponible |
|---|---|
| Feux de 2024 et 2025 | Oui, BDIFF et Météo des forêts |
| Saison 2027, données du SDIS 2A | À demander au SDIS 2A après la saison |
| Saison 2027, BDIFF | En 2028 |

## 9. Question 1 (Ahmed PHILIPPE)

- **Action évaluée :** concentrer patrouilles et guet sur une liste de 20 communes, arrêtée avant le 1er juin 2027 et non modifiée pendant la saison.
- **Territoire traité :** pour la Q1, ce sont les 20 communes de la liste, pas toute la Corse-du-Sud.
- **Indicateur d'effet :** le nombre de feux de l'été (juin à septembre) dans les 20 communes de la liste. I1 (la part de ces feux dans le total) sert à suivre la liste, pas à mesurer l'effet : si le dispositif évite des feux dans la liste, I1 baisse alors que l'action a marché (biais 3 de la fiche).
- **Groupe de comparaison :** les autres communes de Corse-du-Sud, hors liste (104 communes). Elles ont la même météo, la même source et les mêmes étés, mais ne reçoivent pas le renfort.
- **Test sur l'historique (étés 2016-2025) :** avec la liste faite chaque été sur les 10 années précédentes, le nombre de feux varie dans le même sens dans la liste et hors liste 8 fois sur 9 d'un été à l'autre (corrélation des variations : 0,74). Les deux groupes suivent donc la même tendance avant l'action.
- **Groupe écarté, la Haute-Corse :** avec la même méthode, son I1 varie deux fois plus (écart-type de 12,1 points contre 6,5) et pas toujours dans le même sens que le 2A (en 2022 : +33,3 points en 2B, -9,9 points en 2A).
- **Période :** avant, les étés 2016 à 2025 ; après, l'été 2027 (feux saisis par le SDIS 2A, confirmés par la BDIFF en 2028).
- **Règle de lecture :** effet attribuable = évolution du nombre de feux dans la liste moins évolution hors liste, en pourcentage, entre la moyenne des étés 2024-2025 et l'été 2027. Sans aucune action, cet écart a déjà atteint **75,8 points** d'un été à l'autre (de 2018 à 2019 : +12 % dans la liste, +88 % hors liste), parce que les nombres de feux sont petits. Ce seuil est prudent : il vient de variations d'un seul été à l'autre, alors que la règle part de la moyenne de deux étés (2024-2025), qui varie moins qu'un été seul. On conclut à un effet seulement au-delà de ce seuil ; en dessous, on écrit « pas de conclusion ». Un seul été ne suffira donc presque jamais : la lecture se refait chaque été, sur la moyenne des étés depuis 2027. I1 se lit à côté avec son propre seuil d'alerte (13,0 points) ; le seuil de I2 n'est pas estimable, I2 reste un repère.
- **Les trois explications d'un changement, et comment les départager :**

| Explication | Ce qu'on observerait si elle était vraie | Comment le vérifier |
|---|---|---|
| L'action a marché | Les feux baissent dans les 20 communes plus que hors liste, au-delà de 75,8 points d'écart, et la baisse se répète d'un été à l'autre. | Règle de lecture ci-dessus, refaite chaque été ; les données du SDIS 2A disent si des patrouilles ont bien eu lieu dans la liste. |
| Autre chose a changé (météo, nombre de départs, feux déplacés) | Les feux baissent aussi hors liste (été humide, moins de départs partout), ou ils montent dans les communes voisines de la liste (feux déplacés). | Comparer la baisse hors liste à celle de la liste ; regarder à part les communes qui touchent la liste ; lire le niveau de la Météo des forêts de l'été 2027. |
| Pas un vrai changement (bruit, mesure) | L'écart reste sous 75,8 points, ou il vient d'un changement de mesure : feux comptés autrement par le SDIS 2A qu'en BDIFF, alertes simultanées (règle R1), définition d'un feu (Q-3). | Seuil de la règle de lecture ; règles de qualité R1 à R3 sur les données 2027 ; comparaison des feux du SDIS 2A avec la BDIFF en 2028. |

- **Limites :** un été ne compte qu'environ 70 feux, et un feu pèse 1,6 point ; les grands feux partent souvent hors de la liste (Sari-Solenzara, 182 ha en 2025) ; le renfort peut déplacer des départs vers les communes voisines hors liste, ce qui grossirait l'effet ; les alertes simultanées (règle R1) changent le compte des feux ; le choix de 20 communes reste provisoire.

## 10. Question 2 (Arouna TOURE)

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test, la période, la règle de lecture avec le seuil d'alerte (ou « non estimable » avec la raison), et les limites.

## 11. Question 3 (Biolohf TCHATCHOUA)

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test, la période, la règle de lecture avec le seuil d'alerte (ou « non estimable » avec la raison), et les limites.

## 12. Question 4 (Saran DIABAGATE)

À compléter : dire si la Q4 évalue une action ou si elle sert de comparaison pour les autres questions, puis écrire le groupe de comparaison (le reste de la France), la période, la règle de lecture et les limites.
