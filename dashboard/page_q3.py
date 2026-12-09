"""Page Q3 du tableau de bord (Biolohf Tchatchoua) : combien de jours coûte chaque seuil ?

Chiffres refaits avec les règles de src/calcul_diagnostic.py et de
src/calcul_s3_q3.py (kpi/fiche-indicateurs-biolohf-tchatchoua.md, section 11
de kpi/03_attribution.md).
"""

import streamlit as st

import commun
from commun import GRIS, MISE_EN_AVANT, SERIE, TEXTE_2, fr

COUVERTURE_VISEE = 80.0   # [80 %], provisoire
PLAFOND_JOURS = 92        # [92] jours par été, provisoire


@st.cache_data
def calculs():
    j = commun.jours("2A")
    saisons = j["jour"].dt.year.nunique()
    lignes = []
    for seuil in (1, 2, 3, 4):
        decl = j[j["n1"] >= seuil]
        lignes.append({"seuil": seuil, "jours_ete": len(decl) / saisons,
                       "couverture": 100 * decl["feux"].sum() / j["feux"].sum()})
    n2 = j[j["n1"] >= 2]
    par_ete = (100 * n2.groupby(n2["jour"].dt.year)["feux"].sum() / j.groupby(j["jour"].dt.year)["feux"].sum())
    return {"seuils": lignes, "par_ete_n2": par_ete, "feux": int(j["feux"].sum()), "saisons": saisons}


def afficher():
    c = calculs()
    s2 = next(r for r in c["seuils"] if r["seuil"] == 2)
    s3 = next(r for r in c["seuils"] if r["seuil"] == 3)
    commun.entete(
        "Q3 · Combien de jours par été chaque seuil déclencherait-il, et quelle part des feux couvrirait-il ?",
        "**Réponse :** il faut choisir entre couvrir les feux et tenir le budget. Le niveau 2 couvre "
        "presque tous les feux mais déclenche environ un jour sur deux ; le niveau 3 coûte peu mais laisse "
        "passer presque tous les feux. **Décision :** le seuil qui couvre au moins [80 %] des feux sans "
        "dépasser [92] jours par été (valeurs provisoires, à fixer avec le SDIS 2A).",
        "Biolohf Tchatchoua")

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Niveau 2 ou plus · feux couverts", f"{fr(s2['couverture'])} %")
    k1.caption(f"{fr(s2['jours_ete'])} jours déclenchés par été")
    k2.metric("Niveau 3 ou plus · feux couverts", f"{fr(s3['couverture'])} %")
    k2.caption(f"{fr(s3['jours_ete'])} jours déclenchés par été")
    k3.metric("Objectif (provisoire)", f"≥ {fr(COUVERTURE_VISEE, 0)} % des feux")
    k3.caption(f"au plus {PLAFOND_JOURS} jours par été")
    k4.metric("Feux des étés 2024-2025", fr(c["feux"], 0))
    k4.caption("jours du 4 juin au 1er octobre, 120 jours par été")

    st.subheader("Chaque seuil est un compromis entre feux couverts et jours de dispositif")
    fig, ax = commun.figure(hauteur=4.2)
    for r in c["seuils"]:
        ok = r["couverture"] >= COUVERTURE_VISEE and r["jours_ete"] <= PLAFOND_JOURS
        ax.scatter(r["jours_ete"], r["couverture"], s=120, color=MISE_EN_AVANT if ok else SERIE, zorder=3)
        ax.annotate(f"niveau {r['seuil']} ou plus\n{fr(r['jours_ete'])} j., {fr(r['couverture'])} %",
                    (r["jours_ete"], r["couverture"]), textcoords="offset points",
                    xytext=(10, 8 if r["seuil"] == 3 else -12 if r["seuil"] == 4 else -4),
                    fontsize=8, color=TEXTE_2)
    ax.axhline(COUVERTURE_VISEE, color=GRIS, linestyle="--", linewidth=1)
    ax.axvline(PLAFOND_JOURS, color=GRIS, linestyle="--", linewidth=1)
    ax.text(2, COUVERTURE_VISEE + 2, f"[{fr(COUVERTURE_VISEE, 0)} %] des feux", fontsize=8, color=TEXTE_2)
    ax.text(PLAFOND_JOURS + 1, 45, f"[{PLAFOND_JOURS}] jours", fontsize=8, color=TEXTE_2)
    ax.set_xlim(-5, 140)
    ax.set_ylim(-5, 110)
    ax.set_xlabel("Jours de dispositif renforcé par été (coût)", color=TEXTE_2)
    ax.set_ylabel("Feux couverts (%)", color=TEXTE_2)
    st.pyplot(fig)
    st.caption("En vert profond : le seuil qui respecte les deux bornes provisoires. Le niveau 4 n'a jamais "
               "été annoncé en 2024-2025. Couverture du niveau 2 selon l'été : "
               + " puis ".join(f"{fr(v)} % en {a}" for a, v in c["par_ete_n2"].items()) + ".")
    st.markdown(
        f"Le niveau 2 tient tout juste dans le plafond ({fr(s2['jours_ete'])} jours pour {PLAFOND_JOURS}) : "
        "**si le budget est plus serré, on peut limiter le renfort aux 20 communes prioritaires de la Q1.**")

    with st.expander("Limites"):
        st.markdown(
            "- Deux étés seulement : le bruit et le seuil d'alerte ne sont pas estimables.\n"
            "- Les bornes [80 %] et [92] jours sont provisoires : le coût d'un jour de dispositif n'est pas connu.\n"
            "- Un jour déclenché couvre tout le département : il ne dit pas où placer le dispositif (Q1).")
    commun.legende_source()
