"""Page Q1 du tableau de bord (Ahmed Philippe) : où partent les feux de l'été ?

Chiffres refaits avec les fonctions de src/objectif_q1.py (mêmes règles que
kpi/objectif-ahmed-philippe.md, kpi/fiche-indicateurs-ahmed-philippe.md et la
section 9 de kpi/03_attribution.md).
"""

import streamlit as st

import commun
from commun import GRIS, MISE_EN_AVANT, SERIE, TEXTE_2, fr
from objectif_q1 import (ANNEES_CLASSEMENT, ANNEES_REFERENCE, TAILLE_LISTE,
                         classement, part_dans_liste, part_surface, serie_ete)

CIBLE = 60.0  # objectif provisoire 2027, à fixer avec le SDIS 2A


@st.cache_data
def calculs():
    df = commun.feux_2a()
    ete = df[df["ete"]]
    noms = df.drop_duplicates("Code INSEE").set_index("Code INSEE")["Nom de la commune"]
    liste = classement(df, ANNEES_CLASSEMENT).index[:TAILLE_LISTE]
    test = ete[ete["Année"].isin(ANNEES_REFERENCE)]
    a, b = part_dans_liste(test, liste)
    h, t = part_surface(test, liste)
    s = serie_ete(df, ete)
    derniere = int(df["Année"].max())
    liste_2027 = classement(df, range(derniere - 9, derniere + 1)).index[:TAILLE_LISTE]
    par_commune = ete.groupby("Code INSEE").size().sort_values(ascending=False)
    return {"df": df, "noms": noms, "liste": liste, "a": a, "b": b, "h": h, "t": t,
            "s": s, "liste_2027": liste_2027, "par_commune": par_commune,
            "derniere": derniere}


def afficher():
    c = calculs()
    s = c["s"]
    i1 = 100 * c["a"] / c["b"]
    bruit = s["var_i1"].abs().max()
    annee_bruit = int(s["var_i1"].abs().idxmax())
    ecart = 100 * s["dans"].pct_change() - 100 * s["hors"].pct_change()

    st.title("Q1 · Où partent les feux de l'été, et est-ce toujours aux mêmes endroits ?")
    st.markdown(
        "**Réponse :** oui, en grande partie. Une liste de 20 communes choisie à l'avance "
        "retrouve environ la moitié des feux de l'été suivant. **Décision :** figer la liste "
        "avant le 1er juin 2027 et garder une équipe mobile pour les grands feux.")

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("I1 · feux de l'été dans la liste", f"{fr(i1)} %",
              help=f"{c['a']} feux sur {c['b']}, étés {ANNEES_REFERENCE[0]}-{ANNEES_REFERENCE[1]}, "
                   f"liste faite sur {min(ANNEES_CLASSEMENT)}-{max(ANNEES_CLASSEMENT)}")
    k1.caption(f"{c['a']} feux sur {c['b']}")
    k2.metric("Cible 2027 (provisoire)", f"{fr(CIBLE)} %", f"+{fr(CIBLE - i1)} points",
              delta_color="off")
    k2.caption("20 communes au plus, liste figée avant le 1er juin")
    k3.metric("I2 · hectares dans la liste (garde-fou)", f"{fr(100 * c['h'] / c['t'])} %")
    k3.caption(f"{fr(c['h'], 0)} ha sur {fr(c['t'], 0)}")
    k4.metric("Bruit de I1 d'un été à l'autre", f"{fr(bruit)} points")
    k4.caption(f"plus forte variation, {annee_bruit - 1} → {annee_bruit} : seuil d'alerte")

    st.subheader("La liste retrouve la moitié des feux, mais I1 bouge jusqu'à "
                 f"{fr(bruit)} points d'un été à l'autre")
    fig, ax = commun.figure()
    ax.plot(s.index, s["i1"], color=SERIE, marker="o", linewidth=2)
    valeurs = list(s["i1"])
    for i, (annee, v) in enumerate(s["i1"].items()):
        creux = (i == 0 or v < valeurs[i - 1]) and (i == len(valeurs) - 1 or v < valeurs[i + 1])
        ax.annotate(fr(v), (annee, v), textcoords="offset points",
                    xytext=(0, -14 if creux else 7), ha="center", fontsize=8, color=TEXTE_2,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    droite = s.index.max() + 0.3
    ax.axhline(i1, color=GRIS, linestyle="--", linewidth=1)
    ax.text(droite, i1, f"référence {fr(i1)} %", color=TEXTE_2, fontsize=8, va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.axhline(CIBLE, color=MISE_EN_AVANT, linestyle="--", linewidth=1)
    ax.text(droite, CIBLE, f"cible {fr(CIBLE)} %", color=MISE_EN_AVANT, fontsize=8, va="center",
            bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.set_xlim(s.index.min() - 0.5, s.index.max() + 2.2)
    ax.set_ylim(35, 72)
    ax.set_ylabel("I1 (%)", color=TEXTE_2)
    ax.set_xticks(list(s.index))
    st.pyplot(fig)
    st.markdown(
        f"Chaque été, la liste est faite sur les 10 années d'avant. L'objectif vise "
        f"**+{fr(CIBLE - i1)} points**, moins que la variation habituelle ({fr(bruit)} points) : "
        "**un seul été ne pourra pas prouver qu'il est atteint.**")

    gauche, droite = st.columns(2)
    with gauche:
        cumul = c["par_commune"].cumsum() / c["par_commune"].sum()
        st.subheader(f"{int((cumul < 0.5).sum()) + 1} communes font la moitié des feux de l'été")
        top = c["par_commune"].head(25)
        fig, ax = commun.figure(hauteur=6, largeur=5)
        couleurs = [SERIE if code in set(c["liste"]) else GRIS for code in top.index]
        ax.barh([c["noms"][code] for code in top.index][::-1], top.values[::-1],
                color=couleurs[::-1])
        ax.grid(axis="x", color=commun.GRILLE)
        ax.grid(axis="y", visible=False)
        ax.set_xlabel("Feux d'été, 2006-2025", color=TEXTE_2)
        st.pyplot(fig)
        st.caption("En vert : les 20 communes de la liste de référence (classement 2014-2023). "
                   "En gris : hors liste.")
    with droite:
        st.subheader("Mais les grands feux partent souvent ailleurs")
        fig, ax = commun.figure(hauteur=6, largeur=5)
        ax.bar(s.index, s["i2"], color=[GRIS if ha < 20 else SERIE for ha in s["ha"]])
        for annee, r in s.iterrows():
            ax.annotate(f"{fr(r['ha'], 0)} ha", (annee, r["i2"]), textcoords="offset points",
                        xytext=(0, 4), ha="center", fontsize=7, color=TEXTE_2)
        ax.set_ylim(0, 105)
        ax.set_ylabel("I2 : part des hectares de l'été dans la liste (%)", color=TEXTE_2)
        ax.set_xticks(list(s.index))
        ax.tick_params(axis="x", rotation=45)
        st.pyplot(fig)
        st.caption("Au-dessus de chaque barre : surface brûlée de l'été. En gris : sous le "
                   "plancher de 20 ha, non lu. Seuil d'alerte de I2 : non estimable.")

    st.subheader("Comment saura-t-on si la surveillance a marché ? (plan d'attribution)")
    fig, ax = commun.figure()
    ax.plot(s.index, s["dans"], color=SERIE, marker="o", linewidth=2, label="dans la liste")
    ax.plot(s.index, s["hors"], color=GRIS, marker="o", linewidth=2,
            label="hors liste (groupe de comparaison)")
    ax.set_ylabel("Feux d'été", color=TEXTE_2)
    ax.set_xticks(list(s.index))
    ax.legend(frameon=False, fontsize=9)
    st.pyplot(fig)
    st.markdown(
        f"Les deux groupes varient dans le même sens d'un été à l'autre : ce sont des "
        f"communes comparables. **Effet attribuable = évolution dans la liste moins évolution "
        f"hors liste.** Sans aucune action, cet écart a déjà atteint "
        f"**{fr(ecart.abs().max())} points** ({int(ecart.abs().idxmax())}) : on ne conclura "
        "qu'au-delà, sinon « pas de conclusion », ce qui ne veut pas dire « pas d'effet ».")

    with st.expander("Les 20 communes : liste de référence et liste proposée pour 2027"):
        col1, col2 = st.columns(2)
        col1.markdown(f"**Référence** (classement {min(ANNEES_CLASSEMENT)}-{max(ANNEES_CLASSEMENT)})")
        col1.write(", ".join(c["noms"][code] for code in c["liste"]))
        col2.markdown(f"**Proposée pour 2027** (classement {c['derniere'] - 9}-{c['derniere']}, "
                      "à valider avec le SDIS 2A)")
        col2.write(", ".join(c["noms"][code] for code in c["liste_2027"]))

    with st.expander("Limites"):
        st.markdown(
            "- Si les patrouilles évitent des feux dans la liste, I1 baisse alors que l'action a marché.\n"
            "- Le lieu s'arrête à la commune : une grande commune n'est pas couverte en entier.\n"
            "- Depuis 2024, plusieurs feux d'une même commune partent à la même minute (règle R1) : "
            "compté en alertes distinctes, I1 est plus bas (`docs/qualite/regles-et-rapport-qualite.md`).\n"
            "- Le choix de 20 communes est provisoire : il dépend du budget du SDIS 2A.")
    commun.legende_source()
