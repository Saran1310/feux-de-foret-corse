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
| Q2 | Garder le déclenchement du renfort au niveau 3 de la Météo des forêts (prévision de la veille) et lui ajouter un critère, à préciser avec le SDIS 2A, pour réduire les jours déclenchés sans feu | I1 de la Q2 (`kpi/fiche-indicateurs-arouna-toure.md`) | Arouna TOURE |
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

Chaque question propose son groupe dans sa section.

Les choix de la séance 3 (historique retenu, groupe de comparaison, période) sont consignés dans `kpi/decisions-kpi.md` (D-018 à D-020, proposées) et les termes sont définis dans `kpi/glossaire-kpi.md`.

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

- **Action évaluée :** la règle de déclenchement de 2027 : niveau 3 ou plus de la Météo des forêts annoncé la veille (`niveau_j1`), plus un critère à préciser avec le SDIS 2A (vent ou sécheresse observés). La règle est arrêtée avant le 1er juin 2027 et ne change pas pendant la saison.
- **Territoire traité :** la Corse-du-Sud, jours du 4 juin au 1er octobre.
- **Indicateur d'effet :** I1, la part des jours de déclenchement sans aucun feu. Variation attendue : de 41,2 % (7 jours sur 17, étés 2024 et 2025) à 33 %, soit -8,2 points. Bruit : non estimable avec deux étés ; seuil d'alerte : non estimable (`kpi/fiche-indicateurs-arouna-toure.md`, séance 3). I1 se lit toujours avec I2 (limite de 90,6 %) et le nombre de jours de déclenchement.
- **Groupe de comparaison :** la Haute-Corse, avec la règle du niveau 3 seul, que la recommandation ne concerne pas (autre SDIS). Même indice, même source, même fenêtre de jours.
- **Test sur l'historique (BDIFF, 2006-2025) :** I1 n'existe que depuis 2024 ; on teste donc sa base, la part des jours d'été avec au moins un feu. Les deux départements suivent la même baisse (en moyenne sur cinq étés, de 67,7 % à 35,0 % en Corse-du-Sud, de 54,2 % à 33,0 % en Haute-Corse) et leurs niveaux sont liés (corrélation de 0,74). Mais d'un été à l'autre, ils ne varient dans le même sens que 8 fois sur 19 (corrélation des variations : 0,46). Sur 2024-2025, I1 monte dans les deux (Corse-du-Sud : 0 jour sur 3, puis 7 sur 14 ; Haute-Corse : 0 sur 1, puis 3 sur 8). La Haute-Corse est donc comparable sur la tendance, pas sur une saison isolée. Elle n'a jamais eu 10 jours de niveau 3 dans une saison (1 en 2024, 8 en 2025, 9 en 2026) : son I1 ne se lit qu'en cumulant les saisons.
- **Deuxième point de comparaison, sur le même territoire :** les jours de niveau 3 sont publiés. Sur les mêmes jours de 2027, on calcule donc aussi I1 avec l'ancienne règle (niveau 3 seul). Comparer les deux règles sur les mêmes jours retire l'effet de la météo et du nombre de feux de l'été.
- **Période :** avant, les étés 2024 et 2025 (2026 s'ajoutera quand la BDIFF le publiera, en 2027) ; après, l'été 2027, avec les feux saisis par le SDIS 2A en octobre 2027, confirmés par la BDIFF en 2028. Ces choix sont faits avant de voir les résultats de 2027.
- **Règle de lecture :** effet attribuable = (I1 de la Corse-du-Sud en 2027 avec la nouvelle règle - 41,2 %) - (I1 de la Haute-Corse en 2027 avec le niveau 3 seul - 33,3 %). On conclut à un effet seulement si les quatre conditions sont réunies : (1) au moins 10 jours de déclenchement en Corse-du-Sud et 10 jours de niveau 3 en Haute-Corse sur la période lue, sinon on cumule les saisons suivantes ; (2) l'écart dépasse le seuil d'alerte de I1 ; (3) I2 de la Corse-du-Sud ne dépasse pas 90,6 % ; (4) sur les mêmes jours de 2027, I1 de la nouvelle règle est plus bas que celui du niveau 3 seul. Tant que le seuil d'alerte n'est pas estimable, la condition (2) ne peut pas être remplie : on écrit « pas de conclusion » et le résultat est lu comme un repère (section 6).
- **Les trois explications d'un changement, et comment les départager :**

| Explication | Ce qu'on observerait si elle était vraie | Comment le vérifier |
|---|---|---|
| L'action a marché | Sur les mêmes jours de 2027, la nouvelle règle a moins de jours déclenchés sans feu que le niveau 3 seul ; I1 baisse en Corse-du-Sud plus qu'en Haute-Corse ; I2 reste sous 90,6 %. Le résultat se répète d'une saison à l'autre. | Condition (4) de la règle de lecture, puis l'écart avec la Haute-Corse, refait à chaque saison en cumulant les jours. |
| Autre chose a changé (météo, nombre de feux) | I1 bouge aussi avec le niveau 3 seul et en Haute-Corse, dans le même sens ; la part des jours d'été avec feu s'écarte de son niveau récent (35,0 % en moyenne sur 2021-2025, variations de 12,5 points au plus). Si les jours avec feu continuent de baisser, I1 monte quelle que soit la règle. | Comparer la part des jours avec feu de 2027 à l'historique BDIFF ; comparer les deux règles sur les mêmes jours ; lire le nombre de jours de niveau 3 annoncés en 2027. |
| Pas un vrai changement (bruit, mesure) | Moins de 10 jours de déclenchement, un intervalle à 95 % qui contient 41,2 % (21,6 % à 64,0 % au départ, sur 17 jours), ou des feux comptés autrement : saisie du SDIS 2A au lieu de la BDIFF, alertes simultanées (règle R1), définition d'un feu (Q-3). | Seuil plancher et intervalle de Wilson (`src/indicateurs_q2.py`) ; règles de qualité R1 à R3 sur les données de 2027 ; nouveau calcul avec la BDIFF en 2028. |

- **Limites :** avec 3 à 18 jours de déclenchement par saison, un jour pèse de 5 à 33 points, et une saison seule ne permet pas de conclure. Le dispositif peut éviter des feux les jours déclenchés : un jour réussi ressemble alors à une fausse alerte, et l'effet de l'action est sous-estimé (biais 2 de la fiche). La Haute-Corse ne varie pas comme la Corse-du-Sud d'un été à l'autre (8 fois sur 19 dans le même sens). Le critère ajouté à l'indice n'est pas encore défini avec le SDIS 2A, et le seuil qu'il applique aujourd'hui n'est pas connu (D-011).

## 11. Question 3 (Biolohf TCHATCHOUA)

**Indicateur d'effet.** I1 (part des feux de l'été partis un jour déclenché), lu avec I2 (jours déclenchés par été). I1 et I2 se calculent à partir de l'indice de la Météo des forêts et des feux, que le dispositif soit appliqué ou non : choisir un seuil ne les fait pas bouger directement. Ils disent si le seuil retenu attraperait les feux et ce qu'il coûte en jours, pas si le seuil a eu un effet sur les feux. Le seul lien avec l'action est le biais 3 de la fiche (des feux évités par le dispositif), qu'on ne peut pas mesurer. En 2027, ce plan vérifie donc que la couverture et le coût restent au niveau attendu, sans prétendre prouver un effet.

**Groupe de comparaison proposé : la Haute-Corse (2B).** Le SDIS 2B n'applique pas la recommandation, et l'île a la même météo générale. Test sur l'historique (feux de la saison du 4 juin au 1er octobre, 2006 à 2025) :
- Niveau : les feux par été évoluent ensemble (corrélation 0,84 depuis 2006, 0,65 depuis 2011). Les deux départements baissent : 2A de 237 à 63 feux, 2B de 265 à 57.
- Variations d'une année à l'autre : depuis 2011, elles vont dans le même sens seulement 6 années sur 15 (corrélation -0,08). En 2024, le 2A fait +69 % et le 2B -57 %. En 2025, -17 % contre +90 %.
- I1 au niveau 2 : 2A 81,6 % puis 100 % ; 2B 83,3 % puis 94,7 %. Les valeurs sont proches, mais sur deux saisons seulement.

Conclusion : la Haute-Corse suit le même niveau mais pas les mêmes variations. Elle sert de repère, pas de groupe de comparaison valide pour le nombre de feux. Les 13 départements méditerranéens restent à tester avec l'export France. Le choix final est consigné dans `docs/decisions.md`.

**Période.** Avant : 2024 et 2025 pour I1 et I2 (120 jours par saison), 2006 à 2025 pour le test du groupe. Après : saison 2027, mêmes règles des deux côtés.

**Règle de lecture.** Le seuil d'alerte est non estimable : deux saisons ne donnent qu'une variation (I1 passe de 81,6 % à 100 %), et I2 en donne deux, dues au climat de l'été. Repère provisoire, à valider : pas de conclusion sous 10 points d'écart sur un été de 60 à 80 feux. La cible de I1 ([80 %]) et le plafond de I2 ([92] jours) sont provisoires, à fixer avec le SDIS 2A.

**Limites.**
- Le grain est le département : un jour déclenché ne dit pas où le dispositif est placé.
- Deux saisons seulement, et 17 jours au niveau 3 : les pourcentages sont instables.
- La couverture 2027 s'appuiera sur les feux du SDIS 2A, à confirmer avec la BDIFF en 2028.
- 46,5 % des feux partent hors de juin à septembre : l'indicateur ne les voit pas.

**Obstacles à l'attribution.** Ce qui empêche, aujourd'hui, de relier une variation de I1 ou de I2 à la recommandation :

| Obstacle | Pourquoi il bloque | Ce qu'on fait |
|---|---|---|
| I1 et I2 ne dépendent pas de l'action | Ils se calculent sur l'indice et les feux, que le dispositif soit appliqué ou non. | On lit le plan comme une vérification de la couverture et du coût, pas comme une preuve d'effet. |
| Le seuil actuel du SDIS 2A est inconnu | Sans les jours réellement renforcés, on ne sait pas quels jours ont été « traités » (D-011). | On demande ces jours au SDIS 2A (condition de reprise du report de la Q3, `kpi/decisions-kpi.md`). |
| Les feux évités ne se voient pas | Un renfort efficace fait baisser les feux, donc la couverture peut baisser alors que le dispositif marche. | On n'attribue rien à la seule variation de I1 ; on regarde la surface des feux des jours déclenchés. |
| Pas de groupe de comparaison valide | La Haute-Corse suit le niveau mais pas les variations (6 années sur 15). | On la garde comme repère, sans l'utiliser comme groupe valide. |
| Peu de données | Deux saisons, 17 jours au niveau 3, bruit et seuil d'alerte non estimables. | Règle provisoire : pas de conclusion sous 10 points d'écart. |
| La mesure peut changer en 2027 | Feux saisis par le SDIS 2A au lieu de la BDIFF, alertes simultanées (R1), définition d'un feu (Q-3). | Comparaison avec la BDIFF de 2028 et recalcul avec la définition de 2024-2025. |
| Calendrier | La BDIFF 2027 n'est publiée qu'en 2028 ; la mesure d'octobre 2027 repose sur les données du SDIS 2A. | Confirmation en 2028 (D-020). |
| Hors-saison invisible | 46,5 % des feux partent hors de juin à septembre. | Limite écrite, pas corrigée par cet indicateur. |

**Trois explications possibles d'une variation en 2027.** Si I1 ou I2 change en 2027, trois causes sont possibles. Le tableau dit, pour chacune, ce qu'on observerait et comment on le vérifierait.

| Explication | Ce qu'on observerait | Comment le vérifier |
|---|---|---|
| L'action a joué | Avec le seuil retenu, I1 resterait au moins égal à la cible et I2 au plus égal au plafond. L'effet réel du dispositif (des feux éteints plus tôt, donc plus petits ou absents des données) se verrait dans la surface parcourue des feux des jours déclenchés, pas dans I1. | Comparer la surface médiane des feux des jours déclenchés avec celle de 2024 et 2025, et avec la Haute-Corse prise comme repère (pas comme groupe de comparaison valide). Un écart n'est lu que s'il dépasse la variation observée de 2024 à 2025. |
| Le contexte a changé | Une saison plus sèche ou plus humide change le nombre de jours de niveau 2 ou plus (I2) et le nombre de feux (I1, plus bruité quand il y a moins de feux). | Comparer avec les départements qui n'appliquent pas la recommandation : si leur nombre de jours de niveau 2 ou plus (même indice) et leur nombre de feux bougent dans le même sens, la météo explique la variation. Rapporter les variations à celles déjà observées : +58 % pour I2 de 2024 à 2025, +69 % pour le nombre de feux de 2023 à 2024. |
| La mesure a changé | Le nombre de feux ou leur date change sans changement réel : définition d'un feu (Q-3), alertes simultanées (règle R1, 5,4 % en 2024 et 4,3 % en 2025), complétude des données du SDIS 2A, pratiques de saisie. | Comparer les feux de 2027 du SDIS 2A avec la BDIFF de 2028 (même période, même définition) ; recalculer I1 avec la définition de 2024 et 2025 ; relire le taux de la règle R1 en 2027 et la part des feux sans date lisible. |

## 12. Question 4 (Saran DIABAGATE)

- **Ce que la Q4 évalue :** la Q4 ne mesure pas un effet sur les feux. Elle suit si l'écart entre le 2A et sa base de référence reste celui qui a servi à fixer le seuil de déclenchement. L'action est de s'appuyer sur la comparaison avec les autres départements pour fixer ce seuil (section 2).
- **Indicateur suivi :** I1 de la Q4, l'écart en points entre la part de jours avec au moins un feu du 2A et celle de la référence, aux niveaux 1 et 2 de la Météo des forêts. I2, le nombre de jours du 2A au niveau lu, sert de garde-fou (`kpi/fiche-indicateurs-saran-diabagate.md`).
- **Variation attendue :** aucune au-delà de la tolérance `[y points]`, à fixer avec le SDIS 2A : l'écart de 2027 reste à moins de `[y points]` de la valeur figée avant le 1er juin 2027, aux deux niveaux.
- **Référence et bruit :** en 2024-2025, l'écart du 2A est de +14,6 points au niveau 1 et de +17,6 au niveau 2 avec les 94 autres départements, de +6,3 et +9,7 avec la Haute-Corse, de +8,0 et +8,5 avec les 13 départements méditerranéens. Au niveau 2, l'écart varie de 3,5, 4,4 ou 10,2 points entre 2024 et 2025 selon la référence. Le niveau 1 n'est pas interprété (8 jours en 2025) et le seuil d'alerte n'est pas estimable.
- **Point de comparaison :** les trois références de la fiche restent côte à côte, et le choix se fige avant le 1er juin 2027 (D-019). Elles sont comparables au 2A parce qu'elles partagent le même indice (`niveau_j1`), la même source de feux (type F de la BDIFF), la même définition d'un feu et la même fenêtre de 120 jours.
- **Test sur l'historique :** au niveau 2, l'écart du 2A est positif avec les trois références les deux saisons (+19,6 puis +16,1 avec les 94 autres départements, +12,3 puis +7,9 avec la Haute-Corse, +14,0 puis +3,8 avec les départements méditerranéens). Le 2A reste donc au-dessus des références dans le même sens, mais l'écart baisse, et de 3,5 à 10,2 points selon la référence. L'historique est court : `niveau_j1` n'existe que depuis 2024 et l'export national de la BDIFF couvre 2024-2025 (D-016). Seule la Haute-Corse a un test plus long, sur la BDIFF 2006-2025, dans la section 10 : les variations d'un été à l'autre vont dans le même sens 8 fois sur 19.
- **Ce qui empêche la comparabilité parfaite :** le climat et la végétation du 2A, les pratiques de saisie des feux, les 94 autres départements dont beaucoup n'ont aucun lien avec la Corse (3,0 % de jours avec feu au niveau 1, contre 17,5 % en 2A), et la liste des 13 départements méditerranéens, choisie par Saran DIABAGATE sans source officielle ni critère forestier et validée ni par le groupe ni par le SDIS 2A.
- **Période :** avant, 2024 et 2025, soit 120 jours par saison (D-018). Après, la saison 2027 (jours du 4 juin au 1er octobre), mesurée en octobre 2027 sur les feux saisis par le SDIS 2A, puis confirmée avec la BDIFF en 2028 (D-020). Les parts de référence sont figées avant le 1er juin 2027 et ne sont pas recalculées avec les données de 2027.
- **Règle de lecture, fixée avant de regarder les résultats de 2027 :**
  1. On ne lit un niveau que si le 2A compte au moins 30 jours à ce niveau en 2027 (seuil plancher). Sinon, on écrit « pas de lecture ».
  2. L'écart de 2027 est la part de jours avec feu du 2A en 2027, moins la part de référence figée.
  3. Si chaque niveau lisible reste à moins de `[y points]` de la valeur figée, la référence tient. Si un niveau lisible la dépasse, on réexamine la référence pour 2028, sans conclure sur la cause.
  4. Le seuil d'alerte de I1 n'est pas estimable. Tant qu'il ne l'est pas, on n'attribue pas la variation de l'écart à une cause : on écrit « pas de conclusion » et on lit les variations de 3,5 à 10,2 points comme des repères, pas comme un seuil.
- **Les trois explications d'un changement de l'écart, et comment les départager :**

| Explication | Ce qu'on observerait si elle était vraie | Comment le vérifier |
|---|---|---|
| L'action a produit la variation | Le seuil appliqué en 2027 renforce le dispositif aux niveaux 1 et 2, et les feux du 2A baissent à ces niveaux : l'écart avec la référence diminue pendant que la référence reste stable. | Demander au SDIS 2A les jours où le dispositif a été renforcé aux niveaux 1 et 2 ; vérifier que l'écart ne baisse que les jours renforcés. |
| Autre chose a changé en même temps | La météo de 2027 déplace les jours entre niveaux, le nombre de feux baisse partout (tendance de la Corse), ou les références elles-mêmes changent : l'écart bouge sans que le dispositif y soit pour quelque chose. | Comparer le nombre de jours par niveau de 2027 à celui de 2024-2025 ; recalculer l'écart avec la BDIFF de 2027 (publiée en 2028) pour les trois références ; regarder si les 94 autres départements et la Haute-Corse bougent aussi. |
| Ce n'est pas un vrai changement | La variation reste dans l'ordre de grandeur observé sans cause (3,5 à 10,2 points) ; ou le 2A a moins de 30 jours au niveau lu ; ou les feux sont comptés autrement (saisie du SDIS 2A au lieu de la BDIFF, alertes simultanées de la règle R1 à 5,4 % en 2024 et 4,3 % en 2025, définition d'un feu Q-3). | Seuil plancher et intervalles de Wilson et de Newcombe (`src/analyse_comparaison.py`) ; règles de qualité R1 à R3 sur les données de 2027 ; comparaison des feux du SDIS 2A avec la BDIFF de 2028. |

- **Limites :** deux saisons seulement, donc une seule variation de l'écart et aucun seuil d'alerte estimable. Le niveau 1 est presque inobservable (57 jours en 2A sur deux saisons, 8 en 2025). Les intervalles supposent des jours indépendants, ce qui les rend trop étroits. Si le dispositif renforcé empêche des feux de partir, l'écart baisse alors que le dispositif fonctionne : ce biais ne se corrige pas avec nos données. Une corrélation entre le niveau et les feux ne dit pas pourquoi l'écart bouge. Enfin, le 2A est comparé à des références que ni le groupe ni le SDIS 2A n'ont validées.
