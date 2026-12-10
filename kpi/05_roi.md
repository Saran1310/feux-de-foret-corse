# Dossier de ROI de l'objectif de rang 1 (Q1)

- **Séance :** UE01.B, S4 (est-ce que ça vaut son coût ?)
- **Date :** 2026-12-09
- **Statut :** proposition d'Arouna TOURE, à relire par Ahmed PHILIPPE (responsable de la Q1) et à valider par le groupe.
- **Objectif évalué :** la liste de 20 communes prioritaires arrêtée avant le 1er juin 2027 (`kpi/objectif-ahmed-philippe.md`), classée au rang 1 dans `kpi/04_classement.md`.
- **Calcul :** tous les chiffres de ce fichier sont refaits par `python src/roi_q1.py data/raw/bdiff_2A_2006_2025.csv`. Le script lit la même couche que l'indicateur de la Q1 (export BDIFF de la Corse-du-Sud, couche bronze) avec les fonctions de `src/objectif_q1.py`.
- **Ce fichier ne recopie pas** l'objectif, la fiche ni le plan d'attribution de la Q1 : il y renvoie.

## 1. Ce que la recommandation ajoute (la baseline)

**La baseline, c'est ne rien changer.** Pendant l'été, 19 patrouilles de forestiers-sapeurs de la Collectivité de Corse surveillent la Corse-du-Sud, avec au moins deux agents chacune, de juillet à septembre (au moins 70 jours). L'État paie 510 € par point de surveillance et par jour, pour une dépense de 718 080 € HT en 2026 (sourcé, convention État - Collectivité de Corse de 2026, voir les sources). La convention place les patrouilles sur des « secteurs à risque » fixés par l'ordre d'opérations, sans liste de communes publiée.

**La recommandation** ne crée aucune patrouille : elle place les patrouilles et le guet existants sur les 20 communes de la liste, recalculée chaque année avant le 1er juin.

**Conséquence :** les 718 080 € de la surveillance estivale sont payés avec ou sans le projet. **Ils n'entrent pas dans le ROI.** Seuls entrent le travail ajouté pour faire et suivre la liste, et ce que le déplacement des patrouilles peut coûter ailleurs.

**Hypothèse de départ (supposé) :** le SDIS 2A peut faire inscrire la liste dans l'ordre d'opérations qui place les patrouilles. Le placement actuel des patrouilles n'est pas publié : on ne sait pas s'il ressemble déjà à la liste. S'il lui ressemble, le bénéfice est proche de zéro (voir l'hypothèse critique, section 8).

## 2. Le statut de chaque chiffre

**S** = sourcé (établi) ; **E** = estimé (calculé à partir d'un chiffre sourcé, avec une règle écrite) ; **H** = hypothèse (supposé). Aucun chiffre de ce dossier n'est utilisé sans statut.

| Paramètre | Valeur | Statut | Origine |
|---|---|---|---|
| Coût d'un point de surveillance et par jour | 510 € | S | Convention État - Collectivité de Corse 2026 pour la Corse-du-Sud, article 5 (annexe du rapport 2026/181/CP, page 18 du PDF) |
| Agents par patrouille | 2 au minimum | S | Même convention, article 2 (page 16 du PDF) |
| Coût d'un jour de travail d'un agent | 255 € | E | 510 € / 2 agents. Le forfait exclut le fonctionnement des véhicules : il paie surtout les agents. Biais : il ne correspond pas à un cadre du SDIS 2A, sans doute mieux payé (sous-estimation du coût). |
| Coût de restauration d'un hectare de forêt | 5 000 à 10 000 € | S | Ministre de la Transition écologique, 21 juillet 2026 (Banque des territoires) |
| Valeur des services rendus par un hectare de forêt | 970 € par an | S | Centre d'analyse stratégique, 2009 (rapport Chevassus-au-Louis) |
| Durée de reconstitution de l'ambiance forestière | 10 ans | S | ONF, 2025 |
| Services perdus par hectare brûlé | 9 700 € | E | 970 € x 10 ans |
| Hectares d'été brûlés dans la liste | 52,5 ha par été | E | Moyenne des étés 2016-2025, liste des 10 années précédentes (section 4) |
| Hectares d'été brûlés hors liste | 64,2 ha par été | E | Même calcul |
| Part des hectares de la liste évitée par le meilleur placement | 1 %, 5 %, 10 % | H | Aucune source : c'est l'hypothèse critique (section 8) |
| Part des hectares hors liste ajoutée par le départ des patrouilles | 2 %, 1 %, 0 % | H | Aucune source |
| Jours de travail ajoutés | 15,5 jours au départ, 4 par an | H | Détail en section 3 |
| Montée en charge | 50 % en 2027, 100 % ensuite | H | Première saison d'une liste nouvelle |

## 3. Les coûts

Seul compte ce que la recommandation ajoute à la baseline. Le travail du projet (scripts, fiches, analyses) est déjà fait et n'entre pas.

### Coûts initiaux (une fois, en 2027)

| Poste | Jours-agent (H) | Montant (E) |
|---|---|---|
| Concertation SDIS 2A, DDT et forestiers-sapeurs pour inscrire la liste dans l'ordre d'opérations | 6 | 1 530 € |
| Consignes aux chefs de patrouille (19 patrouilles, 2 agents, un quart de journée) | 9,5 | 2 423 € |
| **Total** | **15,5** | **3 952 €** |

### Coûts récurrents (chaque année)

| Poste | Jours-agent (H) | Montant (E) |
|---|---|---|
| Recalcul de la liste avant le 1er juin (`src/objectif_q1.py`) | 1 | 255 € |
| **Mesure de l'indicateur** : I1, I2, feux dans et hors liste en octobre, puis confirmation avec la BDIFF | 2 | 510 € |
| Saisie et transmission des feux de la saison par le SDIS 2A | 1 | 255 € |
| **Total** | **4** | **1 020 € par an** |

Le coût de mesurer l'indicateur est un coût récurrent, comme le demande la consigne.

### Coûts cachés

- **Le report du risque hors liste (chiffré, H).** Les patrouilles qui rejoignent la liste quittent d'autres communes. Or les grands feux partent souvent hors liste : en 2025, 194,5 ha hors liste contre 22,3 ha dans la liste, dont le feu de Sari-Solenzara (182 ha, objectif Q1, « Verdict »). Ce coût est la part des hectares hors liste ajoutée par ce départ, valorisée comme un hectare évité : 2 %, 1 % ou 0 % selon le scénario.
- **Des trajets plus longs (non chiffré).** Les communes de la liste ne sont pas toutes proches des bases des patrouilles. Le fonctionnement des véhicules n'est pas dans le forfait de 510 € : le coût est réel mais non disponible.
- **La dépendance aux données du SDIS 2A (non chiffré).** Sans transmission des feux de 2027, la mesure attend la BDIFF de 2028 : une saison de pilotage est perdue.

## 4. Les bénéfices

Il n'y a pas de recette à encaisser : le bénéfice est un **coût évité**, les hectares qui ne brûlent pas.

| Famille | Bénéfice | Valeur | Indicateur du jeu qui le mesurera |
|---|---|---|---|
| Direct | Aucun : le SDIS 2A n'encaisse rien. | 0 € | |
| Évité | Hectares brûlés évités dans les communes de la liste, valorisés par la restauration et les services perdus. | Section 6 | **Surface brûlée de l'été dans la liste, lue face aux communes hors liste** (numérateur de I2, garde-fou de la Q1), et le nombre de feux de l'été dans la liste face aux communes hors liste, indicateur d'effet du plan d'attribution (`kpi/03_attribution.md`, section 9) |
| Évité | Report du risque hors liste (en négatif, coût caché) | Section 3 | Surface brûlée de l'été hors liste |
| Non monétaire | Un choix des secteurs écrit, fixé avant la saison et vérifiable par tous : il répond à la question de la commande « où faut-il concentrer nos moyens ». | non chiffré | I1, part des feux de l'été dans la liste (KPI principal) |
| Non monétaire | Une détection plus rapide des feux naissants dans les communes les plus touchées. | non mesurable | Aucun : l'heure d'arrivée des secours n'est pas dans la BDIFF. Ce bénéfice n'est donc pas compté. |

**Valeur d'un hectare évité, selon le scénario :**

| Scénario | Calcul | Valeur |
|---|---|---|
| Prudent | Services perdus seuls : la forêt méditerranéenne se régénère souvent seule, sans replantation (ONF) | 9 700 € |
| Central | Restauration au milieu de la fourchette (7 500 €) + services perdus (9 700 €) | 17 200 € |
| Optimiste | Restauration au haut de la fourchette (10 000 €) + services perdus (9 700 €) | 19 700 € |

Biais : ces valeurs concernent la forêt française en moyenne. Une partie des surfaces de la Corse-du-Sud est du maquis, de moindre valeur : elles **surestiment** le bénéfice. Les dommages aux biens, aux personnes et au tourisme ne sont pas comptés : sur ce point, elles le **sous-estiment**.

### Le plafond du bénéfice

Le bénéfice ne peut pas dépasser la valeur de tous les hectares qui brûlent dans la liste. Il est calculé sur la couche que lit l'indicateur de la Q1, avec la liste refaite chaque été sur les 10 années précédentes :

| Été | Feux dans la liste | Hectares dans la liste | Feux hors liste | Hectares hors liste |
|---|---|---|---|---|
| 2016 | 74 | 15,0 | 56 | 11,1 |
| 2017 | 102 | 289,3 | 55 | 371,3 |
| 2018 | 41 | 3,7 | 25 | 1,1 |
| 2019 | 46 | 19,5 | 47 | 2,4 |
| 2020 | 40 | 24,3 | 24 | 4,0 |
| 2021 | 48 | 64,6 | 39 | 6,5 |
| 2022 | 29 | 3,3 | 35 | 20,7 |
| 2023 | 22 | 13,7 | 23 | 13,9 |
| 2024 | 39 | 69,0 | 37 | 16,1 |
| 2025 | 35 | 22,3 | 28 | 194,5 |
| **Moyenne** | **47,6** | **52,5** | | **64,2** |

**Plafond : 52,5 ha par été**, soit 902 458 € par été au scénario central (E). L'été 2017 pèse lourd (289,3 ha) : sans lui, la moyenne tombe à 26,2 ha. Le bénéfice retenu n'en vise qu'une petite part (1 % à 10 %).

## 5. Le ROI

**ROI = (bénéfices - coûts) / coûts**, sur un **horizon de trois saisons : 2027, 2028 et 2029**. Trois saisons, parce que la liste se refait chaque année et que l'attribution demande de cumuler les étés (`kpi/03_attribution.md`, section 9).

| Scénario | Effet (H) | Report (H) | Valeur d'un ha | Bénéfices sur 3 ans | Coûts sur 3 ans | ROI | Retour |
|---|---|---|---|---|---|---|---|
| Prudent | 1 % | 2 % | 9 700 € | 12 724 € | 38 131 € | **-66,6 %** | pas dans l'horizon |
| Central | 5 % | 1 % | 17 200 € | 112 807 € | 34 602 € | **+226,0 %** | 2027 |
| Optimiste | 10 % | 0 % | 19 700 € | 258 407 € | 7 012 € | **+3 585,0 %** | 2027 |

Le ROI optimiste est très grand parce que les coûts sont très petits (7 012 € sur trois ans, sans coût caché) : c'est pourquoi les bénéfices et les coûts sont toujours donnés à côté du ratio.

## 6. L'échéancier

### Scénario central

| Année | Coûts initiaux | Coûts récurrents | Coûts cachés | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|---|
| 2027 | 3 952 € | 1 020 € | 5 518 € | 22 561 € | 12 071 € | 12 071 € |
| 2028 | 0 € | 1 020 € | 11 036 € | 45 123 € | 33 067 € | 45 138 € |
| 2029 | 0 € | 1 020 € | 11 036 € | 45 123 € | 33 067 € | 78 205 € |

**Délai de retour : 2027**, la première saison, même à moitié de sa charge. Cela tient parce que la recommandation n'achète aucun moyen : ses coûts sont des jours de travail.

### Scénario prudent

| Année | Coûts initiaux | Coûts récurrents | Coûts cachés | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|---|
| 2027 | 3 952 € | 1 020 € | 6 224 € | 2 545 € | -8 651 € | -8 651 € |
| 2028 | 0 € | 1 020 € | 12 447 € | 5 089 € | -8 378 € | -17 029 € |
| 2029 | 0 € | 1 020 € | 12 447 € | 5 089 € | -8 378 € | -25 407 € |

Le cumul ne repasse jamais à zéro : si le déplacement des patrouilles ajoute plus d'hectares hors liste qu'il n'en évite dans la liste, la recommandation perd de l'argent chaque année.

### Scénario optimiste

| Année | Coûts initiaux | Coûts récurrents | Coûts cachés | Bénéfices | Flux net | Cumul net |
|---|---|---|---|---|---|---|
| 2027 | 3 952 € | 1 020 € | 0 € | 51 681 € | 46 709 € | 46 709 € |
| 2028 | 0 € | 1 020 € | 0 € | 103 363 € | 102 343 € | 149 052 € |
| 2029 | 0 € | 1 020 € | 0 € | 103 363 € | 102 343 € | 251 395 € |

## 7. Sensibilité

On part du scénario central et on fait varier **un seul paramètre à la fois**.

| Paramètre | x 0,5 | x 1,5 | La conclusion change-t-elle ? |
|---|---|---|---|
| Effet (part des ha de la liste évitée) | ROI +63,0 % | ROI +389,0 % | Non, mais le ROI est divisé par plus de trois |
| Hectares dans la liste (été calme ou sévère) | ROI +63,0 % | ROI +389,0 % | Non |
| Valeur d'un hectare | ROI +171,1 % | ROI +249,6 % | Non |
| Report hors liste | ROI +442,2 % | ROI +133,1 % | Non |

**Variation qui fait basculer la décision (ROI = 0) :**

| Paramètre | Valeur centrale | Valeur de bascule | Variation |
|---|---|---|---|
| Effet | 5 % | 1,53 % | **-69 %** |
| Hectares dans la liste | 52,5 ha par été | 16,1 ha par été | **-69 %** |
| Report hors liste | 1 % | 3,8 % | +283 % |
| Valeur d'un hectare | 17 200 € | 1 415 € | -92 % |
| Jours de travail (initiaux et récurrents) | 27,5 sur trois ans | 334 sur trois ans | +1 115 % |

## 8. L'hypothèse critique

**L'hypothèse critique est l'effet : la part des hectares brûlés dans la liste que le meilleur placement des patrouilles évite.** Il suffit qu'elle passe de 5 % à 1,53 % (-69 %) pour que la recommandation ne rapporte plus rien.

- **Pourquoi l'effet et pas les hectares**, qui basculent à la même variation : les hectares dans la liste sont **mesurés** sur dix étés (section 4), alors que l'effet n'a **aucune source**. La consigne demande le paramètre le moins sourcé à variation égale.
- **Ce que l'on sait des hectares :** sur dix étés, quatre sont sous le seuil de bascule (2016, 2018, 2022 et 2023). Une saison calme peut donc être perdante ; c'est la moyenne sur trois saisons qui compte.
- **Ce qui pourrait rendre l'effet nul :** si les patrouilles sont déjà placées sur ces communes, la liste ne change rien (section 1). C'est la première question à poser au SDIS 2A : où les 19 patrouilles sont-elles placées aujourd'hui ?
- **Vérification par le calcul :** section « Bascule » de la sortie de `src/roi_q1.py`.

## 9. Le lien avec l'attribution

Le plan d'attribution de la Q1 (`kpi/03_attribution.md`, section 9) conclut à un effet si le nombre de feux baisse dans la liste plus que hors liste, au-delà de **75,8 points d'écart**.

**L'écart qui confirmerait le ROI central** est de 5 % des hectares de la liste, soit 2,6 ha par été ; s'il portait aussi sur les feux, environ 2,4 feux par été sur 47,6, soit 5 % de moins dans la liste que hors liste. **C'est 15 fois plus petit que le seuil de la règle de lecture (75,8 points).** Même l'effet optimiste (10 %) reste sept fois plus petit.

**Conséquence, écrite avant de regarder les résultats :** le plan d'attribution ne pourra pas confirmer le ROI en trois saisons. Un résultat favorable ne prouvera pas que la liste a marché ; un résultat défavorable ne prouvera pas qu'elle a échoué. Le ROI de la Q1 reste une **hypothèse** jusqu'à ce que plusieurs saisons s'accumulent, ou jusqu'à ce que le SDIS 2A fournisse une donnée plus fine (heure d'arrivée sur les feux, placement réel des patrouilles).

## 10. Limites

- **Le ROI repose sur une hypothèse non vérifiable aujourd'hui** (l'effet, section 8). Le scénario prudent est négatif : la recommandation n'est rentable que si le meilleur placement évite plus de 1,5 % des hectares de la liste.
- **La baseline n'est pas connue** : le placement actuel des patrouilles n'est pas publié. Si la liste ressemble au placement actuel, le bénéfice est surestimé.
- **Le coût d'une journée de travail est un forfait de patrouille** (255 € par agent), pas le salaire d'un cadre du SDIS 2A : les coûts sont sous-estimés. Même multipliés par dix, ils ne changent pas la conclusion du scénario central (bascule au-delà de 334 jours-agent sur trois ans, contre 27,5).
- **La valeur d'un hectare est une moyenne nationale de forêt** : elle surestime la valeur du maquis et ignore les dommages aux biens et au tourisme (section 4).
- **Les grands feux dominent les hectares** : l'été 2017 (289,3 ha dans la liste) pèse plus que les neuf autres étés réunis (235,4 ha). Le plafond moyen dépend donc de quelques feux.
- **La saison ne coïncide pas tout à fait** : l'indicateur de la Q1 compte les feux de juin à septembre, alors que les patrouilles couvrent juillet à septembre (convention 2026). Les hectares de juin entrent dans le plafond sans pouvoir être évités par les patrouilles : 62,1 ha sur 524,7 dans la liste sur 2016-2025, soit 11,8 % (E). Le plafond est donc surestimé d'autant.
- **La surveillance estivale n'est pas un levier du SDIS 2A seul** : les patrouilles sont celles de la Collectivité de Corse, payées par l'État. La recommandation suppose leur accord.

## Sources

- Convention relative à la participation financière de l'État pour le fonctionnement des patrouilles de la Collectivité de Corse pour la surveillance terrestre des incendies de forêt sur le territoire de la Corse-du-Sud, 2026 : [annexe du rapport n° 2026/181/CP](https://www.isula.corsica/assemblea/docs/RapportCP/2026181CP-annexe.pdf). L'annexe réunit trois conventions : la première porte sur le brûlage dirigé (pages 1 à 7 du PDF), la deuxième sur la Haute-Corse (à partir de la page 8) ; celle de la Corse-du-Sud est la **troisième**, pages 15 à 19 du PDF. Article 2 (page 16) : juillet à septembre, au moins 70 jours, deux agents au minimum par patrouille ; article 2 (page 17) : 19 patrouilles ; article 3 (page 17) : dépense subventionnable de 718 080 € HT ; article 5 (page 18) : 510 € par point de surveillance et par jour.
- Montant de 718 080 € HT pour le dispositif estival de surveillance du Pumonte (Corse-du-Sud) : [rapport n° 2026/181/CP, Commission permanente du 29 juillet 2026](https://www.isula.corsica/assemblea/docs/RapportCP/2026181CP.pdf)
- Coût de restauration d'un hectare de forêt, 5 000 à 10 000 € (Monique Barbut, ministre de la Transition écologique, 21 juillet 2026) : [Banque des territoires, « Adaptation de la forêt au changement climatique : le gouvernement présente un plan pour accélérer la mobilisation »](https://www.banquedesterritoires.fr/adaptation-de-la-foret-au-changement-climatique-le-gouvernement-presente-un-plan-pour-accelerer-la)
- Valeur des services rendus par la forêt, 970 € par hectare et par an : [Centre d'analyse stratégique, « Approche économique de la biodiversité et des services liés aux écosystèmes », avril 2009](https://www.vie-publique.fr/files/rapport/pdf/094000203.pdf)
- Dix ans pour retrouver l'ambiance forestière après un incendie (ONF, 16 novembre 2025) : [FFRandonnée, « Faire renaître la forêt après un feu »](https://www.ffrandonnee.fr/s-informer/actualites/faire-renaitre-la-foret-apres-un-feu-un-travail-au-long-cours-des-equipes-de-l-onf)
- Régénération naturelle de la forêt méditerranéenne sans replantation (ONF) : [Europe 1, « Combien de temps met une forêt à se régénérer »](https://www.europe1.fr/node/982962)
