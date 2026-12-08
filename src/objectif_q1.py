"""Calculs de l'objectif KPI S1 et de la fiche d'indicateurs S2 d'Ahmed Philippe (Q1).

Refait tous les chiffres de kpi/objectif-ahmed-philippe.md et de
kpi/fiche-indicateurs-ahmed-philippe.md à partir de l'export BDIFF
de la Corse-du-Sud (type de feu F, date de première alerte du 2006-01-01 au 2025-12-31,
mêmes critères que docs/qualite/profil-bdiff.md).

Usage :
    python src/objectif_q1.py data/raw/bdiff_2A_2006_2025.csv [data/raw/bdiff_2B_2006_2025.csv]

Le second fichier (Haute-Corse) est facultatif : il sert seulement à tester
la Haute-Corse comme groupe de comparaison (section « Séance 3 »).
"""

import math
import sys

import pandas as pd

TAILLE_LISTE = 20                     # nombre de communes prioritaires de l'objectif
TAILLES_TESTEES = (10, 15, 20, 25, 30)
ANNEES_CLASSEMENT = range(2014, 2024)  # 10 années avant les étés de référence
ANNEES_REFERENCE = (2024, 2025)        # deux derniers étés publiés
MOIS_ETE = range(6, 10)                # juin à septembre


def lire_bdiff(chemin):
    """Lit l'export BDIFF : trois lignes descriptives avant les noms de colonnes."""
    df = pd.read_csv(chemin, sep=";", skiprows=3, dtype={"Code INSEE": str})
    df["date"] = pd.to_datetime(df["Date de première alerte"])
    df["ete"] = df["date"].dt.month.isin(MOIS_ETE)
    df["ha"] = df["Surface parcourue (m2)"] / 10_000
    return df


def classement(df, annees):
    """Communes classées par nombre de feux (années entières), de la plus touchée à la moins touchée."""
    sel = df[df["Année"].isin(annees)]
    return sel.groupby("Code INSEE").size().sort_values(ascending=False, kind="stable")


def part_dans_liste(feux, liste):
    """Nombre de feux dont la commune est dans la liste, et nombre total de feux."""
    return int(feux["Code INSEE"].isin(liste).sum()), len(feux)


def pct(a, b):
    return f"{100 * a / b:.1f} %"


def main(chemin, chemin_2b=None):
    df = lire_bdiff(chemin)
    ete = df[df["ete"]]
    noms = df.drop_duplicates("Code INSEE").set_index("Code INSEE")["Nom de la commune"]
    print(f"Feux lus : {len(df)}, communes : {df['Code INSEE'].nunique()}, "
          f"années {df['Année'].min()}-{df['Année'].max()}")

    # Diagnostic : concentration des feux de l'été et des années entières
    for libelle, sel in (("étés", ete), ("années entières", df)):
        cumul = sel.groupby("Code INSEE").size().sort_values(ascending=False).cumsum() / len(sel)
        print(f"Concentration ({libelle}, {len(sel)} feux) : "
              f"50 % avec {(cumul < 0.5).sum() + 1} communes, 80 % avec {(cumul < 0.8).sum() + 1}")

    # Situation de référence : liste faite sur 2014-2023, feux des étés 2024-2025
    rang = classement(df, ANNEES_CLASSEMENT)
    test = ete[ete["Année"].isin(ANNEES_REFERENCE)]
    print(f"\nSituation de référence (classement {min(ANNEES_CLASSEMENT)}-{max(ANNEES_CLASSEMENT)}, "
          f"étés {ANNEES_REFERENCE[0]}-{ANNEES_REFERENCE[1]})")
    for k in TAILLES_TESTEES:
        a, b = part_dans_liste(test, rang.index[:k])
        print(f"  {k} communes : {a} sur {b} = {pct(a, b)}")
    liste = rang.index[:TAILLE_LISTE]
    print(f"  Ex aequo à la limite : {TAILLE_LISTE}e = {rang.iloc[TAILLE_LISTE - 1]} feux, "
          f"{TAILLE_LISTE + 1}e = {rang.iloc[TAILLE_LISTE]} feux")
    for annee in ANNEES_REFERENCE:
        a, b = part_dans_liste(test[test["Année"] == annee], liste)
        print(f"  Été {annee} : {a} sur {b}")
    print("  Liste : " + ", ".join(noms[liste]))

    # Stabilité : liste des 10 années précédentes, feux de l'été suivant
    print(f"\nStabilité ({TAILLE_LISTE} communes, 10 années précédentes -> été suivant)")
    parts = []
    for annee in range(2016, 2026):
        liste_a = classement(df, range(annee - 10, annee)).index[:TAILLE_LISTE]
        a, b = part_dans_liste(ete[ete["Année"] == annee], liste_a)
        parts.append(a / b)
        print(f"  {annee} : {a} sur {b} = {pct(a, b)}")
    print(f"  Moyenne {100 * sum(parts) / len(parts):.1f} %, "
          f"min {100 * min(parts):.1f} %, max {100 * max(parts):.1f} %")

    # Garde-fou : surfaces brûlées dans la liste
    print("\nSurfaces brûlées des étés de référence dans la liste")
    for libelle, sel in (("2024-2025", test),) + tuple(
            (str(a), test[test["Année"] == a]) for a in ANNEES_REFERENCE):
        dans = sel[sel["Code INSEE"].isin(liste)]["ha"].sum()
        print(f"  {libelle} : {dans:.1f} ha sur {sel['ha'].sum():.1f} ha = {pct(dans, sel['ha'].sum())}")
    print("  Plus grands feux :")
    for _, f in test.nlargest(3, "ha").iterrows():
        print(f"    {f['Date de première alerte']} {f['Nom de la commune']} {f['ha']:.1f} ha"
              f"{'' if f['Code INSEE'] in liste else ' (hors liste)'}")

    # Surfaces 2006-2025 (années entières)
    surf = df.groupby("Code INSEE")["ha"].sum().sort_values(ascending=False)
    print(f"\nSurfaces 2006-2025 : {surf.sum():.0f} ha ; trois premières communes : "
          + ", ".join(f"{noms[c]} {v:.0f} ha" for c, v in surf.head(3).items()))

    fiche_s2(df, ete, test)
    seance_s3(df, ete, chemin_2b)


def part_surface(feux, liste):
    """Surface brûlée (ha) dans la liste, et surface totale."""
    return feux[feux["Code INSEE"].isin(liste)]["ha"].sum(), feux["ha"].sum()


def fiche_s2(df, ete, test):
    """Chiffres de kpi/fiche-indicateurs-ahmed-philippe.md (séance S2)."""
    print("\n=== Fiche d'indicateurs S2 ===")

    # Un paramètre change : k, puis la fenêtre de classement
    print("\nParamètres (I1 et I2 sur les étés 2024-2025 ; stabilité 2016-2025)")
    variantes = [(k, 10) for k in (15, 20, 25)] + [(20, n) for n in (5, 18)]
    for k, n in variantes:
        liste = classement(df, range(2024 - n, 2024)).index[:k]
        a, b = part_dans_liste(test, liste)
        h, t = part_surface(test, liste)
        ligne = f"  k={k}, fenêtre {n} ans : I1 {pct(a, b)}, I2 {pct(h, t)}"
        if k == TAILLE_LISTE:
            parts = []
            for annee in range(2016, 2026):
                liste_a = classement(df, range(annee - n, annee)).index[:k]
                parts.append(ete[ete["Année"] == annee]["Code INSEE"].isin(liste_a).mean())
            ligne += (f", stabilité moyenne {100 * sum(parts) / len(parts):.1f} %, "
                      f"minimum {100 * min(parts):.1f} %")
        print(ligne)
    print(f"  k=30, fenêtre 10 ans : I1 "
          + pct(*part_dans_liste(test, classement(df, ANNEES_CLASSEMENT).index[:30])))

    # I2 été par été, avec la surface totale (seuil plancher : 20 ha)
    print("\nI2 été par été (liste des 10 années précédentes, 20 communes)")
    for annee in range(2016, 2026):
        liste_a = classement(df, range(annee - 10, annee)).index[:TAILLE_LISTE]
        h, t = part_surface(ete[ete["Année"] == annee], liste_a)
        lu = "" if t >= 20 else " (sous le seuil plancher de 20 ha : non lu)"
        print(f"  {annee} : {pct(h, t) if t else 'sans surface'} de {t:.1f} ha{lu}")

    # KPI secondaire : nombre de communes pour la moitié des feux de l'été
    print("\nCommunes qui font la moitié des feux de l'été")
    for libelle, sel in [(str(a), ete[ete["Année"] == a]) for a in ANNEES_REFERENCE] + \
            [("2006-2025", ete)]:
        cumul = sel.groupby("Code INSEE").size().sort_values(ascending=False).cumsum() / len(sel)
        print(f"  {libelle} : {(cumul < 0.5).sum() + 1} communes ({len(sel)} feux)")

    # Lecture mensuelle : nombre de feux par mois (seuil plancher : 20 feux)
    print("\nFeux par mois, étés 2024-2025 (lecture mensuelle si 20 feux ou plus)")
    mois = test.groupby([test["Année"], test["date"].dt.month]).size()
    for (annee, m), n in mois.items():
        print(f"  {annee}-{m:02d} : {n} feux{'' if n >= 20 else ' (non lu)'}")

    # Détournement 2 : petits feux contre grands feux
    par_commune = df.groupby("Nom de la commune").agg(feux=("ha", "size"), ha=("ha", "sum"))
    for nom in ("Ajaccio", "Fozzano"):
        print(f"  {nom} 2006-2025 : {par_commune.loc[nom, 'feux']} feux, "
              f"{par_commune.loc[nom, 'ha']:.0f} ha")


def serie_ete(df, ete, premiere=2016, derniere=2025):
    """I1, I2 et feux dans et hors liste, été par été (liste des 10 années précédentes)."""
    lignes = []
    for annee in range(premiere, derniere + 1):
        liste_a = classement(df, range(annee - 10, annee)).index[:TAILLE_LISTE]
        e = ete[ete["Année"] == annee]
        a, b = part_dans_liste(e, liste_a)
        h, t = part_surface(e, liste_a)
        lignes.append({"annee": annee, "feux": b, "dans": a, "hors": b - a,
                       "i1": 100 * a / b, "ha": t, "i2": 100 * h / t if t else float("nan")})
    s = pd.DataFrame(lignes).set_index("annee")
    s["var_i1"] = s["i1"].diff()
    s["var_i2"] = s["i2"].diff()
    return s


def seance_s3(df, ete, chemin_2b=None):
    """Chiffres de la séance 3 : référence, bruit, seuil d'alerte, tendance, saisonnalité, comparaison."""
    print("\n=== Séance 3 : référence, bruit, seuil d'alerte, attribution ===")
    s = serie_ete(df, ete)

    print("\nI1 et I2 été par été, variation par rapport à l'été précédent (points)")
    for annee, r in s.iterrows():
        v1 = "" if pd.isna(r["var_i1"]) else f" ({r['var_i1']:+.1f})"
        v2 = "" if pd.isna(r["var_i2"]) else f" ({r['var_i2']:+.1f})"
        print(f"  {annee} : I1 {r['i1']:.1f} %{v1}, {int(r['dans'])} sur {int(r['feux'])} feux ; "
              f"I2 {r['i2']:.1f} %{v2}, {r['ha']:.1f} ha")
    for nom in ("i1", "i2"):
        var = s[f"var_{nom}"].abs()
        print(f"  Bruit {nom.upper()} : plus forte variation {var.max():.1f} points "
              f"({int(var.idxmax()) - 1} -> {int(var.idxmax())}), écart-type {s[nom].std():.1f} points")
    print(f"  Écart visé par l'objectif : 60,0 - 53,2 = 6,8 points, "
          f"{'sous' if 6.8 < s['var_i1'].abs().max() else 'au-dessus de'} la plus forte variation de I1")
    print(f"  Poids d'un feu dans I1 à l'été 2025 : {100 / s.loc[2025, 'feux']:.1f} point")

    print("\nTendance : feux d'été par an, moyenne par bloc de 5 ans")
    par_an = ete.groupby("Année").size()
    for debut in range(2006, 2026, 5):
        print(f"  {debut}-{debut + 4} : {par_an.loc[debut:debut + 4].mean():.0f} feux par été")
    for debut in (2016, 2021):
        bloc = s.loc[debut:debut + 4]
        print(f"  I1 {debut}-{debut + 4} : {100 * bloc['dans'].sum() / bloc['feux'].sum():.1f} %")

    print("\nSaisonnalité (2006-2025) : part de chaque mois, en feux et en hectares")
    mois = df["date"].dt.month
    feux_mois = df.groupby(mois).size() / len(df)
    ha_mois = df.groupby(mois)["ha"].sum() / df["ha"].sum()
    for m in range(1, 13):
        print(f"  mois {m:02d} : {100 * feux_mois.get(m, 0):.1f} % des feux, "
              f"{100 * ha_mois.get(m, 0):.1f} % des hectares")
    heure = ete["date"].dt.hour
    print(f"  Étés : {100 * heure.between(12, 17).mean():.1f} % des alertes entre 12 h et 18 h, "
          f"{100 * heure.between(0, 5).mean():.1f} % entre 0 h et 6 h")
    jours = ete["date"].dt.day_of_week.value_counts()
    print(f"  Étés : de {jours.min()} à {jours.max()} feux selon le jour de la semaine")

    print("\nGroupe de comparaison : communes du 2A hors liste (même liste que I1, été par été)")
    var_dans = s["dans"].apply(math.log).diff().dropna()
    var_hors = s["hors"].apply(math.log).diff().dropna()
    meme_sens = int(((var_dans > 0) == (var_hors > 0)).sum())
    print(f"  Variation d'un été à l'autre dans le même sens : {meme_sens} fois sur {len(var_dans)}")
    print(f"  Corrélation des variations (logarithme des nombres de feux) : {var_dans.corr(var_hors):.2f}")
    ecart = 100 * s["dans"].pct_change() - 100 * s["hors"].pct_change()
    print("  Écart d'évolution, liste moins hors liste (points de %), été par été, sans action :")
    print("   " + ", ".join(f"{a} {v:+.1f}" for a, v in ecart.dropna().items()))
    print(f"  Plus fort écart sans action : {ecart.abs().max():.1f} points ({int(ecart.abs().idxmax())}) : "
          f"seuil de la règle de lecture")

    if chemin_2b:
        df_2b = lire_bdiff(chemin_2b)
        s_2b = serie_ete(df_2b, df_2b[df_2b["ete"]])
        print("\nHaute-Corse, même méthode (groupe de comparaison écarté)")
        print(f"  I1 2B : moyenne {s_2b['i1'].mean():.1f} %, écart-type {s_2b['i1'].std():.1f} points, "
              f"plus forte variation {s_2b['var_i1'].abs().max():.1f} points")
        meme = int(((s["var_i1"] > 0) == (s_2b["var_i1"] > 0))[1:].sum())
        print(f"  Variation de I1 dans le même sens que le 2A : {meme} fois sur {len(s) - 1} ; "
              f"2022 : 2A {s.loc[2022, 'var_i1']:+.1f}, 2B {s_2b.loc[2022, 'var_i1']:+.1f}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
