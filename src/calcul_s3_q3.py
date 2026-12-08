"""Séance 3, Q3 : référence, bruit et seuil d'alerte de I1 et I2, et test du groupe de comparaison.

Refait les chiffres ajoutés à kpi/fiche-indicateurs-biolohf-tchatchoua.md (rubriques Référence,
Bruit, Seuil d'alerte) et à la section 11 de kpi/03_attribution.md. Utilise les fonctions de
src/calcul_diagnostic.py (mêmes règles : type de feu F, jour d'un bulletin = publication + 1,
niveau = niveau_j1, fenêtre du 4 juin au 1er octobre).

Usage :
    python src/calcul_s3_q3.py --mdf data/raw/mdf_2024.csv.gz data/raw/mdf_2025.csv.gz data/raw/mdf_2026.csv.gz \
        --bdiff-2a data/raw/bdiff_2A_2006_2025.csv --bdiff-2b data/raw/bdiff_2B_2006_2025.csv \
        --sortie docs/qualite/calculs-s3-q3.md
"""
import argparse
import contextlib
import io
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calcul_diagnostic as cd  # noqa: E402


def fenetre(serie, annee):
    """Jours de la fenêtre commune de la Météo des forêts : du 4 juin au 1er octobre."""
    return (serie >= pd.Timestamp(annee, 6, 4)) & (serie <= pd.Timestamp(annee, 10, 1))


def feux_par_ete(feux):
    f = feux.copy()
    f["a"] = f["alerte"].dt.year
    return pd.Series({a: int(((f["a"] == a) & fenetre(f["jour"], a)).sum()) for a in range(2006, 2026)})


def wilson(k, n, z=1.96):
    """Intervalle de Wilson à 95 % d'une proportion k/n, en pourcentage."""
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5)
    return (c - r) / d * 100, (c + r) / d * 100


def rapport(mdf, feux_2a, feux_2b):
    # A. Nombre de feux du 2A par été (contexte de I1) et bruit d'un été à l'autre
    s = feux_par_ete(feux_2a)
    var = s.pct_change().dropna() * 100
    print("## Feux du 2A par été (4 juin au 1er octobre)\n")
    print(s.to_string())
    print("\nVariation annuelle (%)")
    print(var.round(1).to_string())
    for nom, deb in (("2007-2025", 2007), ("2011-2025", 2011), ("2016-2025", 2016), ("2019-2025", 2019)):
        v = var.loc[deb:].abs()
        print(f"{nom} : variation absolue moyenne {v.mean():.1f} %, médiane {v.median():.1f} %, "
              f"max {v.max():.1f} % ({v.idxmax()})")
    blocs = {f"{b}-{b + 4}": round(float(s.loc[b:b + 4].mean()), 1) for b in (2006, 2011, 2016, 2021)}
    print("Moyennes par bloc de 5 ans :", blocs)

    # B. I2 : jours déclenchés par été (2A)
    m = mdf[mdf["dep"] == "2A"].copy()
    m["a"] = m["jour"].dt.year
    rows = []
    for a in (2024, 2025, 2026):
        x = m[(m["a"] == a) & fenetre(m["jour"], a)]
        rows.append((a, len(x), int((x["n1"] >= 2).sum()), int((x["n1"] >= 3).sum())))
    t = pd.DataFrame(rows, columns=["annee", "jours_vises", "niv>=2", "niv>=3"]).set_index("annee")
    print("\n## I2 : jours déclenchés par été (2A)\n")
    print(t.to_string())
    for c in ("niv>=2", "niv>=3"):
        print(f"{c} : variation 2024->2025 {100 * (t.loc[2025, c] / t.loc[2024, c] - 1):+.0f} %"
              f" | 2025->2026 {100 * (t.loc[2026, c] / t.loc[2025, c] - 1):+.0f} %")

    # C. I1 par saison et par département (2A, puis 2B pour le groupe de comparaison)
    print("\n## I1 : part des feux partis un jour déclenché\n")
    for dep, feux in (("2A", feux_2a), ("2B", feux_2b)):
        j = cd.table_jours(mdf, feux, dep)
        j["a"] = j["jour"].dt.year
        for a in (2024, 2025):
            x = j[j["a"] == a]
            tot = int(x["feux"].sum())
            for seuil in (2, 3):
                c = int(x.loc[x["n1"] >= seuil, "feux"].sum())
                print(f"{dep} {a} niveau>={seuil} : jours {int((x['n1'] >= seuil).sum())}/{len(x)} ; "
                      f"feux couverts {c}/{tot} = {100 * c / tot:.1f} %")

    # C bis. Intervalle de Wilson à 95 % de la couverture I1 du 2A au niveau 2 (feux supposés indépendants)
    j = cd.table_jours(mdf, feux_2a, "2A")
    j["a"] = j["jour"].dt.year
    print("\n## I1 : intervalle de Wilson à 95 % (2A, niveau>=2, feux supposés indépendants)\n")
    for nom, annees in (("2024 et 2025", (2024, 2025)), ("2024", (2024,)), ("2025", (2025,))):
        x = j[j["a"].isin(annees)]
        k = int(x.loc[x["n1"] >= 2, "feux"].sum())
        n = int(x["feux"].sum())
        bas, haut = wilson(k, n)
        print(f"{nom} : {k}/{n} = {100 * k / n:.1f} % ; intervalle {bas:.1f} % à {haut:.1f} %")

    # D. Test du groupe de comparaison (Haute-Corse) sur l'historique des feux par été
    d = pd.DataFrame({"2A": s, "2B": feux_par_ete(feux_2b)})
    v = d.pct_change().dropna() * 100
    print("\n## Groupe de comparaison : Haute-Corse (2B)\n")
    print(d.T.to_string())
    for deb in (2007, 2011):
        w = v.loc[deb:]
        meme = int(((w["2A"] > 0) == (w["2B"] > 0)).sum())
        print(f"{deb}-2025 : variations de même sens {meme}/{len(w)} ; "
              f"corrélation des variations {w['2A'].corr(w['2B']):.2f} ; "
              f"corrélation des niveaux {d.loc[deb - 1:, '2A'].corr(d.loc[deb - 1:, '2B']):.2f}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mdf", nargs="+", required=True)
    p.add_argument("--bdiff-2a", required=True)
    p.add_argument("--bdiff-2b", required=True)
    p.add_argument("--sortie", required=True)
    a = p.parse_args()
    mdf = cd.lire_mdf([Path(c) for c in a.mdf])
    f2a, _ = cd.lire_bdiff(Path(a.bdiff_2a), "2A")
    f2b, _ = cd.lire_bdiff(Path(a.bdiff_2b), "2B")
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        rapport(mdf, f2a, f2b)
    texte = "# Séance 3 : calculs de la Q3 (référence, bruit, groupe de comparaison)\n\n" \
            "Produit par `python src/calcul_s3_q3.py` ; ne pas modifier à la main.\n\n" + tampon.getvalue()
    Path(a.sortie).write_text(texte, encoding="utf-8")
    print(f"Écrit : {a.sortie}")


if __name__ == "__main__":
    main()