# Séance 3 : calculs de la Q3 (référence, bruit, groupe de comparaison)

Produit par `python src/calcul_s3_q3.py` ; ne pas modifier à la main.

## Feux du 2A par été (4 juin au 1er octobre)

2006    237
2007    232
2008    101
2009    223
2010    185
2011    168
2012    110
2013    135
2014    110
2015    152
2016    128
2017    153
2018     64
2019     91
2020     65
2021     83
2022     64
2023     45
2024     76
2025     63

Variation annuelle (%)
2007     -2.1
2008    -56.5
2009    120.8
2010    -17.0
2011     -9.2
2012    -34.5
2013     22.7
2014    -18.5
2015     38.2
2016    -15.8
2017     19.5
2018    -58.2
2019     42.2
2020    -28.6
2021     27.7
2022    -22.9
2023    -29.7
2024     68.9
2025    -17.1
2007-2025 : variation absolue moyenne 34.2 %, médiane 27.7 %, max 120.8 % (2009)
2011-2025 : variation absolue moyenne 30.2 %, médiane 27.7 %, max 68.9 % (2024)
2016-2025 : variation absolue moyenne 33.1 %, médiane 28.1 %, max 68.9 % (2024)
2019-2025 : variation absolue moyenne 33.9 %, médiane 28.6 %, max 68.9 % (2024)
Moyennes par bloc de 5 ans : {'2006-2010': 195.6, '2011-2015': 135.0, '2016-2020': 100.2, '2021-2025': 66.2}

## I2 : jours déclenchés par été (2A)

       jours_vises  niv>=2  niv>=3
annee                             
2024           120      71       3
2025           120     112      14
2026           120     120      18
niv>=2 : variation 2024->2025 +58 % | 2025->2026 +7 %
niv>=3 : variation 2024->2025 +367 % | 2025->2026 +29 %

## I1 : part des feux partis un jour déclenché

2A 2024 niveau>=2 : jours 71/120 ; feux couverts 62/76 = 81.6 %
2A 2024 niveau>=3 : jours 3/120 ; feux couverts 4/76 = 5.3 %
2A 2025 niveau>=2 : jours 112/120 ; feux couverts 63/63 = 100.0 %
2A 2025 niveau>=3 : jours 14/120 ; feux couverts 9/63 = 14.3 %
2B 2024 niveau>=2 : jours 67/120 ; feux couverts 25/30 = 83.3 %
2B 2024 niveau>=3 : jours 1/120 ; feux couverts 1/30 = 3.3 %
2B 2025 niveau>=2 : jours 102/120 ; feux couverts 54/57 = 94.7 %
2B 2025 niveau>=3 : jours 8/120 ; feux couverts 7/57 = 12.3 %

## I1 : intervalle de Wilson à 95 % (2A, niveau>=2, feux supposés indépendants)

2024 et 2025 : 125/139 = 89.9 % ; intervalle 83.8 % à 93.9 %
2024 : 62/76 = 81.6 % ; intervalle 71.4 % à 88.7 %
2025 : 63/63 = 100.0 % ; intervalle 94.3 % à 100.0 %

## Groupe de comparaison : Haute-Corse (2B)

    2006  2007  2008  2009  2010  2011  2012  2013  2014  2015  2016  2017  2018  2019  2020  2021  2022  2023  2024  2025
2A   237   232   101   223   185   168   110   135   110   152   128   153    64    91    65    83    64    45    76    63
2B   265   230    85   185    87   164   198   158   113   136   133   125    45    61    68    62    73    69    30    57
2007-2025 : variations de même sens 10/19 ; corrélation des variations 0.41 ; corrélation des niveaux 0.84
2011-2025 : variations de même sens 6/15 ; corrélation des variations -0.08 ; corrélation des niveaux 0.65
