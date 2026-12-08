# Journal des décisions du cours de KPI

Dernière mise à jour : 2026-12-08 (ticket #137)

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

## Objectifs abandonnés ou reportés

Aucun à ce jour. Le classement de la séance 4 les consignera, avec ce que chaque report coûte.
