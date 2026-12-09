# Classement des objectifs (séance 4)

- **Séance :** UE01.B, S4 (que mener en premier, et est-ce que ça vaut son coût ?)
- **Date :** 2026-12-09
- **Statut :** proposition d'Arouna TOURE, à valider par le groupe (Saran DIABAGATE, Ahmed PHILIPPE, Biolohf TCHATCHOUA).
- **Ce fichier contient :** le classement des quatre objectifs retenus. Le dossier de ROI de l'objectif de rang 1 est dans `kpi/05_roi.md`. Les objectifs reportés sont consignés dans `kpi/decisions-kpi.md`.
- **Ce fichier ne recopie pas** les objectifs, les fiches ni le plan d'attribution : il y renvoie. Chaque chiffre repris ici a son calcul dans la pièce citée.

## 1. Méthode

La méthode suit la consigne du dossier KPI (partie F), dans cet ordre :

1. **Données manquantes d'abord.** Un objectif dont une donnée nécessaire manque et ne peut pas être remplacée avant le 1er juin 2027 est reporté (ou éliminé) avant tout classement.
2. **Puis impact et coût lus ensemble**, sur une matrice. On ne divise pas l'impact par le coût : une division cache les deux valeurs.
3. **Un bénéfice qui n'est qu'une hypothèse** est classé avec cette réserve, écrite.

**Impact** : ce que la décision éclairée par l'objectif change pour le SDIS 2A pendant la saison 2027, mesuré par la part des feux ou des jours de dispositif qu'elle touche. Trois niveaux :

| Niveau | Règle |
|---|---|
| Fort | La décision touche la majorité des départs de feu de l'été ou la majorité des jours de dispositif renforcé. |
| Moyen | Elle touche une part limitée mais mesurable des feux ou des jours. |
| Faible | Elle ne change ni le lieu ni le nombre de jours du dispositif en 2027 : elle prépare ou contrôle une autre décision, ou elle touche moins d'un jour de dispositif par été. |

**Coût** : ce que la recommandation ajoute par rapport à ne rien faire (la baseline, voir `kpi/glossaire-kpi.md`). Ce que le SDIS 2A paie déjà sans le projet n'entre pas. Trois niveaux :

| Niveau | Règle |
|---|---|
| Faible | Aucun moyen nouveau : on redéploie les moyens existants, et la mesure se refait avec un script déjà commité. |
| Moyen | Une donnée nouvelle à collecter ou une règle nouvelle à construire avec le SDIS 2A, sans moyen opérationnel en plus. |
| Élevé | Des jours de dispositif renforcé en plus, payés chaque été. |

Le coût d'un jour de dispositif renforcé n'est publié nulle part (D-011 de `docs/decisions.md`) : les coûts ci-dessous sont donc des **niveaux** et non des montants. Les montants sont traités, pour l'objectif de rang 1 seulement, dans `kpi/05_roi.md`.

## 2. Étape 1 : les données qui manquent

| Objectif | Question | Donnée qui manque | Remplaçable avant le 1er juin 2027 ? | Suite |
|---|---|---|---|---|
| Liste de 20 communes prioritaires (`kpi/objectif-ahmed-philippe.md`) | Q1 | Le nombre de communes que le budget permet de couvrir (20 est provisoire). | Oui : la référence est calculée pour 10 à 30 communes, la liste se recalcule pour toute valeur. Rien ne bloque. | Retenu |
| Seuil qui couvre au moins [80 %] des feux sans dépasser [92] jours (`kpi/objectif-biolohf-tchatchoua.md`) | Q3 | Le nombre de jours finançables et le coût d'un jour (à demander au SDIS 2A, D-011). | En partie : le choix entre niveau 2 et niveau 3 se lit déjà sur les données ; seul le plafond [92] attend le budget. | Retenu, avec réserve |
| Base de référence du seuil du 2A (`kpi/objectif-saran-diabagate.md`) | Q4 | La tolérance [y points] (à fixer avec le SDIS 2A). | Oui pour l'étape 1 (choisir et figer la base, données 2024-2025 disponibles). L'étape 2 attend [y points]. | Retenu, avec réserve |
| Moins de jours de déclenchement sans feu (`kpi/objectif-arouna-toure.md`) | Q2 | Le seuil réellement appliqué par le SDIS 2A (D-011) et le critère à ajouter à l'indice (vent ou sécheresse). Sans ce critère, aucune règle testée n'atteint 33 % sans dépasser 90,6 % de feux hors déclenchement (section « Atteignable » de l'objectif). | Non : le critère n'existe dans aucune source ouverte du projet, il doit être défini par le SDIS 2A. | **Reporté** |

## 3. Étape 2 : impact et coût

| Objectif | Q | Impact | Ce qui fonde l'impact (statut) | Coût | Ce qui fonde le coût (statut) |
|---|---|---|---|---|---|
| Liste de communes | Q1 | **Fort** | La liste guide le placement des patrouilles et du guet tous les jours de l'été. Elle retrouve 53,2 % des départs de feu des étés 2024-2025 avec 16 % des communes (établi, objectif Q1). Que ces moyens réduisent les feux ou leurs surfaces est une **hypothèse** : nos données ne le montrent pas. | **Faible** | Redéploiement des moyens existants, sans moyen en plus (hypothèse : le SDIS 2A patrouille déjà, son dispositif actuel n'est pas connu). La liste se recalcule avec `src/objectif_q1.py` (établi, script commité). | 
| Seuil de déclenchement | Q3 | **Fort** | Le choix du seuil fixe le nombre de jours de dispositif : environ 8,5 jours par été au niveau 3, environ 91,5 au niveau 2 (établi, objectif Q3, section 6). La couverture passe de 9,4 % à 89,9 % des feux. | **Élevé** | Au niveau 2, environ 83 jours de dispositif en plus par été par rapport au niveau 3 (estimé : 91,5 moins 8,5). Le coût d'un jour n'est pas connu (D-011) : le montant est non disponible. |
| Base de référence | Q4 | **Faible** | Elle ne change ni le lieu ni le nombre de jours en 2027 : elle dit sur quelles données le seuil de la Q3 se fixe (établi, objectif Q4, « Décision que la réponse nourrit »). | **Faible** | Le calcul existe (`src/analyse_comparaison.py`, établi) ; figer la base est une décision écrite, sans moyen en plus. |
| Moins de fausses alertes | Q2 | **Faible** | L'écart visé (-8,2 points) vaut 1,4 jour sur 17 jours de déclenchement en deux étés (établi, objectif Q2, « Mesure de la séance 3 »), soit environ 0,7 jour par été (estimé). | **Moyen** | Un critère à construire avec le SDIS 2A et une donnée à collecter chaque jour (hypothèse). |

## 4. Matrice

|  | Coût faible | Coût moyen | Coût élevé |
|---|---|---|---|
| **Impact fort** | **Q1** (rang 1) |  | Q3 (rang 2) |
| **Impact moyen** |  |  |  |
| **Impact faible** | Q4 (rang 3) | Q2 (reporté) |  |

## 5. Classement

| Rang | Q | Objectif | Impact | Coût | Réserve écrite |
|---|---|---|---|---|---|
| 1 | Q1 | Liste de 20 communes prioritaires, arrêtée avant le 1er juin 2027 | Fort | Faible | Le bénéfice sur les feux évités ou les hectares épargnés est une hypothèse. La liste couvre les départs de feu, pas les grands feux (30,2 % des hectares des étés 2024-2025 dans la liste, objectif Q1). |
| 2 | Q3 | Seuil qui couvre au moins [80 %] des feux sans dépasser [92] jours | Fort | Élevé | Le plafond [92] et le coût d'un jour sont inconnus : le coût n'est qu'un ordre de grandeur en jours. |
| 3 | Q4 | Base de référence figée avant le 1er juin 2027 | Faible | Faible | Bénéfice indirect : il ne vaut que si la Q3 est menée. |
| Reporté | Q2 | Part des jours de déclenchement sans feu de 41,2 % à 33 % | Faible | Moyen | Donnée manquante (critère de déclenchement en plus de l'indice). |

**Pourquoi Q1 avant Q3.** Les deux ont un impact fort, mais la Q1 ne demande aucun moyen en plus et toutes ses données sont disponibles. La Q3 engage environ 83 jours de dispositif en plus par été au niveau 2, pour un coût que personne ne connaît encore : la classer première reviendrait à engager une dépense non chiffrée.

**Pourquoi Q3 avant Q4.** La Q3 touche directement le nombre de jours de dispositif ; la Q4 ne sert qu'à fixer le seuil de la Q3 sur de meilleures données. Une case « impact faible, coût faible » ne passe pas devant une case « impact fort » quand l'objectif faible n'a de valeur qu'à travers l'autre.

## 6. Ce que l'on abandonne ou reporte, et ce que ça coûte

| Q | Rang | Ce qu'on abandonne ou reporte | Pourquoi | Ce que ça coûte |
|---|---|---|---|---|
| Q3 | 2 | On ne fixe pas le plafond [92] jours avant d'avoir le budget du SDIS 2A. Le choix entre niveau 2 et niveau 3 reste présenté à la direction, chiffré en jours et en feux couverts. | Engager environ 83 jours de plus par été sans en connaître le coût serait une décision non fondée. | Tant que le budget n'est pas connu, la saison 2027 garde le seuil actuel du SDIS 2A, que nous ne connaissons pas : on ne sait pas si elle couvre 9,4 % ou 89,9 % des feux. |
| Q4 | 3 | On garde l'étape 1 (choisir et figer la base avant le 1er juin 2027), qui ne coûte presque rien. On reporte l'étape 2 (contrôle d'octobre 2027) tant que [y points] n'est pas fixé. | Sans tolérance, l'écart de 2027 ne se lit pas. | Le seuil de la Q3 se fixe sur deux saisons du 2A seul (17 jours au niveau 3) ou sur une base dont la proximité n'est pas confirmée (objectif Q4, « Ce que montre l'analyse »). |
| Q2 | Reporté | On reporte l'objectif jusqu'à ce que le SDIS 2A donne son seuil actuel et un critère en plus de l'indice. Les indicateurs I1 et I2 de la Q2 restent suivis comme contexte, puisqu'ils se calculent sans coût sur la couche or. | Donnée manquante, et impact faible : environ 0,7 jour de dispositif par été. | Les jours de déclenchement sans feu restent à 41,2 % (7 sur 17 en deux étés), soit environ 3,5 jours de dispositif par été sans feu au niveau 3 (estimé). La question des fausses alertes soulevée par les chefs de centre reste sans réponse en 2027. |

Le report de la Q2 est consigné dans `kpi/decisions-kpi.md` (section « Objectifs abandonnés ou reportés »).

## 7. Limites

- Les niveaux d'impact et de coût sont des jugements fondés sur des chiffres établis, pas des montants : le coût d'un jour de dispositif et le budget du SDIS 2A ne sont pas connus (D-011).
- L'impact se lit en part des feux et des jours, pas en hectares épargnés : l'effet des moyens sur les feux n'est pas mesurable avec nos données (voir les « Limites » de chaque objectif).
- Si le SDIS 2A communique le coût d'un jour et son budget, la ligne Q3 peut passer de « coût élevé » à « coût moyen » et le classement est à refaire.
