"""Éléments communs du tableau de bord : données, style des graphiques, page de synthèse."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import MaxNLocator  # noqa: E402
import streamlit as st  # noqa: E402

import pandas as pd  # noqa: E402

import calcul_diagnostic as cd  # noqa: E402
from objectif_q1 import lire_bdiff  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
RAW = RACINE / "data/raw"
BDIFF_2A = RAW / "bdiff_2A_2006_2025.csv"
MDF = [RAW / f"mdf_{a}.csv.gz" for a in (2024, 2025, 2026)]

# Palette du tableau de bord, définie une seule fois (verts de HETIC).
# Vérifiée avec un contrôle de contraste et de daltonisme : les trois couleurs
# des graphiques restent distinctes pour tous les lecteurs ; le gris de
# contexte est volontairement discret, avec étiquettes directes à côté.
MISE_EN_AVANT = "#00382B"   # vert profond : ce qui compte (2025, niveau 3, cible)
SERIE = "#2E8B6F"           # vert moyen : la série principale
GRIS = "#AEB4B0"            # gris vert : le contexte (hors liste, repères)
CLAIR = "#E6EBE8"           # quatrième série, toujours avec un contour GRIS
TEXTE = "#10231E"
TEXTE_2 = "#4A5A54"
GRILLE = "#E2E8E5"
# Interface (pas les données)
VERT_HETIC = "#00634B"
MENTHE = "#2EE7C4"
FOND_MENTHE = "#EAF9F4"

STYLE = f"""
<style>
[data-testid="stSidebar"] {{ background: {MISE_EN_AVANT}; }}
[data-testid="stSidebar"] * {{ color: #FFFFFF !important; }}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {{
    color: #C9E9DF !important; font-size: 0.78rem; }}
[data-testid="stSidebar"] h1 {{ border-bottom: 3px solid {MENTHE};
    padding-bottom: 0.4rem; font-size: 1.35rem; }}
h1 {{ color: {MISE_EN_AVANT}; font-size: 2.0rem !important;
    border-left: 6px solid {MENTHE}; padding-left: 0.8rem; }}
h2, h3 {{ color: {MISE_EN_AVANT}; }}
[data-testid="stMetric"] {{ background: #FFFFFF; border: 1px solid {GRILLE};
    border-left: 5px solid {VERT_HETIC}; border-radius: 8px;
    padding: 0.8rem 1rem; box-shadow: 0 1px 3px rgba(0, 56, 43, 0.08); }}
[data-testid="stMetricValue"] {{ color: {MISE_EN_AVANT}; }}
[data-testid="stAlertContainer"], [data-testid="stAlert"] > div {{
    background-color: {FOND_MENTHE} !important; color: {TEXTE} !important;
    border-left: 4px solid {VERT_HETIC}; }}
[data-testid="stAlertContainer"] * {{ color: {TEXTE} !important; }}
[data-testid="stMetricValue"] * {{ white-space: normal !important;
    overflow: visible !important; text-overflow: clip !important; }}
[data-testid="stMetricLabel"] p {{ color: {TEXTE_2}; font-weight: 600;
    white-space: normal !important; overflow: visible !important; }}
[data-testid="stMetricLabel"] div {{ overflow: visible !important; }}
[data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * {{
    white-space: normal !important; overflow: visible !important;
    text-overflow: clip !important; max-width: none !important; height: auto !important; }}
[data-testid="stExpander"] {{ border-color: {GRILLE}; }}
</style>
"""


def appliquer_style():
    """Style commun des pages (couleurs HETIC), appelé une fois par app.py."""
    st.markdown(STYLE, unsafe_allow_html=True)

SOURCE = ("Fait à partir de la base BDIFF, https://bdiff.agriculture.gouv.fr "
          "(droits de reproduction réservés et strictement limités), et des "
          "Archives de la Météo des forêts, Météo-France, data.gouv.fr "
          "(Licence Ouverte 2.0).")


@st.cache_data
def feux_2a():
    """Feux de la BDIFF Corse-du-Sud (type F, 2006-2025), lus dans la couche bronze."""
    return lire_bdiff(BDIFF_2A)


@st.cache_data
def bulletins():
    """Bulletins de la Météo des forêts 2024-2026, jour visé = publication + 1 (src/calcul_diagnostic.py)."""
    return cd.lire_mdf(MDF)


@st.cache_data
def jours(dep):
    """Un jour par ligne (saisons 2024 et 2025, du 4 juin au 1er octobre) : niveau_j1 et nombre de feux.

    Mêmes règles que src/calcul_diagnostic.py, utilisé par les fiches Q2, Q3 et Q4.
    """
    feux, _ = cd.lire_bdiff(RAW / f"bdiff_{dep}_2006_2025.csv", dep)
    return cd.table_jours(bulletins(), feux, dep)


def wilson(k, n, z=1.96):
    """Intervalle de Wilson à 95 % d'une part k/n, en pourcentage (jours supposés indépendants)."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5)
    return (c - r) / d * 100, (c + r) / d * 100


def fr(x, decimales=1):
    """Nombre au format français : virgule décimale, espace des milliers."""
    return f"{x:,.{decimales}f}".replace(",", " ").replace(".", ",")


def figure(hauteur=3.6, largeur=9):
    """Figure au style commun. largeur=5 pour un graphique en demi-colonne."""
    fig, ax = plt.subplots(figsize=(largeur, hauteur), dpi=110)
    for cote in ("top", "right"):
        ax.spines[cote].set_visible(False)
    ax.spines["left"].set_color(GRILLE)
    ax.spines["bottom"].set_color(GRILLE)
    ax.tick_params(colors=TEXTE_2, labelsize=9)
    ax.grid(axis="y", color=GRILLE, linewidth=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def legende_source():
    st.caption(SOURCE + " Calculs : scripts de src/, couche bronze (data/raw).")


def page_synthese():
    df = feux_2a()
    ete = df[df["ete"]]
    par_an = df.groupby("Année").agg(feux=("ha", "size"), ha=("ha", "sum"))
    derniere = int(par_an.index.max())
    moyenne = par_an.loc[derniere - 10:derniere - 1, "feux"].mean()

    st.title("Feux de forêt en Corse-du-Sud : où et quand renforcer les moyens en 2027 ?")
    st.markdown(
        "**La commande du SDIS 2A :** le budget ne permet pas de renforcer le dispositif "
        "partout, tout l'été. Le projet aide la direction à choisir **où** (Q1) et "
        "**quand** (Q2, Q3), et dit sur quelles données fixer son seuil (Q4).")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Feux 2006-2025", fr(len(df), 0), help="BDIFF, type de feu F, Corse-du-Sud")
    c2.metric("Communes touchées", fr(df["Code INSEE"].nunique(), 0), help="sur 124")
    c3.metric(f"Feux en {derniere}", fr(par_an.loc[derniere, "feux"], 0),
              f"{fr(100 * (par_an.loc[derniere, 'feux'] / moyenne - 1), 0)} % vs {derniere - 10}-{derniere - 1}",
              delta_color="off")
    c4.metric("Surface brûlée 2006-2025", f"{fr(df['ha'].sum(), 0)} ha")

    st.subheader("Le nombre de feux baisse depuis 2006, la surface dépend de quelques grands feux")
    fig, ax = figure()
    couleurs = [MISE_EN_AVANT if a == derniere else SERIE for a in par_an.index]
    ax.bar(par_an.index, par_an["feux"], color=couleurs, width=0.65)
    ax.hlines(moyenne, derniere - 10 - 0.4, derniere - 1 + 0.4, colors=TEXTE,
              linestyles="--", linewidth=1.2, zorder=3)
    boite = dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9)
    ax.annotate(f"moyenne\n{fr(moyenne, 0)} feux", (derniere - 0.55, moyenne),
                ha="left", va="center", fontsize=8, color=TEXTE, bbox=boite, zorder=4)
    ax.annotate(f"{fr(par_an.loc[derniere, 'feux'], 0)} feux",
                (derniere, par_an.loc[derniere, "feux"]), textcoords="offset points",
                xytext=(0, 14), ha="center", fontsize=8, color=MISE_EN_AVANT,
                fontweight="bold", zorder=4)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_ylabel("Feux par an", color=TEXTE_2)
    st.pyplot(fig)
    blocs = ete.groupby("Année").size()
    st.markdown(
        "Feux d'été (juin à septembre) en moyenne par an : "
        + " ; ".join(f"{d}-{d + 4} : **{fr(blocs.loc[d:d + 4].mean(), 0)}**"
                     for d in range(2006, 2026, 5))
        + ". Les comparaisons entre années se font donc en part, pas en nombre.")
    st.caption("Fenêtre : juin à septembre, mois de la date de première alerte (comme la Q1). La Q3 compte "
               "sur la fenêtre de la Météo des forêts, du 4 juin au 1er octobre : ses moyennes diffèrent "
               "légèrement (D-020).")

    st.subheader("Les quatre questions")
    st.markdown(
        "| Question | Décision du SDIS 2A | Responsable |\n|---|---|---|\n"
        "| Q1 | Où concentrer patrouilles et guet | Ahmed Philippe |\n"
        "| Q2 | À partir de quel niveau d'alerte déclencher le renfort | Arouna Touré |\n"
        "| Q3 | Quel seuil de déclenchement choisir | Biolohf Tchatchoua |\n"
        "| Q4 | Sur quelles données fixer le seuil du 2A | Saran Diabagate |")
    st.info("Règle d'affichage D-017 : aucune case croisant la cause ou les dégâts avec une "
            "commune n'est affichée sous 5 feux. Les données ne sont pas modifiées.")
    legende_source()


def entete(question, reponse, responsable):
    st.title(question)
    st.markdown(reponse)
    st.caption(f"Responsable : {responsable}.")
