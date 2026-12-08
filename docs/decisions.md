# Journal des décisions (Corse)

Une entrée par décision, la plus récente en bas. On ne supprime jamais une entrée : si une décision change, on ajoute une nouvelle entrée qui remplace l'ancienne et on l'indique.

Dernière mise à jour : 2026-12-08 (D-018 proposée)

## Modèle d'entrée

### D-000 · Titre court
- **Date :** AAAA-MM-JJ
- **Décidé par :** Prénom(s)
- **Contexte :** quel problème ou quelle question ?
- **Options envisagées :** A, B, C
- **Décision :** ce qui est retenu
- **Raison :** pourquoi
- **Conséquences :** ce que ça change pour le projet
- **Liens :** tickets, pull requests, glossaire

---

## Décisions prises

### D-001 · Répartition des rôles
- **Date :** 2026-11-16
- **Décidé par :** Saran DIABAGATE, Biolohf TCHATCHOUA, Ahmed PHILIPPE, Arouna TOURE
- **Contexte :** l'énoncé impose quatre rôles. À quatre, chaque membre en prend un.
- **Options envisagées :** répartition des quatre rôles entre les membres selon les responsabilités nécessaires au projet.
- **Décision :**
  - Chef de projet : Saran DIABAGATE (dépôt, tickets, checkpoints, journal des décisions)
  - Responsable sources : Biolohf TCHATCHOUA (inventaire, fiches d'identité, matrice questions × sources)
  - Responsable qualité et conformité : Ahmed PHILIPPE (règles de qualité, tests, données personnelles)
  - Responsable pipeline et modèle : Arouna TOURE (chargement, consolidation, entrepôt)
- **Raison :** chaque membre a accepté le rôle indiqué ci-dessus. Les motivations de chacun peuvent être ajoutées par la personne concernée, sans reconstruire de justification.
- **Conséquences :** chaque responsable relit et valide les tickets de son domaine. Tout changement de rôle sera écrit dans ce journal, avec la raison.
- **Liens :** README, ticket #4

### D-002 · Méthode de travail
- **Date :** 2026-11-17
- **Décidé par :** Saran DIABAGATE (chef de projet), à confirmer par le groupe
- **Contexte :** l'énoncé évalue l'organisation du groupe : tickets, branches et commits atomiques, historique lisible.
- **Options envisagées :** fusion par « merge commit », par « squash », ou par « rebase ».
- **Décision :**
  - un ticket par tâche, une branche par ticket (`docs/8-journal-decisions`, `analyse/commande-prenom`, etc.) ;
  - des commits petits, un par changement logique, avec le numéro du ticket dans le message ;
  - tout passe par une pull request relue par au moins un autre membre, puis fusionnée dans `main` ;
  - fusion par **merge commit** (pas de squash), **proposition à confirmer par les quatre membres**.
- **Raison :** le merge commit garde chaque commit et montre qui a fait quoi, ce qui répond à la consigne sur la contribution individuelle visible dans l'historique. La consigne du dépôt ne précise pas de méthode de fusion.
- **Conséquences :** on ne pousse jamais directement sur `main`. Chaque pull request ne traite qu'un sujet. Si le groupe ou un enseignant demande une autre méthode, une nouvelle entrée remplacera celle-ci.
- **Liens :** ticket #8, pull request #3

### D-003 · Glossaire version 0
- **Date :** 2026-11-17
- **Décidé par :** Saran DIABAGATE (auteure de la pull request).
- **Relu et approuvé par :** Biolohf TCHATCHOUA et Arouna TOURE.
- **Relu par :** Ahmed PHILIPPE (2026-11-29) : il confirme la version 0 et signale les fiches à mettre à jour, ce que fait la version 1 (ticket #121, pull request #122, fusionnée le 2026-12-03).
- **Contexte :** le glossaire est à rendre en fin de S1, avec au moins 8 termes, par pull request.
- **Décision :** fusionner dans `main` un glossaire de 23 termes (pull request #3, effectivement fusionnée), construit à partir des termes inconnus des 4 analyses individuelles. Statut « à vérifier » pour presque tous, car aucune définition n'est encore confirmée dans la documentation des sources.
- **Raison :** le document du cours demande de ne pas gommer les divergences et de garder le statut « à vérifier » tant que la source n'a pas confirmé.
- **Conséquences :** toute modification du glossaire passe par un ticket et une pull request. Les divergences ouvertes sont listées ci-dessous.
- **Liens :** ticket #2, pull request #3 (fusionnée), `docs/glossaire.md`

### D-004 · Questions communes du groupe
- **Date :** 2026-11-17
- **Statut :** proposition de Saran DIABAGATE, confirmée par Ahmed PHILIPPE (2026-11-29), Biolohf TCHATCHOUA (2026-11-30) et Arouna TOURE (2026-12-05). La pull request #33 est fusionnée depuis le 2026-11-17.
- **Contexte :** les quatre analyses individuelles posent des questions différentes (4, 4, 6 et 10 questions). Il faut un socle commun pour l'inventaire des sources et la matrice questions × sources. Les analyses individuelles ne sont plus modifiées.
- **Options envisagées :**
  - A. garder 4 questions communes (répartition géographique des feux, lien entre niveau de danger et feux, nombre de jours selon le seuil, comparaison Corse-du-Sud / Haute-Corse / France) ;
  - B. ajouter une 5e question : « À quelles périodes de la saison les feux sont-ils les plus fréquents ? ». Elle a été examinée, puis écartée du socle principal, parce qu'elle utilise les mêmes données que la question 1.
- **Décision proposée :** option A, **4 questions communes** :
  1. Où se concentrent les départs de feu en Corse-du-Sud ?
  2. À chaque niveau de la Météo des forêts, quelle part des jours compte au moins un départ de feu ?
  3. Combien de jours par été chaque seuil envisagé aurait-il déclenché ?
  4. Le lien entre l'indice et les feux est-il le même en Haute-Corse et dans le reste de la France ?
- **Raison :** ce sont les questions que les quatre analyses ont en commun, et chacune change une décision de la direction. La question sur les périodes de la saison utilise les mêmes données que la question 1 : on conserve la date de chaque feu pour pouvoir y répondre plus tard.
- **Conséquences :** ces questions sont dans `docs/analyse/commande-groupe.md` et servent de base à `docs/sources/inventaire.md` et à la matrice questions × sources. Le coût journalier du dispositif renforcé (question 3) n'a aucune source ouverte : à demander au SDIS.
- **Liens :** `docs/analyse/commande-groupe.md`, glossaire

### D-005 · Répartition des sources de l'exercice 2
- **Date :** 2026-11-17
- **Décidé par :** Saran DIABAGATE (chef de projet), à confirmer par le groupe
- **Contexte :** l'exercice 2 demande une fiche d'identité par source, avec un commit par fiche sur sa propre branche, puis une pull request.
- **Options envisagées :** une branche et un ticket par source, ou une branche et un ticket par personne.
- **Décision :** une branche et un ticket par personne, avec une relecture par le responsable du domaine avant validation :
  - Arouna TOURE : Archives de la Météo des forêts et BDIFF (ticket #26) ; relecture prévue par Biolohf TCHATCHOUA.
  - Biolohf TCHATCHOUA : Interventions SDIS et Prométhée (ticket #27) ; relecture prévue par Saran DIABAGATE.
  - Ahmed PHILIPPE : BD Forêt et Corine Land Cover (ticket #28) ; relecture prévue par Biolohf TCHATCHOUA.
  - Saran DIABAGATE : Admin Express (ticket #29) ; relecture prévue par Biolohf TCHATCHOUA.
  - Inventaire des sources (ticket #19) : rédigé par Saran DIABAGATE et relu par Biolohf TCHATCHOUA.
  - **Statut des relectures :** une relecture prévue ne vaut validation qu'une fois faite et confirmée.
- **Raison :** Tchatchoua, responsable des sources, prend les deux sources de feux. Ahmed, côté qualité, prend le contexte forestier. Admin Express est la source la plus simple : elle donne la clé de jointure (communes et départements), ce qui laisse du temps à la cheffe de projet.
- **Conséquences :** une valeur qu'on n'a pas pu vérifier s'écrit « non vérifiée », avec la raison ; une valeur supposée compte comme une erreur. Une PR qui contient un fichier d'un autre ticket est corrigée avant d'être fusionnée.
- **Liens :** tickets #19, #26, #27, #28, #29 ; pull requests #30, #31, #34

### D-006 · Analyses individuelles dans `main`
- **Date :** 2026-11-17
- **Décidé par :** Saran DIABAGATE (cheffe de projet), à confirmer par le groupe
- **Contexte :** la consigne du dépôt dit que tout le travail doit y passer et que la contribution de chacun doit être visible dans l'historique.
- **Options envisagées :** laisser les analyses individuelles sur leurs branches, ou les fusionner dans `main`.
- **Décision :** fusionner les quatre analyses individuelles dans `main` (`docs/analyse/commande-prenom-nom.md`), par merge commit, après relecture par un autre membre. L'analyse de groupe (`commande-groupe.md`) est un fichier séparé.
- **Raison :** les analyses individuelles montrent qui a fait quoi ; l'analyse de groupe est le résultat commun.
- **Conséquences :** les analyses individuelles sont considérées comme finalisées après leur fusion. Toute correction ultérieure devra passer par un ticket et une pull request, pour garder la trace dans l'historique du dépôt.
- **Liens :** tickets #15 à #18 ; pull requests #1, #24, #25, #35

### D-007 · Millésime retenu pour CORINE Land Cover
- **Date :** 2026-11-18
- **Décidé par :** Ahmed PHILIPPE (proposition), à confirmer par le groupe
- **Contexte :** CORINE Land Cover existe en plusieurs millésimes (1990, 2000, 2006, 2012, 2018). La page data.gouv.fr ne propose que 1990 à 2012 ; le millésime 2018 est publié par le producteur français (SDES).
- **Options envisagées :** A. prendre 2012 sur data.gouv.fr ; B. prendre 2018 sur le site du SDES ; C. mélanger plusieurs millésimes.
- **Décision :** option B, un seul millésime : **2018**, téléchargé chez le SDES. Le millésime est conservé comme colonne dans l'entrepôt.
- **Raison :** c'est le plus proche des feux étudiés (2024-2026), et un seul millésime évite de mélanger des époques.
- **Conséquences :** l'occupation du sol décrite a 6 à 8 ans de retard sur les feux ; à signaler dans la restitution. À réviser si CLC+ (nouvelle génération) est publié avant le rendu.
- **Liens :** tickets #28 et #43, pull request #40, `docs/sources/fiche-corine-land-cover.md`

### D-008 · Ne pas additionner CORINE Land Cover et BD Forêt
- **Date :** 2026-11-18
- **Décidé par :** Ahmed PHILIPPE (proposition), à confirmer par le groupe
- **Contexte :** CORINE Land Cover et la BD Forêt mesurent toutes deux la surface boisée, avec des règles différentes (maille de 25 ha contre 0,5 ha, millésime 2018 contre 2007-2018 selon le département).
- **Options envisagées :** A. additionner ou fusionner les deux ; B. retenir une seule source par usage.
- **Décision :** option B. Pour la surface boisée par commune (Q1), la **BD Forêt** ; pour comparer les départements (Q4), **CORINE Land Cover**, homogène dans toute la France. Les deux ne sont jamais additionnées.
- **Raison :** additionner deux mesures de la même chose compte deux fois les mêmes surfaces, et le total ne correspond à aucune des deux définitions.
- **Conséquences :** chaque indicateur de surface cite sa source ; un indicateur communal et un indicateur départemental de surface boisée ne sont pas comparables entre eux.
- **Liens :** tickets #28 et #43, pull request #40, `docs/sources/fiche-bd-foret.md`, `docs/sources/fiche-corine-land-cover.md`

### D-009 · Feux de 2026 exclus de l'analyse
- **Date :** 2026-11-18
- **Décidé par :** Arouna TOURE (proposition, commentaire sur la pull request #46) et Saran DIABAGATE (cheffe de projet) ; formulation écrite par Biolohf TCHATCHOUA dans la matrice
- **Contexte :** les feux de la saison 2026 manquent dans la BDIFF (diffusion publique jusqu'à l'année antérieure). La matrice disait d'abord « collecter, à défaut approximer » : demander ces feux au SDIS 2A, et utiliser la BDIFF 2006-2025 sans réponse.
- **Options envisagées :** A. collecter les feux de 2026 auprès du SDIS ; B. approximer avec la BDIFF 2006-2025, sans 2026 ; C. renoncer à 2026 (position d'Ahmed PHILIPPE dans sa relecture de la pull request #46).
- **Décision :** option B, **approximer**. La BDIFF 2006-2025 sert de base, les feux de 2026 sont exclus. L'exclusion ne concerne que les feux : la saison 2026 de la Météo des forêts est complète (bulletins du 28 mai au 5 octobre 2026) et reste utilisée.
- **Raison :** l'année 2026 n'est pas terminée, et 46,5 % des feux du 2A ont lieu hors de juin-septembre (fiche BDIFF) : il manque donc les feux d'octobre à décembre. Des chiffres transmis par le SDIS seraient provisoires et ne se comparent pas aux 20 années complètes : même collectés, ils ne combleraient pas le manque. Ahmed y voit un renoncement à 2026. Nous retenons « approximer » parce que Q1 reçoit une réponse, approchée par 2006-2025 ; seules les données de 2026 sont écartées.
- **Conséquences :** les évolutions de 2026 ne sont pas visibles, ce qu'il faudra écrire dans la restitution. Les sections 5 individuelles sont mises en accord avec cette décision (ticket #61) : la matrice (#64) et les sections 5 de Saran DIABAGATE (#62), d'Arouna TOURE (#49), de Biolohf TCHATCHOUA (#59) et d'Ahmed PHILIPPE (#48) sont fusionnées.
- **Liens :** ticket #61, pull requests #46, #48, #49, #59, #62 et #64, `docs/sources/matrice.md` (décision 1)

### D-010 · Seuil de déclenchement : approximer avec deux saisons communes
- **Date :** 2026-11-18
- **Décidé par :** Biolohf TCHATCHOUA (matrice, pull request #46), relue par Arouna TOURE
- **Contexte :** la question Q2 demande la part des jours avec au moins un feu à chaque niveau de la Météo des forêts. L'historique des niveaux couvre trois saisons : juin-septembre 2024 et 2025, 28 mai-5 octobre 2026, et seuls 139 feux du 2A tombent dans la période commune à la BDIFF (juin-septembre 2024 et 2025).
- **Options envisagées :** collecter un historique plus long (aucune source ouverte identifiée) ; approximer avec la période commune ; renoncer à la question.
- **Décision :** **approximer** : croiser `niveau_j1` (prévision J+1) avec les feux de la BDIFF sur juin-septembre 2024 et 2025, et compléter avec le 2B (Q4).
- **Raison :** c'est le seul croisement possible avec les sources ouvertes. On prend `niveau_j1` parce que c'est la prévision qui déclenche le dispositif. Ce choix est provisoire tant que la question ouverte Q-4 (J+1 ou J+2) n'est pas tranchée par le groupe.
- **Conséquences :** avec 139 feux pour le 2A, les taux sont fragiles : le résultat sera présenté comme une tendance exploratoire, pas comme un seuil opérationnel. Les 46,5 % de feux hors saison restent hors du champ de l'indice. La colonne `date` de la Météo des forêts est une date de publication : il faut associer chaque feu au bulletin publié la veille (décalage documenté dans la fiche Météo des forêts, points 3 et 5).
- **Liens :** ticket #20, pull request #46, `docs/sources/matrice.md` (décision 2), `docs/sources/fiche-meteo-des-forets.md`

### D-011 · Coût journalier et seuil actuel : à demander au SDIS 2A
- **Date :** 2026-11-18
- **Décidé par :** Biolohf TCHATCHOUA (matrice, pull request #46), relue par Arouna TOURE
- **Contexte :** la question Q3 demande combien de jours par été chaque seuil aurait déclenché, et à quel coût. Aucune source ouverte ne contient le coût journalier du dispositif renforcé ni le seuil actuellement utilisé (voir D-004).
- **Options envisagées :** collecter auprès du SDIS ; approximer le coût ; renoncer au coût.
- **Décision :** **collecter** le coût journalier et le seuil actuel auprès du SDIS 2A. Le nombre de jours par seuil se calcule déjà avec la Météo des forêts.
- **Raison :** seul le SDIS 2A détient ces informations.
- **Conséquences :** dépend d'une réponse du SDIS avant le 11 décembre ; sans elle, le résultat est exprimé en jours et non en euros.
- **Liens :** ticket #20, `docs/sources/matrice.md` (décision 3)

### D-012 · Comparaison 2A, 2B et France : approximer avec la Haute-Corse
- **Date :** 2026-11-18
- **Décidé par :** Biolohf TCHATCHOUA (matrice, pull request #64)
- **Contexte :** la matrice proposait d'abord de vérifier la présence du 2B dans la Météo des forêts et d'exporter la BDIFF pour le 2B, puis d'approximer (les cellules « inconnu » appellent une vérification avant toute décision).
- **Options envisagées :** vérifier puis approximer ; renoncer à la comparaison avec la Haute-Corse et le reste de la France.
- **Décision :** **approximer**, après vérification. Le profilage (pull request #52) montre 371 bulletins pour la Haute-Corse dans la Météo des forêts, et la BDIFF a été exportée pour le 2B (4 992 feux, 2006-2025). La comparaison 2A / 2B est possible. L'export de la France entière a été fait ensuite et versionné (voir D-016).
- **Raison :** la vérification demandée par l'exercice est faite, et le 2B est présent dans les deux sources.
- **Conséquences :** comparaison limitée à deux saisons communes ; la comparaison avec le reste de la France demande l'export national, ajouté par D-016.
- **Liens :** tickets #20 et #51, pull requests #52 et #64, `docs/qualite/profil-mdf.md`, `docs/qualite/profil-bdiff-2b.md`

### D-013 · La BDIFF comme source de référence pour les feux
- **Date :** 2026-11-18
- **Décidé par :** Biolohf TCHATCHOUA (matrice, pull request #46), relue par Arouna TOURE
- **Contexte :** deux sources décrivent les feux du 2A : la BDIFF et le jeu de la DDT 2A, qui reprend la BDIFF depuis 2023.
- **Options envisagées :** BDIFF seule ; DDT 2A seule ; les deux.
- **Décision :** la **BDIFF** est la source de référence pour les feux (Q1 à Q4). La DDT 2A est gardée en complément pour la localisation.
- **Raison :** la BDIFF est la seule base nationale documentée, avec la date et la commune de chaque feu (la couverture nationale n'est pas encore vérifiée ; l'export de la France entière, 2024-2025, est dans la couche bronze, voir D-016).
- **Conséquences :** en cas de désaccord depuis 2023, la BDIFF prévaut. La licence de la BDIFF n'est pas ouverte (« aucune modification ni altération ») : la question Q-7 est tranchée par D-015 (copie exacte en couche bronze, transformations à partir de la couche argent). Le dénominateur de surface boisée suit D-007 et D-008.
- **Liens :** ticket #20, pull request #46, `docs/sources/matrice.md` (décisions 5 et 6), `docs/sources/fiche-bdiff.md`

### D-014 · Protection de `main` et relecture des pull requests
- **Date :** 2026-11-17 (protection de `main`), 2026-11-18 (restauration de l'analyse de Biolohf)
- **Décidé par :** Saran DIABAGATE (cheffe de projet), à confirmer par le groupe
- **Contexte :** le 17 novembre, entre 19 h 28 et 21 h 15 (heure de Paris), cinq pull requests de Saran DIABAGATE ont été fusionnées par Biolohf TCHATCHOUA sans qu'aucune approbation n'ait été déposée avant la fusion : #33 (analyse de groupe), #34 (fiche Admin Express), #36 (journal D-001 à D-006), #37 (rôles) et #38 (structure du dépôt). Arouna TOURE a approuvé quatre d'entre elles après la fusion (#38 à 21 h 25, #36 à 21 h 32, #37 à 21 h 36, #33 à 21 h 38). La #34 n'a eu aucune relecture avant la fusion ; Biolohf TCHATCHOUA l'a approuvée le 2026-11-20. Le même jour, le fichier `docs/analyse/commande-biolohf-tchatchoua.md`, ajouté par la pull request #25, avait été retiré de `main` par le commit `af10da7` (« retirer l'analyse en doublon de la branche sources »), arrivé dans `main` avec la pull request #31, alors que D-006 prévoit les quatre analyses individuelles dans `main`.
- **Options envisagées :** A. garder la règle d'équipe de D-002 sans règle technique ; B. protéger `main` par un ruleset GitHub et demander une relecture après coup pour les cinq pull requests ; C. annuler les cinq fusions et rouvrir les pull requests.
- **Décision :** option B.
  - Ruleset `protection-main`, actif depuis le 2026-11-17 (22 h 25) sur la branche par défaut : pull request obligatoire, 1 approbation requise, approbation annulée quand la branche reçoit un nouveau commit, fusion par merge commit uniquement, suppression de la branche et envoi forcé interdits, aucun compte autorisé à contourner la règle.
  - Les cinq pull requests restent dans `main`. Un commentaire « relu et validé » est demandé à un relecteur autre que l'auteure sur chacune.
  - L'analyse de Biolohf TCHATCHOUA est restaurée à l'identique depuis la branche `analyse/commande-biolohf` (pull request #42, ticket #41), approuvée par Biolohf TCHATCHOUA et Ahmed PHILIPPE avant la fusion, le 2026-11-18.
- **Raison :** D-002 demandait déjà que tout passe par une pull request relue, mais rien ne l'imposait, et l'historique ne permettait pas de prouver la relecture. Annuler les fusions (option C) n'aurait pas apporté plus de preuve qu'une relecture après coup, et aurait brouillé l'historique.
- **Conséquences :** plus aucune fusion sans l'approbation d'un autre membre que l'auteur(e). Chaque nouveau commit annule les approbations déjà données : on approuve juste avant de fusionner. Les cinq pull requests gardent une relecture qui n'est pas prouvée avant la fusion ; l'historique le montre et ce journal le dit. La #34 a été approuvée par Biolohf TCHATCHOUA le 2026-11-20, après la fusion.
- **Liens :** tickets #9, #41 et #57 ; pull requests #25, #31, #33, #34, #36, #37, #38, #39 et #42 ; D-002 et D-006

### D-015 · Licence de la BDIFF : copie exacte en couche bronze, transformations à partir de la couche argent
- **Date :** 2026-11-20
- **Décidé par :** réponse de l'enseignante du 2026-11-20, relayée par Arouna TOURE ; mise en œuvre à confirmer par le groupe
- **Contexte :** la fiche BDIFF cite une licence qui interdit toute « modification » et toute « altération » des données (question ouverte Q-7, D-013). Nous ne savions pas si le pipeline avait le droit de transformer les exports.
- **Options envisagées :** A. ne pas versionner les exports BDIFF et ne rien transformer ; B. versionner une copie exacte des exports et transformer seulement dans les couches suivantes ; C. versionner des exports déjà nettoyés.
- **Réponse de l'enseignante :** la licence restrictive ne nous concerne pas dans ce cadre. Elle interdit la vente, la location et l'utilisation commerciale ou publicitaire. Elle interdit aussi de modifier les valeurs de la base (changer la date ou le lieu d'un feu, ajouter des lignes, compléter des valeurs manquantes) tout en la présentant comme la nôtre ou comme la base de la BDIFF. Dans l'architecture médaillon en trois couches, la couche bronze est la copie exacte de l'export. Le nettoyage et le feature engineering sont autorisés à partir de la couche argent, tant que les valeurs d'origine restent disponibles dans la couche bronze. Le README doit citer la source, indiquer que les droits de reproduction sont réservés et strictement limités, et employer la formule « fait à partir de la base BDIFF ».
- **Décision du groupe (à confirmer) :** option B. Les exports BDIFF bruts sont versionnés tels quels dans `data/raw/`, avec une vérification par empreinte SHA-256. Seul `data/processed/` est exclu du dépôt.
- **Raison :** notre travail est une analyse de la base, pas une redistribution. Garder la copie exacte à côté des données transformées permet de prouver qu'aucune valeur d'origine n'a été changée. C'est aussi ce qui est attendu pour respecter le lineage : chaque chiffre transformé se rattache à la ligne d'origine de la couche bronze.
- **Conséquences :**
  - Appliqué en partie : la pull request #88 (couche bronze, Arouna TOURE) est fusionnée le 2026-11-20. Les exports BDIFF bruts sont dans `data/raw/`, avec un manifeste d'empreintes SHA-256.
  - La pull request #83 (`.gitignore`) a été corrigée puis fusionnée le 2026-11-20 : elle n'exclut plus que `data/processed/`.
  - Le README cite la source (https://bdiff.agriculture.gouv.fr), la mention des droits réservés et la formule « fait à partir de la base BDIFF » (pull request #88).
  - Aucune vente, location ni utilisation commerciale des données ou des résultats.
  - La fiche `docs/sources/fiche-bdiff.md` et les objectifs qui disent que `data/raw` n'est pas versionné doivent être mis à jour, maintenant que la #88 est fusionnée.
- **Liens :** question ouverte Q-7 ; D-013 ; pull requests #83 et #88 ; `docs/sources/fiche-bdiff.md`

### D-016 · Export BDIFF de la France entière versionné dans la couche bronze
- **Date :** 2026-11-23
- **Décidé par :** Saran DIABAGATE (cheffe de projet), à confirmer par le groupe
- **Contexte :** la comparaison de la Q4 (`src/analyse_comparaison.py`, fiche S2 de Saran DIABAGATE) met la Corse-du-Sud en regard des autres départements. Elle lit l'export BDIFF de la France entière (type F, du 2024-01-01 au 2025-12-31, 3 908 feux), fait le 2026-11-19, qui n'était pas dans le dépôt : un autre membre ne pouvait pas retrouver ses chiffres. D-012 et D-013 notaient que cet export restait à faire.
- **Options envisagées :** A. ne pas le versionner et décrire seulement la procédure d'export ; B. le versionner tel quel dans `data/raw/`, comme les exports du 2A et du 2B (D-015).
- **Décision :** option B. Le fichier `data/raw/bdiff_france_2024_2025.csv` est la copie exacte de l'export, sans aucune modification. Son empreinte SHA-256 est dans `data/manifeste.csv` et `python src/donnees_brutes.py verifier` la contrôle.
- **Raison :** D-015 demande une copie exacte de chaque export BDIFF en couche bronze. Sans ce fichier, la fiche S2 et la comparaison de la Q4 ne se refont pas depuis le dépôt (lineage). Il pèse 469 Ko, comme les autres exports.
- **Conséquences :**
  - Le fichier couvre 2024 et 2025 seulement, pas 2006-2025 : la comparaison avec le reste de la France porte sur les deux saisons de la Météo des forêts.
  - Il n'est pas chargé dans le pipeline (`src/pipeline.py` lit seulement le 2A et le 2B) ; son profil de qualité est dans `docs/qualite/profil-bdiff-france.md`, généré avec `src/profilage.py`.
  - `src/donnees_brutes.py` décrit maintenant les exports quel que soit le nombre de lignes d'information en tête de fichier (2 pour l'export national, 3 pour ceux de la Corse), et le manifeste garde la date des fichiers inchangés.
  - Mêmes règles de licence que D-015 : source citée, droits de reproduction réservés et strictement limités, aucune utilisation commerciale.
- **Liens :** D-012, D-013, D-015 ; tickets #102 et #107, pull request #106 ; `docs/donnees-brutes.md`

### D-017 · Seuil d'affichage : aucune case sous 5 feux
- **Date :** 2026-12-03 (proposée le 2026-11-29)
- **Décidé par :** Saran DIABAGATE (cheffe de projet), sur proposition d'Ahmed PHILIPPE. Les quatre membres sont d'accord sur le ticket #97 : Ahmed (2026-11-29), Biolohf TCHATCHOUA (2026-11-30) et Arouna TOURE (2026-12-04).
- **Contexte :** la fiche de la BDIFF demande de ne pas relier un feu de malveillance à une commune et à une date. Le tableau de bord croise la cause et les dégâts avec la commune.
- **Options envisagées :** un seuil de 3 feux (40 communes masquées pour la malveillance), de 5, ou de 10 (71 communes masquées).
- **Décision :** aucune case qui croise la cause ou les dégâts avec une commune ne s'affiche si elle contient moins de 5 feux : elle est regroupée (« autres communes ») ou masquée. La règle porte sur l'affichage, pas sur les données (D-015).
- **Raison :** sur la BDIFF 2A, 2006-2025, 767 feux de malveillance sont répartis sur 93 communes. 61 communes ont moins de 5 feux (130 feux) ; les 32 autres restent affichées et regroupent 637 feux, soit 83 %. Par commune et par année, 26 cases sur 352 passent le seuil : on ne peut pas relier un feu de malveillance à une commune et à une année. Un seul feu a touché un bâtiment en 20 ans (2024) : il n'est jamais affiché seul. Chiffres d'Ahmed PHILIPPE, vérifiés sur le fichier.
- **Conséquences :** la règle est à appliquer dans le tableau de bord et à écrire dans `docs/pipeline/schema-entrepot.md` avec la règle d'usage agrégé du ticket #97 (Arouna TOURE, pull request #124).
- **Liens :** ticket #97 ; `docs/qualite/regles-et-rapport-qualite.md` (section « Repérage des données personnelles ») ; D-015

### D-018 · Séance 3 : historique retenu et règles de lecture
- **Date :** 2026-12-08 (proposée)
- **Décidé par :** proposée par Saran DIABAGATE (cheffe de projet) à partir de la fiche Q4, à confirmer par Ahmed PHILIPPE, Biolohf TCHATCHOUA et Arouna TOURE.
- **Contexte :** la séance 3 demande, pour chaque indicateur, une référence, un historique retenu, le bruit et un seuil d'alerte. La Météo des forêts n'existe que pour 2024 et 2025 avant 2026 (D-009, D-010).
- **Options envisagées :** (A) 2024 et 2025, les deux saisons communes à la Météo des forêts et à la BDIFF ; (B) pour un indicateur qui n'utilise que la BDIFF, un historique plus long depuis 2006 ; (C) ajouter 2026, exclu par D-009 (année incomplète).
- **Décision :** l'historique retenu est 2024 et 2025, soit 120 jours par saison (du 4 juin au 1er octobre), pour tout indicateur qui utilise la Météo des forêts. Un indicateur qui n'utilise que la BDIFF peut prendre un historique plus long s'il le justifie dans sa fiche. Le groupe de comparaison d'une question est choisi avant le 1er juin 2027, sans regarder les résultats de 2027, et sa comparabilité est testée sur l'historique (règle de `kpi/03_attribution.md`, section 4). Quand l'historique ne donne qu'une variation d'une saison à l'autre, le seuil d'alerte s'écrit « non estimable ».
- **Raison :** deux saisons ne donnent qu'une variation, pas une variation habituelle. Figer la référence avant 2027 évite de la choisir après coup.
- **Conséquences :** pour la Q4, le bruit au niveau 2 est de 3,5 points (94 autres départements), 4,4 (Haute-Corse) et 10,2 (13 départements méditerranéens) ; le niveau 1 n'est pas interprété (8 jours en 2025) ; la tolérance `[y points]` reste à fixer avec le SDIS 2A. La question Q-6 reste ouverte pour une série plus longue.
- **Liens :** ticket #137 ; tickets #132 et #134 ; pull requests #133 et #135 ; `kpi/03_attribution.md` ; fiches du glossaire « Attribution », « Bruit », « Groupe de comparaison », « Historique retenu » et « Seuil d'alerte »

---

## Décisions en attente de confirmation

Ces entrées sont des propositions de la cheffe de projet, pas encore validées par tout le groupe. Quand un membre confirme, on le note ici avec la date.

| Sujet | Entrée | Personnes concernées | Statut |
|---|---|---|---|
| Méthode de fusion par merge commit | D-002 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) |
| Questions communes du groupe | D-004 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (la pull request #33 est fusionnée) |
| Validation du glossaire | D-003 | Ahmed PHILIPPE | Relue par Ahmed (2026-11-29) : version 0 confirmée ; version 1 fusionnée (pull request #122, 2026-12-03) |
| Répartition des sources de l'exercice 2 | D-005 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) |
| Analyses individuelles dans `main` | D-006 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) |
| Millésime 2018 de CORINE Land Cover | D-007 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (ticket #43) |
| Ne pas additionner CORINE Land Cover et BD Forêt | D-008 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (ticket #43) |
| Feux de 2026 exclus | D-009 | Ahmed PHILIPPE (avait proposé « renoncer » ; sa section 5 est alignée sur « approximer », commit 0725b14) | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (ticket #61) |
| Décisions de la matrice : seuil, coût, 2B, source de référence | D-010 à D-013 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (ticket #56) |
| Protection de `main` et relecture des pull requests | D-014 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) (ticket #57) |
| Licence de la BDIFF : copie exacte en couche bronze | D-015 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) |
| Export BDIFF de la France entière versionné en couche bronze | D-016 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-05) |
| Seuil d'affichage : aucune case sous 5 feux | D-017 | Les 4 membres | Confirmé par Ahmed (2026-11-29), Biolohf (2026-11-30) et Arouna (2026-12-04), ticket #97 |
| Historique retenu et règles de lecture (séance 3) | D-018 | Les 4 membres | Proposée le 2026-12-08 (ticket #137), en attente de confirmation d'Ahmed, de Biolohf et d'Arouna |

---

## Questions ouvertes (à décider par le groupe)

Chaque décision prise ici devra aussi mettre à jour la fiche du glossaire concernée.

| # | Question | Origine | Fiche du glossaire |
|---|---|---|---|
| Q-1 | Que veut dire « danger élevé » : le niveau 3 (orange) seul, ou les niveaux 3 et 4 ? | Tchatchoua, Arouna, Ahmed | Danger élevé |
| Q-2 | L'IFM mesure-t-il un danger météo (Arouna) ou un risque d'éclosion (Ahmed) ? | Arouna, Ahmed | IFM, Danger et risque |
| Q-3 | Qu'appelle-t-on « un feu » : départ de feu, feu de forêt, feu de végétation, intervention ? Quel seuil de surface ? | Saran, Arouna, Tchatchoua | Feu de forêt, Départ de feu |
| Q-4 | Quelle prévision utiliser : J+1 ou J+2 ? (J+1 retenu provisoirement dans D-010) | Arouna | Météo des forêts |
| Q-5 | Le périmètre du SDIS 2A est-il le même que celui du département 2A ? | Tchatchoua | Département, SDIS 2A |
| Q-6 | Quelle période de référence pour comparer les saisons (archives depuis juin 2024, feux depuis 2006 ou 1973) ? Pour la séance 3, 2024 et 2025 (D-018, proposée). | Saran, Arouna | Météo des forêts, BDIFF, Prométhée |
| Q-8 | L'énoncé de l'exercice 3 cite `docs/journal-des-decisions.md` ; le dépôt utilise `docs/decisions.md`. À signaler à l'enseignante. | Saran | Sans objet |

---

## Questions tranchées

| # | Question | Réponse | Décision |
|---|---|---|---|
| Q-7 | La licence de la BDIFF (« aucune modification, ni altération ») permet-elle de transformer les données dans le pipeline ? | Oui, à partir de la couche argent, la couche bronze restant une copie exacte. | D-015 |