# Schéma de l'entrepôt

- **Rédigé par :** Arouna TOURE (responsable pipeline)
- **Date :** 2026-11-20
- **Construit par :** `src/pipeline.py` ; contrôles et chiffres dans `docs/pipeline/rapport-pipeline.md` ; tests dans `tests/test_pipeline.py`
- **Ticket :** #23

## Lancer le pipeline

Depuis la racine du dépôt :

```
pip install -r requirements.txt
python src/pipeline.py
python tests/test_pipeline.py
```

Le pipeline :

1. vérifie que la couche bronze est intacte (manifeste SHA-256, voir `docs/donnees-brutes.md`) ;
2. applique les règles de qualité de la BDIFF de Corse-du-Sud (`src/regles_qualite.py`, voir `docs/qualite/regles-et-rapport-qualite.md`) ;
3. construit les trois couches dans `data/processed/entrepot.duckdb` ;
4. lance les contrôles de chaque couche et s'arrête au premier échec ;
5. exporte les tables de la couche or en Parquet dans `data/processed/or/` pour Power BI ;
6. écrit le rapport `docs/pipeline/rapport-pipeline.md`.

`data/processed/` n'est pas versionné : tout ce qu'il contient se reconstruit avec la commande ci-dessus, en quelques secondes. Le rapport est versionné : le relancer sur un autre poste doit donner un fichier identique.

## Les trois couches

| Couche | Schéma DuckDB | Contenu | Règle |
|---|---|---|---|
| Bronze | `bronze` | Les fichiers de `data/raw/`, toutes les valeurs en texte, telles qu'écrites | Aucune transformation. Chaque ligne garde `fichier_source` et `ligne_source` (numéro de ligne dans le fichier) |
| Argent | `argent` | Données typées et nettoyées | Texte vide devenu valeur manquante ; surfaces en nombres ; dates en dates ; codes de département sur deux caractères. Aucune valeur inventée ni complétée. Chaque ligne garde `fichier_source` et `ligne_source` de la couche bronze |
| Or | `gold` | Schéma en étoile pour le tableau de bord | Indicateurs calculés (hectares, classes de surface, jour visé par la prévision) |

Le schéma de la couche or s'appelle `gold` dans DuckDB, car `or` est un mot réservé du langage SQL.

`fichier_source` et `ligne_source` assurent le lineage : depuis n'importe quel feu ou jour de danger du tableau de bord, on retrouve la ligne exacte du fichier BDIFF ou Météo des forêts d'origine. `tests/test_pipeline.py` le vérifie sur un échantillon de 50 lignes de chaque fait.

## Couche or : schéma en étoile

```mermaid
erDiagram
    dim_date ||--o{ fait_feu : "id_date"
    dim_date ||--o{ fait_danger_jour : "id_date"
    dim_departement ||--o{ fait_feu : "departement"
    dim_departement ||--o{ fait_danger_jour : "departement"
    dim_commune ||--o{ fait_feu : "code_insee"
```

Schéma en étoile strict : chaque fait est relié directement à chaque dimension, sans relation entre dimensions (la colonne `departement` de `dim_commune` est un simple attribut). Deux faits partagent les dimensions date et département : on peut ainsi croiser, pour un même jour et un même département, le niveau de danger prévu et les feux observés.

### fait_feu : un feu de forêt (BDIFF, 2006-2025, 2A et 2B)

| Colonne | Type | Description |
|---|---|---|
| `id_feu` | texte | Année et numéro BDIFF (`2006-7357`), clé unique |
| `id_date` | entier | Jour de la première alerte, `AAAAMMJJ` |
| `code_insee` | texte | Commune |
| `departement` | texte | `2A` ou `2B` |
| `date_alerte` | date et heure | Date de première alerte (heure à laquelle l'information arrive au CODIS) |
| `heure_alerte` | entier | Heure de la première alerte (0 à 23) |
| `surface_parcourue_ha` | décimal | Surface parcourue, en hectares |
| `surface_foret_ha` | décimal | Dont forêt, en hectares (manquante si non renseignée) |
| `surface_maquis_garrigues_ha` | décimal | Dont maquis et garrigues, en hectares (manquante si non renseignée) |
| `classe_surface` | texte | `moins de 1 ha`, `1 a 10 ha`, `10 a 50 ha` (50 ha inclus), `plus de 50 ha` |
| `cause` | texte | Colonne `Nature` de la BDIFF, `Non renseignee` si vide |
| `cause_renseignee` | booléen | Faux si la BDIFF ne donne pas de cause |
| `precision_surfaces` | texte | `Estimées` ou `Mesurées`, souvent manquante (la première ligne de l'export BDIFF signale que certaines données viennent de l'ancienne version du formulaire) |
| `deces_ou_batiments_touches` | texte | `Oui`, `Non` ou manquante |
| `fichier_source`, `ligne_source` | texte, entier | Origine dans la couche bronze |

### fait_danger_jour : niveau de danger prévu pour un jour et un département (Météo des forêts, saisons 2024 à 2026, 96 départements)

| Colonne | Type | Description |
|---|---|---|
| `id_date` | entier | Jour visé par la prévision, `AAAAMMJJ` |
| `departement` | texte | Code sur deux caractères |
| `niveau_j1` | entier | Niveau prévu la veille (bulletin publié le jour précédent), de 1 à 4 |
| `niveau_j2` | entier | Niveau prévu pour ce jour par le bulletin publié deux jours avant ; manquant le premier jour de chaque saison |
| `danger_eleve` | booléen | `niveau_j1` supérieur ou égal à 3 |
| `jour_publication` | date | Jour de publication du bulletin, heure de Paris |
| `fichier_source`, `ligne_source` | texte, entier | Origine dans la couche bronze |

Le jour visé suit la méthode de `src/calcul_diagnostic.py` : la date du fichier est l'heure de publication en UTC, convertie à l'heure de Paris ; `niveau_j1` vise le lendemain de la publication.

### dim_date : un jour du 1er janvier 2006 au 31 décembre 2026

`id_date` (clé, `AAAAMMJJ`), `date`, `annee`, `mois`, `nom_mois`, `jour_du_mois`, `jour_semaine`, `week_end`, `ete_juin_septembre`.

### dim_commune : une commune de Corse (référentiel Admin Express)

`code_insee` (clé), `nom_commune`, `departement`, `dans_admin_express`, `a_eu_un_feu`.

- Construite à partir d'Admin Express (IGN, `data/raw/admin_express_communes_corse.csv`), le référentiel officiel des communes : toutes les communes apparaissent, y compris celles qui n'ont eu aucun feu de 2006 à 2025 (ticket #97). Ainsi, dans le tableau de bord, une commune sans feu s'affiche avec 0, au lieu de disparaître.
- 124 communes en Corse-du-Sud, toutes avec au moins un feu ; 236 en Haute-Corse, dont 10 sans aucun feu.
- `nom_commune` est le nom officiel d'Admin Express. Une commune de la BDIFF absente d'Admin Express (commune fusionnée, par exemple) est gardée avec le nom de la BDIFF et `dans_admin_express` faux, et le pipeline le signale par une ALERTE ; avec les fichiers actuels, il n'y en a aucune.

### dim_departement : un département de la Météo des forêts

`departement` (clé), `nom_departement`, `corse` (vrai pour 2A et 2B). 96 départements.

## Couche argent

| Table | Une ligne = | Colonnes |
|---|---|---|
| `argent.feu` | un feu de la BDIFF | Les 24 colonnes de l'export, renommées et typées (surfaces en m², date en date et heure), plus `id_feu`, `fichier_source`, `ligne_source` |
| `argent.bulletin_danger` | un bulletin de la Météo des forêts pour un département | `publication_utc`, `publication_paris`, `jour_publication`, `departement`, `nom_departement` (colonne `nom_dep`, ou `dep_nom` en 2025), `niveau_j1`, `niveau_j2`, `fichier_source`, `ligne_source` |

## Contrôles

Chaque contrôle arrête le pipeline s'il échoue. Liste et résultats : `docs/pipeline/rapport-pipeline.md`.

- **Qualité (BDIFF Corse-du-Sud) :** les règles R1, R2a, R2b et R3 de `src/regles_qualite.py`, avec leurs seuils. Une règle « bloquer » en échec (R2a, année absente ; R3, surfaces incohérentes) arrête le pipeline ; une règle « alerter » en échec (R1, alertes simultanées ; R2b, volume annuel) est écrite dans le rapport avec le statut ALERTE, et le pipeline continue. Les seuils sont calibrés sur la Corse-du-Sud : les règles ne sont pas appliquées à la Haute-Corse (voir les limites du rapport de qualité). Le manifeste SHA-256 bloque déjà toute modification des fichiers de référence : la barrière protège surtout un nouvel export, une fois le manifeste régénéré.
- **Bronze :** empreintes identiques au manifeste ; critères d'export BDIFF (type F, département, période) ; nombre de lignes égal au manifeste ; colonnes attendues.
- **Argent :** autant de lignes qu'en bronze ; clé unique ; dates dans la période exportée ; commune, date et surface renseignées ; aucune surface négative ; code INSEE cohérent avec le département ; un seul nom par code INSEE ; un bulletin par département et par jour ; niveaux entre 1 et 4.
- **Or :** aucune ligne de fait sans sa dimension ; clés uniques ; un niveau par jour et par département ; surface totale identique entre argent et or.

`tests/test_pipeline.py` vérifie aussi la barrière de qualité : le fichier réel passe avec la seule alerte R1, une année retirée arrête le pipeline sur R2a, une surface modifiée d'un mètre carré l'arrête sur R3. Il vérifie en plus que les chiffres recalculés depuis la couche or sont ceux que `src/calcul_diagnostic.py` obtient directement sur les fichiers bruts : deux chemins de calcul différents donnent le même résultat.

## Utilisation dans Power BI

Dans Power BI Desktop : Obtenir des données, Parquet, puis choisir chaque fichier de `data/processed/or/`. Relations à créer dans la vue Modèle :

| De | Vers | Cardinalité |
|---|---|---|
| `fait_feu[id_date]` | `dim_date[id_date]` | plusieurs à un |
| `fait_feu[code_insee]` | `dim_commune[code_insee]` | plusieurs à un |
| `fait_feu[departement]` | `dim_departement[departement]` | plusieurs à un |
| `fait_danger_jour[id_date]` | `dim_date[id_date]` | plusieurs à un |
| `fait_danger_jour[departement]` | `dim_departement[departement]` | plusieurs à un |

Mention à placer sous chaque visuel : voir `docs/donnees-brutes.md`, section « Licences et citation ».

### Règle d'usage agrégé des données sensibles (ticket #97, D-017)

La fiche BDIFF demande de n'utiliser la cause « Malveillance » et les décès ou bâtiments touchés qu'en agrégé : un feu de malveillance ne doit pas pouvoir être rattaché à une commune et à une date. Dans tout visuel ou tableau du tableau de bord :

1. aucune ligne ne décrit un feu un par un avec les colonnes `cause` ou `deces_ou_batiments_touches` ;
2. une case qui croise la cause ou les dégâts avec une commune et qui contient **moins de 5 feux** n'est pas affichée : elle est regroupée dans « autres communes » ou masquée ;
3. les dégâts (un seul feu avec un bâtiment touché en Corse-du-Sud de 2006 à 2025) n'apparaissent qu'en total.

Le seuil de 5 a été validé par le groupe sur le ticket #97 : sur la Corse-du-Sud, 61 communes sur 93 ont moins de 5 feux de malveillance (130 feux) et sont regroupées ; les 32 autres communes restent affichées avec 637 feux, soit 83 % des feux de malveillance. La règle porte seulement sur l'affichage : les données de l'entrepôt ne sont pas modifiées (D-015). Elle est aussi décrite dans `docs/qualite/regles-et-rapport-qualite.md`.

Le tableau de bord Python (`dashboard/`) respecte déjà cette règle : il montre des nombres de feux et des surfaces par commune, jamais la cause ni les dégâts.
