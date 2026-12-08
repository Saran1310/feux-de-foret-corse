# Chiffres de la fiche d'indicateurs Q2

Genere par `src/indicateurs_q2.py` a partir de la couche or de l'entrepot. Ne pas modifier a la main.

- I1 : part des jours de declenchement sans aucun feu.
- I2 : part des feux partis hors des jours de declenchement.
- Jours vises des saisons 2024 et 2025 (du 4 juin au 1er octobre) ; feux de 2026 exclus (D-009).

## 1. Valeurs de depart (saisons 2024 et 2025)

| Departement | Regle de declenchement | Jours declenches | Dont sans feu | I1 | Feux | Feux hors declenchement | I2 |
|---|---|---|---|---|---|---|---|
| 2A | niveau_j1 >= 2 | 183 | 106 | 57.9 % | 139 | 14 | 10.1 % |
| 2A | niveau_j1 >= 3 (retenue) | 17 | 7 | 41.2 % | 139 | 126 | 90.6 % |
| 2A | niveau_j2 >= 3 (prevision a deux jours) | 1 | 0 | 0.0 % | 139 | 137 | 98.6 % |
| 2A | niveau_j1 >= 3 et niveau_j2 >= 3 | 1 | 0 | 0.0 % | 139 | 137 | 98.6 % |
| 2B | niveau_j1 >= 2 | 169 | 114 | 67.5 % | 87 | 8 | 9.2 % |
| 2B | niveau_j1 >= 3 (retenue) | 9 | 3 | 33.3 % | 87 | 79 | 90.8 % |
| 2B | niveau_j2 >= 3 (prevision a deux jours) | 0 | 0 | sans objet | 87 | 87 | 100.0 % |
| 2B | niveau_j1 >= 3 et niveau_j2 >= 3 | 0 | 0 | sans objet | 87 | 87 | 100.0 % |

## 2. Saison par saison (niveau_j1 >= 3)

| Departement | Saison | Jours declenches | Dont sans feu | I1 | Feux | Feux hors declenchement | I2 |
|---|---|---|---|---|---|---|---|
| 2A | 2024 | 3 | 0 | 0.0 % | 76 | 72 | 94.7 % |
| 2A | 2025 | 14 | 7 | 50.0 % | 63 | 54 | 85.7 % |
| 2B | 2024 | 1 | 0 | 0.0 % | 30 | 29 | 96.7 % |
| 2B | 2025 | 8 | 3 | 37.5 % | 57 | 50 | 87.7 % |

## 3. Poids d'un jour dans I1 (2A, niveau_j1 >= 3)

- 7 jours sans feu sur 17 : 41.2 % ; un jour sans feu de moins : 35.3 % ; un de plus : 47.1 %.
- Un jour pese 5.9 points sur 17 jours ; sur 10 jours, il pese 10 points ; sur 3 jours (ete 2024), 33.3 points.

## 4. Jours declenches et feux par saison (niveau_j1 >= 3)

| Departement | Saison | Jours vises | Jours declenches | Feux de l'ete | Jours avec au moins un feu |
|---|---|---|---|---|---|
| 2A | 2024 | 120 | 3 | 76 | 42 |
| 2A | 2025 | 120 | 14 | 63 | 45 |
| 2A | 2026 | 131 | 18 | exclus (D-009) | exclus (D-009) |
| 2B | 2024 | 120 | 1 | 30 | 26 |
| 2B | 2025 | 120 | 8 | 57 | 37 |
| 2B | 2026 | 131 | 9 | exclus (D-009) | exclus (D-009) |

## 5. Part des jours avec feu, jours de declenchement et autres jours (2A, saisons 2024 et 2025)

- Jours de declenchement avec feu : 10 sur 17 (58.8 %).
- Autres jours avec feu : 77 sur 223 (34.5 %).

## 6. Seance 3 : reference, bruit et seuil d'alerte

### 6.1 Jours de declenchement par saison, du 4 juin au 1er octobre (niveau_j1 >= 3)

La Meteo des forets ne demande pas les feux : la saison 2026 est utilisable pour ce compte (D-009 n'exclut que les feux de 2026).

| Departement | Saison | Jours vises | Jours declenches | Variation sur la saison precedente |
|---|---|---|---|---|
| 2A | 2024 | 120 | 3 |  |
| 2A | 2025 | 120 | 14 | +11 jours |
| 2A | 2026 | 120 | 18 | +4 jours |
| 2B | 2024 | 120 | 1 |  |
| 2B | 2025 | 120 | 8 | +7 jours |
| 2B | 2026 | 120 | 9 | +1 jour |

### 6.2 Intervalles de confiance a 95 % (Wilson, jours ou feux supposes independants)

| Departement | Indicateur | Periode | Valeur | Intervalle |
|---|---|---|---|---|
| 2A | I1 | 2024 et 2025 | 7 sur 17 | 21.6 % a 64.0 % |
| 2A | I2 | 2024 et 2025 | 126 sur 139 | 84.7 % a 94.5 % |
| 2A | I1 | 2024 | 0 sur 3 | 0.0 % a 56.2 % |
| 2A | I2 | 2024 | 72 sur 76 | 87.2 % a 97.9 % |
| 2A | I1 | 2025 | 7 sur 14 | 26.8 % a 73.2 % |
| 2A | I2 | 2025 | 54 sur 63 | 75.0 % a 92.3 % |
| 2B | I1 | 2024 et 2025 | 3 sur 9 | 12.1 % a 64.6 % |
| 2B | I2 | 2024 et 2025 | 79 sur 87 | 82.9 % a 95.3 % |
| 2B | I1 | 2024 | 0 sur 1 | 0.0 % a 79.3 % |
| 2B | I2 | 2024 | 29 sur 30 | 83.3 % a 99.4 % |
| 2B | I1 | 2025 | 3 sur 8 | 13.7 % a 69.4 % |
| 2B | I2 | 2025 | 50 sur 57 | 76.8 % a 93.9 % |

### 6.3 Historique de la BDIFF : part des jours du 4 juin au 1er octobre avec au moins un feu

Contexte de I1 : quand les jours avec feu se rarefient, les jours de declenchement sans feu deviennent plus frequents a regle egale.

| Saison | 2A | Variation 2A | 2B | Variation 2B |
|---|---|---|---|---|
| 2006 | 84 sur 120 (70.0 %) |  | 83 sur 120 (69.2 %) |  |
| 2007 | 97 sur 120 (80.8 %) | +10.8 | 78 sur 120 (65.0 %) | -4.2 |
| 2008 | 53 sur 120 (44.2 %) | -36.7 | 49 sur 120 (40.8 %) | -24.2 |
| 2009 | 86 sur 120 (71.7 %) | +27.5 | 67 sur 120 (55.8 %) | +15.0 |
| 2010 | 86 sur 120 (71.7 %) | +0.0 | 48 sur 120 (40.0 %) | -15.8 |
| 2011 | 77 sur 120 (64.2 %) | -7.5 | 73 sur 120 (60.8 %) | +20.8 |
| 2012 | 66 sur 120 (55.0 %) | -9.2 | 78 sur 120 (65.0 %) | +4.2 |
| 2013 | 69 sur 120 (57.5 %) | +2.5 | 68 sur 120 (56.7 %) | -8.3 |
| 2014 | 62 sur 120 (51.7 %) | -5.8 | 62 sur 120 (51.7 %) | -5.0 |
| 2015 | 84 sur 120 (70.0 %) | +18.3 | 64 sur 120 (53.3 %) | +1.7 |
| 2016 | 70 sur 120 (58.3 %) | -11.7 | 66 sur 120 (55.0 %) | +1.7 |
| 2017 | 81 sur 120 (67.5 %) | +9.2 | 59 sur 120 (49.2 %) | -5.8 |
| 2018 | 48 sur 120 (40.0 %) | -27.5 | 30 sur 120 (25.0 %) | -24.2 |
| 2019 | 59 sur 120 (49.2 %) | +9.2 | 37 sur 120 (30.8 %) | +5.8 |
| 2020 | 50 sur 120 (41.7 %) | -7.5 | 43 sur 120 (35.8 %) | +5.0 |
| 2021 | 53 sur 120 (44.2 %) | +2.5 | 44 sur 120 (36.7 %) | +0.8 |
| 2022 | 38 sur 120 (31.7 %) | -12.5 | 44 sur 120 (36.7 %) | +0.0 |
| 2023 | 32 sur 120 (26.7 %) | -5.0 | 47 sur 120 (39.2 %) | +2.5 |
| 2024 | 42 sur 120 (35.0 %) | +8.3 | 26 sur 120 (21.7 %) | -17.5 |
| 2025 | 45 sur 120 (37.5 %) | +2.5 | 37 sur 120 (30.8 %) | +9.2 |

Moyenne par bloc de cinq saisons (tendance) :

| Bloc | 2A | 2B |
|---|---|---|
| 2006-2010 | 67.7 % | 54.2 % |
| 2011-2015 | 59.7 % | 57.5 % |
| 2016-2020 | 51.3 % | 39.2 % |
| 2021-2025 | 35.0 % | 33.0 % |

- 2A, bloc 2021-2025 (niveau actuel, apres la baisse) : plus forte variation d'une saison a l'autre -12.5 points.
- 2B, bloc 2021-2025 (niveau actuel, apres la baisse) : plus forte variation d'une saison a l'autre -17.5 points.

### 6.4 Comparabilite de la Haute-Corse (2006-2025)

- Correlation des parts de jours avec feu : 0.74.
- Correlation des variations d'une saison a l'autre : 0.46.
- Variations de meme sens : 8 sur 19.

### 6.5 Ecart vise de l'objectif

- I1 de depart : 41.2 % (7 sur 17) ; cible provisoire : 33.0 %.
- Ecart vise : 8.2 points, soit 1.4 jours sur 17 (un jour pese 5.9 points).

