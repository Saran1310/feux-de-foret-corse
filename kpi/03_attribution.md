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

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test sur l'historique, la période, la règle de lecture avec le seuil d'alerte de la fiche, et les limites.

## 10. Question 2 (Arouna TOURE)

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test, la période, la règle de lecture avec le seuil d'alerte (ou « non estimable » avec la raison), et les limites.

## 11. Question 3 (Biolohf TCHATCHOUA)

À compléter : l'indicateur d'effet, le groupe de comparaison proposé et le résultat de son test, la période, la règle de lecture avec le seuil d'alerte (ou « non estimable » avec la raison), et les limites.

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
