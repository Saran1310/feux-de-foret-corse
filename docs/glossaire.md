# Glossaire — Corse

Dernière mise à jour : 2026-12-08 (version 2, ticket #137)

Version 1 : les fiches « Feu de forêt », « BDIFF », « Météo des forêts », « Danger élevé » et « Saison feux » sont complétées avec les noms de colonnes et les chiffres relevés dans les fichiers de `data/raw/`, et la fiche « Alertes simultanées » est ajoutée. Version 2 : cinq fiches s'ajoutent pour la séance 3 (« Attribution », « Bruit », « Groupe de comparaison », « Historique retenu », « Seuil d'alerte »). Les autres fiches sont inchangées depuis la version 0 (D-003). Une définition reste « à vérifier » tant que la documentation de la source ne l'a pas confirmée ; « vérifié dans les données » veut dire que les colonnes et l'exemple ont été relevés dans le fichier, pas que la définition est validée.

## Alertes simultanées

- **Définition :** Plusieurs feux de la BDIFF qui ont la même commune (`Code INSEE`) et la même date et heure de première alerte, à la minute près. Ce peut être plusieurs départs réels signalés ensemble, ou un même feu saisi plusieurs fois : la BDIFF ne permet pas de trancher.
- **Sources et colonnes :** BDIFF : `Code INSEE`, `Date de première alerte`. Contrôlé par la règle R1 de `src/regles_qualite.py`.
- **Divergences :** Compter en feux (une ligne = un feu) ou en alertes distinctes change les indicateurs : l'indicateur I1 de la Q1 vaut 53,2 % en feux (74 sur 139) et 49,6 % en alertes distinctes (64 sur 129) sur les étés 2024-2025.
- **Règle retenue :** R1 : alerter (sans bloquer) si les feux en trop dépassent 2,0 % des feux d'une année. Les feux en trop d'un groupe sont tous ses feux sauf un. Les livrables comptent en feux et donnent l'écart en alertes distinctes (`docs/qualite/regles-et-rapport-qualite.md`).
- **Unité ou granularité :** Un groupe de feux : une commune, une minute.
- **Exemple :** Calcatoggio (`2A048`), alerte du 2025-08-26 à 15 h 11 : trois feux (numéros 11662, 11663 et 11665 de 2025), de 0,2, 1,6 et 0,6 ha. Sur 2006-2025, le 2A compte 86 feux répartis en 40 groupes, soit 46 feux en trop sur 4 694 (1,0 %) ; 5,4 % de feux en trop en 2024 et 4,3 % en 2025, au-dessus du seuil de R1.
- **Statut :** vérifié dans les données ; l'interprétation (doublon ou départs multiples) reste à demander au SDIS 2A
- **Origine de la définition :** Règle de qualité R1 (ticket #22, pull request #108) ; repérée aussi dans le profil de l'export national (91 feux répartis en 42 groupes, soit 49 feux en trop sur 3 908, `docs/qualite/profil-bdiff-france.md`).
- **Ajouté par :** Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## Attribution

- **Définition :** Rattacher la variation d'un indicateur à l'action recommandée, et non à autre chose. La recommandation n'est pas déployée : le projet écrit un plan d'attribution, pas un résultat. L'effet attribuable est la variation de l'indicateur dans le territoire traité, moins sa variation dans le groupe de comparaison.
- **Sources et colonnes :** `kpi/03_attribution.md` (sections 4 à 6). Pas de colonne propre : le plan s'appuie sur les indicateurs des fiches et sur les colonnes `Département`, `Date de première alerte` et `niveau_j1`.
- **Divergences :** Une variation qui reste dans le bruit donne « pas de conclusion », ce qui ne veut pas dire « pas d'effet ». Quand le seuil d'alerte n'est pas estimable, le résultat se lit comme un repère, sans chiffre de conclusion.
- **Règle retenue :** On conclut à un effet seulement si l'écart entre le territoire traité et le groupe de comparaison dépasse le seuil d'alerte de l'indicateur (`kpi/03_attribution.md`, section 6).
- **Unité ou granularité :** Un écart, en points de pourcentage ou en jours, entre deux variations.
- **Exemple :** Pour la Q4, le territoire traité est la Corse-du-Sud, la période « avant » est 2024-2025 et la période « après » est la saison 2027.
- **Statut :** défini ; plan en cours d'écriture, une section par question
- **Origine de la définition :** Séance 3 (« Mesurer un indicateur ») et `kpi/03_attribution.md`.
- **Ajouté par :** Saran DIABAGATE, v2, 2026-12-08 (ticket #137)

## BDIFF

- **Définition :** Base de données sur les incendies de forêt en France, éditée par le ministère de l'Agriculture et hébergée par l'IGN. Elle recense chaque feu avec sa date de première alerte, sa commune, ses surfaces et, quand elle est connue, sa cause. Source de référence du projet pour les feux (D-013).
- **Sources et colonnes :** Exports CSV de la consultation publique, copiés à l'identique dans `data/raw/` (D-015, D-016) : `bdiff_2A_2006_2025.csv`, `bdiff_2B_2006_2025.csv`, `bdiff_france_2024_2025.csv`. 24 colonnes ; celles utilisées : `Année`, `Numéro`, `Département`, `Code INSEE`, `Nom de la commune`, `Date de première alerte`, `Surface parcourue (m2)` et les sous-surfaces, `Nature` (cause), `Décès ou bâtiments touchés`. Clé unique : `Année` + `Numéro` (`Numéro` seul n'est pas unique).
- **Divergences :** Pas de coordonnées précises : le lieu s'arrête à la commune. Les surfaces sont en m2 (1 ha = 10 000 m2). La cause (`Nature`) est vide pour 47 % des feux du 2A. L'en-tête des exports a 3 lignes d'information pour un département, 2 pour la France entière. Ses définitions peuvent différer de celles de Prométhée et du SDIS (voir « Feu de forêt »).
- **Règle retenue :** BDIFF comme source de référence pour les feux (D-013) ; feux de 2026 exclus (D-009) ; copie exacte en couche bronze, transformations à partir de la couche argent (D-015).
- **Unité ou granularité :** Un feu, rattaché à une commune et à une date et heure de première alerte. Export 2A : 4 694 feux de 2006 à 2025, 124 communes.
- **Exemple :** Année 2025, numéro 9246, Sari-Solenzara (`2A269`), alerte le 2025-06-23 à 16 h 49, `Surface parcourue (m2)` = 1 821 100 (182 ha), dont 1 817 600 m2 de forêt : le plus grand feu du 2A en 2025.
- **Statut :** vérifié dans les données (colonnes, clé, exemple) ; définitions officielles à recopier depuis le document « Définitions » du site
- **Origine de la définition :** Fiche de source `docs/sources/fiche-bdiff.md`, profils `docs/qualite/profil-bdiff.md`, `profil-bdiff-2b.md` et `profil-bdiff-france.md`.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17 ; complété par Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## Bruit

- **Définition :** Variation d'un indicateur d'une saison à l'autre alors qu'aucune action n'a eu lieu. Elle donne l'ordre de grandeur de ce qui peut changer sans cause.
- **Sources et colonnes :** Calcul : `src/analyse_comparaison.py`, section « Bruit » (BDIFF : `Date de première alerte`, `Département` ; Météo des forêts : `niveau_j1`). Détail dans la fiche Q4 de `kpi/fiche-indicateurs-saran-diabagate.md`.
- **Divergences :** Avec deux saisons, on observe une seule variation, qui dépend de la référence choisie (3,5, 4,4 ou 10,2 points au niveau 2). Au niveau 1, le 2A n'a que 8 jours en 2025, sous le plancher de 30 jours : la variation n'est pas interprétée.
- **Règle retenue :** Une variation qui reste dans le bruit ne permet pas de conclure (voir « Attribution »).
- **Unité ou granularité :** Points de pourcentage (variation de l'écart du 2A avec une référence entre deux saisons).
- **Exemple :** Niveau 2, 2A comparé aux 94 autres départements : écart de +19,6 points en 2024, de +16,1 en 2025, soit une variation de 3,5 points.
- **Statut :** vérifié dans les données (calcul reproductible) ; un seuil d'alerte n'est pas estimable avec deux saisons
- **Origine de la définition :** Séance 3 et fiche Q4 (ticket #134, pull request #135).
- **Ajouté par :** Saran DIABAGATE, v2, 2026-12-08 (ticket #137)

## Chef de centre

- **Définition :** Officier ou sous-officier qui commande un centre d'incendie et de secours (une caserne) du SDIS. Ce sont des chefs de centre qui disent à la direction que l'indice annonce souvent un danger élevé sans feu, et que des feux partent certains jours où l'indice est au plus bas.
- **Sources et colonnes :** Aucune donnée : c'est un témoignage de la commande, à interroger.
- **Divergences :** Leurs constats sont des impressions, pas des chiffres. Il faut les vérifier avec les données (voir « Fausse alerte / feu manqué »).
- **Règle retenue :** sans objet
- **Unité ou granularité :** Un centre d'incendie et de secours (CIS).
- **Exemple :** À demander au SDIS : quels centres et quels jours ont été cités.
- **Statut :** à vérifier
- **Origine de la définition :** Analyses individuelles d'Ahmed et d'Arouna, et commande du SDIS 2A.
- **Ajouté par :** Ahmed PHILIPPE et Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## CODIS

- **Définition :** Centre opérationnel départemental d'incendie et de secours : il coordonne les interventions du département.
- **Sources et colonnes :** Aucune donnée identifiée. Il peut être la porte d'entrée pour les données d'intervention du SDIS.
- **Divergences :** Aucune divergence repérée. Le terme n'apparaît que dans l'analyse d'Arouna.
- **Règle retenue :** sans objet
- **Unité ou granularité :** Un centre par département.
- **Exemple :** À demander au SDIS.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna. À confirmer avec le SDIS.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Concentration des moyens

- **Définition :** Affectation prioritaire des moyens humains et financiers du SDIS sur certaines zones ou certaines périodes, parce que le budget ne permet pas de renforcer le dispositif partout, tout l'été. C'est la première question de la commande.
- **Sources et colonnes :** Aucune donnée : les moyens réellement disponibles et les critères de répartition sont à demander au SDIS.
- **Divergences :** La commande ne dit pas ce qu'est une zone prioritaire. Les critères utilisés par le SDIS sont inconnus.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Une zone ou une période (à préciser).
- **Exemple :** À demander au SDIS.
- **Statut :** à vérifier
- **Origine de la définition :** Commande du SDIS 2A et analyse individuelle de Saran.
- **Ajouté par :** Saran DIABAGATE, 2026-11-17

## Danger élevé

- **Définition :** Niveau de danger de feu de forêt annoncé par la Météo des forêts. Quand un chef de centre dit que l'indice « annonce un danger élevé », il faut préciser de quel niveau il parle.
- **Sources et colonnes :** Météo des forêts, colonne `niveau_j1` (voir « Météo des forêts »), croisée avec `Date de première alerte` de la BDIFF.
- **Divergences :** « Danger élevé » peut désigner le niveau 3 (orange) seul, les niveaux 3 et 4 ; le seuil de déclenchement pourrait aussi être placé dès le niveau 2. Le choix change tout : sur la fenêtre des étés 2024-2025 en Corse-du-Sud (240 jours), le niveau 2 ou plus couvre 183 jours et 89,9 % des feux, le niveau 3 ou plus 17 jours et 9,4 % des feux. Le niveau 4 n'a jamais été annoncé sur ces deux saisons.
- **Règle retenue :** à décider par le groupe avec le SDIS (question Q-1 ; le seuil actuel du SDIS est demandé, D-011).
- **Unité ou granularité :** Un niveau (1 à 4) par département et par jour.
- **Exemple :** Corse-du-Sud, étés 2024-2025 : 57 jours au niveau 1, 166 au niveau 2, 17 au niveau 3, 0 au niveau 4.
- **Statut :** à vérifier (Q-1 ouverte)
- **Origine de la définition :** Analyses individuelles de Tchatchoua, d'Arouna et d'Ahmed ; chiffres du diagnostic de binôme `kpi/diagnostic-binome-ahmed-biolohf.md` et de `kpi/02_fiches_indicateurs.md`.
- **Ajouté par :** Biolohf TCHATCHOUA, Arouna TOURE et Ahmed PHILIPPE, repris par Saran DIABAGATE, 2026-11-17 ; complété par Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## Danger et risque

- **Définition :** Le danger est ce que mesure la météo : des conditions favorables au feu. Le risque est la probabilité qu'un feu parte réellement. Un danger élevé ne veut pas dire qu'un feu va se déclarer.
- **Sources et colonnes :** Notion transversale : elle concerne le niveau de la Météo des forêts et les feux de la base des incendies.
- **Divergences :** Arouna insiste sur cette différence : la plupart des départs sont d'origine humaine. Ahmed décrit l'IFM comme un indicateur du risque d'éclosion. Voir « IFM ».
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Sans objet.
- **Exemple :** Un jour de danger élevé sans aucun feu.
- **Statut :** à vérifier
- **Origine de la définition :** Analyses individuelles d'Arouna et de Saran (remarque sur les données).
- **Ajouté par :** Arouna TOURE et Saran DIABAGATE, 2026-11-17

## Départ de feu

- **Définition :** Début d'un incendie de forêt ou de végétation recensé par les secours, quelle que soit la surface brûlée au final (éclosion). C'est l'expression utilisée par la direction du SDIS dans sa commande.
- **Sources et colonnes :** Base des feux (BDIFF, Prométhée) et interventions du SDIS : date, commune, surface. À identifier.
- **Divergences :** La direction parle de départs de feu, une source recense des feux de forêt, une autre des interventions pour incendie. Ce ne sont peut-être pas les mêmes événements. Voir « Feu de forêt ».
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un événement (un départ de feu), avec sa date et sa localisation.
- **Exemple :** À trouver dans une source.
- **Statut :** à vérifier
- **Origine de la définition :** Commande du SDIS 2A et analyses individuelles de Saran et d'Ahmed.
- **Ajouté par :** Saran DIABAGATE et Ahmed PHILIPPE, 2026-11-17

## Département

- **Définition :** Territoire administratif de la Corse (2A Corse-du-Sud, 2B Haute-Corse), identifié par un code INSEE. C'est aussi l'échelle à laquelle la Météo des forêts donne son niveau de danger.
- **Sources et colonnes :** Limites administratives (Admin Express, IGN) : codes département et commune.
- **Divergences :** Le périmètre du SDIS 2A peut ne pas être le même que celui du département. Il faut utiliser des codes cohérents : 2A et 2B, pas 20 (ancien code de la Corse).
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un département (2A ou 2B).
- **Exemple :** 2A = Corse-du-Sud ; 2B = Haute-Corse.
- **Statut :** à vérifier
- **Origine de la définition :** Analyses individuelles de Tchatchoua et d'Arouna.
- **Ajouté par :** Biolohf TCHATCHOUA et Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## DFCI

- **Définition :** Défense des forêts contre l'incendie : l'ensemble des aménagements de prévention, comme les pistes, les points d'eau et le débroussaillement.
- **Sources et colonnes :** Aucune source identifiée à ce stade.
- **Divergences :** Aucune divergence repérée. Le terme n'apparaît que dans l'analyse d'Arouna et reste à lier à la question de la prévention.
- **Règle retenue :** sans objet
- **Unité ou granularité :** Sans objet.
- **Exemple :** À trouver.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Dispositif renforcé

- **Définition :** Mobilisation supplémentaire du SDIS pendant les périodes à risque : patrouilles, guet, pré-positionnement de véhicules, avec des moyens terrestres ou aériens. Il est déclenché avant tout départ de feu. C'est ce que la direction veut déclencher à partir d'un certain niveau de l'indice.
- **Sources et colonnes :** Aucune source publique. Les déclenchements, les effectifs et le coût journalier sont à demander au SDIS (données internes).
- **Divergences :** La commande ne précise pas ce que le dispositif contient exactement, ni ce qu'il coûte par jour. Les « patrouilles renforcées » n'en sont qu'une partie.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Une journée de dispositif, par zone ou par centre (à préciser).
- **Exemple :** À demander au SDIS.
- **Statut :** à vérifier
- **Origine de la définition :** Commande du SDIS 2A, analyses individuelles de Tchatchoua, d'Arouna, d'Ahmed et de Saran. À confirmer avec le SDIS.
- **Ajouté par :** Biolohf TCHATCHOUA, Arouna TOURE, Ahmed PHILIPPE et Saran DIABAGATE, 2026-11-17

## Emprise géographique

- **Définition :** Territoire couvert par une donnée ou une analyse, par exemple la Corse-du-Sud seule, la Corse entière ou toute la France.
- **Sources et colonnes :** Chaque source : colonnes de commune, de département ou de zone.
- **Divergences :** Le niveau géographique change selon la source : la Météo des forêts est au département, la BDIFF à la commune, les stations météo sont des points, le zonage de danger est un découpage infra-départemental.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Commune, département ou zone, selon la source.
- **Exemple :** À trouver dans chaque source.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle de Saran (colonne « emprise » du tableau des données).
- **Ajouté par :** Saran DIABAGATE, 2026-11-17

## Fausse alerte / feu manqué

- **Définition :** Une fausse alerte est un jour où l'indice annonce un danger élevé sans qu'aucun feu ne parte. Un feu manqué est un feu qui part un jour où l'indice était bas. Ce sont les deux problèmes signalés par les chefs de centre dans la commande.
- **Sources et colonnes :** À construire en croisant les niveaux de la Météo des forêts avec la base des feux, par jour et par zone.
- **Divergences :** Les termes « faux positif » et « faux négatif » viennent des analyses d'Arouna et d'Ahmed. Ils ne sont pas dans la commande. Pour compter, il faut d'abord décider ce que sont un « danger élevé » et un « feu ».
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un jour et un département.
- **Exemple :** À calculer à partir des données.
- **Statut :** proposé
- **Origine de la définition :** Analyses individuelles d'Arouna et d'Ahmed, et commande du SDIS 2A.
- **Ajouté par :** Arouna TOURE et Ahmed PHILIPPE, repris par Saran DIABAGATE, 2026-11-17

## Feu de forêt

- **Définition :** Dans ce projet, un feu de forêt est une ligne de la BDIFF de type « F » (forêt) : un incendie qui a touché de la forêt, du maquis, de la garrigue ou d'autres espaces naturels, quelle que soit la surface brûlée. C'est le terme des bases de données, à ne pas confondre avec les « départs de feu » de la direction ni avec les interventions pour incendie du SDIS.
- **Sources et colonnes :** BDIFF, critère d'export « Type de feu : F » (écrit dans la 3e ligne d'information de chaque export et contrôlé par `src/pipeline.py`). Une ligne = un feu ; les surfaces sont dans `Surface parcourue (m2)` et ses sous-colonnes (`Surface forêt (m2)`, `Surface maquis garrigues (m2)`…).
- **Divergences :** Aucune taille minimale dans les données : sur 4 694 feux du 2A, la surface va de 1 m2 à plusieurs milliers d'hectares, et 4 222 font moins de 1 ha. Prométhée et les interventions du SDIS peuvent compter autrement (feux de végétation, interventions). La question Q-3 (quel seuil de surface) reste ouverte ; tout seuil doit dire s'il est strict ou non (89 feux sont enregistrés à exactement 1 ha).
- **Règle retenue :** Appliquée dans les livrables : tous les feux de type F de la BDIFF, sans seuil de surface. Un seuil éventuel (Q-3) sera consigné dans `docs/decisions.md`.
- **Unité ou granularité :** Un feu (clé `Année` + `Numéro`).
- **Exemple :** Voir l'exemple de la fiche « BDIFF » (Sari-Solenzara, 2025, 182 ha). À l'autre bout, 412 feux du 2A sont enregistrés à 50 m2.
- **Statut :** à vérifier (définition officielle du type F à confirmer dans la documentation de la BDIFF ; Q-3 ouverte)
- **Origine de la définition :** Analyses individuelles d'Arouna et de Tchatchoua, commande du SDIS 2A ; complétée avec les exports BDIFF de `data/raw/`.
- **Ajouté par :** Biolohf TCHATCHOUA et Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17 ; complété par Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## Groupe de comparaison

- **Définition :** Territoires que la recommandation ne concerne pas et qui ont une météo et une tendance proches de celles du territoire traité. Ils servent à lire ce qui aurait changé sans l'action.
- **Sources et colonnes :** BDIFF (`Département`, `Date de première alerte`) et Météo des forêts (`niveau_j1`). Règle de choix dans `kpi/03_attribution.md`, section 4.
- **Divergences :** Pour la Q4, trois références restent côte à côte : les 94 autres départements, la Haute-Corse et 13 départements méditerranéens. Cette dernière liste a été choisie par Saran DIABAGATE, sans source officielle ni critère forestier, et n'est validée ni par le groupe ni par le SDIS 2A.
- **Règle retenue :** Le groupe est choisi avant de regarder les résultats de 2027. Sa comparabilité est testée sur l'historique (tendance, niveau, variations d'une année à l'autre), et on écrit pourquoi il est comparable (D-018, proposée).
- **Unité ou granularité :** Un ensemble de départements.
- **Exemple :** Q4 : le 2A est comparé à la Haute-Corse, dont l'écart avec le 2A est de +12,3 points en 2024 et de +7,9 en 2025 au niveau 2.
- **Statut :** règle commune écrite ; choix du groupe de chaque question en cours
- **Origine de la définition :** Séance 3 et `kpi/03_attribution.md`.
- **Ajouté par :** Saran DIABAGATE, v2, 2026-12-08 (ticket #137)

## Guet (GAAr)

- **Définition :** Surveillance de terrain : vigies fixes ou guet aérien. Le GAAr est le guet aérien armé, avec des avions bombardiers d'eau qui volent en surveillance.
- **Sources et colonnes :** Aucune source identifiée. À demander au SDIS.
- **Divergences :** L'analyse d'Arouna marque cette définition « à vérifier ». La commande cite le guet sans le définir.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un moyen de surveillance, par jour et par zone.
- **Exemple :** À demander au SDIS.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna et commande du SDIS 2A.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Historique retenu

- **Définition :** Les saisons utilisées pour mesurer la valeur de référence et le bruit d'un indicateur.
- **Sources et colonnes :** Météo des forêts (`niveau_j1`) et BDIFF (`Date de première alerte`).
- **Divergences :** La BDIFF remonte à 2006, mais la Météo des forêts n'existe que pour 2024 et 2025 avant 2026 (D-010). Les feux de 2026 sont exclus (D-009). Un indicateur qui n'utilise que la BDIFF peut prendre un historique plus long, à justifier dans sa fiche.
- **Règle retenue :** 2024 et 2025, soit 120 jours par saison (du 4 juin au 1er octobre) pour tout indicateur qui utilise la Météo des forêts (D-018, proposée).
- **Unité ou granularité :** Une saison (120 jours par département).
- **Exemple :** Q4 : 240 jours par département sur les deux saisons, dont 139 feux en Corse-du-Sud.
- **Statut :** proposé, en attente de confirmation (D-018)
- **Origine de la définition :** Séance 3, D-009, D-010 et D-018.
- **Ajouté par :** Saran DIABAGATE, v2, 2026-12-08 (ticket #137)

## IFM (Indice Forêt Météo)

- **Définition :** Indice d'origine canadienne qui estime le danger de feu à partir de la météo : température, humidité de l'air, vent, précipitations et sécheresse de la végétation. La Météo des forêts s'appuie dessus. Il est aussi appelé « indice de danger ».
- **Sources et colonnes :** Météo-France (valeur de l'indice par point ou par zone). Colonne exacte à identifier.
- **Divergences :** Arouna dit qu'il mesure un danger météo, pas la probabilité qu'un feu soit allumé. Ahmed parle d'un indicateur du risque d'éclosion et de propagation. Il existe aussi des indices opérationnels (IFMx, indice de danger intégré) fournis à la Sécurité civile, différents de la carte grand public. À trancher avec la documentation de Météo-France.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Une valeur numérique par jour et par zone (à vérifier).
- **Exemple :** À trouver dans la source.
- **Statut :** à vérifier
- **Origine de la définition :** Analyses individuelles d'Arouna, d'Ahmed et de Saran. À confirmer dans la documentation de Météo-France.
- **Ajouté par :** Arouna TOURE, Ahmed PHILIPPE et Saran DIABAGATE, 2026-11-17

## Maquis

- **Définition :** Végétation basse et dense d'arbustes et de buissons (formation dite « sclérophylle »), très répandue en Corse. Elle brûle facilement : savoir si elle compte comme « forêt » change la surface exposée au feu.
- **Sources et colonnes :** BD Forêt (colonne `TFV`, classes de « landes » ; le maquis n'y apparaît pas sous ce nom) ; CORINE Land Cover (nomenclature à 44 postes, classe à identifier).
- **Divergences :** La BD Forêt semble ranger le maquis dans les « landes » (49 884 ha de « lande ligneuse » en Corse-du-Sud, notice IGN, photos de 2011). CORINE Land Cover a peut-être une classe propre : à vérifier dans sa nomenclature. Les bases de feux (BDIFF) distinguent forêt et autres végétations dans leurs colonnes de surface.
- **Règle retenue :** à décider par le groupe : compter ou non le maquis dans la surface exposée (à consigner dans le journal des décisions).
- **Unité ou granularité :** Une surface (hectares), par polygone de végétation.
- **Exemple :** Corse-du-Sud : 53 362 ha de landes, dont 49 884 ha de lande ligneuse (notice BD Forêt V2, IGN).
- **Statut :** à vérifier
- **Origine de la définition :** Fiches BD Forêt et CORINE Land Cover (exercice 2) ; définition à confirmer dans la nomenclature des deux producteurs.
- **Ajouté par :** Ahmed PHILIPPE, 2026-11-18

## Météo des forêts

- **Définition :** Dispositif national de Météo-France qui annonce le niveau de danger de feux de forêt et de végétation, par département, sur une échelle de 4 niveaux (1 vert, 2 jaune, 3 orange, 4 rouge), pour le lendemain (J+1) et le surlendemain (J+2), pendant l'été.
- **Sources et colonnes :** Archives sur data.gouv.fr (Licence Ouverte 2.0), copiées dans `data/raw/mdf_2024.csv.gz`, `mdf_2025.csv.gz`, `mdf_2026.csv.gz`. Colonnes : `date` (date et heure de publication, en UTC), `num_dep`, `niveau_j1`, `niveau_j2`, et le nom du département (`nom_dep` en 2024 et 2026, `dep_nom` en 2025).
- **Divergences :** `date` est une date de publication : le jour concerné par `niveau_j1` est le lendemain, après conversion à l'heure de Paris. Les archives commencent en juin 2024 alors que la carte existe depuis juin 2023. Rien d'octobre à mai : 46,5 % des feux du 2A partent hors de juin-septembre et n'ont aucun niveau associé. Séparateur différent en 2026 (point-virgule).
- **Règle retenue :** `niveau_j1` (prévision J+1), retenu provisoirement (D-010, question Q-4 ouverte).
- **Unité ou granularité :** Un bulletin : un département, une date de publication, deux niveaux (J+1 et J+2). Pour la Corse-du-Sud : 371 bulletins (120 en 2024, 120 en 2025, 131 en 2026).
- **Exemple :** `2025-06-03T14:50:06Z`, `2A`, `niveau_j1` = 1, `niveau_j2` = 1 : bulletin publié le 3 juin 2025 à 16 h 50 (heure de Paris), qui annonce le niveau 1 pour le 4 juin.
- **Statut :** vérifié dans les données (colonnes, période, exemple) ; documentation de Météo-France à citer pour la définition des niveaux
- **Origine de la définition :** Commande du SDIS 2A, analyses individuelles ; fiche `docs/sources/fiche-meteo-des-forets.md` et profil `docs/qualite/profil-mdf.md`.
- **Ajouté par :** Saran DIABAGATE, Biolohf TCHATCHOUA, Arouna TOURE et Ahmed PHILIPPE, 2026-11-17 ; complété par Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## OLD

- **Définition :** Obligations légales de débroussaillement : ce que les propriétaires doivent débroussailler autour des constructions.
- **Sources et colonnes :** Aucune source identifiée à ce stade.
- **Divergences :** Aucune divergence repérée. Le terme n'apparaît que dans l'analyse d'Arouna.
- **Règle retenue :** sans objet
- **Unité ou granularité :** Sans objet.
- **Exemple :** À trouver.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Patrouilles renforcées

- **Définition :** Augmentation de la surveillance sur le terrain dans certaines zones pendant les périodes à risque. Elles font partie du « dispositif renforcé » demandé par le SDIS.
- **Sources et colonnes :** Aucune source identifiée. À demander au SDIS.
- **Divergences :** Le SDIS ne précise pas ce que contient exactement le dispositif renforcé (patrouilles, guet, etc.). Conditions de déclenchement à vérifier avec la direction.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Une zone et une période (à préciser).
- **Exemple :** À demander au SDIS.
- **Statut :** à vérifier
- **Origine de la définition :** Commande du SDIS 2A et analyse individuelle de Saran. À confirmer avec le SDIS.
- **Ajouté par :** Saran DIABAGATE, 2026-11-17

## PPFENI

- **Définition :** Plan de protection des forêts et des espaces naturels contre les incendies.
- **Sources et colonnes :** Aucune source identifiée à ce stade.
- **Divergences :** Aucune divergence repérée. Le terme n'apparaît que dans l'analyse d'Arouna.
- **Règle retenue :** sans objet
- **Unité ou granularité :** Sans objet.
- **Exemple :** À trouver.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Prométhée

- **Définition :** Base de données des incendies de forêt des 15 départements méditerranéens, dont la Corse-du-Sud et la Haute-Corse, depuis 1973. Elle est gérée par la Délégation à la protection de la forêt méditerranéenne.
- **Sources et colonnes :** Prométhée : incendies détaillés et causes. Noms de colonnes à relever.
- **Divergences :** Les conditions d'accès sont à vérifier. Les causes ont été peu renseignées en Corse. Ses définitions et seuils de surface peuvent différer de ceux de la BDIFF (voir « Feu de forêt »).
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un feu.
- **Exemple :** À trouver dans la source.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna. À confirmer dans la documentation de Prométhée.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17

## Saison feux

- **Définition :** Période de l'été pendant laquelle le SDIS s'attend aux feux de forêt et peut renforcer son dispositif. La commande vise la saison 2027.
- **Sources et colonnes :** BDIFF, `Date de première alerte` ; Météo des forêts, `date` et `niveau_j1`.
- **Divergences :** Trois périodes coexistent : l'« été » des livrables (juin à septembre, sur la date d'alerte), la fenêtre couverte par `niveau_j1` (du 4 juin au 1er octobre en 2024 et 2025 ; du 29 mai au 6 octobre en 2026) et la saison réelle des feux, plus large : 46,5 % des feux du 2A partent entre octobre et mai. Les dates officielles de la saison du SDIS ne sont pas connues. La version 0 donnait la saison 2026 comme référence : c'est contraire à D-009, qui exclut les feux de 2026 (année incomplète) ; seule la Météo des forêts 2026 reste utilisable.
- **Règle retenue :** Dans les livrables, « été » = juin à septembre des années 2006-2025 (feux de 2026 exclus, D-009) ; pour les croisements avec la Météo des forêts, les jours couverts par `niveau_j1` en 2024 et 2025 (D-010). Les dates de la saison du SDIS restent à demander.
- **Unité ou granularité :** Une saison (une année).
- **Exemple :** Étés 2024 et 2025 : 139 feux en Corse-du-Sud de juin à septembre, tous dans la fenêtre de `niveau_j1`.
- **Statut :** à vérifier (dates du SDIS à demander)
- **Origine de la définition :** Commande du SDIS 2A et analyse individuelle d'Arouna ; mise en accord avec D-009 et D-010 en version 1.
- **Ajouté par :** Saran DIABAGATE et Arouna TOURE, 2026-11-17 ; corrigé par Ahmed PHILIPPE, v1, 2026-11-29 (ticket #121)

## SDIS 2A

- **Définition :** Service départemental d'incendie et de secours de la Corse-du-Sud (2A). C'est le client du projet. Le SDIS 2B est celui de la Haute-Corse.
- **Sources et colonnes :** Données d'intervention internes, à demander (non publiques).
- **Divergences :** Le territoire du SDIS et le département (code 2A) peuvent ne pas coïncider. Voir « Département ».
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Un service d'incendie, couvrant un département.
- **Exemple :** SDIS 2A = Corse-du-Sud ; SDIS 2B = Haute-Corse.
- **Statut :** à vérifier
- **Origine de la définition :** Commande du SDIS 2A et analyses individuelles de Saran, d'Ahmed et d'Arouna. À confirmer avec le SDIS.
- **Ajouté par :** Saran DIABAGATE, Ahmed PHILIPPE et Arouna TOURE, 2026-11-17

## Seuil d'alerte

- **Définition :** Plus forte variation habituelle d'un indicateur d'une année à l'autre. Au-delà, on lit un écart comme un signal ; en dessous, on écrit « pas de conclusion ».
- **Sources et colonnes :** Calculé à partir de la variation d'une saison à l'autre (voir « Bruit »). Chaque fiche d'indicateur le donne ou écrit « non estimable ».
- **Divergences :** Il faut plusieurs variations pour estimer une variation habituelle. Avec deux saisons, on n'en a qu'une : le seuil est alors « non estimable ».
- **Règle retenue :** Dans la fiche Q4, le seuil d'alerte est non estimable, et la tolérance `[y points]` de l'objectif reste à fixer avec le SDIS 2A.
- **Unité ou granularité :** Points de pourcentage, ou unité de l'indicateur.
- **Exemple :** Q4 : variation de 3,5, 4,4 et 10,2 points au niveau 2 selon la référence, sans seuil estimable.
- **Statut :** défini ; non estimable pour la Q4, autres fiches en cours
- **Origine de la définition :** Séance 3 et `kpi/03_attribution.md` (section 6).
- **Ajouté par :** Saran DIABAGATE, v2, 2026-12-08 (ticket #137)

## Zonage infra-départemental

- **Définition :** Découpage d'un département en zones de danger météo, utilisé pour réguler l'accès aux massifs. Il est plus fin que le niveau départemental de la Météo des forêts.
- **Sources et colonnes :** Zonage de danger météorologique (Météo-France / État) : polygones par zone. À identifier.
- **Divergences :** Les polygones n'ont pas d'historique de niveau, donc on ne peut pas y rattacher les feux passés. L'indice n'existe qu'au grain du département.
- **Règle retenue :** à décider par le groupe (à consigner dans le journal des décisions)
- **Unité ou granularité :** Une zone (polygone).
- **Exemple :** À trouver dans la source.
- **Statut :** à vérifier
- **Origine de la définition :** Analyse individuelle d'Arouna. À confirmer dans la documentation de Météo-France.
- **Ajouté par :** Arouna TOURE, repris par Saran DIABAGATE, 2026-11-17
