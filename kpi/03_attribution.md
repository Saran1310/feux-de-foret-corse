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

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test sur l'historique, la période, la règle de lecture avec le seuil d'alerte de la fiche, et les limites.

## 10. Question 2 (Arouna TOURE)

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test, la période, la règle de lecture avec le seuil d'alerte (ou « non estimable » avec la raison), et les limites.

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

**Trois explications possibles d'une variation en 2027.** Si I1 ou I2 change en 2027, trois causes sont possibles. Le tableau dit, pour chacune, ce qu'on observerait et comment on le vérifierait.

| Explication | Ce qu'on observerait | Comment le vérifier |
|---|---|---|
| L'action a joué | Avec le seuil retenu, I1 resterait au moins égal à la cible et I2 au plus égal au plafond. L'effet réel du dispositif (des feux éteints plus tôt, donc plus petits ou absents des données) se verrait dans la surface parcourue des feux des jours déclenchés, pas dans I1. | Comparer la surface médiane des feux des jours déclenchés avec celle de 2024 et 2025, et avec la Haute-Corse prise comme repère (pas comme groupe de comparaison valide). Un écart n'est lu que s'il dépasse la variation observée de 2024 à 2025. |
| Le contexte a changé | Une saison plus sèche ou plus humide change le nombre de jours de niveau 2 ou plus (I2) et le nombre de feux (I1, plus bruité quand il y a moins de feux). | Comparer avec les départements qui n'appliquent pas la recommandation : si leur nombre de jours de niveau 2 ou plus (même indice) et leur nombre de feux bougent dans le même sens, la météo explique la variation. Rapporter les variations à celles déjà observées : +58 % pour I2 de 2024 à 2025, +69 % pour le nombre de feux de 2023 à 2024. |
| La mesure a changé | Le nombre de feux ou leur date change sans changement réel : définition d'un feu (Q-3), alertes simultanées (règle R1, 5,4 % en 2024 et 4,3 % en 2025), complétude des données du SDIS 2A, pratiques de saisie. | Comparer les feux de 2027 du SDIS 2A avec la BDIFF de 2028 (même période, même définition) ; recalculer I1 avec la définition de 2024 et 2025 ; relire le taux de la règle R1 en 2027 et la part des feux sans date lisible. |

## 12. Question 4 (Saran DIABAGATE)

À compléter : dire si la Q4 évalue une action ou si elle sert de comparaison pour les autres questions, puis écrire le groupe de comparaison (le reste de la France), la période, la règle de lecture et les limites.
