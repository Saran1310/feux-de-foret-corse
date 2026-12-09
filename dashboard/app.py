"""Tableau de bord du projet, pour la soutenance du 11 décembre 2026.

Une page de synthèse, puis une page par question (Q1 à Q4). Chaque membre
écrit sa page dans son propre fichier (dashboard/page_q1.py ... page_q4.py) :
les pull requests ne se touchent pas.

Toutes les valeurs sont recalculées à partir de la couche bronze (data/raw),
avec les mêmes fonctions que les scripts de src/ : aucun chiffre n'est écrit
à la main.

Lancement, depuis la racine du dépôt :

    pip install -r requirements.txt
    streamlit run dashboard/app.py
"""

import sys
from pathlib import Path

import streamlit as st

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import commun  # noqa: E402
import page_q1  # noqa: E402
import page_q2  # noqa: E402
import page_q3  # noqa: E402
import page_q4  # noqa: E402

st.set_page_config(page_title="Feux de forêt en Corse-du-Sud", layout="wide")

PAGES = {
    "Synthèse": commun.page_synthese,
    "Q1 · Où partent les feux ?": page_q1.afficher,
    "Q2 · Q2 (Arouna)": page_q2.afficher,
    "Q3 · Q3 (Biolohf)": page_q3.afficher,
    "Q4 · Q4 (Saran)": page_q4.afficher,
}

st.sidebar.title("Feux de forêt · SDIS 2A")
choix = st.sidebar.radio("Page", list(PAGES))
st.sidebar.caption(commun.SOURCE)
PAGES[choix]()
