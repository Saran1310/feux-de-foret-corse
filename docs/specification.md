# Spécification du projet

- **Rédigé par :** Saran DIABAGATE (cheffe de projet)
- **Date :** 2026-12-07
- **Ticket :** #130
- **But :** permettre à une personne qui ne connaît pas le projet de le refaire sur son ordinateur et d'obtenir les mêmes fichiers et les mêmes chiffres. Ce document renvoie vers les autres fichiers du dépôt sans les recopier : en cas de désaccord, le fichier cité fait foi.

## 1. Objectif et périmètre

Le projet aide le SDIS 2A (Corse-du-Sud) à préparer la saison des feux de forêt 2027 : où placer les moyens, quels jours renforcer le dispositif et à partir de quel niveau de danger. Il compare aussi la Corse-du-Sud à la Haute-Corse et au reste de la France.

- Les quatre questions, une par membre : `docs/analyse/commande-groupe.md` et les quatre fichiers `docs/analyse/commande-*.md`.
- Les rôles : `docs/roles.md`. Le mode de travail (tickets, branches, pull requests, checkpoints) : `docs/workflow.md`.
- Les choix du groupe et leurs raisons : `docs/decisions.md`. Les termes : `docs/glossaire.md`.

## 2. Ce qu'il faut avoir

- **Python 3.13.** C'est la version avec laquelle cette spécification a été testée.
- **Git**, pour récupérer le dépôt.
- **Une connexion internet**, seulement pour installer les paquets. Les données sont déjà dans le dépôt.
- **Les paquets** de `requirements.txt` : `pandas>=2.0`, `duckdb>=1.1` et `matplotlib>=3.7`. Versions installées lors du test : pandas 3.1.2, duckdb 2.0.1, matplotlib 3.11.2, numpy 2.5.5.

## 3. Installer

Dans un terminal, depuis le dossier où mettre le projet :

```
git clone https://github.com/Saran1310/feux-de-foret-corse.git
cd feux-de-foret-corse
python -m venv .venv
```

Activer l'environnement, puis installer les paquets :

- Linux et macOS : `source .venv/bin/activate`
- Windows (PowerShell) : `.venv\Scripts\Activate.ps1`

```
pip install -r requirements.txt
```

Si PowerShell refuse d'activer l'environnement, on peut appeler Python directement : `.venv\Scripts\python.exe src/pipeline.py`. Le dossier `.venv` ne doit pas être ajouté à Git.

## 4. Les données

Le dossier `data/raw/` est la couche bronze : des copies exactes des fichiers sources, jamais modifiées (décision D-015). Il contient 7 fichiers :

| Fichier | Contenu |
|---|---|
| `bdiff_2A_2006_2025.csv` | Feux de forêt de Corse-du-Sud, 2006-2025 (4 694 lignes) |
| `bdiff_2B_2006_2025.csv` | Feux de forêt de Haute-Corse, 2006-2025 (4 992 lignes) |
| `bdiff_france_2024_2025.csv` | Feux de forêt de la France entière, 2024-2025 (3 908 lignes) |
| `admin_express_communes_corse.csv` | Les 360 communes de Corse (IGN, Admin Express) |
| `mdf_2024.csv.gz`, `mdf_2025.csv.gz`, `mdf_2026.csv.gz` | Niveaux de danger de la Météo des forêts, saisons 2024 à 2026 |

Origine, licence et procédure de remplacement : `docs/donnees-brutes.md`. Fiches des sources : `docs/sources/`.

Vérifier que les fichiers sont identiques à ceux qui ont servi aux résultats :

```
python src/donnees_brutes.py verifier
```

Résultat attendu : sept lignes `OK`, puis « Tous les fichiers bruts sont identiques a ceux du manifeste. ». Une ligne `DIFFERENT` veut dire que le fichier n'est pas celui du dépôt : les chiffres ne seront pas les mêmes.

## 5. Construire l'entrepôt et lancer les tests

```
python src/pipeline.py
python tests/test_pipeline.py
```

- Le pipeline lit la couche bronze, applique les règles de qualité, puis écrit l'entrepôt `data/processed/entrepot.duckdb` et les fichiers Parquet de `data/processed/or/`. Ce dossier n'est pas versionné : il se reconstruit en quelques secondes.
- Résultat attendu pour le pipeline : toutes les lignes de contrôle sont `OK`. Une alerte R1 (alertes simultanées, 5,4 % en 2024 et 4,3 % en 2025, au-dessus du seuil de 2,0 %) est normale : elle n'arrête pas le pipeline.
- Résultat attendu pour les tests : « 10/10 tests reussis ».
- Le pipeline réécrit `docs/pipeline/rapport-pipeline.md`. Après un lancement, `git status` ne doit pas signaler de différence sur ce fichier.

Schéma de l'entrepôt : `docs/pipeline/schema-entrepot.md`. Règles de qualité : `docs/qualite/regles-et-rapport-qualite.md`.

## 6. Les indicateurs

Chaque question a un indicateur principal (I1) et un garde-fou (I2). Les définitions, les cibles provisoires et les limites sont dans `kpi/02_fiches_indicateurs.md` et dans les quatre fiches individuelles de `kpi/`. Les valeurs de départ ci-dessous sont mesurées sur les étés 2024 et 2025.

| Question | Commande | I1 attendu | I2 attendu |
|---|---|---|---|
| Q1 | `python src/objectif_q1.py data/raw/bdiff_2A_2006_2025.csv data/raw/bdiff_2B_2006_2025.csv` | 53,2 % (74 feux sur 139) | 30,2 % (91 ha sur 302) |
| Q2 | `python src/pipeline.py` puis `python src/indicateurs_q2.py` | 41,2 % (7 jours sur 17) | 90,6 % (126 feux sur 139) |
| Q3 | `python src/calcul_diagnostic.py --mdf data/raw/mdf_2024.csv.gz data/raw/mdf_2025.csv.gz data/raw/mdf_2026.csv.gz --bdiff-2a data/raw/bdiff_2A_2006_2025.csv --bdiff-2b data/raw/bdiff_2B_2006_2025.csv --sortie docs/qualite/calculs-diagnostic.md` | 89,9 % (125 feux sur 139) | 91,5 jours par été (71 en 2024, 112 en 2025) |
| Q4 | `python src/analyse_comparaison.py data/raw/bdiff_france_2024_2025.csv data/raw/mdf_2024.csv.gz data/raw/mdf_2025.csv.gz` | +14,6 points (niveau 1), +17,6 points (niveau 2) | 57 jours (niveau 1), 166 jours (niveau 2) |

Les scripts de la Q1 et de la Q4 affichent leurs résultats dans le terminal (section « Fiche d'indicateurs S2 » ; pour la Q1, la section « Séance 3 » donne aussi le bruit, le seuil d'alerte et le test du groupe de comparaison, et le second argument, facultatif, sert au test de la Haute-Corse). Ceux de la Q2 et de la Q3 écrivent un fichier dans `docs/qualite/` : après un lancement, `git status` ne doit pas signaler de différence sur `docs/qualite/indicateurs-q2.md` ni sur `docs/qualite/calculs-diagnostic.md`.

Pour la Q2, la section 6 de `docs/qualite/indicateurs-q2.md` donne aussi les chiffres de la séance 3 (référence, bruit, seuil d'alerte et comparabilité de la Haute-Corse) ; ils sont repris dans `kpi/fiche-indicateurs-arouna-toure.md`.

Pour la Q3, `python src/calcul_s3_q3.py` (mêmes fichiers que `calcul_diagnostic.py`, plus `--sortie docs/qualite/calculs-s3-q3.md`) écrit les chiffres de la séance 3 (référence, intervalle de Wilson, bruit et seuil d'alerte) ; ils sont repris dans `kpi/fiche-indicateurs-biolohf-tchatchoua.md`. Pour la Q4, la section « Bruit » de `src/analyse_comparaison.py` donne la variation de l'écart du 2A entre 2024 et 2025 ; elle est reprise dans `kpi/fiche-indicateurs-saran-diabagate.md`, et le plan d'attribution de la Q4 est la section 12 de `kpi/03_attribution.md`.

Chaque indicateur garde la fenêtre de saison de sa source, écrite dans sa fiche : juin à septembre pour la Q1, du 4 juin au 1er octobre (120 jours) pour les indicateurs qui lisent la Météo des forêts. Deux indicateurs ne se comparent que sur la même fenêtre (`kpi/decisions-kpi.md`, D-018 et D-020).

## 7. Le tableau de bord

```
python src/pipeline.py
python src/dataviz.py
```

Les quatre graphiques et la page sont écrits dans `dashboard/` (voir `dashboard/README.md`). Les chiffres sont les mêmes à chaque lancement. Les images PNG peuvent différer de quelques octets d'une version de matplotlib à l'autre : `git status` peut les signaler comme modifiées sans que les chiffres aient changé.

## 8. Règles à respecter

- **Licence de la BDIFF.** Droits de reproduction réservés et limités : les fichiers ne sont ni vendus, ni modifiés, ni présentés comme un travail original. La source est citée sur chaque visuel (`docs/donnees-brutes.md`).
- **Seuil d'affichage de 5 feux (D-017).** Aucune case qui croise la cause ou les dégâts avec une commune ne s'affiche si elle contient moins de 5 feux : elle est regroupée ou masquée. La règle porte sur l'affichage, pas sur les données (`docs/pipeline/schema-entrepot.md`).
- **Couche bronze.** On n'y change rien. Toute transformation part de la couche argent (D-015).

## 9. Où trouver quoi

| Dossier | Contenu |
|---|---|
| `docs/analyse/` | La commande du SDIS 2A, vue par le groupe et par chaque membre |
| `docs/sources/` | Une fiche par source de données, l'inventaire et la matrice |
| `docs/pipeline/` | Le schéma de l'entrepôt et le rapport du pipeline |
| `docs/qualite/` | Les règles de qualité, les profils des sources et les calculs des indicateurs |
| `kpi/` | Les objectifs, les fiches d'indicateurs et le diagnostic |
| `data/` | Les données brutes, le manifeste et l'entrepôt reconstruit |
| `src/` et `tests/` | Le code du pipeline, des indicateurs et du tableau de bord, et ses tests |
| `dashboard/` | Les graphiques et la page du tableau de bord |

## 10. Ce que cette spécification ne couvre pas

- Les cibles des indicateurs sont provisoires et les questions Q-1 à Q-6 et Q-8 du journal sont encore ouvertes (`docs/decisions.md`).
- Les données du SDIS 2A pour 2027 ne sont pas disponibles : la BDIFF ne publiera 2027 qu'en 2028.
