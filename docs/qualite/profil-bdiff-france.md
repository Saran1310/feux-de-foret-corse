# Profil de la source : BDIFF

- **Généré par :** `src/profilage.py` le 2026-11-29
- **Fichiers lus :** `data/raw/bdiff_france_2024_2025.csv`
- **Lignes :** 3908
- **Colonnes :** 24

Ce rapport décrit les données telles qu'elles sont. Il ne décide rien : les règles de qualité et leurs seuils sont fixés à partir de ces constats.

## Informations du fichier

- Nombre d'incendies suivant les critères de sélection : 3908
- Critères de sélection => ; Date de première alerte, de : 2024-01-01 00:00:00 ; Date de première alerte, jusqu'à : 2025-12-31 23:59:00 ; France entière ; Type de feu : F

## Profil des colonnes

| Colonne | Type observe | Non vides | Vides (%) | Distinctes | Min | Max | 3 valeurs les plus frequentes |
|---|---|---|---|---|---|---|---|
| Année | entier | 3908 | 0.00 | 2 | 2024 | 2025 | 2025 (2541), 2024 (1367) |
| Numéro | entier | 3908 | 0.00 | 3828 | 1 | 29 813 | 19230 (2), 18875 (2), 19556 (2) |
| Département | texte | 3908 | 0.00 | 93 |  |  | 13 (489), 34 (295), 11 (292) |
| Code INSEE | texte | 3908 | 0.00 | 2213 |  |  | 13055 (39), 13056 (37), 13001 (32) |
| Nom de la commune | texte | 3907 | 0.03 | 2197 |  |  | Marseille (39), Martigues (37), Aix-en-Provence (32) |
| Date de première alerte | date | 3908 | 0.00 | 3819 | 2024-01-01 12:02 | 2025-12-31 16:22 | 2024-04-18 12:10:00 (5), 2025-08-26 15:11:00 (5), 2024-08-13 01:24:00 (4) |
| Surface parcourue (m2) | entier | 3908 | 0.00 | 949 | 1 | 111 330 000 | 10 (215), 100 (194), 1 (165) |
| Surface forêt (m2) | entier | 3908 | 0.00 | 627 | 0 | 56 120 000 | 0 (1048), 100 (163), 10 (144) |
| Surface maquis garrigues (m2) | entier | 2360 | 39.61 | 359 | 0 | 51 160 000 | 0 (1220), 10 (58), 50 (53) |
| Autres surfaces naturelles hors forêt (m2) | entier | 3826 | 2.10 | 100 | 0 | 1 925 000 | 0 (3673), 5 (19), 10000 (7) |
| Surfaces agricoles (m2) | entier | 3852 | 1.43 | 108 | 0 | 4 050 000 | 0 (3689), 30000 (11), 10000 (9) |
| Autres surfaces (m2) | entier | 3851 | 1.46 | 51 | 0 | 632 400 | 0 (3790), 600 (3), 5000 (2) |
| Surface autres terres boisées (m2) | vide | 0 | 100.00 | 0 |  |  |  |
| Surfaces non boisées naturelles (m2) | vide | 0 | 100.00 | 0 |  |  |  |
| Surfaces non boisées artificialisées (m2) | vide | 0 | 100.00 | 0 |  |  |  |
| Surfaces non boisées (m2) | vide | 0 | 100.00 | 0 |  |  |  |
| Précision des surfaces | texte | 3908 | 0.00 | 2 |  |  | Estimées (2326), Mesurées (1582) |
| Type de peuplement | entier | 1182 | 69.75 | 6 | 1 | 6 | 1 (715), 5 (143), 4 (133) |
| Nature | texte | 2215 | 43.32 | 5 |  |  | Malveillance (660), Involontaire (particulier) (454), Involontaire (travaux) (419) |
| Décès ou bâtiments touchés | texte | 3832 | 1.94 | 2 |  |  | Non (3796), Oui (36) |
| Nombre de décès | entier | 467 | 88.05 | 2 | 0 | 1 | 0 (463), 1 (4) |
| Nombre de bâtiments totalement détruits | entier | 467 | 88.05 | 6 | 0 | 80 | 0 (447), 1 (16), 4 (1) |
| Nombre de bâtiments partiellement détruits | entier | 466 | 88.08 | 7 | 0 | 74 | 0 (449), 1 (11), 2 (2) |
| Précision de la donnée | texte | 90 | 97.70 | 1 |  |  | Données partielles ou non valides (90) |

## Contrôles propres à la source

- Doublons sur la cle (`Année`, `Numéro`) : 0 lignes sur 3908.
- Lignes entierement identiques : 0.
- Feux differents avec la meme commune et la meme date et heure d'alerte (doublons possibles a examiner) : 91 lignes.
- `Code INSEE` au format attendu (5 caracteres, 2A ou 2B possibles) : 3908 conformes, 0 non conformes, 0 vides. Communes distinctes : 2213.
- `Date de première alerte` illisible ou vide : 0 lignes. Periode couverte : du 2024-01-01 12:02:00 au 2025-12-31 16:22:00.
- `Année` differente de l'annee de la date d'alerte : 0 lignes.
- Dates d'alerte dans le futur : 0.
- `Surface parcourue (m2)` : 0 vides, 0 negatives, 0 egales a 0. Mediane 456 m2, maximum 111 330 000 m2 (11 133 ha).
- Feux de plus de 1 ha (strictement) : 692 ; d'au moins 1 ha : 786 ; dont exactement 1 ha : 94.
- Feux de plus de 50 ha (strictement) : 48 ; d'au moins 50 ha : 48 ; dont exactement 50 ha : 0.
- Feux hors juin-septembre : 1276 (32.7 %).
- Annees sans aucun feu entre 2024 et 2025 : aucune.
- Feux par annee : 2024 : 1367, 2025 : 2541.
- `Nature` (cause) vide : 1693 lignes (43.3 %).
- Part de `Nature` vide par annee (%) : 2024 : 40.7, 2025 : 44.7.

## Repérage des données personnelles

Colonnes signalées automatiquement (nom de colonne ou contenu). Un signal n'est pas une conclusion : chaque colonne est à examiner.

| Colonne | Signal |
|---|---|
| Nom de la commune | nom de colonne contenant : nom |
| Décès ou bâtiments touchés | nom de colonne contenant : deces, batiment |
| Nombre de décès | nom de colonne contenant : deces |
| Nombre de bâtiments totalement détruits | nom de colonne contenant : batiment |
| Nombre de bâtiments partiellement détruits | nom de colonne contenant : batiment |
