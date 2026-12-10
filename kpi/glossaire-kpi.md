# Glossaire du cours de KPI

Dernière mise à jour : 2026-12-10 (ticket #164)

Ce glossaire définit les termes du cours de KPI utilisés dans `kpi/`. Les termes des sources et des données (BDIFF, Météo des forêts, feu de forêt, saison feux, etc.) sont dans `docs/glossaire.md` et ne sont pas recopiés ici : la section « Termes des sources et des données », en bas de ce fichier, renvoie vers chacun. Quand deux sources diffèrent sur la définition d'un concept, la fiche le note dans « Divergences » et la rubrique « Règle retenue » tranche. Les termes de la séance 4 (baseline, classement par impact et coût, coût évité, délai de retour, hypothèse critique, plafond du bénéfice, ROI, statut d'un chiffre) ont été ajoutés le 2026-12-09 (ticket #158).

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

## Baseline

- **Définition :** Ce qui se passe si l'on ne fait rien : les moyens, les coûts et les résultats sans la recommandation. Seul ce que la recommandation ajoute à la baseline entre dans le ROI ; ce qui est déjà payé ou fait sans le projet n'y entre pas.
- **Sources et colonnes :** `kpi/05_roi.md` (section 1). Pas de colonne : la baseline de la Q1 vient de la convention État - Collectivité de Corse de 2026 (19 patrouilles, 510 € par point de surveillance et par jour).
- **Divergences :** La consigne parle de « ne rien faire ». Pour le SDIS 2A, « ne rien faire » ne veut pas dire « zéro moyen » : la surveillance estivale existe déjà. On garde le sens de la consigne : la baseline est le dispositif actuel, inchangé.
- **Règle retenue :** La baseline est le dispositif en place avant la recommandation. Les 718 080 € de la surveillance estivale 2026 de la Corse-du-Sud sont dans la baseline et hors du ROI.
- **Unité ou granularité :** Euros, jours de travail, ou la valeur de l'indicateur sans action.
- **Exemple :** Q1 : les 19 patrouilles sont payées avec ou sans la liste de communes ; seuls les 15,5 jours de travail du départ et les 4 jours par an pour faire et mesurer la liste sont ajoutés.
- **Statut :** défini
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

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

## Classement par impact et coût

- **Définition :** Ordre dans lequel mener les objectifs retenus. Les objectifs dont une donnée nécessaire manque sont reportés d'abord ; les autres sont placés sur une matrice qui croise leur impact et leur coût, lus ensemble.
- **Sources et colonnes :** `kpi/04_classement.md` (sections 1 à 5), où sont écrites les règles des trois niveaux d'impact et des trois niveaux de coût.
- **Divergences :** Diviser l'impact par le coût donnerait un seul chiffre, mais il cache les deux valeurs : un objectif très utile et très cher peut avoir le même ratio qu'un objectif inutile et gratuit.
- **Règle retenue :** Pas de ratio. Impact et coût sont donnés côte à côte, en niveaux (fort, moyen, faible), parce que le coût d'un jour de dispositif n'est pas connu (D-011 de `docs/decisions.md`). Un bénéfice qui n'est qu'une hypothèse est classé avec cette réserve écrite.
- **Unité ou granularité :** Un rang par objectif (une question analytique Q1 à Q4).
- **Exemple :** Q1 : impact fort, coût faible, rang 1 ; Q2 : donnée manquante, reportée (section « Objectifs abandonnés ou reportés » de `kpi/decisions-kpi.md`).
- **Statut :** défini ; classement proposé, à valider par le groupe
- **Origine de la définition :** Consigne du dossier KPI (partie F).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

## Coût évité

- **Définition :** Bénéfice d'une recommandation qui ne rapporte aucune recette : la dépense ou la perte qui n'a pas lieu grâce à elle.
- **Sources et colonnes :** `kpi/05_roi.md` (section 4). Pour la Q1, un hectare non brûlé est valorisé par la restauration (5 000 à 10 000 €, ministère, 2026) et par les services rendus par la forêt pendant sa reconstitution (970 € par an pendant 10 ans, Centre d'analyse stratégique 2009 et ONF).
- **Divergences :** Deux façons de valoriser un hectare : ce que coûte sa restauration, ou ce que la société perd tant qu'il n'est pas reconstitué. La forêt méditerranéenne se régénère souvent seule, sans replantation (ONF) : la restauration n'est alors pas payée.
- **Règle retenue :** Le scénario prudent ne compte que les services perdus (9 700 € par hectare) ; les scénarios central et optimiste y ajoutent la restauration (17 200 € et 19 700 € par hectare). Chaque coût évité est mesuré par un indicateur du jeu.
- **Unité ou granularité :** Euros par saison.
- **Exemple :** Q1, scénario central : 5 % des 52,5 ha brûlés par été dans la liste évités, soit 45 123 € par saison pleine.
- **Statut :** défini ; la part évitée est une hypothèse (voir « Hypothèse critique »)
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

## Délai de retour

- **Définition :** L'année où le cumul net (bénéfices moins coûts, additionnés année après année) passe à zéro ou au-dessus. Il se lit avec l'horizon : un délai au-delà de l'horizon veut dire que la recommandation ne se rembourse pas dans la période étudiée.
- **Sources et colonnes :** `kpi/05_roi.md` (section 6, échéancier) ; calcul : `src/roi_q1.py`.
- **Divergences :** Aucune.
- **Règle retenue :** Les coûts initiaux, les coûts récurrents et les bénéfices sont séparés année par année. Le bénéfice de la première année est réduit tant que le dispositif n'est pas pleinement en place (50 % en 2027 pour la Q1).
- **Unité ou granularité :** Une année.
- **Exemple :** Q1 : retour en 2027 au scénario central ; pas de retour d'ici 2029 au scénario prudent.
- **Statut :** défini
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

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

## Hypothèse critique

- **Définition :** Le paramètre du ROI qui fait basculer la décision (ROI égal à zéro) pour la plus petite variation, en pourcentage. Il se trouve par le calcul, en faisant varier un paramètre à la fois.
- **Sources et colonnes :** `kpi/05_roi.md` (sections 7 et 8) ; calcul : `src/roi_q1.py`, section « Bascule ».
- **Divergences :** Deux paramètres de la Q1 basculent à la même variation (-69 %) : l'effet et les hectares brûlés dans la liste.
- **Règle retenue :** À variation égale, l'hypothèse critique est le paramètre le moins sourcé. Pour la Q1, c'est l'effet (aucune source), et non les hectares (mesurés sur dix étés).
- **Unité ou granularité :** Un paramètre et sa variation de bascule, en pourcentage.
- **Exemple :** Q1 : la part des hectares de la liste évitée par le meilleur placement des patrouilles ; si elle passe de 5 % à 1,53 %, le ROI tombe à zéro.
- **Statut :** vérifié par le calcul
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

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

## Plafond du bénéfice

- **Définition :** La plus grande valeur que le bénéfice peut atteindre, si la recommandation évitait tout ce qu'elle vise. Il est calculé sur la couche de données que lisent les indicateurs.
- **Sources et colonnes :** `kpi/05_roi.md` (section 4) ; calcul : `src/roi_q1.py`, sur l'export BDIFF de la Corse-du-Sud (couche bronze : `Code INSEE`, `Date de première alerte`, `Surface parcourue (m2)`), avec les fonctions de `src/objectif_q1.py`.
- **Divergences :** La moyenne des hectares dépend de quelques grands feux : avec l'été 2017, 52,5 ha par été dans la liste ; sans lui, 26,2 ha.
- **Règle retenue :** On garde la moyenne des étés 2016-2025, l'historique de la Q1 (D-018), sans retirer l'été 2017, et on écrit son poids.
- **Unité ou granularité :** Hectares par été, puis euros par été.
- **Exemple :** Q1 : 52,5 ha par été, soit 902 458 € par été au scénario central. Le bénéfice retenu n'en vise que 1 % à 10 %.
- **Statut :** vérifié dans les données (calcul reproductible)
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

## ROI

- **Définition :** Retour sur investissement : (bénéfices moins coûts) divisé par les coûts, sur un horizon écrit. Les coûts sont ceux que la recommandation ajoute à la baseline, en trois familles : initiaux (une fois), récurrents (chaque année, dont le coût de mesurer l'indicateur) et cachés.
- **Sources et colonnes :** `kpi/05_roi.md` (section 5) ; calcul : `src/roi_q1.py`.
- **Divergences :** Quand les coûts sont très petits, le ratio devient très grand sans que la décision soit plus sûre (Q1, scénario optimiste : +3 585 % pour 7 012 € de coûts). Le rapport du Sénat d'août 2022 sur le risque incendie propose de mieux prendre en compte la « valeur du sauvé », sans en faire un ratio rapporté aux coûts.
- **Règle retenue :** Le ROI est toujours donné avec les bénéfices et les coûts en euros à côté, et avec trois scénarios (prudent, central, optimiste). Chaque chiffre a un statut (voir « Statut d'un chiffre »).
- **Unité ou granularité :** Pourcentage, sur l'horizon choisi (trois saisons, 2027 à 2029, pour la Q1).
- **Exemple :** Q1 : -66,6 % (prudent), +226,0 % (central : 112 807 € de bénéfices pour 34 602 € de coûts), +3 585,0 % (optimiste).
- **Statut :** défini ; le bénéfice reste une hypothèse
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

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

## Statut d'un chiffre

- **Définition :** L'origine d'un chiffre, écrite à côté de lui : **sourcé** (établi, tiré d'une source citée ou des données), **estimé** (calculé à partir d'un chiffre sourcé, avec une règle écrite) ou **hypothèse** (supposé, sans source).
- **Sources et colonnes :** `kpi/05_roi.md` (section 2), où chaque paramètre du ROI a son statut ; `src/roi_q1.py`, où chaque constante est marquée S, E ou H.
- **Divergences :** Un chiffre qui vient d'un tableur ou d'un script n'est pas sourcé pour autant : il est estimé si la règle de calcul et le chiffre de départ sont écrits.
- **Règle retenue :** Aucun chiffre du dossier de ROI n'est partagé sans statut.
- **Unité ou granularité :** Un statut par chiffre.
- **Exemple :** 510 € par point de surveillance et par jour : sourcé ; 255 € par jour et par agent : estimé (510 € / 2 agents) ; 5 % d'hectares évités : hypothèse.
- **Statut :** défini
- **Origine de la définition :** Consigne du dossier KPI (partie G).
- **Ajouté par :** Arouna TOURE, 2026-12-09 (ticket #158)

## Termes des sources et des données

Ces termes sont définis une seule fois, dans `docs/glossaire.md` (D-024). Le tableau indique où lire chacun.

| Terme | Définition complète |
|---|---|
| BDIFF | [docs/glossaire.md, BDIFF](../docs/glossaire.md#bdiff) |
| Météo des forêts | [docs/glossaire.md, Météo des forêts](../docs/glossaire.md#météo-des-forêts) |
| SDIS 2A | [docs/glossaire.md, SDIS 2A](../docs/glossaire.md#sdis-2a) |
| Dispositif renforcé | [docs/glossaire.md, Dispositif renforcé](../docs/glossaire.md#dispositif-renforcé) |
| Patrouilles renforcées | [docs/glossaire.md, Patrouilles renforcées](../docs/glossaire.md#patrouilles-renforcées) |
| Danger élevé | [docs/glossaire.md, Danger élevé](../docs/glossaire.md#danger-élevé) |
| Feu de forêt | [docs/glossaire.md, Feu de forêt](../docs/glossaire.md#feu-de-forêt) |
| Départ de feu | [docs/glossaire.md, Départ de feu](../docs/glossaire.md#départ-de-feu) |
| Alertes simultanées | [docs/glossaire.md, Alertes simultanées](../docs/glossaire.md#alertes-simultanées) |
| Fausse alerte / feu manqué | [docs/glossaire.md, Fausse alerte / feu manqué](../docs/glossaire.md#fausse-alerte--feu-manqué) |
| Saison feux | [docs/glossaire.md, Saison feux](../docs/glossaire.md#saison-feux) |