## Fiches d'indicateurs : Saran Diabagate (Q4)

- **Séance :** UE01.B, S2 (construire un indicateur, le protéger)
- **Objectif suivi :** `kpi/objectif-saran-diabagate.md` (ticket #71)
- **Calculs :** `python src/analyse_comparaison.py data/raw/bdiff_france_2024_2025.csv data/raw/mdf_2024.csv.gz data/raw/mdf_2025.csv.gz` (section « Fiche d'indicateurs S2 » de la sortie). Les fichiers de la Météo des forêts sont dans la couche bronze (D-015). L'export BDIFF « France entière » (type de feu "F", du 2024-01-01 au 2025-12-31, 3 908 feux) sert à tous les calculs de cette fiche. Il est aussi dans la couche bronze, depuis D-016 : `data/raw/bdiff_france_2024_2025.csv`.

### I1 · Écart entre la part de jours avec feu du 2A et celle de la base de référence (KPI principal)

| Rubrique | Contenu |
|---|---|
| 1. Question et objectif | Q4 : à chaque niveau de la Météo des forêts, la part des jours avec au moins un feu est-elle comparable en Corse-du-Sud et ailleurs ? Objectif (provisoire, [y points] reste à fixer avec le SDIS 2A) : avant le 1er juin 2027, choisir la base de référence et figer ses parts aux niveaux 1 et 2 ; en octobre 2027, vérifier que l'écart observé en 2A reste d'au plus [y points] à chacun des deux niveaux. La tolérance, la référence et la règle de la rubrique 8 sont à fixer avec le SDIS 2A, pas seule. |
| 2. Formule | **Part (groupe G, niveau n)** = nombre de jours-départements du groupe G au niveau n avec au moins un feu, divisé par le nombre de jours-départements du groupe G au niveau n. **I1 (niveau n)** = Part(2A, n) moins Part(référence, n). **Unité :** points de pourcentage, pour n = 1 et n = 2. |
| 3. Paramètres | **La base de référence** : les 94 autres départements, la Haute-Corse (2B), ou 13 départements méditerranéens (choix exploratoire de l'auteure, ni validé par le groupe ni par le SDIS). **Les niveaux** : 1 et 2 (le niveau 3 n'a que 17 jours en 2A, le niveau 4 aucun). **La prévision** : `niveau_j1`, la prévision du lendemain. **La saison** : bulletins publiés du 3 juin au 30 septembre, soit les jours du 4 juin au 1er octobre (120 jours). **La définition d'un feu**, règle fixée à l'avance dans cette fiche : un feu de forêt est une ligne de l'export BDIFF de type de feu "F", toutes surfaces. Le glossaire la dit encore « à harmoniser » (question Q-3 de `docs/decisions.md`) : tant qu'elle ne l'est pas, c'est cette règle qui fait foi. **La règle de calcul** : proportion globale (tous les jours-départements d'un groupe comptés ensemble). |
| 4. Périmètre, période, grain, fréquence | Corse-du-Sud et base de référence ; saison de juin à septembre ; grain de la donnée : un jour d'un département, agrégé en une valeur par niveau et par saison ; calcul en fin de saison (octobre). Pas de lecture en cours d'été, parce qu'un niveau n'a pas assez de jours. |
| 5. Source et champs | Météo des forêts, archives sur data.gouv.fr (`docs/sources/fiche-meteo-des-forets.md`) : `date` (date de publication, heure UTC), `num_dep`, `niveau_j1`. BDIFF, export de la consultation publique (`docs/sources/fiche-bdiff.md`) : `Département`, `Date de première alerte`. Pour 2027 : feux saisis par le SDIS 2A (à demander), confirmés par la BDIFF en 2028. |
| 6. Lignes utilisables | **BDIFF :** `Département`, `Code INSEE` et `Date de première alerte` renseignés sur 3 908 lignes sur 3 908, aucune date illisible. Sur ces 3 908 feux, 2 612 tombent dans la fenêtre de la Météo des forêts (139 en Corse-du-Sud, 87 en Haute-Corse), 1 252 sont hors fenêtre (avant le 4 juin ou après le 1er octobre) et 44 sont dans des départements d'outre-mer absents de la Météo des forêts. **Météo des forêts :** 23 040 lignes, soit 96 départements sur 240 jours, `date`, `num_dep` et `niveau_j1` renseignés partout, `niveau_j1` toujours entre 1 et 4, aucun doublon. |
| 7. Proxy et biais | La donnée voulue est « le comportement des feux en 2A à un niveau de l'indice est comparable à celui d'une autre base ». Le proxy est la part de jours avec au moins un feu. **Biais 1 :** les départements n'ont pas la même taille : un grand département continental est plus vaste qu'un département corse, donc un jour avec feu n'y a pas le même sens (écart **surestimé ou sous-estimé** selon la taille). **Biais 2 :** les départements ne saisissent pas tous les petits feux de la même façon dans la BDIFF : un écart peut venir de la saisie. **Biais 3 :** la date de la BDIFF n'a pas de fuseau précisé ; 24 feux sur 204 en 2A tombent entre 22 h et 2 h. Test : en lisant les dates en UTC puis à l'heure de Paris, les parts du 2A changent de moins de 1 point aux niveaux 1 et 2 (17,5 % et 39,8 %). **Biais 4 :** si le dispositif empêche des feux de partir, les parts du 2A changent sans que le lien entre l'indice et les feux ait changé, et l'écart bouge pour une raison qui n'a rien à voir avec la ressemblance des bases. |
| 8. Décision éclairée | **Écart d'au plus [y points] aux niveaux 1 et 2** : la référence tient, le SDIS 2A peut fixer son seuil avec des données plus nombreuses que les siennes. **Écart supérieur à la tolérance** : la référence est réexaminée avant 2028 (une saison différente peut l'expliquer) et, si l'écart se confirme, le SDIS fixe un seuil propre au 2A à partir de ses données. **Un seul niveau dépasse la tolérance** (par exemple le niveau 1 tient et le niveau 2 non) : proposition à valider avec le SDIS. On n'emprunte pas la référence pour le niveau qui dépasse, et on la réexamine pour ce niveau avant 2028. Un niveau sans assez de jours (voir I2) ne décide rien. |
| 9. Propriétaire | Calcul : Saran Diabagate (`src/analyse_comparaison.py`). Relecture : Arouna Touré (pipeline). |

**Valeur de départ (2024-2025) :** part du 2A de 17,5 % au niveau 1 (10 jours sur 57) et de 40,4 % au niveau 2 (67 sur 166). Écart avec les 94 autres départements : **+14,6 points** au niveau 1 et **+17,6 points** au niveau 2 (proportion globale). Le 2A est au-dessus de la moyenne des 94 autres départements aux niveaux 1 et 2. L'écart est plus faible avec la Haute-Corse (+6,3 et +9,7 points), et son intervalle n'exclut pas zéro. La référence reste à choisir.

#### Un paramètre change : la base de référence

| Référence | Écart au niveau 1 | Écart au niveau 2 | Largeur de l'intervalle au niveau 2 |
|---|---|---|---|
| Les 94 autres départements | +14,6 | +17,6 | 15,1 points |
| 13 départements méditerranéens | +8,0 | +8,5 | 15,6 points |
| Haute-Corse | +6,3 | +9,7 | 20,5 points |

- **Ce qui bouge :** la valeur de l'écart, de 6,3 à 14,6 points au niveau 1 et de 8,5 à 17,6 points au niveau 2, selon la référence. Avec la moyenne des autres départements, le 2A paraît très éloigné ; avec la Haute-Corse ou les départements méditerranéens, il l'est moins. Une règle « niveau 2 ou plus » déclencherait le dispositif 17,1 % des jours dans les autres départements, contre 76,25 % des jours en 2A (183 jours sur 240).
- **Ce qui ne bouge pas :** la formule, la source, les parts du 2A (17,5 % et 40,4 %), et le sens de l'écart (positif aux deux niveaux avec les trois références). Les intervalles suggèrent un écart positif entre le 2A et les références, mais il faut les lire avec prudence : ils supposent des jours indépendants, alors que des jours consécutifs ont des conditions météorologiques proches, et certains niveaux ont peu de jours. L'intervalle exclut à peine zéro avec les départements méditerranéens et ne l'exclut pas avec la Haute-Corse. Il ne prouve donc aucune différence entre territoires.
- **Autre variante :** la moyenne des proportions de chaque département, au lieu de la proportion globale, donne des parts de référence plus basses (3,6 % au niveau 1, 16,9 % au niveau 2) et donc des écarts plus grands (13,9 et 23,5 points). La proportion globale est gardée (voir « Rôle de chaque indicateur »). Elle donne plus de poids aux départements qui ont plus de jours observés. Elle décrit l'ensemble des observations, pas un département moyen.

#### Référence, bruit et seuil d'alerte (séance 3)

| Rubrique | Contenu |
|---|---|
| Référence | Les trois références de la fiche : les 94 autres départements, la Haute-Corse et les 13 départements méditerranéens. Elles restent affichées côte à côte, sans en privilégier une. Les 94 autres départements servent à la valeur de départ ; le choix définitif se fige avant le 1er juin 2027 et se consigne dans le journal. Les 13 départements méditerranéens sont une référence exploratoire, validée ni par le groupe ni par le SDIS 2A. |
| Historique retenu | 2024 et 2025, soit 120 jours par saison. Les feux de 2026 sont exclus (D-009), donc les niveaux de la Météo des forêts ne se croisent avec des feux que sur ces deux saisons (D-010) ; ces deux décisions sont dans `docs/decisions.md`. Le choix est consigné dans D-018 de `kpi/decisions-kpi.md`. |
| Bruit estimé | Variation de l'écart du 2A entre 2024 et 2025, au niveau 2 : **3,5 points** avec les 94 autres départements (+19,6 puis +16,1), **4,4 points** avec la Haute-Corse (+12,3 puis +7,9) et **10,2 points** avec les départements méditerranéens (+14,0 puis +3,8). Au niveau 1, le 2A n'a que 8 jours en 2025, sous le plancher de 30 jours de I2 : la variation entre saisons n'est pas interprétée. |
| Tendance | Non vérifiable avec deux saisons. Au niveau 2, l'écart du 2A baisse de 2024 à 2025 avec chacune des trois références, mais deux valeurs ne permettent pas de distinguer une tendance d'une variation due au hasard. À revérifier quand une saison s'ajoute. |
| Seuil d'alerte | Non estimable. Le seuil se place au-delà de la plus forte variation habituelle, et deux saisons ne donnent qu'une variation observée. Quand il sera estimable, il déclenchera le réexamen de la référence prévu à l'étape 2 de l'objectif. |
| Précision de la mesure | L'intervalle à 95 % de l'écart du 2A mesure de 19 à 32 points de large par saison au niveau 2, et 15,1 points sur 2024-2025 avec les 94 autres départements. Il est plus large que les variations observées : la stabilité entre les deux saisons ne dit pas que l'écart est mesuré avec cette précision. |
| Effet sur la tolérance [y points] | Les variations observées donnent un premier ordre de grandeur de la sensibilité de l'indicateur à la saison et à la référence. Elles ne permettent pas de fixer une tolérance robuste. La tolérance est à discuter avec le SDIS 2A et à réévaluer quand d'autres saisons seront disponibles. |
| Couche lue | Le script lit l'export national et les fichiers de la Météo des forêts de la couche bronze (`data/raw`). La couche argent du pipeline garde une ligne par feu de la couche bronze (`docs/pipeline/rapport-pipeline.md`), mais elle ne contient que la BDIFF du 2A et du 2B : les 94 autres départements n'y sont pas (D-016). |
| Calcul | `python src/analyse_comparaison.py data/raw/bdiff_france_2024_2025.csv data/raw/mdf_2024.csv.gz data/raw/mdf_2025.csv.gz` : sections « Écart du 2A avec chaque référence, par saison » et « Bruit » de la sortie. |

#### Avis RACER

| Critère | Avis |
|---|---|
| Relevant | Oui : il mesure directement si le lien entre l'indice et les feux du 2A ressemble à celui d'une base plus grande, ce qui décide si le SDIS peut s'appuyer sur elle pour son seuil. |
| Accepted | À confirmer avec le SDIS 2A : le choix de la référence, la définition d'un feu (type "F", toutes surfaces) et la tolérance [y points]. |
| Credible | Oui si la référence et la définition sont figées avant le 1er juin 2027 ; un écart peut quand même venir d'une saison différente (météo, nombre de feux) ou de la façon de saisir les feux, pas seulement d'un lien différent. |
| Easy | Oui pour le calcul : cinq champs renseignés à 100 %, et tout est recalculé par `src/analyse_comparaison.py` à partir de fichiers versionnés dans `data/raw/` (l'export France entière depuis D-016), donc le groupe peut refaire le calcul. La difficulté est d'obtenir les feux de 2027 auprès du SDIS 2A, car la BDIFF ne les publiera qu'en 2028. |
| Robust | Pas seul : il dépend de la référence choisie (de 6,3 à 14,6 points au niveau 1) et on ne peut plus le lire quand un niveau a trop peu de jours (8 jours au niveau 1 en 2025). C'est le rôle de I2. |

### I2 · Nombre de jours du 2A au niveau lu (garde-fou de I1)

| Rubrique | Contenu |
|---|---|
| Formule | Nombre de jours du 2A dont `niveau_j1` vaut n sur la saison (120 jours au plus), accompagné de la largeur de l'intervalle à 95 % de l'écart de I1 (méthode de Newcombe). **Unité :** jours ; points pour la largeur. |
| Paramètres | Les mêmes que I1 (saison, niveau, référence). **Le seuil plancher** : 30 jours (voir ci-dessous). |
| Source et lignes utilisables | Météo des forêts, champ `niveau_j1` : 23 040 lignes sur 23 040 renseignées, niveau toujours entre 1 et 4. |
| Valeur de départ | Sur 2024-2025 : 57 jours au niveau 1 et 166 au niveau 2 ; par saison, 49 et 68 jours en 2024, **8** et 98 jours en 2025. Largeur de l'intervalle de l'écart avec les 94 autres départements : 19,6 points au niveau 1 et 15,1 au niveau 2. |
| Seuil plancher | I1 n'est pas lu à un niveau si le 2A a moins de **30 jours** à ce niveau dans la saison. C'est une règle pratique provisoire, que j'ai fixée pour que le garde-fou soit vérifiable. Elle ne vient ni de la commande ni du cours, et ni la statistique ni le groupe ne l'ont validée. Pour une part de 40 %, l'intervalle à 95 % de la part du 2A a une demi-largeur d'environ 20 points avec 20 jours, 16,5 avec 30, 14,5 avec 40 et 12,3 avec 57 (calcul de Wilson, jours supposés indépendants). 30 jours ne rendent donc pas la mesure fiable : ils écartent seulement les cas extrêmes, comme les 8 jours du niveau 1 en 2025 (aucun feu). Avec ce plancher, ce niveau n'est pas lu, et l'écart de -4,2 à -16,7 points selon la référence ne dit rien. |
| Décision éclairée | Si un niveau est sous le plancher, la direction ne tire aucune conclusion à ce niveau pour la saison. Elle regarde l'autre niveau, ou elle cumule avec les saisons précédentes, mais seulement si les périodes et les conditions restent assez comparables (même fenêtre de saison, même définition d'un feu, même référence). |
| Biais | Un jour de plus ou de moins pèse beaucoup : au niveau 1 en 2025, un seul jour avec feu ferait passer la part de 0 % à 12,5 %. Le plancher dit si on peut lire I1, pas si le lien est le même ailleurs. |
| Propriétaire | Saran Diabagate, relu par Arouna Touré. |

### Pre-mortem

On imagine qu'à l'automne 2027, le SDIS 2A a pris une mauvaise décision à cause de I1.

| Rang | Raison de l'échec | Probabilité | Gravité | Garde-fou |
|---|---|---|---|---|
| 1 | La référence est choisie après coup, ou trop proche du 2A : l'écart est petit et le SDIS emprunte un seuil qui ne vaut pas pour lui. | Moyenne : le choix est libre tant qu'il n'est pas figé. | Haute : le seuil est faux pour tout l'été. | La référence et son critère sont figés avant le 1er juin 2027 (écrit dans l'objectif). Les trois références sont toujours affichées côte à côte (écarts de 6,3 à 14,6 points au niveau 1), avec l'effet d'une règle empruntée : « niveau 2 ou plus » déclencherait 17,1 % des jours dans les autres départements contre 76,25 % en 2A. |
| 2 | Une seule saison est lue comme une preuve, à un niveau qui a trop peu de jours. En 2025, le niveau 1 a 8 jours en 2A, aucun avec feu, et le niveau 2 avec les départements méditerranéens passe de +14,0 points en 2024 à +3,8 en 2025. | Haute : la mesure de 2027 est une saison, et les saisons varient de plus de 10 points. | Moyenne : la référence est abandonnée ou gardée à tort. | I2 : seuil plancher de 30 jours par niveau, intervalle de l'écart toujours affiché, les deux niveaux lus en même temps (comme dans l'objectif). |
| 3 | Les feux de 2027 transmis par le SDIS 2A ne sont pas saisis comme ceux de la BDIFF (petits feux, dates) : l'écart vient de la saisie, pas du comportement des feux. | Moyenne. | Moyenne : la mesure d'octobre 2027 est faussée, mais elle est corrigée en 2028 avec la BDIFF. | Quelques feux relus avec le SDIS, comparaison avec la BDIFF en 2028, et test sur le fuseau horaire (moins de 1 point d'écart aux niveaux 1 et 2). |

### Effets pervers et garde-fous (K4)

| Rubrique | Contenu |
|---|---|
| Détournement | **Par qui :** la personne qui choisit la base de référence (moi aujourd'hui, le SDIS 2A ou le groupe plus tard). **Comment :** elle choisit la référence après avoir vu les résultats, la plus proche du 2A, pour que l'écart paraisse petit (par exemple la Haute-Corse au niveau 1, +6,3 points, plutôt que les 94 autres départements, +14,6). **Effet :** le SDIS 2A emprunte un seuil qui ne vaut pas pour lui, parce qu'une base qui lui ressemble sur le papier ne lui ressemble pas pour les feux. |
| Garde-fou | La référence et son critère sont figés avant le 1er juin 2027 et écrits dans l'objectif. Les trois références restent affichées côte à côte, avec l'intervalle de l'écart. |
| Risque résiduel | Un écart peut venir de la façon dont les départements saisissent les petits feux dans la BDIFF (biais 2), et la référence ne le voit pas : on peut croire à une ressemblance, ou à une différence, entre territoires alors que c'est la saisie qui change. Ce risque reste après les garde-fous. Il ne se vérifie qu'en relisant quelques feux avec le SDIS 2A, puis en comparant avec la BDIFF en 2028. Je le dis au SDIS 2A avec chaque résultat. |

### Rôle de chaque indicateur (ma part du jeu)

| Rôle | Indicateur | Raison |
|---|---|---|
| KPI principal | I1, écart entre la part de jours avec feu du 2A et celle de la référence, aux niveaux 1 et 2 | Il répond à la décision de la Q4 : sur quelles données le SDIS 2A fixe son seuil. |
| KPI secondaire | Part des jours avec au moins un feu en 2A, à chaque niveau (17,5 % au niveau 1, 40,4 % au niveau 2) | Elle situe le 2A lui-même, sans dépendre de la référence : si cette part monte beaucoup, la direction le voit même si l'écart reste le même. |
| Garde-fou | I2, nombre de jours du 2A au niveau lu, avec la largeur de l'intervalle | Il évite de lire comme un résultat un écart dû au hasard (8 jours au niveau 1 en 2025). |
| Contexte | Nombre de feux du 2A dans la fenêtre (76 en 2024, 63 en 2025) et nombre de jours par niveau | Il montre si la saison a été calme ou sévère. On le note sans le piloter : le SDIS ne choisit pas le nombre de feux. |
| Écarté | Écart avec la moyenne des proportions de chaque département | Il dépend du nombre de jours de chaque département : au niveau 1, la médiane des départements est de 1,4 % contre 3,6 % pour la moyenne, et seuls 50 des 94 autres départements atteignent le niveau 3. La proportion globale est plus stable. |
| Écarté | Écart au niveau 3 | Le 2A n'a que 17 jours au niveau 3 sur deux saisons, et l'intervalle de l'écart avec les 94 autres départements va de -11,4 à +31,7 points : il ne dit rien. |
| Écarté | Écart au niveau 4 | Jamais atteint en Corse en 2024 et 2025 : rien à comparer. |
