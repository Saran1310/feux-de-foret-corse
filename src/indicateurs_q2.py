"""Chiffres de la fiche d'indicateurs Q2 (seuil de declenchement).

Lit la couche or de l'entrepot (data/processed/entrepot.duckdb, construit par
src/pipeline.py) et ecrit docs/qualite/indicateurs-q2.md : tous les chiffres
de kpi/fiche-indicateurs-arouna-toure.md.

Definitions (identiques a src/calcul_diagnostic.py) :

- jour : jour vise par la prevision de la Meteo des forets (fait_danger_jour),
  heure de Paris ; saisons 2024 et 2025 (du 4 juin au 1er octobre) pour les
  calculs avec les feux, les feux de 2026 etant exclus (D-009) ;
- jour de declenchement : jour ou la regle de declenchement est vraie
  (par defaut niveau_j1 >= 3) ;
- feu : feu de foret de la BDIFF (type F, toutes surfaces), rattache au jour
  de sa date de premiere alerte et a son departement ;
- I1 : part des jours de declenchement sans aucun feu ;
- I2 : part des feux partis hors des jours de declenchement.

Seance 3 (section 6 de la sortie) : jours de declenchement par saison dans
la meme fenetre (4 juin au 1er octobre), intervalles de confiance de Wilson
a 95 %, historique de la BDIFF 2006-2025 (part des jours de la fenetre avec
au moins un feu, moyennes par bloc de cinq ans, variations d'une saison a
l'autre), comparabilite de la Haute-Corse et ecart vise de l'objectif.

Utilisation, depuis la racine du depot :

    python src/pipeline.py
    python src/indicateurs_q2.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import duckdb

ENTREPOT = Path("data/processed/entrepot.duckdb")
SORTIE = Path("docs/qualite/indicateurs-q2.md")

REGLES = {
    "niveau_j1 >= 2": "niveau_j1 >= 2",
    "niveau_j1 >= 3 (retenue)": "niveau_j1 >= 3",
    "niveau_j2 >= 3 (prevision a deux jours)": "niveau_j2 >= 3",
    "niveau_j1 >= 3 et niveau_j2 >= 3": "niveau_j1 >= 3 AND niveau_j2 >= 3",
}


# Fenetre des saisons de la Meteo des forets 2024 et 2025 (jours vises du
# 4 juin au 1er octobre), appliquee aussi a 2026 et a l'historique BDIFF
# pour comparer des periodes equivalentes.
FENETRE = "(month(dd.date) * 100 + day(dd.date)) BETWEEN 604 AND 1001"
CIBLE_I1 = 33.0  # cible provisoire de l'objectif (kpi/objectif-arouna-toure.md)


def pct(n: int, d: int) -> str:
    return "sans objet" if d == 0 else f"{100 * n / d:.1f} %"


def wilson(k: int, n: int, z: float = 1.96) -> str:
    """Intervalle de confiance de Wilson a 95 % d'une proportion k sur n."""
    if n == 0:
        return "sans objet"
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    demi = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return f"{100 * (centre - demi):.1f} % a {100 * (centre + demi):.1f} %"


def correlation(x: list[float], y: list[float]) -> float:
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x)
                    * sum((b - my) ** 2 for b in y))
    return num / den


def jours(con: duckdb.DuckDBPyConnection) -> None:
    """Table temporaire : un jour vise par departement, avec ses feux."""
    con.execute("""
        CREATE TEMP TABLE j AS
        SELECT d.departement, dd.annee AS saison, d.id_date,
               d.niveau_j1, d.niveau_j2,
               (SELECT count(*) FROM gold.fait_feu f
                WHERE f.id_date = d.id_date
                  AND f.departement = d.departement) AS feux
        FROM gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)
        WHERE d.departement IN ('2A', '2B')
    """)


def mesure(con: duckdb.DuckDBPyConnection, dep: str, regle: str,
           saisons: tuple[int, ...]) -> dict:
    s = ", ".join(str(a) for a in saisons)
    r = con.execute(f"""
        SELECT
            count(*) FILTER (WHERE {regle}),
            count(*) FILTER (WHERE ({regle}) AND feux = 0),
            coalesce(sum(feux), 0),
            coalesce(sum(feux) FILTER (WHERE {regle}), 0)
        FROM j WHERE departement = '{dep}' AND saison IN ({s})
    """).fetchall()[0]
    declenches, sans_feu, feux, couverts = r
    return {"declenches": declenches, "sans_feu": sans_feu, "feux": feux,
            "hors": feux - couverts,
            "i1": pct(sans_feu, declenches), "i2": pct(feux - couverts, feux)}


def seance_3(con: duckdb.DuckDBPyConnection) -> list[str]:
    """Section 6 de la sortie : chiffres de la seance 3."""
    l = ["## 6. Seance 3 : reference, bruit et seuil d'alerte", ""]

    # 6.1 KPI secondaire : jours de declenchement, meme fenetre chaque saison
    l += ["### 6.1 Jours de declenchement par saison, du 4 juin au 1er "
          "octobre (niveau_j1 >= 3)", "",
          "La Meteo des forets ne demande pas les feux : la saison 2026 est "
          "utilisable pour ce compte (D-009 n'exclut que les feux de 2026).",
          "",
          "| Departement | Saison | Jours vises | Jours declenches | "
          "Variation sur la saison precedente |",
          "|---|---|---|---|---|"]
    for dep in ("2A", "2B"):
        rows = con.execute(f"""
            SELECT dd.annee, count(*), count(*) FILTER (WHERE niveau_j1 >= 3)
            FROM gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)
            WHERE d.departement = '{dep}' AND {FENETRE}
            GROUP BY 1 ORDER BY 1
        """).fetchall()
        avant = None
        for saison, vises, decl in rows:
            if avant is None:
                var = ""
            else:
                d = decl - avant
                var = f"{d:+d} jour{'s' if abs(d) > 1 else ''}"
            l.append(f"| {dep} | {saison} | {vises} | {decl} | {var} |")
            avant = decl
    l.append("")

    # 6.2 Precision de la mesure : intervalles de Wilson
    l += ["### 6.2 Intervalles de confiance a 95 % (Wilson, jours ou feux "
          "supposes independants)", "",
          "| Departement | Indicateur | Periode | Valeur | Intervalle |",
          "|---|---|---|---|---|"]
    for dep in ("2A", "2B"):
        for nom, saisons in (("2024 et 2025", (2024, 2025)),
                             ("2024", (2024,)), ("2025", (2025,))):
            m = mesure(con, dep, "niveau_j1 >= 3", saisons)
            l.append(f"| {dep} | I1 | {nom} | {m['sans_feu']} sur "
                     f"{m['declenches']} | {wilson(m['sans_feu'], m['declenches'])} |")
            l.append(f"| {dep} | I2 | {nom} | {m['hors']} sur {m['feux']} | "
                     f"{wilson(m['hors'], m['feux'])} |")
    l.append("")

    # 6.3 Historique BDIFF : part des jours de la fenetre avec au moins un feu
    rows = con.execute(f"""
        WITH jours AS (
            SELECT dd.annee, dd.id_date FROM gold.dim_date dd
            WHERE {FENETRE} AND dd.annee BETWEEN 2006 AND 2025),
        feux AS (
            SELECT departement, id_date, count(*) AS n
            FROM gold.fait_feu GROUP BY 1, 2)
        SELECT j.annee, t.dep, count(*),
               count(*) FILTER (WHERE coalesce(f.n, 0) > 0)
        FROM jours j CROSS JOIN (VALUES ('2A'), ('2B')) t(dep)
        LEFT JOIN feux f ON f.id_date = j.id_date AND f.departement = t.dep
        GROUP BY 1, 2 ORDER BY 2, 1
    """).fetchall()
    part: dict[str, dict[int, float]] = {"2A": {}, "2B": {}}
    compte: dict[str, dict[int, tuple[int, int]]] = {"2A": {}, "2B": {}}
    for annee, dep, n, avec in rows:
        part[dep][annee] = 100 * avec / n
        compte[dep][annee] = (avec, n)
    annees = sorted(part["2A"])
    l += ["### 6.3 Historique de la BDIFF : part des jours du 4 juin au 1er "
          "octobre avec au moins un feu", "",
          "Contexte de I1 : quand les jours avec feu se rarefient, les jours "
          "de declenchement sans feu deviennent plus frequents a regle egale.",
          "",
          "| Saison | 2A | Variation 2A | 2B | Variation 2B |",
          "|---|---|---|---|---|"]
    for i, a in enumerate(annees):
        va = "" if i == 0 else f"{part['2A'][a] - part['2A'][annees[i - 1]]:+.1f}"
        vb = "" if i == 0 else f"{part['2B'][a] - part['2B'][annees[i - 1]]:+.1f}"
        (ka, na), (kb, nb) = compte["2A"][a], compte["2B"][a]
        l.append(f"| {a} | {ka} sur {na} ({part['2A'][a]:.1f} %) | {va} | "
                 f"{kb} sur {nb} ({part['2B'][a]:.1f} %) | {vb} |")
    l += ["", "Moyenne par bloc de cinq saisons (tendance) :", "",
          "| Bloc | 2A | 2B |", "|---|---|---|"]
    for debut in range(2006, 2026, 5):
        bloc = range(debut, debut + 5)
        ma = sum(part["2A"][a] for a in bloc) / 5
        mb = sum(part["2B"][a] for a in bloc) / 5
        l.append(f"| {debut}-{debut + 4} | {ma:.1f} % | {mb:.1f} % |")
    l.append("")
    for dep in ("2A", "2B"):
        recent = [part[dep][a] for a in range(2021, 2026)]
        var = [recent[i + 1] - recent[i] for i in range(4)]
        plus = max(var, key=abs)
        l.append(f"- {dep}, bloc 2021-2025 (niveau actuel, apres la baisse) :"
                 f" plus forte variation d'une saison a l'autre {plus:+.1f} "
                 f"points.")
    l.append("")

    # 6.4 Comparabilite de la Haute-Corse sur l'historique
    xa = [part["2A"][a] for a in annees]
    xb = [part["2B"][a] for a in annees]
    va = [xa[i + 1] - xa[i] for i in range(len(xa) - 1)]
    vb = [xb[i + 1] - xb[i] for i in range(len(xb) - 1)]
    meme = sum(1 for a, b in zip(va, vb) if a * b > 0)
    l += ["### 6.4 Comparabilite de la Haute-Corse (2006-2025)", "",
          f"- Correlation des parts de jours avec feu : "
          f"{correlation(xa, xb):.2f}.",
          f"- Correlation des variations d'une saison a l'autre : "
          f"{correlation(va, vb):.2f}.",
          f"- Variations de meme sens : {meme} sur {len(va)}.", ""]

    # 6.5 Ecart vise de l'objectif
    m = mesure(con, "2A", "niveau_j1 >= 3", (2024, 2025))
    depart = 100 * m["sans_feu"] / m["declenches"]
    ecart = depart - CIBLE_I1
    l += ["### 6.5 Ecart vise de l'objectif", "",
          f"- I1 de depart : {depart:.1f} % ({m['sans_feu']} sur "
          f"{m['declenches']}) ; cible provisoire : {CIBLE_I1:.1f} %.",
          f"- Ecart vise : {ecart:.1f} points, soit "
          f"{ecart * m['declenches'] / 100:.1f} jours sur "
          f"{m['declenches']} (un jour pese {100 / m['declenches']:.1f} "
          f"points).", ""]
    return l


def main() -> int:
    if not ENTREPOT.exists():
        print(f"{ENTREPOT} introuvable : lancer d'abord python src/pipeline.py",
              file=sys.stderr)
        return 1
    con = duckdb.connect(str(ENTREPOT), read_only=True)
    jours(con)
    deux = (2024, 2025)
    l = ["# Chiffres de la fiche d'indicateurs Q2",
         "",
         "Genere par `src/indicateurs_q2.py` a partir de la couche or de "
         "l'entrepot. Ne pas modifier a la main.",
         "",
         "- I1 : part des jours de declenchement sans aucun feu.",
         "- I2 : part des feux partis hors des jours de declenchement.",
         "- Jours vises des saisons 2024 et 2025 (du 4 juin au 1er "
         "octobre) ; feux de 2026 exclus (D-009).",
         ""]

    # 1. Valeurs de depart, par departement et par regle
    l += ["## 1. Valeurs de depart (saisons 2024 et 2025)", "",
          "| Departement | Regle de declenchement | Jours declenches | "
          "Dont sans feu | I1 | Feux | Feux hors declenchement | I2 |",
          "|---|---|---|---|---|---|---|---|"]
    for dep in ("2A", "2B"):
        for nom, regle in REGLES.items():
            m = mesure(con, dep, regle, deux)
            l.append(f"| {dep} | {nom} | {m['declenches']} | {m['sans_feu']}"
                     f" | {m['i1']} | {m['feux']} | {m['hors']} | {m['i2']} |")
    l.append("")

    # 2. Saison par saison, regle retenue
    l += ["## 2. Saison par saison (niveau_j1 >= 3)", "",
          "| Departement | Saison | Jours declenches | Dont sans feu | I1 | "
          "Feux | Feux hors declenchement | I2 |",
          "|---|---|---|---|---|---|---|---|"]
    for dep in ("2A", "2B"):
        for saison in deux:
            m = mesure(con, dep, "niveau_j1 >= 3", (saison,))
            l.append(f"| {dep} | {saison} | {m['declenches']} | "
                     f"{m['sans_feu']} | {m['i1']} | {m['feux']} | "
                     f"{m['hors']} | {m['i2']} |")
    l.append("")

    # 3. Sensibilite de I1 a un jour
    m = mesure(con, "2A", "niveau_j1 >= 3", deux)
    n, s = m["declenches"], m["sans_feu"]
    l += ["## 3. Poids d'un jour dans I1 (2A, niveau_j1 >= 3)", "",
          f"- {s} jours sans feu sur {n} : {pct(s, n)} ; un jour sans feu de "
          f"moins : {pct(s - 1, n)} ; un de plus : {pct(s + 1, n)}.",
          f"- Un jour pese {100 / n:.1f} points sur {n} jours ; sur 10 jours,"
          " il pese 10 points ; sur 3 jours (ete 2024), 33.3 points.", ""]

    # 4. KPI secondaire et contexte : jours declenches et feux par saison
    l += ["## 4. Jours declenches et feux par saison (niveau_j1 >= 3)", "",
          "| Departement | Saison | Jours vises | Jours declenches | "
          "Feux de l'ete | Jours avec au moins un feu |",
          "|---|---|---|---|---|---|"]
    for dep in ("2A", "2B"):
        rows = con.execute(f"""
            SELECT saison, count(*), count(*) FILTER (WHERE niveau_j1 >= 3),
                   sum(feux), count(*) FILTER (WHERE feux > 0)
            FROM j WHERE departement = '{dep}' GROUP BY 1 ORDER BY 1
        """).fetchall()
        for saison, vises, decl, feux, avec in rows:
            exclus = saison not in deux
            l.append(f"| {dep} | {saison} | {vises} | {decl} | "
                     f"{'exclus (D-009)' if exclus else feux} | "
                     f"{'exclus (D-009)' if exclus else avec} |")
    l.append("")

    # 5. Part des jours avec feu selon le niveau (ecart entre niveaux)
    l += ["## 5. Part des jours avec feu, jours de declenchement et autres "
          "jours (2A, saisons 2024 et 2025)", ""]
    a = con.execute("""
        SELECT count(*) FILTER (WHERE niveau_j1 >= 3 AND feux > 0),
               count(*) FILTER (WHERE niveau_j1 >= 3),
               count(*) FILTER (WHERE niveau_j1 < 3 AND feux > 0),
               count(*) FILTER (WHERE niveau_j1 < 3)
        FROM j WHERE departement = '2A' AND saison IN (2024, 2025)
    """).fetchall()[0]
    l += [f"- Jours de declenchement avec feu : {a[0]} sur {a[1]} "
          f"({pct(a[0], a[1])}).",
          f"- Autres jours avec feu : {a[2]} sur {a[3]} ({pct(a[2], a[3])}).",
          ""]

    # 6. Seance 3 : reference, bruit, seuil d'alerte, comparabilite
    l += seance_3(con)
    con.close()
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text("\n".join(l) + "\n", encoding="utf-8")
    print(f"Chiffres ecrits : {SORTIE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
