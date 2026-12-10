# Rapport Power BI : captures et ouverture sur un autre poste

Captures des 10 pages du rapport `powerbi/Feux.pbip`, filtres sur « Tout » (ticket #168).

| Page | Capture |
| --- | --- |
| Accueil | [01-accueil.png](01-accueil.png) |
| Synthèse | [02-synthese.png](02-synthese.png) |
| Q1 · Où | [03-q1-ou.png](03-q1-ou.png) |
| Q2 · Niveau 3 | [04-q2-niveau-3.png](04-q2-niveau-3.png) |
| Q3 · Seuil et couverture | [05-q3-seuil-couverture.png](05-q3-seuil-couverture.png) |
| Q4 · Comparaison | [06-q4-comparaison.png](06-q4-comparaison.png) |
| Communes et causes | [07-communes-causes.png](07-communes-causes.png) |
| Liste des feux | [08-liste-des-feux.png](08-liste-des-feux.png) |
| Qualité des données | [09-qualite-des-donnees.png](09-qualite-des-donnees.png) |
| Méthode et limites | [10-methode-limites.png](10-methode-limites.png) |

## Ouvrir le rapport avec les données sur un autre poste

Les données exportées (`data/processed/powerbi/`) ne sont pas versionnées (D-015), et le modèle garde le chemin absolu des fichiers Parquet du poste qui l'a généré. Il faut donc régénérer le projet sur chaque poste.

Depuis la racine du dépôt, avec Python et les paquets de `requirements.txt` installés :

```
python src/pipeline.py
python powerbi/generer_powerbi.py
```

1. `src/pipeline.py` construit l'entrepôt `data/processed/entrepot.duckdb` à partir de `data/raw/`.
2. `powerbi/generer_powerbi.py` exporte les tables en Parquet dans `data/processed/powerbi/` et réécrit le projet avec les chemins du poste.
3. Ouvrir `powerbi/Feux.pbip` dans Power BI Desktop, puis cliquer sur **Actualiser** (onglet Accueil).
