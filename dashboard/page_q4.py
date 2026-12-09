"""Page Q4 du tableau de bord (Saran Diabagate) : le 2A ressemble-t-il aux autres départements ?

Chiffres refaits avec les règles de src/analyse_comparaison.py
(kpi/fiche-indicateurs-saran-diabagate.md, section 12 de kpi/03_attribution.md).
"""

import pandas as pd
import streamlit as st

import commun
from commun import GRIS, SERIE, TEXTE_2, fr

MEDITERRANEE = ["04", "05", "06", "07", "11", "13", "26", "30", "34", "48", "66", "83", "84"]


@st.cache_data
def calculs():
    chemin = commun.RAW / "bdiff_france_2024_2025.csv"
    with open(chemin, encoding="utf-8-sig") as f:
        ligne = next(i for i, t in enumerate(f) if t.startswith("Année"))
    b = pd.read_csv(chemin, sep=";", skiprows=ligne, encoding="utf-8-sig",
                    dtype={"Département": str}, low_memory=False)
    b["dep"] = b["Département"].str.zfill(2)
    b["jour"] = pd.to_datetime(b["Date de première alerte"]).dt.normalize()
    m = commun.bulletins()
    m = m[m["jour"].dt.year.isin([2024, 2025])][["dep", "jour", "n1"]]
    feux = b.groupby(["dep", "jour"]).size().rename("feux").reset_index()
    x = m.merge(feux, on=["dep", "jour"], how="left").fillna({"feux": 0})
    groupes = {"Corse-du-Sud": x[x["dep"] == "2A"], "Haute-Corse": x[x["dep"] == "2B"],
               "13 dép. méditerranéens": x[x["dep"].isin(MEDITERRANEE)],
               "94 autres départements": x[~x["dep"].isin(["2A", "2B"])]}
    lignes = []
    for nom, g in groupes.items():
        for n in (1, 2, 3):
            s = g[g["n1"] == n]
            k = int((s["feux"] > 0).sum())
            lignes.append({"groupe": nom, "niveau": n, "jours": len(s), "avec_feu": k,
                           "part": 100 * k / len(s) if len(s) else float("nan")})
    return pd.DataFrame(lignes)


def afficher():
    t = calculs()
    part = t.set_index(["groupe", "niveau"])["part"]
    commun.entete(
        "Q4 · Le lien entre l'indice et les feux est-il le même ailleurs qu'en Corse-du-Sud ?",
        "**Réponse :** à même niveau d'indice, la Corse-du-Sud a plus de jours avec feu que les autres "
        "départements, et l'écart dépend de la référence choisie. **Décision :** on choisit une "
        "base de référence avant le 1er juin 2027 et on vérifie en octobre 2027 que le 2A reste à moins de "
        "[y points] de cette base.",
        "Saran Diabagate")

    k1, k2, k3, k4 = st.columns(4)
    for col, n in ((k1, 1), (k2, 2)):
        ecart = part[("Corse-du-Sud", n)] - part[("94 autres départements", n)]
        col.metric(f"Écart du 2A au niveau {n}", f"{'+' if ecart > 0 else ''}{fr(ecart)} points")
        col.caption(f"{fr(part[('Corse-du-Sud', n)])} % des jours avec feu en 2A, "
                    f"{fr(part[('94 autres départements', n)])} % dans les 94 autres")
    e2b = part[("Corse-du-Sud", 2)] - part[("Haute-Corse", 2)]
    k3.metric("Écart avec la Haute-Corse (niveau 2)", f"{'+' if e2b > 0 else ''}{fr(e2b)} points")
    k3.caption("l'intervalle à 95 % contient zéro : écart incertain (fiche Q4)")
    jours1 = int(t[(t["groupe"] == "Corse-du-Sud") & (t["niveau"] == 1)]["jours"].iloc[0])
    k4.metric("Jours du 2A au niveau 1", fr(jours1, 0))
    k4.caption("sous le plancher de 30 jours par saison en 2025 : niveau 1 non interprété")

    st.subheader("À même niveau d'indice, la Corse-du-Sud a plus de jours avec feu")
    fig, ax = commun.figure(hauteur=4.2)
    noms = list(dict.fromkeys(t["groupe"]))
    largeur = 0.2
    teintes = [commun.MISE_EN_AVANT, SERIE, GRIS, commun.CLAIR]
    for i, nom in enumerate(noms):
        g = t[t["groupe"] == nom]
        pos = [n - 1 + (i - 1.5) * largeur for n in g["niveau"]]
        ax.bar(pos, g["part"], width=largeur, color=teintes[i], label=nom,
               edgecolor=GRIS if i == 3 else "none", linewidth=0.8)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["niveau 1", "niveau 2", "niveau 3"])
    ax.set_ylabel("Jours avec au moins un feu (%)", color=TEXTE_2)
    ax.legend(frameon=False, fontsize=8)
    st.pyplot(fig)
    st.caption("Étés 2024 et 2025, jours du 4 juin au 1er octobre, export national de la BDIFF. "
               "Liste des 13 départements méditerranéens choisie par le groupe, sans source officielle. "
               "Niveau 3 : trop peu de jours en Corse pour comparer.")
    st.markdown(
        "Le seuil de la Corse-du-Sud se lit donc sur ses propres données, ou sur une base dont on "
        "connaît l'écart. En 2027, si l'écart bouge au-delà de la tolérance, on réexamine la base, "
        "**sans conclure trop vite** : avec deux saisons, le seuil d'alerte n'est pas encore estimable.")
    with st.expander("Limites"):
        st.markdown(
            "- Deux saisons seulement (2024 et 2025) : une seule variation observée.\n"
            "- Les départements ne saisissent pas tous les petits feux de la même façon dans la BDIFF.\n"
            "- La tolérance [y points] reste à fixer avec le SDIS 2A.")
    commun.legende_source()
