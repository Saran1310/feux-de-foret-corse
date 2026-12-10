"""Page Q2 du tableau de bord (Arouna Touré) : à chaque niveau, quelle part des jours a un feu ?

Chiffres refaits avec les règles de src/calcul_diagnostic.py et de
src/indicateurs_q2.py (kpi/fiche-indicateurs-arouna-toure.md, section 10 de
kpi/03_attribution.md).
"""

import streamlit as st
from matplotlib.ticker import MaxNLocator

import commun
from commun import GRIS, MISE_EN_AVANT, SERIE, TEXTE_2, fr

SEUIL = 3      # règle de départ : niveau_j1 >= 3
CIBLE_I1 = 33.0  # objectif provisoire 2027


@st.cache_data
def calculs():
    j = commun.jours("2A")
    par_niveau = j.groupby("n1").agg(jours=("feux", "size"), avec_feu=("feux", lambda f: int((f > 0).sum())))
    decl = j[j["n1"] >= SEUIL]
    sans_feu = int((decl["feux"] == 0).sum())
    feux_hors = int(j.loc[j["n1"] < SEUIL, "feux"].sum())
    b = commun.bulletins()
    b2a = b[(b["dep"] == "2A") & (b["jour"].dt.month * 100 + b["jour"].dt.day).between(604, 1001)]
    decl_saison = b2a[b2a["n1"] >= SEUIL].groupby(b2a["jour"].dt.year).size()
    df = commun.feux_2a()
    jours_feu = df[(df["date"].dt.month * 100 + df["date"].dt.day).between(604, 1001)]
    part_an = jours_feu.groupby("Année")["date"].apply(lambda d: d.dt.normalize().nunique()) / 120 * 100
    return {"par_niveau": par_niveau, "n_decl": len(decl), "sans_feu": sans_feu,
            "feux_hors": feux_hors, "feux": int(j["feux"].sum()), "decl_saison": decl_saison,
            "part_an": part_an}


def afficher():
    c = calculs()
    i1 = 100 * c["sans_feu"] / c["n_decl"]
    lo, hi = commun.wilson(c["sans_feu"], c["n_decl"])
    commun.entete(
        "Q2 · À chaque niveau de la Météo des forêts, quelle part des jours a au moins un feu ?",
        "**Réponse :** plus le niveau monte, plus les jours avec feu sont fréquents, mais le niveau 3 "
        "seul se trompe encore souvent. **Décision proposée :** déclencher au niveau 3, avec un critère "
        "en plus (vent ou sécheresse) à fixer avec le SDIS 2A, règle figée avant le 1er juin 2027.",
        "Arouna Touré")

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("I1 · jours déclenchés sans aucun feu", f"{fr(i1)} %")
    k1.caption(f"{c['sans_feu']} jours sur {c['n_decl']} (niveau {SEUIL} ou plus, étés 2024-2025)")
    k2.metric("Cible 2027 (provisoire)", f"{fr(CIBLE_I1)} %", f"{fr(CIBLE_I1 - i1)} points", delta_color="off")
    k2.caption(f"un écart d'environ {fr((i1 - CIBLE_I1) / 100 * c['n_decl'])} jour sur {c['n_decl']}")
    k3.metric("I2 · feux hors des jours déclenchés", f"{fr(100 * c['feux_hors'] / c['feux'])} %")
    k3.caption(f"{c['feux_hors']} feux sur {c['feux']} (garde-fou)")
    k4.metric("Précision de I1", f"{fr(lo, 0)} à {fr(hi, 0)} %")
    k4.caption(f"intervalle à 95 % : {c['n_decl']} jours seulement")

    st.subheader("Plus le niveau monte, plus il y a de jours avec feu, mais jamais à coup sûr")
    p = c["par_niveau"]
    fig, ax = commun.figure()
    parts = 100 * p["avec_feu"] / p["jours"]
    bornes = [commun.wilson(r.avec_feu, r.jours) for r in p.itertuples()]
    ax.bar([f"niveau {n}" for n in p.index], parts,
           color=[MISE_EN_AVANT if n >= SEUIL else SERIE for n in p.index], width=0.55)
    ax.errorbar(range(len(p)), parts, yerr=[[v - b[0] for v, b in zip(parts, bornes)],
                                            [b[1] - v for v, b in zip(parts, bornes)]],
                fmt="none", ecolor=TEXTE_2, capsize=4, linewidth=1)
    for i, (n, r) in enumerate(p.iterrows()):
        ax.annotate(f"{fr(parts[n])} %\n{r['avec_feu']} j. sur {r['jours']}", (i, bornes[i][1]),
                    textcoords="offset points", xytext=(0, 4), ha="center", fontsize=8, color=TEXTE_2,
                    bbox=dict(facecolor="white", edgecolor="none", pad=1), zorder=4)
    tous = 100 * p["avec_feu"].sum() / p["jours"].sum()
    ax.axhline(tous, color=GRIS, linestyle="--", linewidth=1.2, zorder=0)
    ax.annotate(f"tous niveaux\n{fr(tous)} %", (1.5, tous), textcoords="offset points",
                xytext=(0, 3), ha="center", va="bottom", fontsize=8, color=TEXTE_2)
    ax.set_ylabel("Jours avec au moins un feu (%)", color=TEXTE_2)
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    st.caption("Étés 2024 et 2025, Corse-du-Sud, jours du 4 juin au 1er octobre. En vert profond : "
               "le niveau de déclenchement. Trait noir : intervalle à 95 %. Pointillé : part de tous "
               "les jours de la fenêtre. Le niveau 4 n'a jamais été annoncé.")

    gauche, droite = st.columns(2)
    with gauche:
        st.subheader("Le nombre de jours déclenchés change beaucoup d'un été à l'autre")
        d = c["decl_saison"]
        fig, ax = commun.figure(hauteur=4, largeur=5)
        ax.bar(d.index.astype(str), d.values, color=SERIE, width=0.5)
        for x, v in zip(d.index.astype(str), d.values):
            ax.annotate(f"{v} jours", (x, v), textcoords="offset points", xytext=(0, 4), ha="center",
                        fontsize=9, color=TEXTE_2)
        ax.set_ylabel(f"Jours au niveau {SEUIL} ou plus", color=TEXTE_2)
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        st.pyplot(fig)
        st.caption("2026 : Météo des forêts seule, les feux de 2026 ne sont pas encore publiés (D-009).")
    with droite:
        st.subheader("Les jours d'été avec feu deviennent plus rares")
        a = c["part_an"]
        fig, ax = commun.figure(hauteur=4, largeur=5)
        ax.plot(a.index, a.values, color=SERIE, marker="o", markersize=4, linewidth=1.5)
        for debut in range(int(a.index.min()), int(a.index.max()) + 1, 5):
            bloc = a.loc[debut:debut + 4]
            ax.hlines(bloc.mean(), debut - 0.3, debut + 4.3, colors=MISE_EN_AVANT,
                      linestyles="--", linewidth=1.3)
            ax.annotate(f"{fr(bloc.mean(), 0)} %", (debut + 2, bloc.mean()),
                        textcoords="offset points", xytext=(0, 5), ha="center",
                        fontsize=8, color=MISE_EN_AVANT, fontweight="bold",
                        bbox=dict(facecolor="white", edgecolor="none", pad=1, alpha=0.85))
        ax.set_ylabel("Jours de la fenêtre avec feu (%)", color=TEXTE_2)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_ylim(0, 100)
        st.pyplot(fig)
        st.caption("Part des 120 jours du 4 juin au 1er octobre avec au moins un feu, BDIFF 2006-2025. "
                   "Pointillés : moyenne de chaque bloc de cinq étés. À règle égale, moins de jours "
                   "avec feu font monter I1 : la tendance joue contre l'objectif.")

    st.subheader("Comment saura-t-on si la nouvelle règle marche ?")
    st.markdown(
        "Sur les **mêmes jours de 2027**, on compare la nouvelle règle (niveau 3 + critère) à l'ancienne "
        "(niveau 3 seul) : même météo, mêmes feux, seule la règle change. La Haute-Corse sert de repère. "
        "Avec 3 à 18 jours de déclenchement par été, un seul été ne suffit pas : on cumule les saisons.")
    with st.expander("Limites"):
        st.markdown(
            "- Un jour déclenché sans feu peut être un feu évité grâce au dispositif, pas une fausse alerte.\n"
            "- Le seuil appliqué aujourd'hui par le SDIS 2A n'est pas connu.\n"
            "- Le critère ajouté au niveau 3 (vent, sécheresse) reste à définir avec le SDIS 2A.")
    commun.legende_source()
