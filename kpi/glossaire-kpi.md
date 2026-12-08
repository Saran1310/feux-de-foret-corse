# Glossaire du cours de KPI

Dernière mise à jour : 2026-12-08 (ticket #137)

Ce glossaire définit les termes du cours de KPI utilisés dans `kpi/`. Les termes des sources et des données (BDIFF, Météo des forêts, feu de forêt, saison feux, etc.) sont dans `docs/glossaire.md` et ne sont pas recopiés ici. Quand deux sources diffèrent sur la définition d'un concept, la fiche le note dans « Divergences » et la rubrique « Règle retenue » tranche. Les termes de la séance 4 (baseline, ROI, hypothèse critique) seront ajoutés ensuite.

## Attribution

- **Définition :** Établir qu'une variation d'un indicateur vient de l'action recommandée. La recommandation n'est pas déployée, donc le projet écrit un plan d'attribution et n'a aucun résultat à présenter. L'effet attribuable est la variation de l'indicateur dans le territoire traité, moins sa variation dans le groupe de comparaison.
- **Sources et colonnes :** `kpi/03_attribution.md` (sections 4 à 6). Pas de colonne propre : le plan s'appuie sur les indicateurs des fiches et sur les colonnes `Département`, `Date de première alerte` et `niveau_j1`.
- **Divergences :** Une variation qui reste dans le bruit donne « pas de conclusion », ce qui ne veut pas dire « pas d'effet ». Quand le seuil d'alerte n'est pas estimable, le résultat se lit comme un repère, sans chiffre de conclusion.
- **Règle retenue :** On conclut à un effet seulement si l'écart entre le territoire traité et le groupe de comparaison dépasse le seuil d'alerte de l'indicateur (`kpi/03_attribution.md`, section 6).
- **Unité ou granularité :** Un écart, en points de pourcentage ou en jours, entre deux variations.
- **Exemple :** Pour la Q4, le territoire traité est la Corse-du-Sud, la période « avant » est 2024-2025 et la période « après » est la saison 2027.
- **Statut :** défini ; plan en cours d'écriture, une section par question
- **Origine de la définition :** Consigne du dossier KPI (partie E) et `kpi/03_attribution.md`.
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)

## Bruit

- **Définition :** Variation d'un indicateur d'une année à l'autre alors qu'aucune action n'a eu lieu. Elle donne l'ordre de grandeur de ce qui peut changer sans cause. On vérifie d'abord s'il y a une tendance.
- **Sources et colonnes :** Calcul : `src/analyse_comparaison.py`, section « Bruit » (BDIFF : `Date de première alerte`, `Département` ; Météo des forêts : `niveau_j1`). Détail dans la fiche Q4 (`kpi/fiche-indicateurs-saran-diabagate.md`).
- **Divergences :** Avec deux saisons, on observe une seule variation, qui dépend de la référence choisie (3,5, 4,4 ou 10,2 points au niveau 2). Au niveau 1, le 2A n'a que 8 jours en 2025, sous le plancher de 30 jours : la variation n'est pas interprétée.
- **Règle retenue :** Une variation qui reste dans le bruit ne permet pas de conclure (voir « Attribution »).
- **Unité ou granularité :** Points de pourcentage (variation de l'écart du 2A avec une référence entre deux saisons).
- **Exemple :** Niveau 2, 2A comparé aux 94 autres départements : écart de +19,6 points en 2024, de +16,1 en 2025, soit une variation de 3,5 points.
- **Statut :** vérifié dans les données (calcul reproductible) ; un seuil d'alerte n'est pas estimable avec deux saisons
- **Origine de la définition :** Consigne du dossier KPI (partie D) et fiche Q4 (ticket #134, pull request #135).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)

## Groupe de comparaison

- **Définition :** Territoires que la recommandation ne concerne pas et qui ont une météo et une tendance proches de celles du territoire traité. Ils servent à lire ce qui aurait changé sans l'action.
- **Sources et colonnes :** BDIFF (`Département`, `Date de première alerte`) et Météo des forêts (`niveau_j1`). Règle de choix dans `kpi/03_attribution.md`, section 4.
- **Divergences :** Pour la Q4, trois références restent côte à côte : les 94 autres départements, la Haute-Corse et 13 départements méditerranéens. Cette dernière liste a été choisie par Saran DIABAGATE, sans source officielle ni critère forestier, et n'est validée ni par le groupe ni par le SDIS 2A.
- **Règle retenue :** Le groupe est choisi avant de regarder les résultats de 2027. Sa comparabilité est testée sur l'historique (tendance, niveau, variations d'une année à l'autre), et on écrit pourquoi il est comparable (D-019, proposée, `kpi/decisions-kpi.md`).
- **Unité ou granularité :** Un ensemble de départements ou de communes.
- **Exemple :** Q4 : le 2A est comparé à la Haute-Corse, dont l'écart avec le 2A est de +12,3 points en 2024 et de +7,9 en 2025 au niveau 2.
- **Statut :** règle commune écrite ; choix du groupe de chaque question en cours
- **Origine de la définition :** Consigne du dossier KPI (partie E) et `kpi/03_attribution.md`.
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)

## Historique retenu

- **Définition :** Les saisons utilisées pour mesurer la situation de référence et le bruit d'un indicateur, avec la raison du choix.
- **Sources et colonnes :** Météo des forêts (`niveau_j1`) et BDIFF (`Date de première alerte`).
- **Divergences :** La BDIFF remonte à 2006. La Météo des forêts couvre aussi 2026 (jours du 29 mai au 6 octobre), mais les feux de 2026 sont exclus (D-009 de `docs/decisions.md`) : les niveaux et les feux ne se croisent que sur 2024 et 2025 (D-010 du même fichier). Un indicateur qui n'utilise que la BDIFF peut prendre un historique plus long. Un indicateur qui n'utilise que la Météo des forêts, sans feux, peut ajouter 2026. Dans les deux cas, la fiche le justifie. Deux définitions de l'été coexistent : la Q1 compte les feux de juin à septembre, par mois (`src/objectif_q1.py`), et les Q2, Q3 et Q4 utilisent la fenêtre de la Météo des forêts (du 4 juin au 1er octobre, 120 jours). La fiche « Saison feux » de `docs/glossaire.md` le signale déjà.
- **Règle retenue :** 2024 et 2025, soit 120 jours par saison (du 4 juin au 1er octobre), pour tout indicateur qui croise la Météo des forêts avec des feux (D-018, proposée, `kpi/decisions-kpi.md`). Chaque indicateur garde la fenêtre de sa source, écrite dans sa fiche, et deux indicateurs ne se comparent que sur la même fenêtre.
- **Unité ou granularité :** Une saison (120 jours par département).
- **Exemple :** Q4 : 240 jours par département sur les deux saisons, dont 139 feux en Corse-du-Sud.
- **Statut :** proposé, en attente de confirmation (D-018)
- **Origine de la définition :** Consigne du dossier KPI (partie D), D-009 et D-010 ; corrigée après la relecture d'Arouna TOURE (pull request #139).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)

## Intervalle de confiance

- **Définition :** Plage de valeurs compatible avec la mesure d'un indicateur. À 95 %, on s'attend à ce que la vraie valeur y soit dans 95 cas sur 100, si les hypothèses du calcul sont vraies.
- **Sources et colonnes :** Calcul : `src/analyse_comparaison.py` (Q4) et `src/indicateurs_q2.py` (Q2). Wilson pour une part, Newcombe pour la différence de deux parts.
- **Divergences :** Le calcul suppose des jours indépendants. Les jours consécutifs et les départements voisins se ressemblent, donc les vrais intervalles sont plus larges que ceux qui sont écrits.
- **Règle retenue :** On écrit l'intervalle à côté de la valeur chaque fois qu'elle repose sur peu de jours ou de feux, et on le lit comme un minimum d'incertitude.
- **Unité ou granularité :** Points de pourcentage, ou unité de l'indicateur.
- **Exemple :** Q4 : part de jours avec feu du 2A au niveau 2, 40,4 % [33,2 ; 48,0]. Q2 : valeur de départ de I1, 41,2 % [21,6 ; 64,0].
- **Statut :** défini ; hypothèse d'indépendance des jours non testée
- **Origine de la définition :** Fiches Q2 et Q4 (`kpi/fiche-indicateurs-arouna-toure.md`, `kpi/fiche-indicateurs-saran-diabagate.md`).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137), à la demande d'Arouna TOURE (pull request #139)

## Seuil d'alerte

- **Définition :** Seuil placé au-delà de la plus forte variation observée d'une année à l'autre, et lié à une décision écrite. Au-delà, on lit un écart comme un signal ; en dessous, on écrit « pas de conclusion ». Ce n'est pas la cible de l'objectif.
- **Sources et colonnes :** Calculé à partir de la variation d'une saison à l'autre (voir « Bruit »). Chaque fiche d'indicateur le donne ou écrit « non estimable » avec la raison.
- **Divergences :** Il faut plusieurs variations pour estimer une variation habituelle. Avec deux saisons, on n'en a qu'une : le seuil est alors « non estimable ».
- **Règle retenue :** Dans la fiche Q4, le seuil d'alerte est non estimable, et la tolérance `[y points]` de l'objectif reste à fixer avec le SDIS 2A.
- **Unité ou granularité :** Points de pourcentage, ou unité de l'indicateur.
- **Exemple :** Q4 : variation de 3,5, 4,4 et 10,2 points au niveau 2 selon la référence, sans seuil estimable.
- **Statut :** défini ; non estimable pour la Q4, autres fiches en cours
- **Origine de la définition :** Consigne du dossier KPI (partie D) et `kpi/03_attribution.md` (section 6).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)

## Seuil plancher

- **Définition :** Nombre minimal de jours (ou d'observations) en dessous duquel un indicateur n'est pas lu pour une saison, parce qu'une seule observation changerait trop sa valeur.
- **Sources et colonnes :** Fiches d'indicateurs : Q2 (10 jours de déclenchement), Q4 (30 jours par niveau).
- **Divergences :** Le seuil dépend de l'indicateur : 10 jours pour I1 de la Q2, 30 jours par niveau pour I2 de la Q4. Il ne se confond pas avec le seuil d'alerte, qui juge une variation.
- **Règle retenue :** Sous le plancher, l'indicateur n'est pas lu pour la saison. Il est cumulé avec la saison précédente ou la variation n'est pas interprétée.
- **Unité ou granularité :** Un nombre de jours.
- **Exemple :** Q2 : sur 17 jours de déclenchement, un jour pèse 5,9 points, et sur 3 jours (été 2024), il pèse 33,3 points. Q4 : le 2A n'a que 8 jours au niveau 1 en 2025, sous le plancher de 30 jours.
- **Statut :** défini
- **Origine de la définition :** Fiches Q2 et Q4 (`kpi/fiche-indicateurs-arouna-toure.md`, `kpi/fiche-indicateurs-saran-diabagate.md`).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137), à la demande d'Arouna TOURE (pull request #139)

## Situation de référence

- **Définition :** La situation à laquelle on compare la valeur d'un indicateur, choisie avant de regarder les résultats, en tenant compte de la saisonnalité. En S1, c'était la valeur de départ « [x %] » de l'objectif ; en S3, elle est mesurée.
- **Sources et colonnes :** Rubrique « Référence » de chaque fiche d'indicateurs (`kpi/fiche-indicateurs-*.md`) et section « Situation de référence » de chaque objectif (`kpi/objectif-*.md`).
- **Divergences :** Le vocabulaire varie : « valeur de départ » (S1 et S2) et « situation de référence » (S3) désignent la même chose. On écrit « situation de référence » dans les nouveaux textes.
- **Règle retenue :** On compare toujours une saison à d'autres saisons, jamais l'été à l'hiver. La référence est écrite avant de regarder les résultats de 2027.
- **Unité ou granularité :** Celle de l'indicateur (pourcentage, points, jours).
- **Exemple :** Q1 : 53,2 % des feux de l'été dans les communes prioritaires (74 feux sur 139, étés 2024 et 2025).
- **Statut :** défini
- **Origine de la définition :** Consigne du dossier KPI (parties B et D).
- **Ajouté par :** Saran DIABAGATE, 2026-12-08 (ticket #137)
