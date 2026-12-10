# Journal des décisions du cours de KPI

Dernière mise à jour : 2026-12-10 (ticket #164)

Les décisions du cours de KPI (historique retenu, groupe de comparaison, période, indicateur impossible à calculer, objectifs abandonnés ou reportés) sont consignées ici. Les décisions du projet (rôles, sources, pipeline, qualité) restent dans `docs/decisions.md`. Une entrée s'ajoute en bas ; on ne supprime jamais une entrée, on en ajoute une qui la remplace. Les entrées ci-dessous sont proposées par la cheffe de projet et attendent la confirmation d'Ahmed PHILIPPE, de Biolohf TCHATCHOUA et d'Arouna TOURE.

## Décisions

### D-018 · Historique retenu pour estimer le bruit
- **Date :** 2026-12-08 (proposée)
- **Décidé par :** proposée par Saran DIABAGATE (cheffe de projet) à partir de la fiche Q4, à confirmer par les trois autres membres.
- **Contexte :** la séance 3 demande, pour chaque indicateur, une référence, un historique retenu, le bruit et un seuil d'alerte. La BDIFF remonte à 2006. La Météo des forêts couvre 2024, 2025 et 2026 (jours du 29 mai au 6 octobre en 2026), mais les feux de 2026 sont exclus (D-009 de `docs/decisions.md`) : les niveaux et les feux ne se croisent que sur 2024 et 2025 (D-010 du même fichier).
- **Options envisagées :** (A) 2024 et 2025, les deux saisons communes à la Météo des forêts et à la BDIFF ; (B) pour un indicateur qui n'utilise que la BDIFF, un historique plus long depuis 2006 ; (C) pour un indicateur qui n'utilise que la Météo des forêts, sans feux, ajouter 2026, dont la Météo des forêts est complète.
- **Décision :** l'historique retenu est 2024 et 2025, soit 120 jours par saison (du 4 juin au 1er octobre), pour tout indicateur qui utilise la Météo des forêts. Un indicateur qui n'utilise que la BDIFF peut prendre un historique plus long, et un indicateur qui n'utilise que la Météo des forêts peut ajouter 2026 sur la même fenêtre, à condition de le justifier dans sa fiche.
- **Raison :** avec deux saisons, on observe une seule variation, trop peu pour parler de variation habituelle. Le seuil d'alerte s'écrit alors « non estimable », avec la raison.
- **Conséquences :** pour la Q4, le bruit au niveau 2 est de 3,5 points (94 autres départements), 4,4 (Haute-Corse) et 10,2 (13 départements méditerranéens) ; le niveau 1 n'est pas interprété (8 jours en 2025) ; la tolérance `[y points]` reste à fixer avec le SDIS 2A. Pour la Q1, qui n'utilise que la BDIFF (option B), l'historique est celui des étés 2016 à 2025, justifié dans sa fiche : la liste de communes a besoin des 10 années précédentes. Le bruit de I1 est de 13,0 points (seuil d'alerte), celui de I2 n'est pas estimable, et le seuil de la règle d'attribution est de 75,8 points (pull request #138). La question Q-6 de `docs/decisions.md` reste ouverte pour une série plus longue.
- **Liens :** tickets #134 et #137 ; pull requests #135 et #139 ; `kpi/glossaire-kpi.md` (« Historique retenu », « Bruit », « Seuil d'alerte »)

### D-019 · Groupe de comparaison choisi avant les résultats
- **Date :** 2026-12-08 (proposée)
- **Décidé par :** proposée par Saran DIABAGATE, à confirmer par les trois autres membres. La règle commune est dans `kpi/03_attribution.md` (section 4), approuvée par Arouna TOURE, Ahmed PHILIPPE et Biolohf TCHATCHOUA (pull request #133).
- **Contexte :** l'attribution compare le territoire traité à un groupe que la recommandation ne concerne pas. Un groupe choisi après avoir vu les résultats biaiserait la lecture.
- **Options envisagées :** choisir le groupe après la saison 2027 ; le choisir avant et tester sa comparabilité sur l'historique.
- **Décision :** le groupe de comparaison de chaque question est choisi avant le 1er juin 2027, sans regarder les résultats de 2027. Sa comparabilité est testée sur l'historique (tendance, niveau, variations d'une année à l'autre) et on écrit pourquoi il est comparable et ce qui l'empêche de l'être parfaitement.
- **Raison :** un choix après coup permettrait de trouver un effet en changeant de groupe.
- **Conséquences :** chaque question propose son groupe dans sa section de `kpi/03_attribution.md`. Pour la Q4, trois références restent côte à côte (94 autres départements, Haute-Corse, 13 départements méditerranéens) et le choix se fige avant le 1er juin 2027.
- **Liens :** ticket #132 ; pull request #133 ; `kpi/03_attribution.md` ; `kpi/glossaire-kpi.md` (« Groupe de comparaison »)

### D-020 · Période avant et après l'action
- **Date :** 2026-12-08 (proposée)
- **Décidé par :** proposée par Saran DIABAGATE, à confirmer par les trois autres membres.
- **Contexte :** pour attribuer une variation à l'action, il faut une période « avant » et une période « après », avec les mêmes règles des deux côtés.
- **Options envisagées :** comparer la saison 2027 à la seule saison 2025 ; la comparer à l'ensemble de l'historique retenu.
- **Décision :** « avant » = les saisons déjà observées (D-018) ; « après » = la saison 2027, soit les jours du 4 juin au 1er octobre pour les indicateurs qui utilisent la Météo des forêts, et juin à septembre (mois de la date de première alerte) pour la Q1, qui n'utilise que la BDIFF. Les deux côtés utilisent la même saison des feux (D-009), la même définition d'un feu (type F de la BDIFF, sans seuil de surface, la question Q-3 restant ouverte) et les mêmes sources.
- **Raison :** une comparaison à une seule saison serait dominée par le bruit.
- **Conséquences :** la mesure d'octobre 2027 se fait sur les feux saisis par le SDIS 2A, puis elle est confirmée avec la BDIFF en 2028.
- **Liens :** `kpi/03_attribution.md` (section 5) ; `kpi/objectif-saran-diabagate.md`

### D-021 · Indicateur impossible à calculer : approximer, ou écrire « non estimable »
- **Date :** 2026-12-08 (proposée)
- **Décidé par :** proposée par Saran DIABAGATE, à confirmer par les trois autres membres.
- **Contexte :** certaines valeurs ne se calculent pas avec les sources ouvertes : la prévision de déclenchement du SDIS 2A, le seuil d'alerte avec deux saisons, la tolérance `[y points]`.
- **Options envisagées :** collecter la donnée manquante ; approximer avec les données disponibles en le disant ; renoncer à l'indicateur.
- **Décision :** collecter quand la source existe (demande au SDIS 2A) ; sinon approximer avec la meilleure source disponible, en déclarant l'approximation ; sinon écrire « non estimable » avec la raison, sans inventer de valeur.
- **Raison :** une valeur inventée ferait passer une hypothèse pour un fait.
- **Conséquences :** deux saisons de Météo des forêts donnent une approximation (D-010 de `docs/decisions.md`) ; le seuil d'alerte de la Q4 est « non estimable » (D-018) ; la tolérance `[y points]` reste à fixer avec le SDIS 2A.
- **Liens :** D-010 et D-011 de `docs/decisions.md` ; fiche Q4 (`kpi/fiche-indicateurs-saran-diabagate.md`)

### D-022 · Méthode du classement des objectifs
- **Date :** 2026-12-09 (proposée)
- **Décidé par :** proposée par Arouna TOURE, à confirmer par Saran DIABAGATE (cheffe de projet), Ahmed PHILIPPE et Biolohf TCHATCHOUA.
- **Contexte :** la séance 4 demande de classer les objectifs retenus et de dire ce que l'on abandonne ou reporte. Le coût d'un jour de dispositif renforcé et le budget du SDIS 2A ne sont pas connus (D-011 de `docs/decisions.md`).
- **Options envisagées :** (A) un score unique, impact divisé par coût ; (B) une matrice qui croise impact et coût, en niveaux (fort, moyen, faible), après avoir écarté les objectifs dont une donnée manque ; (C) un classement en euros.
- **Décision :** option B. Les objectifs dont une donnée nécessaire manque et ne peut pas être remplacée avant le 1er juin 2027 sont reportés d'abord. Les autres sont placés sur la matrice ; les règles des niveaux sont écrites dans `kpi/04_classement.md` (section 1).
- **Raison :** un ratio cache les deux valeurs (consigne, partie F) ; des montants en euros supposeraient le coût d'un jour de dispositif, qui n'est pas connu.
- **Conséquences :** rang 1 : Q1 ; rang 2 : Q3 ; rang 3 : Q4 ; Q2 reportée (voir « Objectifs abandonnés ou reportés »). Le dossier de ROI porte sur la Q1 (`kpi/05_roi.md`). Si le SDIS 2A communique le coût d'un jour et son budget, le classement est à refaire.
- **Liens :** ticket #156 ; pull request #157 ; `kpi/04_classement.md` ; `kpi/glossaire-kpi.md` (« Classement par impact et coût »)

### D-023 · Baseline et horizon du ROI de la Q1
- **Date :** 2026-12-09 (proposée)
- **Décidé par :** proposée par Arouna TOURE, à confirmer par Ahmed PHILIPPE (responsable de la Q1) et par Saran DIABAGATE.
- **Contexte :** le ROI ne compte que ce que la recommandation ajoute à la baseline. En Corse-du-Sud, 19 patrouilles de forestiers-sapeurs surveillent déjà les massifs l'été, pour 718 080 € HT en 2026 (convention État - Collectivité de Corse). La part des hectares que le meilleur placement des patrouilles éviterait n'a aucune source.
- **Options envisagées :** compter la surveillance estivale dans les coûts ; la laisser dans la baseline et ne compter que le travail ajouté. Pour l'horizon : une saison, ou trois saisons.
- **Décision :** la surveillance estivale existante est dans la baseline et hors du ROI ; seuls entrent les jours de travail ajoutés (15,5 au départ, 4 par an, dont le coût de mesurer l'indicateur) et le coût caché du report du risque hors liste. L'horizon est de trois saisons (2027, 2028, 2029). La part d'hectares évitée est traitée comme une hypothèse, avec trois scénarios (1 %, 5 %, 10 %), selon la règle de D-021 (ne pas inventer de valeur).
- **Raison :** la recommandation ne crée aucune patrouille. Trois saisons, parce que la liste se refait chaque année et que le plan d'attribution demande de cumuler les étés (`kpi/03_attribution.md`, section 9).
- **Conséquences :** ROI de -66,6 % (prudent), +226,0 % (central) et +3 585,0 % (optimiste) ; l'hypothèse critique est la part d'hectares évitée (bascule à 1,53 % au lieu de 5 %). L'effet attendu est trop petit pour être confirmé par la règle de lecture du plan d'attribution en trois saisons : le ROI reste une hypothèse.
- **Liens :** ticket #156 ; pull request #157 ; `kpi/05_roi.md` ; `src/roi_q1.py` ; `kpi/glossaire-kpi.md` (« Baseline », « ROI », « Hypothèse critique »)

### D-024 · Termes des sources et des données dans le glossaire du cours
- **Date :** 2026-12-10
- **Décidé par :** proposée par Saran DIABAGATE (cheffe de projet) ; accord d'Ahmed PHILIPPE, de Biolohf TCHATCHOUA et d'Arouna TOURE donné dans le groupe le 2026-12-10.
- **Contexte :** la consigne demande que tout ce qui est évalué soit dans `kpi/` et qu'on ne se répète pas. Les termes des sources et des données sont définis dans `docs/glossaire.md`. Les fiches de `kpi/` les utilisent souvent (BDIFF, SDIS 2A, Météo des forêts, dispositif renforcé).
- **Options envisagées :** (A) ne rien changer ; (B) ajouter dans `kpi/glossaire-kpi.md` un tableau qui renvoie vers chaque fiche de `docs/glossaire.md` ; (C) recopier les définitions dans `kpi/`.
- **Décision :** option B.
- **Raison :** chaque définition reste écrite à un seul endroit, comme la consigne le demande, et le glossaire du cours se lit en entier depuis `kpi/`. Recopier aurait donné deux versions à tenir à jour.
- **Conséquences :** si une définition change, on ne modifie que `docs/glossaire.md`. Si une fiche de `kpi/` utilise un nouveau terme, on ajoute une ligne au tableau.
- **Liens :** ticket #164 ; `docs/glossaire.md` ; `kpi/glossaire-kpi.md` (section « Termes des sources et des données »)

## Objectifs abandonnés ou reportés

Le classement de la séance 4 (`kpi/04_classement.md`, D-022) n'abandonne aucun objectif ; il en reporte un en entier et deux en partie.

### Q2 · Moins de jours de déclenchement sans feu (reporté)
- **Date :** 2026-12-09 (proposée par Arouna TOURE, responsable de la Q2, à confirmer par le groupe)
- **Ce qui est reporté :** l'objectif de faire passer de 41,2 % à 33 % la part des jours de déclenchement sans feu (`kpi/objectif-arouna-toure.md`).
- **Pourquoi :** une donnée manque. Le SDIS 2A n'a communiqué ni son seuil actuel (D-011 de `docs/decisions.md`) ni le critère à ajouter à l'indice (vent ou sécheresse) ; sans ce critère, aucune règle testée n'atteint la cible. L'impact est aussi faible : environ 0,7 jour de dispositif par été.
- **Ce que ça coûte :** les jours de déclenchement sans feu restent à 41,2 % (7 sur 17 en deux étés), soit environ 3,5 jours de dispositif par été sans feu au niveau 3 ; la question des fausses alertes soulevée par les chefs de centre reste sans réponse en 2027.
- **Ce que l'on garde :** I1 et I2 de la Q2 restent suivis comme indicateurs de contexte, sans coût (couche or).
- **Condition de reprise :** le SDIS 2A communique son seuil actuel et un critère de déclenchement en plus de l'indice.

### Q3 · Plafond de jours du seuil de déclenchement (reporté en partie)
- **Date :** 2026-12-09 (proposée par Arouna TOURE, à confirmer par Biolohf TCHATCHOUA, responsable de la Q3)
- **Ce qui est reporté :** la fixation du plafond [92] jours par été. Le choix entre niveau 2 et niveau 3 reste présenté à la direction, chiffré en jours et en feux couverts.
- **Pourquoi :** le nombre de jours finançables et le coût d'un jour ne sont pas connus (D-011 de `docs/decisions.md`).
- **Ce que ça coûte :** tant que le budget n'est pas connu, la saison 2027 garde le seuil actuel du SDIS 2A, que nous ne connaissons pas : on ne sait pas s'il couvre 9,4 % ou 89,9 % des feux.
- **Condition de reprise :** le SDIS 2A communique son budget et le coût d'un jour de dispositif.

### Q4 · Contrôle d'octobre 2027 de la base de référence (reporté en partie)
- **Date :** 2026-12-09 (proposée par Arouna TOURE, à confirmer par Saran DIABAGATE, responsable de la Q4)
- **Ce qui est reporté :** l'étape 2 de l'objectif (vérifier en octobre 2027 l'écart avec la base). L'étape 1 (choisir et figer la base avant le 1er juin 2027) est gardée, car elle ne coûte presque rien.
- **Pourquoi :** la tolérance [y points] n'est pas fixée ; sans elle, l'écart de 2027 ne se lit pas.
- **Ce que ça coûte :** le seuil de la Q3 se fixe sur deux saisons du 2A seul (17 jours au niveau 3) ou sur une base dont la proximité n'est pas confirmée.
- **Condition de reprise :** la tolérance [y points] est fixée avec le SDIS 2A.
