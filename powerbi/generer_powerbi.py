"""Projet Power BI du groupe : les donnees de l'entrepot et les indicateurs Q1 a Q4.

Usage, depuis la racine du depot :
    python src/pipeline.py               # construit data/processed/entrepot.duckdb
    python powerbi/generer_powerbi.py    # exporte les donnees et regenere le projet
puis ouvrir powerbi/Feux.pbip dans Power BI Desktop et cliquer sur Actualiser.

Les donnees sont exportees en Parquet dans data/processed/powerbi/ (non versionne,
D-015). Le projet (modele model.bim + rapport PBIR) est ecrit dans powerbi/, avec
le chemin absolu des donnees de cette machine : relancer le script sur chaque poste.

Les indicateurs reprennent les fiches de kpi/ :
- Q1 (Ahmed Philippe) : serie ete par ete calculee par src/objectif_q1.py, et
  liste des 20 communes prioritaires (classement 2014-2023) ;
- Q2 (Arouna Toure) : jours de declenchement au niveau 3, 2A, fenetre 4 juin - 1er octobre ;
- Q3 (Biolohf Tchatchoua) : meme fenetre, seuil au niveau 2 ;
- Q4 (Saran Diabagate) : 2A compare aux 94 autres departements (BDIFF France 2024-2025),
  meme jointure que src/analyse_comparaison.py.
Regle D-017 : aucun visuel ne croise la cause d'un feu et sa commune.
"""
import json
import shutil
import sys
from pathlib import Path

import duckdb
import pandas as pd

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
DONNEES = RACINE / "data/processed/powerbi"
sys.path.insert(0, str(RACINE / "src"))
import objectif_q1  # noqa: E402

# ---------------------------------------------------------------- 1. export des donnees
DONNEES.mkdir(parents=True, exist_ok=True)
for f in DONNEES.glob("*.parquet"):
    f.unlink()
con = duckdb.connect(str(RACINE / "data/processed/entrepot.duckdb"), read_only=True)

# Q1 : listes de 20 communes (memes fonctions que src/objectif_q1.py)
bdiff_2a = objectif_q1.lire_bdiff(RACINE / "data/raw/bdiff_2A_2006_2025.csv")
liste_ref = list(objectif_q1.classement(bdiff_2a, objectif_q1.ANNEES_CLASSEMENT)
                 .index[:objectif_q1.TAILLE_LISTE])
derniere = int(bdiff_2a["Année"].max())
liste_2027 = list(objectif_q1.classement(bdiff_2a, range(derniere - 9, derniere + 1))
                  .index[:objectif_q1.TAILLE_LISTE])
listes = pd.DataFrame({"code_insee": sorted(set(liste_ref) | set(liste_2027))})
listes["liste_reference"] = listes.code_insee.isin(liste_ref)
listes["liste_2027"] = listes.code_insee.isin(liste_2027)
con.register("listes", listes)

serie = objectif_q1.serie_ete(bdiff_2a, bdiff_2a[bdiff_2a["ete"]]).reset_index()
serie["i1"] /= 100
serie["i2"] /= 100
serie["var_i1"] = serie["i1"].diff()
serie["ha_dans"] = serie["i2"].fillna(0) * serie["ha"]
con.register("serie", serie[["annee", "feux", "dans", "hors", "i1", "i2", "ha", "var_i1", "ha_dans"]])

# Q4 : feux de tous les departements, par jour (meme lecture que src/analyse_comparaison.py)
chemin = RACINE / "data/raw/bdiff_france_2024_2025.csv"
with open(chemin, encoding="utf-8-sig") as f:
    entete = next(i for i, t in enumerate(f) if t.startswith("Année"))
fr = pd.read_csv(chemin, sep=";", skiprows=entete, encoding="utf-8-sig",
                 dtype={"Département": str}, low_memory=False)
fr["departement"] = fr["Département"].str.zfill(2)
fr["id_date"] = pd.to_datetime(fr["Date de première alerte"]).dt.strftime("%Y%m%d").astype(int)
feux_fr = fr.groupby(["departement", "id_date"]).size().rename("nb_feux").reset_index()
con.register("feux_fr", feux_fr)

# Libelles officiels de la Meteo des forets (docs/glossaire.md) : 1 vert, 2 jaune, 3 orange, 4 rouge
NIVEAU = """CASE {c} WHEN 1 THEN '1 - faible' WHEN 2 THEN '2 - modéré'
             WHEN 3 THEN '3 - élevé' ELSE '4 - très élevé' END"""
FENETRE = "(month(dd.date) * 100 + day(dd.date)) BETWEEN 604 AND 1001"  # comme src/indicateurs_q2.py
req = {
    "fait_feu": """SELECT id_feu, id_date, code_insee, departement, date_alerte, heure_alerte,
        surface_parcourue_ha, surface_foret_ha, surface_maquis_garrigues_ha,
        CASE classe_surface WHEN 'moins de 1 ha' THEN '1 - moins de 1 ha'
             WHEN '1 a 10 ha' THEN '2 - 1 à 10 ha' WHEN '10 a 50 ha' THEN '3 - 10 à 50 ha'
             WHEN 'plus de 50 ha' THEN '4 - plus de 50 ha' ELSE classe_surface END AS classe_surface,
        CASE WHEN cause IS NULL OR cause = 'Non renseignee' THEN 'Non renseignée' ELSE cause END AS cause
        FROM gold.fait_feu""",
    "danger_jour": f"""SELECT d.id_date, d.departement, d.niveau_j1,
        {NIVEAU.format(c='d.niveau_j1')} AS libelle_niveau,
        (SELECT count(*) FROM gold.fait_feu f WHERE f.id_date = d.id_date
            AND f.departement = d.departement) AS nb_feux
        FROM gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)
        WHERE d.departement IN ('2A', '2B') AND dd.annee IN (2024, 2025) AND {FENETRE}""",
    "dim_date": """SELECT id_date, CAST(date AS TIMESTAMP) AS date, annee, mois,
        CASE nom_mois WHEN 'fevrier' THEN 'février' WHEN 'aout' THEN 'août' WHEN 'decembre' THEN 'décembre'
             ELSE nom_mois END AS nom_mois,
        jour_semaine, ete_juin_septembre,
        CAST(2006 + 5 * ((annee - 2006) // 5) AS VARCHAR) || '-'
            || CAST(2010 + 5 * ((annee - 2006) // 5) AS VARCHAR) AS bloc_5_ans
        FROM gold.dim_date""",
    "dim_commune": """SELECT c.code_insee, c.nom_commune, c.departement AS dep_commune,
        coalesce(l.liste_reference, false) AS liste_reference,
        coalesce(l.liste_2027, false) AS liste_2027,
        CASE WHEN l.liste_reference THEN 'Liste prioritaire (20 communes)'
             ELSE 'Pas dans la liste' END AS statut_liste
        FROM gold.dim_commune c LEFT JOIN listes l USING (code_insee)""",
    "dim_departement": "SELECT departement, nom_departement FROM gold.dim_departement WHERE corse",
    "q1_serie": "SELECT * FROM serie",
    "q4_jours": f"""SELECT d.departement, dd.annee, d.niveau_j1,
        {NIVEAU.format(c='d.niveau_j1')} AS libelle_niveau,
        CASE d.departement WHEN '2A' THEN '1 - Corse-du-Sud (2A)'
             WHEN '2B' THEN '2 - Haute-Corse (2B)' ELSE '3 - Autres départements' END AS groupe,
        coalesce(f.nb_feux, 0) AS nb_feux
        FROM gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)
        LEFT JOIN feux_fr f ON f.departement = d.departement AND f.id_date = d.id_date
        WHERE dd.annee IN (2024, 2025)""",
    "seuil": "SELECT range::BIGINT AS seuil, 'Dès le niveau ' || range AS libelle_seuil FROM range(1, 5)",
    # une ligne par annee : le filtre Annee agit sur toutes les tables (feux, niveaux, Q1, Q4)
    "annee": "SELECT DISTINCT annee FROM gold.dim_date ORDER BY annee",
    "carte_dep": f"SELECT departement, nom, trace FROM read_csv('{(ICI / 'geo' / 'departements_svg.csv').as_posix()}', "
                 "header = true, all_varchar = true)",
}


# Controles de qualite (cours S3 : six dimensions, une regle = un test avec un seuil et une decision)
def val(sql):
    return con.execute(sql).fetchall()[0][0]


J = "gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)"
FF = "gold.fait_feu f JOIN gold.dim_date dd USING (id_date)"
n_jours_corse = val(f"SELECT count(*) FROM {J} WHERE d.departement IN ('2A','2B') AND dd.annee IN (2024,2025) AND {FENETRE}")
n_q4 = val(f"SELECT count(*) FROM {J} WHERE dd.annee IN (2024,2025)")
n_dep = val(f"SELECT count(DISTINCT d.departement) FROM {J} WHERE dd.annee IN (2024,2025)")
hors_dom = val("SELECT count(*) FROM gold.fait_danger_jour WHERE niveau_j1 IS NULL OR niveau_j1 NOT BETWEEN 1 AND 4")
decal = val("SELECT count(*) FROM gold.fait_danger_jour WHERE datediff('day', jour_publication, "
            "strptime(CAST(id_date AS VARCHAR), '%Y%m%d')) <> 1")
doublons_niv = val("SELECT count(*) FROM (SELECT id_date, departement FROM gold.fait_danger_jour GROUP BY ALL HAVING count(*) > 1)")
feux_2a = val(f"SELECT count(*) FROM {FF} WHERE f.departement = '2A' AND dd.annee IN (2024,2025)")
feux_fen = val(f"SELECT count(*) FROM {FF} WHERE f.departement = '2A' AND dd.annee IN (2024,2025) AND {FENETRE}")
fr_2a = int((fr["departement"] == "2A").sum())
doublons_feu = val("SELECT count(*) - count(DISTINCT id_feu) FROM gold.fait_feu")
simult = val(f"SELECT count(*) - count(DISTINCT (f.code_insee, f.date_alerte)) FROM {FF} "
             f"WHERE f.departement = '2A' AND dd.annee IN (2024,2025) AND {FENETRE}")
surf_ko = val("SELECT count(*) FROM gold.fait_feu WHERE surface_parcourue_ha IS NULL OR surface_parcourue_ha <= 0 "
              "OR surface_parcourue_ha > 10000")
surf_max = val("SELECT max(surface_parcourue_ha) FROM gold.fait_feu")
cause_nr = val("SELECT 100 * avg(CASE WHEN cause IS NULL OR NOT cause_renseignee THEN 1 ELSE 0 END) FROM gold.fait_feu")
derniere_mdf = val("SELECT max(dd.annee) FROM gold.fait_danger_jour d JOIN gold.dim_date dd USING (id_date)")
derniere_feu = val(f"SELECT max(dd.annee) FROM {FF}")
ok = lambda b: "Réussi" if b else "Alerte"
controles = pd.DataFrame([
    (1, "Complétude (période)", "Météo des forêts : 120 jours par saison et par département corse dans la fenêtre",
     f"{n_jours_corse} jours sur 480 attendus", ok(n_jours_corse == 480), "Bloquer si un jour manque"),
    (2, "Complétude (population)", "Q4 : les 96 départements ont 240 jours (2024-2025)",
     f"{n_dep} départements, {n_q4} jours-départements sur 23 040", ok(n_dep == 96 and n_q4 == 23040), "Bloquer"),
    (3, "Validité", "Niveau de danger (niveau_j1) entre 1 et 4",
     f"{hors_dom} valeur hors domaine", ok(hors_dom == 0), "Bloquer"),
    (4, "Cohérence", "Le jour visé est le lendemain de la publication (heure de Paris)",
     f"{decal} bulletin décalé", ok(decal == 0), "Bloquer : sinon les feux sont rattachés au mauvais niveau"),
    (5, "Unicité", "Un seul niveau par jour et par département",
     f"{doublons_niv} doublon", ok(doublons_niv == 0), "Bloquer"),
    (6, "Cohérence entre sources", "Feux du 2A en 2024-2025 : BDIFF départementale = BDIFF France",
     f"{feux_2a} et {fr_2a} feux", ok(feux_2a == fr_2a), "Alerter"),
    (7, "Complétude (périmètre des niveaux)", "Feux du 2A en 2024-2025 qui ont un niveau de danger",
     f"{feux_fen} feux sur {feux_2a} ({100 * feux_fen / feux_2a:.1f} %)".replace(".", ",") + f" ; {feux_2a - feux_fen} feux hors de la fenêtre "
     "du 4 juin au 1er octobre n'ont aucun niveau", "Alerte",
     "Tolérer : Q2 et Q3 se lisent sur la fenêtre seulement, pas sur l'année"),
    (8, "Unicité", "Feu identifié une seule fois (id_feu)", f"{doublons_feu} doublon", ok(doublons_feu == 0), "Bloquer"),
    (9, "Unicité (règle R1)", "Alertes simultanées : même commune, même minute (2A, fenêtre 2024-2025)",
     f"{simult} feux en trop sur {feux_fen} ; comptés une fois : Q3 I1 89,1 % au lieu de 89,9 %, "
     "Q2 I2 89,9 % au lieu de 90,6 %, Q2 I1 inchangé", "Alerte",
     "Tolérer et afficher : le SDIS 2A doit dire si une série compte pour un départ"),
    (10, "Exactitude (bornes)", "Surface parcourue entre 0 et 10 000 ha",
     f"{surf_ko} feu hors bornes ; plus grand feu {surf_max:,.0f} ha".replace(",", " "), ok(surf_ko == 0), "Alerter"),
    (11, "Complétude (valeurs)", "Cause du feu renseignée",
     f"{cause_nr:.1f} % des feux sans cause".replace(".", ","), "Alerte",
     "Tolérer : la répartition des causes ne se lit que sur les causes connues, jamais à la commune (D-017)"),
    (12, "Actualité", "Les feux et les niveaux couvrent les mêmes saisons",
     f"niveaux jusqu'en {derniere_mdf}, feux jusqu'en {derniere_feu}", "Alerte",
     f"Tolérer : la saison {derniere_mdf} est exclue tant que la BDIFF ne l'a pas publiée (D-009)"),
], columns=["ordre", "dimension", "regle", "resultat", "statut", "decision"])
con.register("controles_df", controles)
req["controles"] = "SELECT * FROM controles_df"
print(controles[["ordre", "statut", "resultat"]].to_string(index=False))

for nom, sql in req.items():
    con.execute(f"COPY ({sql}) TO '{(DONNEES / nom).as_posix()}.parquet' (FORMAT parquet)")
    print(f"{nom:16s} {con.execute(f'SELECT count(*) FROM ({sql})').fetchall()[0][0]:>6} lignes")
con.close()

# ---------------------------------------------------------------- 2. modele semantique
TABLES = {
    "fait_feu": [("id_feu", "string"), ("id_date", "int64"), ("code_insee", "string"),
                 ("departement", "string"), ("date_alerte", "dateTime"), ("heure_alerte", "int64"),
                 ("surface_parcourue_ha", "double"), ("surface_foret_ha", "double"),
                 ("surface_maquis_garrigues_ha", "double"), ("classe_surface", "string"),
                 ("cause", "string")],
    "danger_jour": [("id_date", "int64"), ("departement", "string"), ("niveau_j1", "int64"),
                    ("libelle_niveau", "string"), ("nb_feux", "int64")],
    "dim_date": [("id_date", "int64"), ("date", "dateTime"), ("annee", "int64"), ("mois", "int64"),
                 ("nom_mois", "string"), ("jour_semaine", "string"), ("ete_juin_septembre", "boolean"),
                 ("bloc_5_ans", "string")],
    "dim_commune": [("code_insee", "string"), ("nom_commune", "string"), ("dep_commune", "string"),
                    ("liste_reference", "boolean"), ("liste_2027", "boolean"),
                    ("statut_liste", "string")],
    "dim_departement": [("departement", "string"), ("nom_departement", "string")],
    "q1_serie": [("annee", "int64"), ("feux", "int64"), ("dans", "int64"), ("hors", "int64"),
                 ("i1", "double"), ("i2", "double"), ("ha", "double"), ("var_i1", "double"),
                 ("ha_dans", "double")],
    "annee": [("annee", "int64")],
    "carte_dep": [("departement", "string"), ("nom", "string"), ("trace", "string")],
    "q4_jours": [("departement", "string"), ("annee", "int64"), ("niveau_j1", "int64"),
                 ("libelle_niveau", "string"), ("groupe", "string"), ("nb_feux", "int64")],
    "seuil": [("seuil", "int64"), ("libelle_seuil", "string")],
    "controles": [("ordre", "int64"), ("dimension", "string"), ("regle", "string"), ("resultat", "string"),
                  ("statut", "string"), ("decision", "string")],
}
A2 = 'fait_feu[departement] = "2A"'
ETE_REF = "REMOVEFILTERS(annee), dim_date[ete_juin_septembre] = TRUE(), dim_date[annee] IN {2024, 2025}"
D2A = 'danger_jour[departement] = "2A"'
PCT, NB, HA = "0.0 %", "#,0", "#,0.0"
CARTE = 'VAR traces = CONCATENATEX(carte_dep, VAR p = [Part des jours avec feu au niveau 2] VAR c = IF(ISBLANK(p), "%23D9DED9", SWITCH(TRUE(), p < 0.1, "%23E5F2E0", p < 0.2, "%23B5DCA0", p < 0.3, "%2378BE6E", p < 0.4, "%23339A52", "%230B5E35")) RETURN "<path d=\'" & carte_dep[trace] & "\' fill=\'" & c & "\' stroke=\'white\' stroke-width=\'0.6\'/>", "") VAR corse = "<path d=\'" & LOOKUPVALUE(carte_dep[trace], carte_dep[departement], "2A") & "\' fill=\'none\' stroke=\'%23F59A3A\' stroke-width=\'2.5\'/>" RETURN "data:image/svg+xml;utf8,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 600 600\'>" & traces & corse & "<rect x=\'8\' y=\'340\' width=\'22\' height=\'20\' fill=\'%23E5F2E0\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'356\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>moins de 10 %25</text><rect x=\'8\' y=\'370\' width=\'22\' height=\'20\' fill=\'%23B5DCA0\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'386\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>10 à 20 %25</text><rect x=\'8\' y=\'400\' width=\'22\' height=\'20\' fill=\'%2378BE6E\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'416\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>20 à 30 %25</text><rect x=\'8\' y=\'430\' width=\'22\' height=\'20\' fill=\'%23339A52\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'446\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>30 à 40 %25</text><rect x=\'8\' y=\'460\' width=\'22\' height=\'20\' fill=\'%230B5E35\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'476\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>40 %25 et plus</text><rect x=\'8\' y=\'490\' width=\'22\' height=\'20\' fill=\'%23D9DED9\' stroke=\'%23666\' stroke-width=\'0.5\'/><text x=\'38\' y=\'506\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>non lu (moins de 30 jours)</text><rect x=\'8\' y=\'520\' width=\'22\' height=\'20\' fill=\'none\' stroke=\'%23F59A3A\' stroke-width=\'3\'/><text x=\'38\' y=\'536\' font-family=\'Segoe UI\' font-size=\'19\' fill=\'%231E2A23\'>Corse-du-Sud</text></svg>"'
TRAITS = 40  # points superposés qui dessinent le trait vertical de l'intervalle à 95 % (Q2)
MEASURES = {
    "fait_feu": [
        ("Nombre de feux", "COUNTROWS(fait_feu)", NB),
        ("Surface brûlée (ha)", "SUM(fait_feu[surface_parcourue_ha])", NB),
        ("Surface moyenne par feu (ha)", "DIVIDE([Surface brûlée (ha)], [Nombre de feux])", "#,0.00"),
        ("Feux par an", "DIVIDE([Nombre de feux], CALCULATE(DISTINCTCOUNT(dim_date[annee]), fait_feu))", NB),
        ("Feux d'été 2A", f"CALCULATE([Nombre de feux], dim_date[ete_juin_septembre] = TRUE(), {A2})", NB),
        ("Q1 Feux de l'été (2024-2025)", f"CALCULATE([Nombre de feux], {ETE_REF}, {A2})", NB),
        ("Q1 Feux dans la liste", "CALCULATE([Q1 Feux de l'été (2024-2025)], dim_commune[liste_reference] = TRUE())", NB),
        ("Q1 I1 part des feux dans la liste", "DIVIDE([Q1 Feux dans la liste], [Q1 Feux de l'été (2024-2025)])", PCT),
        ("Q1 I2 part des hectares dans la liste",
         f"DIVIDE(CALCULATE([Surface brûlée (ha)], {ETE_REF}, {A2}, dim_commune[liste_reference] = TRUE()), "
         f"CALCULATE([Surface brûlée (ha)], {ETE_REF}, {A2}))", PCT),
        ("Q1 Cible 2027", "0.60", PCT),
        ("Feux de l'année", "[Nombre de feux]", NB),
        ("Feux d'été par an de la période",
         "VAR b = MAX(dim_date[bloc_5_ans]) RETURN IF(ISBLANK([Nombre de feux]), BLANK(), "
         "CALCULATE([Feux d'été par an (moyenne)], REMOVEFILTERS(annee), REMOVEFILTERS(dim_date), dim_date[bloc_5_ans] = b))", NB),
        ("Hectares de l'année", "[Surface brûlée (ha)]", NB),
        ("Étiquette feux d'été de la période",
         "IF(MAX(annee[annee]) IN {2008, 2013, 2018, 2023}, [Feux d'été par an de la période])", NB),
        # Valeur = hectares (le chiffre se place au-dessus de la barre), affichée comme l'année
        # grâce au format dynamique (FORMATS_DYNAMIQUES) : « 2009 » au-dessus de la barre rouge.
        ("Année des pires étés",
         "IF(MAX(annee[annee]) IN {2009, 2017, 2020}, [Surface brûlée (ha)])", NB),
        ("Part des hectares des 3 pires années",
         "DIVIDE(CALCULATE([Surface brûlée (ha)], annee[annee] IN {2009, 2017, 2020}), [Surface brûlée (ha)])", "0 %"),
        ("Étés avec feu (2016-2025)",
         "IF(SELECTEDVALUE(dim_commune[liste_reference]) = TRUE(), "
         "COUNTROWS(FILTER(CALCULATETABLE(VALUES(annee[annee]), annee[annee] >= 2016, annee[annee] <= 2025), "
         "CALCULATE([Feux d'été 2A]) > 0)) + 0)", "0"),
        ("Étés avec feu : 8 ou plus", "VAR e = [Étés avec feu (2016-2025)] RETURN IF(e >= 8, e)", "0"),
        ("Étés avec feu : moins de 8", "VAR e = [Étés avec feu (2016-2025)] RETURN IF(e < 8, e)", "0"),
        ("Feux d'été par an (médiane)",
         "MEDIANX(CALCULATETABLE(VALUES(dim_date[annee]), fait_feu, dim_date[ete_juin_septembre] = TRUE()), "
         "CALCULATE([Nombre de feux], dim_date[ete_juin_septembre] = TRUE()))", NB),
        ("Feux de 500 ha et plus", "CALCULATE([Nombre de feux], fait_feu[surface_parcourue_ha] >= 500)", NB),
        ("Part des hectares des feux de 500 ha et plus",
         "DIVIDE(CALCULATE([Surface brûlée (ha)], fait_feu[surface_parcourue_ha] >= 500), [Surface brûlée (ha)])", "0.0 %"),
        ("Feux d'été dans la commune (liste)",
         "IF(MAX(annee[annee]) < 2016, BLANK(), CALCULATE([Feux d'été 2A], dim_commune[liste_reference] = TRUE()))", NB),
        ("Plus grand feu (ha)", "MAX(fait_feu[surface_parcourue_ha])", NB),
        ("Commune du plus grand feu",
         "MAXX(TOPN(1, fait_feu, fait_feu[surface_parcourue_ha], DESC), RELATED(dim_commune[nom_commune]))", None),
        ("Part du plus grand feu dans les hectares", "DIVIDE([Plus grand feu (ha)], [Surface brûlée (ha)])", "0 %"),
        ("Moyenne sur 5 ans",
         "VAR a = MAX(annee[annee]) RETURN IF(ISBLANK([Nombre de feux]) || a < 2010, BLANK(), "
         "AVERAGEX(FILTER(ALL(annee[annee]), annee[annee] > a - 5 && annee[annee] <= a), CALCULATE([Nombre de feux])))", NB),
        ("Part des feux", "DIVIDE([Nombre de feux], CALCULATE([Nombre de feux], REMOVEFILTERS(fait_feu[classe_surface])))", PCT),
        ("Part des hectares",
         "DIVIDE([Surface brûlée (ha)], CALCULATE([Surface brûlée (ha)], REMOVEFILTERS(fait_feu[classe_surface])))", PCT),
        ("Hectares des feux de plus de 50 ha", 'CALCULATE([Part des hectares], fait_feu[classe_surface] = "4 - plus de 50 ha")', PCT),
        ("Évolution des feux d'été",
         'VAR d = CALCULATE([Feux d\'été par an (moyenne)], REMOVEFILTERS(annee), dim_date[bloc_5_ans] = "2006-2010") '
         'VAR f = CALCULATE([Feux d\'été par an (moyenne)], REMOVEFILTERS(annee), dim_date[bloc_5_ans] = "2021-2025") '
         'RETURN DIVIDE(f - d, d)', "+0 %;-0 %"),
        ("Q1 I1 volume", "FORMAT([Q1 Feux dans la liste], \"0\") & \" feux sur \" & FORMAT([Q1 Feux de l'été (2024-2025)], \"0\")", None),
        ("Feux d'été par an (moyenne)",
         "DIVIDE(CALCULATE([Nombre de feux], dim_date[ete_juin_septembre] = TRUE()), "
         "CALCULATE(DISTINCTCOUNT(dim_date[annee]), CALCULATETABLE(fait_feu, dim_date[ete_juin_septembre] = TRUE())))", NB),
    ],
    "q1_serie": [
        ("Q1 I1 par été", "SUM(q1_serie[i1])", PCT),
        ("Q1 I2 par été (lu au-dessus de 20 ha)", "IF(SUM(q1_serie[ha]) >= 20, SUM(q1_serie[i2]))", PCT),
        ("Q1 Référence", "[Q1 I1 part des feux dans la liste]", PCT),
        ("Q1 I1 étés sélectionnés", "DIVIDE(SUM(q1_serie[dans]), SUM(q1_serie[feux]))", PCT),
        # Moyenne des I1 été par été, comme la fiche Q1 (55,2 % sur 2016-2025).
        ("Q1 I1 moyenne par été", "AVERAGE(q1_serie[i1])", PCT),
        ("Q1 Volume étés sélectionnés",
         'IF(ISBLANK(SUM(q1_serie[feux])), BLANK(), FORMAT(SUM(q1_serie[dans]), "0") & " sur " '
         '& FORMAT(SUM(q1_serie[feux]), "0") & " feux")', None),
        ("Q1 I2 étés sélectionnés",
         "IF(SUM(q1_serie[ha]) >= 20, DIVIDE(SUM(q1_serie[ha_dans]), SUM(q1_serie[ha])))", PCT),
        ("Q1 Cible", "[Q1 Cible 2027]", PCT),
        ("Q1 Bruit (points)", "100 * MAXX(ALL(q1_serie), ABS(q1_serie[var_i1]))", "0.0"),
        ("Q1 Feux dans la liste par été", "SUM(q1_serie[dans])", NB),
        ("Q1 Feux hors liste par été", "SUM(q1_serie[hors])", NB),
        # Barres empilées à 100 % : chaque été = tous ses feux, la partie foncée = feux partis de la liste.
        ("Q1 Part dans la liste",
         "DIVIDE(SUM(q1_serie[dans]), SUM(q1_serie[dans]) + SUM(q1_serie[hors]))", "0 %"),
        ("Q1 Part hors liste",
         "DIVIDE(SUM(q1_serie[hors]), SUM(q1_serie[dans]) + SUM(q1_serie[hors]))", "0 %"),
    ],
    "danger_jour": [
        ("Jours", "COUNTROWS(danger_jour)", NB),
        ("Jours avec au moins un feu", "CALCULATE([Jours], danger_jour[nb_feux] > 0)", NB),
        ("Part des jours avec feu", "DIVIDE([Jours avec au moins un feu], [Jours])", PCT),
        ("Feux ces jours-là", "SUM(danger_jour[nb_feux])", NB),
        ("Part des jours avec feu 2A", f"CALCULATE([Part des jours avec feu], {D2A})", PCT),
        ("Jours niveau 3 ou plus", "CALCULATE([Jours], danger_jour[niveau_j1] >= 3)", NB),
        # Q2 (graphique de l'équipe) : part des jours avec feu par niveau, intervalle de Wilson à 95 %
        ("Q2 Jours 2A", f"CALCULATE([Jours], {D2A})", NB),
        ("Q2 Jours avec feu 2A", f"CALCULATE([Jours avec au moins un feu], {D2A})", NB),
        ("Q2 Part des jours avec feu", "DIVIDE([Q2 Jours avec feu 2A], [Q2 Jours 2A])", PCT),
        ("Q2 Étiquette", "[Q2 Part des jours avec feu] * 0.42", PCT),
        ("Q2 Intervalle haut",
         "VAR k = [Q2 Jours avec feu 2A] VAR n = [Q2 Jours 2A] VAR z = 1.96 VAR p = DIVIDE(k, n) "
         "RETURN IF(n > 0, (p + z*z/(2*n) + z * SQRT(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n))", PCT),
        ("Q2 Intervalle bas",
         "VAR k = [Q2 Jours avec feu 2A] VAR n = [Q2 Jours 2A] VAR z = 1.96 VAR p = DIVIDE(k, n) "
         "RETURN IF(n > 0, (p + z*z/(2*n) - z * SQRT(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n))", PCT),
        *[(f"Q2 Trait {k:02d}", f"[Q2 Intervalle bas] + {k} / {TRAITS - 1} * ([Q2 Intervalle haut] - [Q2 Intervalle bas])", PCT)
          for k in range(TRAITS)],
        ("Q2 Tous niveaux",
         "IF(ISBLANK([Q2 Jours 2A]), BLANK(), CALCULATE([Q2 Part des jours avec feu], "
         "REMOVEFILTERS(danger_jour[libelle_niveau]), REMOVEFILTERS(danger_jour[niveau_j1])))", PCT),
        ("Q2 I1 (par département)",
         "IF([Jours niveau 3 ou plus] >= 10, "
         "DIVIDE(CALCULATE([Jours], danger_jour[niveau_j1] >= 3, danger_jour[nb_feux] = 0) + 0, [Jours niveau 3 ou plus]))", PCT),
        ("Q2 I2 (par département)",
         "DIVIDE(CALCULATE([Feux ces jours-là], danger_jour[niveau_j1] < 3), [Feux ces jours-là])", PCT),
        ("Q2 Lecture",
         'IF(ISBLANK([Jours]), BLANK(), IF([Jours niveau 3 ou plus] < 10, "Non lu (< 10 j)", "Lu"))', None),
        ("Jours niveau 2 ou plus", "CALCULATE([Jours], danger_jour[niveau_j1] >= 2)", NB),
        ("Q3 I1 (par département)",
         "DIVIDE(CALCULATE([Feux ces jours-là], danger_jour[niveau_j1] >= 2), [Feux ces jours-là])", PCT),
        ("Q3 I1 volume (par département)",
         'IF(ISBLANK([Jours]), BLANK(), FORMAT(CALCULATE([Feux ces jours-là], danger_jour[niveau_j1] >= 2) + 0, "0") '
         '& " feux sur " & FORMAT([Feux ces jours-là] + 0, "0"))', None),
        ("Q2 Jours de déclenchement (niveau 3)", f"CALCULATE([Jours niveau 3 ou plus], {D2A})", NB),
        ("Q2 I1 jours déclenchés sans feu", f"CALCULATE([Q2 I1 (par département)], {D2A})", PCT),
        ("Q2 I1 volume",
         f'FORMAT(CALCULATE([Jours], danger_jour[niveau_j1] >= 3, danger_jour[nb_feux] = 0, {D2A}) + 0, "0") '
         '& " jours sans feu sur " & FORMAT([Q2 Jours de déclenchement (niveau 3)], "0")', None),
        ("Q2 I2 feux hors jours de déclenchement", f"CALCULATE([Q2 I2 (par département)], {D2A})", PCT),
        ("Q2 Lecture 2A", f"CALCULATE([Q2 Lecture], {D2A})", None),
        ("Q2 Cible I1", "0.33", PCT),
        ("Q3 I1 feux couverts (niveau 2)", f"CALCULATE([Q3 I1 (par département)], {D2A})", PCT),
        ("Q3 I1 volume", f"CALCULATE([Q3 I1 volume (par département)], {D2A})", None),
        ("Q3 Jours déclenchés (niveau 2)", f"CALCULATE([Jours niveau 2 ou plus], {D2A})", NB),
        ("Q3 I2 jours déclenchés par été",
         f"DIVIDE([Q3 Jours déclenchés (niveau 2)], "
         f"CALCULATE(DISTINCTCOUNT(dim_date[annee]), CALCULATETABLE(danger_jour, {D2A})))", "#,0.#"),
        ("Q3 Jours déclenchés sans feu (niveau 2)",
         f"DIVIDE(CALCULATE([Jours], danger_jour[niveau_j1] >= 2, danger_jour[nb_feux] = 0, {D2A}) + 0, "
         "[Q3 Jours déclenchés (niveau 2)])", PCT),
        ("Q3 Cible I1", "0.80", PCT),
        ("Feux en Corse-du-Sud", 'CALCULATE(COUNTROWS(fait_feu), fait_feu[departement] = "2A")', NB),
        ("Communes du 2A touchées", 'CALCULATE(DISTINCTCOUNT(fait_feu[code_insee]), fait_feu[departement] = "2A")', NB),
        ("Feux du 2A en 2024-2025",
         'CALCULATE(COUNTROWS(fait_feu), REMOVEFILTERS(annee), fait_feu[departement] = "2A", dim_date[annee] IN {2024, 2025})', NB),
        ("Feux sans niveau de danger",
         'VAR t = [Feux du 2A en 2024-2025] VAR f = CALCULATE([Feux ces jours-là], REMOVEFILTERS(annee), ' + D2A + ') '
         'RETURN FORMAT(t - f, "0") & " feux sur " & FORMAT(t, "0") & " (" & FORMAT(DIVIDE(t - f, t), "0 %") & ")"', None),
        ("Seuil choisi", "SELECTEDVALUE(seuil[seuil], 3)", "0"),
        ("Feux par niveau 2A", f"CALCULATE([Feux ces jours-là], {D2A})", NB),
        ("Simulation jours déclenchés",
         "VAR s = [Seuil choisi] RETURN CALCULATE([Jours], danger_jour[niveau_j1] >= s)", NB),
        ("Simulation part des feux couverts",
         "VAR s = [Seuil choisi] RETURN DIVIDE(CALCULATE([Feux ces jours-là], danger_jour[niveau_j1] >= s), "
         "[Feux ces jours-là])", PCT),
        ("Simulation jours déclenchés sans feu",
         "VAR s = [Seuil choisi] RETURN IF([Simulation jours déclenchés] >= 10, DIVIDE(CALCULATE([Jours], "
         "danger_jour[niveau_j1] >= s, danger_jour[nb_feux] = 0) + 0, [Simulation jours déclenchés]))", PCT),
        ("Simulation 2A feux couverts", f"CALCULATE([Simulation part des feux couverts], {D2A})", PCT),
        ("Simulation 2A part des jours déclenchés",
         f"DIVIDE(CALCULATE([Simulation jours déclenchés], {D2A}), CALCULATE([Jours], {D2A}))", PCT),
        ("Q3 Part des jours déclenchés (niveau 2)",
         f"DIVIDE([Q3 Jours déclenchés (niveau 2)], CALCULATE([Jours], {D2A}))", PCT),
        ("Q3 Feux couverts au niveau 3", "CALCULATE([Simulation 2A feux couverts], seuil[seuil] = 3)", PCT),
        ("Simulation 2A jours par été",
         f"DIVIDE(CALCULATE([Simulation jours déclenchés], {D2A}), "
         f"CALCULATE(DISTINCTCOUNT(dim_date[annee]), CALCULATETABLE(danger_jour, {D2A})))", "#,0"),
    ],
    "q4_jours": [
        ("Q4 Jours", "COUNTROWS(q4_jours)", NB),
        ("Q4 Jours avec feu", "CALCULATE([Q4 Jours], q4_jours[nb_feux] > 0)", NB),
        ("Q4 Part des jours avec feu", "IF([Q4 Jours] >= 30, DIVIDE([Q4 Jours avec feu], [Q4 Jours]))", PCT),
        ("Q4 Part niveaux 1 et 2", "IF(MAX(q4_jours[niveau_j1]) <= 2, [Q4 Part des jours avec feu])", PCT),
        ("Q4 Écart 2A - autres (points)",
         'VAR a = CALCULATE([Q4 Part des jours avec feu], q4_jours[groupe] = "1 - Corse-du-Sud (2A)") '
         'VAR r = CALCULATE([Q4 Part des jours avec feu], q4_jours[groupe] = "3 - Autres départements") '
         'RETURN IF(ISBLANK(a) || ISBLANK(r), BLANK(), 100 * (a - r))', "+0.0;-0.0;0.0"),
        ("Q4 I1 écart au niveau 1", "CALCULATE([Q4 Écart 2A - autres (points)], q4_jours[niveau_j1] = 1)", "+0.0;-0.0;0.0"),
        ("Q4 I1 écart au niveau 2", "CALCULATE([Q4 Écart 2A - autres (points)], q4_jours[niveau_j1] = 2)", "+0.0;-0.0;0.0"),
        ("Q4 Lecture niveau 1", 'IF(ISBLANK([Q4 Jours]), BLANK(), IF([Q4 Jours 2A au niveau 1] >= 30, "Lu", "Non lu (< 30 j)"))', None),
        ("Q4 Lecture niveau 2", 'IF(ISBLANK([Q4 Jours]), BLANK(), IF([Q4 Jours 2A au niveau 2] >= 30, "Lu", "Non lu (< 30 j)"))', None),
        ("Q4 Lecture", 'IF(ISBLANK([Q4 Jours]), BLANK(), IF([Q4 Jours] < 30, "Non lu (< 30 j)", "Lu"))', None),
        ("Q4 Jours 2A au niveau 1", 'CALCULATE([Q4 Jours], q4_jours[groupe] = "1 - Corse-du-Sud (2A)", q4_jours[niveau_j1] = 1)', NB),
        ("Q4 Jours 2A au niveau 2", 'CALCULATE([Q4 Jours], q4_jours[groupe] = "1 - Corse-du-Sud (2A)", q4_jours[niveau_j1] = 2)', NB),
        ("Q4 Bruit au niveau 2 (points)",
         "ABS(CALCULATE([Q4 I1 écart au niveau 2], q4_jours[annee] = 2025) "
         "- CALCULATE([Q4 I1 écart au niveau 2], q4_jours[annee] = 2024))", "0.0"),
    ],
    "carte_dep": [
        ("Part des jours avec feu au niveau 2", "CALCULATE([Q4 Part des jours avec feu], q4_jours[niveau_j1] = 2)", PCT),
        ("Carte de France", CARTE, None),
        ("Rang du 2A",
         'VAR p = CALCULATE([Part des jours avec feu au niveau 2], carte_dep[departement] = "2A") '
         'VAR lus = COUNTROWS(FILTER(ALL(carte_dep), NOT ISBLANK([Part des jours avec feu au niveau 2]))) '
         'VAR rang = COUNTROWS(FILTER(ALL(carte_dep), [Part des jours avec feu au niveau 2] > p)) + 1 '
         'RETURN IF(ISBLANK(p), "Non lu", FORMAT(rang, "0") & IF(rang = 1, "er", "e") & " sur " & FORMAT(lus, "0"))', None),
    ],
    "controles": [
        ("Contrôles réussis", 'CALCULATE(COUNTROWS(controles), controles[statut] = "Réussi")', NB),
        ("Contrôles en alerte", 'CALCULATE(COUNTROWS(controles), controles[statut] = "Alerte")', NB),
    ],
}
RELS = [("dim_date", "annee", "annee", "annee"),
        ("q1_serie", "annee", "annee", "annee"),
        ("q4_jours", "annee", "annee", "annee"),
        ("q4_jours", "departement", "carte_dep", "departement"),
        ("fait_feu", "id_date", "dim_date", "id_date"),
        ("fait_feu", "code_insee", "dim_commune", "code_insee"),
        ("fait_feu", "departement", "dim_departement", "departement"),
        ("danger_jour", "id_date", "dim_date", "id_date"),
        ("danger_jour", "departement", "dim_departement", "departement")]
HIDDEN = {"id_date", "code_insee", "id_feu", "heure_alerte"}


def colonne(t, c, d):
    col = {"name": c, "dataType": d, "sourceColumn": c, "summarizeBy": "none"}
    if d == "int64":
        col["formatString"] = "0"
    if d == "double":
        col["formatString"] = PCT if c in ("i1", "i2", "var_i1") else HA
    if d == "dateTime":
        col["formatString"] = "dd/mm/yyyy" if c == "date" else "dd/mm/yyyy hh:nn"
    if c in HIDDEN or (t in ("fait_feu", "danger_jour") and c == "departement"):
        col["isHidden"] = True
    if (t, c) == ("dim_date", "nom_mois"):
        col["sortByColumn"] = "mois"
    return col


FORMATS_DYNAMIQUES = {"Année des pires étés": '"""" & MAX(annee[annee]) & """"',
                      "Q2 Étiquette":
                          '"""" & FORMAT([Q2 Part des jours avec feu], "0.0 %") & " · " & [Q2 Jours avec feu 2A] & " j. sur " & [Q2 Jours 2A] & """"'}

tables = [{"name": t,
           "columns": [colonne(t, c, d) for c, d in cols],
           "measures": [{"name": n, "expression": e,
                         **({"formatString": f} if f and n not in FORMATS_DYNAMIQUES else {}),
                         **({"formatStringDefinition": {"expression": FORMATS_DYNAMIQUES[n]}}
                            if n in FORMATS_DYNAMIQUES else {}),
                         **({"dataCategory": "ImageUrl"} if n == "Carte de France" else {})}
                                for n, e, f in MEASURES.get(t, [])],
           "partitions": [{"name": t, "mode": "import", "source": {"type": "m", "expression": [
               "let", f'    Source = Parquet.Document(File.Contents("{DONNEES / (t + ".parquet")}"))',
               "in", "    Source"]}}]}
          for t, cols in TABLES.items()]
model = {"name": "Feux", "compatibilityLevel": 1601,
         "model": {"culture": "fr-FR", "defaultPowerBIDataSourceVersion": "powerBI_V3",
                   "sourceQueryCulture": "fr-FR", "tables": tables,
                   "relationships": [{"name": f"{a}_{b}_{c}", "fromTable": a, "fromColumn": b,
                                      "toTable": c, "toColumn": d} for a, b, c, d in RELS],
                   "annotations": [{"name": "PBI_QueryOrder", "value": json.dumps(list(TABLES))}]}}

for old in ("Feux.SemanticModel", "Feux.Report"):
    shutil.rmtree(ICI / old, ignore_errors=True)
sm = ICI / "Feux.SemanticModel"
sm.mkdir(parents=True)
(sm / "model.bim").write_text(json.dumps(model, indent=2, ensure_ascii=False), encoding="utf-8")
(sm / "definition.pbism").write_text(json.dumps({"version": "1.0", "settings": {}}), encoding="utf-8")

# ---------------------------------------------------------------- 3. theme vert (palette validee CVD)
VERT, VERT_FONCE, VERT_PALE, ORANGE = "#0B6B3F", "#1F3B2E", "#EEF5F0", "#F59A3A"
THEME = {
    "name": "Feux HETIC vert",
    # ordre fixe autour du vert : paires adjacentes verifiees (deuteranopie, protanopie, tritanopie : delta E >= 14)
    "dataColors": [VERT, "#6AAA2A", "#5E7D6A", "#2F8FB8", ORANGE, "#7A5A1E"],
    "foreground": VERT_FONCE, "foregroundNeutralSecondary": "#2A332D", "background": "#FFFFFF",
    "backgroundLight": VERT_PALE, "tableAccent": VERT,
    "good": VERT, "neutral": "#C9A227", "bad": "#B3261E", "maximum": VERT, "center": "#C9D9CE",
    "minimum": VERT_PALE,
    "textClasses": {
        "title": {"fontFace": "Segoe UI Semibold", "fontSize": 15, "color": VERT_FONCE},
        "header": {"fontFace": "Segoe UI Semibold", "fontSize": 13, "color": VERT_FONCE},
        "callout": {"fontFace": "Segoe UI Semibold", "fontSize": 32, "color": VERT},
        "label": {"fontFace": "Segoe UI", "fontSize": 12, "color": "#1E2A23"},
    },
    "visualStyles": {
        "page": {"*": {"background": [{"color": {"solid": {"color": VERT_PALE}}, "transparency": 0}]}},
        "*": {"*": {
            "background": [{"show": True, "color": {"solid": {"color": "#FFFFFF"}}, "transparency": 0}],
            "border": [{"show": True, "color": {"solid": {"color": "#D5E5DA"}}, "radius": 8}],
            "title": [{"show": True, "fontColor": {"solid": {"color": VERT_FONCE}}, "fontSize": 14, "bold": True}],
            "valueAxis": [{"gridlineColor": {"solid": {"color": "#DCE6DF"}}, "fontSize": 12,
                           "labelColor": {"solid": {"color": "#1E2A23"}}}],
            "categoryAxis": [{"fontSize": 12, "labelColor": {"solid": {"color": "#1E2A23"}}}],
            "legend": [{"fontSize": 12, "labelColor": {"solid": {"color": "#1E2A23"}}, "position": "Top"}],
            "columnHeaders": [{"fontSize": 12, "fontColor": {"solid": {"color": "#1E2A23"}}}],
            "values": [{"fontSize": 12, "fontColorPrimary": {"solid": {"color": "#1E2A23"}}}],
        }},
        "textbox": {"*": {"background": [{"show": False}], "border": [{"show": False}]}},
    },
}

# ---------------------------------------------------------------- 4. rapport (format PBIR)
COL, MES = False, True
SCH = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"


def lit(v):
    return {"expr": {"Literal": {"Value": v}}}


def field(t, n, m):
    return {("Measure" if m else "Column"): {"Expression": {"SourceRef": {"Entity": t}}, "Property": n}}


def container(vid, x, y, w, h, visual):
    return {"$schema": SCH + "visualContainer/2.15.0/schema.json", "name": vid,
            "position": {"x": x, "y": y, "z": 0, "height": h, "width": w, "tabOrder": 0},
            "visual": visual}


NOMS = {
    "annee": "Année", "nom_departement": "Département", "libelle_niveau": "Niveau prévu la veille",
    "groupe": "Groupe", "seuil": "Seuil (niveau ≥)", "nom_commune": "Commune", "date_alerte": "Date d'alerte",
    "classe_surface": "Taille", "surface_parcourue_ha": "Surface (ha)", "cause": "Cause", "bloc_5_ans": "Bloc de 5 ans",
    "nom_mois": "Mois", "statut_liste": "Liste", "ordre": "N°", "dimension": "Dimension", "regle": "Règle",
    "resultat": "Résultat", "statut": "Statut", "decision": "Décision",
    "Q1 I1 par été": "I1 de l'été", "Q1 Référence": "Référence 53,2 %", "Q1 Cible": "Cible 60,0 %",
    "Q1 Feux dans la liste par été": "Feux dans la liste", "Q1 Feux hors liste par été": "Feux hors liste",
    "Q1 Part dans la liste": "Feux partis des 20 communes", "Q1 Part hors liste": "Feux partis des autres communes",
    "Q1 I2 par été (lu au-dessus de 20 ha)": "I2 de l'été", "Feux d'été 2A": "Feux d'été",
    "Jours niveau 3 ou plus": "Jours au niveau 3 ou plus", "Q2 I1 (par département)": "I1 jours sans feu",
    "Q2 I2 (par département)": "I2 feux hors déclenchement", "Q2 Lecture": "Lecture",
    "Q2 Jours de déclenchement (niveau 3)": "Jours déclenchés", "Q2 I1 jours déclenchés sans feu": "I1 jours sans feu",
    "Q2 Lecture 2A": "Lecture", "Q2 Part des jours avec feu": "Jours avec feu",
    "Q2 Intervalle haut": "Intervalle à 95 % (haut)", "Q2 Intervalle bas": "Intervalle à 95 % (bas)",
    "Q2 Tous niveaux": "Tous niveaux : 36,2 %", "Q2 Étiquette": " ", "Q3 I1 feux couverts (niveau 2)": "I1 feux couverts", "Q3 I1 volume": "Volume",
    "Q3 I2 jours déclenchés par été": "Jours déclenchés", "Simulation jours déclenchés": "Jours déclenchés",
    "Simulation part des feux couverts": "Feux couverts", "Simulation jours déclenchés sans feu": "Jours déclenchés sans feu",
    "Q4 Part des jours avec feu": "Part des jours avec feu", "Q4 Part niveaux 1 et 2": "Part des jours avec feu", "Q4 Jours": "Jours", "Q4 Jours avec feu": "Jours avec feu",
    "Q4 Lecture": "Lecture", "Q4 Lecture niveau 1": "Lecture niv. 1", "Q4 Lecture niveau 2": "Lecture niv. 2", "Q4 I1 écart au niveau 1": "Écart niveau 1 (points)",
    "Q4 I1 écart au niveau 2": "Écart niveau 2 (points)", "Q4 Jours 2A au niveau 1": "Jours 2A niveau 1",
    "Q4 Jours 2A au niveau 2": "Jours 2A niveau 2", "Part des jours avec feu 2A": "Part des jours avec feu",
    "Feux d'été par an (moyenne)": "Moyenne", "Feux d'été par an (médiane)": "Médiane",
    "Feux d'été par an de la période": "Feux d'été par an (moyenne de la période)",
    "Hectares de l'année": "Hectares brûlés", "Étiquette feux d'été de la période": " ",
    "Feux par niveau 2A": "Feux", "Simulation 2A feux couverts": "Feux de l'été couverts",
    "Simulation 2A jours par été": "Jours par été",
    "Plus grand feu (ha)": "Plus grand feu (ha)",
    "Étés avec feu : 8 ou plus": "8 étés ou plus sur 10", "Étés avec feu : moins de 8": "Moins de 8 étés",
    "Étés avec feu (2016-2025)": "Étés avec feu", "Feux d'été dans la commune (liste)": "Feux d'été", "Commune du plus grand feu": "Commune",
    "Part du plus grand feu dans les hectares": "Part des hectares de l'année",
    "Simulation 2A part des jours déclenchés": "Jours de l'été où le renfort est déclenché", "Carte de France": " ",
}


def visual(vid, vtype, x, y, w, h, title, roles, order=None, extra=None):
    qs = {role: {"projections": [{"field": field(t, n, m), "queryRef": f"{t}.{n}", "nativeQueryRef": n,
                                  **({"displayName": NOMS[n]} if n in NOMS else {})}
                                 for t, n, m in fields]} for role, fields in roles.items()}
    query = {"queryState": qs}
    if order:
        query["sortDefinition"] = {"sort": [{"field": field(*order[:3]),
                                             "direction": "Ascending" if order[3] == 1 else "Descending"}],
                                   "isDefaultSort": True}
    v = {"visualType": vtype, "query": query, "drillFilterOtherVisuals": True}
    if title:
        taille = {"card": "11D", "slicer": "11D"}.get(vtype)
        v["visualContainerObjects"] = {
            "title": [{"properties": {"show": lit("true"), "text": lit("'" + title.replace("'", "''") + "'"),
                                      **({"fontSize": lit(taille)} if taille else {})}}],
            "subTitle": [{"properties": {"show": lit("false")}}]}
    objets = {}
    if vtype in ("clusteredColumnChart", "clusteredBarChart", "lineChart"):
        axe = {"showAxisTitle": lit("false")}
        if roles.get("Category", [("", "", COL)])[0][0] == "q1_serie":  # 10 etes : axe par categorie
            axe["axisType"] = lit("'Categorical'")
        objets["categoryAxis"] = [{"properties": axe}]
        objets["valueAxis"] = [{"properties": {"showAxisTitle": lit("false"), "labelDisplayUnits": lit("1D")}}]
    if vtype == "tableEx":
        objets["total"] = [{"properties": {"totals": lit("false")}}]
        objets["values"] = [{"properties": {"wordWrap": lit("true")}}]
        objets["columnHeaders"] = [{"properties": {"wordWrap": lit("true")}}]
    if vtype == "slicer":
        objets["header"] = [{"properties": {"show": lit("false")}}]
        objets["items"] = [{"properties": {"fontSize": lit("11D")}}]
    if vtype == "card":
        objets["categoryLabels"] = [{"properties": {"show": lit("false")}}]
        objets["labels"] = [{"properties": {"labelDisplayUnits": lit("1D"), "fontSize": lit("30D"),
                                            "color": {"solid": {"color": lit(f"'{VERT}'")}}}}]
    objets.update(extra or {})
    if objets:
        v["objects"] = objets
    return container(vid, x, y, w, h, v)


def largeurs(colonnes):
    """Largeur fixe (px) par colonne d'un tableau : {queryRef: largeur}."""
    return {"columnWidth": [{"properties": {"value": lit(f"{l}D")}, "selector": {"metadata": q}}
                            for q, l in colonnes.items()]}


def text(vid, x, y, w, h, lines, size=18, bold=True, color=VERT_FONCE, fond=None, bord=False):
    """lines : texte, ou (texte, taille, gras, couleur) pour varier le style ligne par ligne."""
    paras = []
    for l in lines:
        t, sz, gr, co = (l if isinstance(l, tuple) else (l, size, bold, color))
        paras.append({"textRuns": [{"value": t, "textStyle": {"fontSize": f"{sz}pt", "color": co,
                                                             **({"fontWeight": "bold"} if gr else {})}}]})
    v = {"visualType": "textbox", "drillFilterOtherVisuals": True,
         "objects": {"general": [{"properties": {"paragraphs": paras}}]}}
    if fond or bord:
        v["visualContainerObjects"] = {
            "background": [{"properties": {"show": lit("true"), "color": {"solid": {"color": lit(f"'{fond or '#FFFFFF'}'")}},
                                           "transparency": lit("0D")}}],
            "border": [{"properties": {"show": lit("true" if bord else "false"),
                                       "color": {"solid": {"color": lit("'#D5E5DA'")}}, "radius": lit("8D")}}],
            "padding": [{"properties": {"top": lit("8D"), "left": lit("12D"), "right": lit("12D"), "bottom": lit("8D")}}]}
    return container(vid, x, y, w, h, v)


def note(vid, x, y, w, h, lines):
    if h < 60:  # ligne de source en pied de page : texte simple, sans encadre
        return text(vid, x, y, w, h, lines, 11, False, "#1E2A23")
    return text(vid, x, y, w, h, [("À lire", 13, True, VERT_FONCE)] + list(lines), 12, False, "#1E2A23",
                fond="#FFFFFF", bord=True)


GRIS_CLAIR = "#D7EBD9"


def bandeau(vid, titre, reponse, largeur=1240):
    """Bandeau vert fonce en tete de page : titre et reponse en une phrase."""
    return [text(vid + "_fond", 0, 0, 1280, 80, [""], fond=VERT_FONCE),
            text(vid, 10, 4, largeur - 10, 74, [(titre, 24, True, "#FFFFFF"), (reponse, 14, False, "#FFFFFF")])]


def slicer(vid, x, y, w, h, title, t, n, mode="Dropdown"):
    return visual(vid, "slicer", x, y, w, h, title, {"Values": [(t, n, COL)]},
                  extra={"data": [{"properties": {"mode": lit(f"'{mode}'")}}]})


def filtre_annees(vid, x=720, y=8, w=260, h=64):
    """Choix des annees (liste deroulante, plusieurs possibles), commun a toutes les donnees."""
    return slicer(vid, x, y, w, h, "Années", "annee", "annee")


TEXTE = {"Rang du 2A", "Q1 I1 volume", "Q1 Volume étés sélectionnés", "Q2 I1 volume", "Q3 I1 volume", "Q2 Lecture 2A", "Feux sans niveau de danger"}


ALERTE = {"Q2 I2 feux hors jours de déclenchement"}  # garde-fou : valeur haute = mauvais signe, en orange


def card(vid, x, y, w, h, title, t, n):
    v = visual(vid, "card", x, y, w, h, title, {"Values": [(t, n, MES)]})
    if n in TEXTE:
        v["visual"]["objects"]["labels"][0]["properties"]["fontSize"] = lit("20D")
    if n in ALERTE:
        v["visual"]["objects"]["labels"][0]["properties"]["color"] = {"solid": {"color": lit("'#C25E00'")}}
    return v


LABELS = {"labels": [{"properties": {"show": lit("true"), "labelDisplayUnits": lit("1D"), "fontSize": lit("12D"),
                                    "color": {"solid": {"color": lit("'#1E2A23'")}}}}]}
RAMPE_NIVEAUX = ["#9FD08F", "#5FAE3A", "#2E8B57", "#0B4A2B"]  # sequentiel vert, du niveau 1 au niveau 4
LIBELLES_NIVEAUX = ["1 - faible", "2 - modéré", "3 - élevé", "4 - très élevé"]


def couleurs(t, c, valeurs_couleurs):
    """Couleur fixe par valeur d'une colonne (la couleur suit la valeur, jamais son rang)."""
    return [{"properties": {"fill": {"solid": {"color": lit(f"'{coul}'")}}},
             "selector": {"data": [{"scopeId": {"Comparison": {
                 "ComparisonKind": 0, "Left": field(t, c, COL), "Right": {"Literal": {"Value": f"{v}L" if isinstance(v, int) else f"'{v}'"}}}}}]}}
            for v, coul in valeurs_couleurs]


def niveaux_en_vert(t):
    return {**LABELS, "dataPoint": couleurs(t, "libelle_niveau", zip(LIBELLES_NIVEAUX, RAMPE_NIVEAUX))}
F, DJ, Q4 = "fait_feu", "danger_jour", "q4_jours"
N, S = (F, "Nombre de feux", MES), (F, "Surface brûlée (ha)", MES)
AN, DEP = ("dim_date", "annee", COL), ("dim_departement", "nom_departement", COL)
NIV = (DJ, "libelle_niveau", COL)
SRC = ("Sources : BDIFF (feux de forêt, type F) et Archives de la Météo des forêts (Météo-France). "
       "Couche or de l'entrepôt (src/pipeline.py), indicateurs des fiches de kpi/.")


def cartes(prefix, y, items):
    """Rangée de cartes de même largeur : items = [(titre, table, mesure)]."""
    w = (1240 - 15 * (len(items) - 1)) // len(items)
    return [card(f"{prefix}{i}", 20 + i * (w + 15), y, w, 110, ti, t, m) for i, (ti, t, m) in enumerate(items)]


def ecartes(vid, x, y, w, h, lignes):
    return text(vid, x, y, w, h, [("Indicateurs écartés (fiche du groupe)", 10, True, VERT_FONCE)]
                + ["• " + l for l in lignes], 12, False, "#1E2A23", fond="#FFFFFF", bord=True)


ANNEES_ROUGES = [2009, 2017, 2020]  # 18 110 ha sur 37 406 = 48,4 % des hectares 2006-2025
p_synthese = [
    *bandeau("t1", "Synthèse · Feux de forêt en Corse, 2006-2025",
             "Les feux baissent (feux d'été : 366 → 125 par an) ; 3 années font 48 % des hectares.", 700),
    filtre_annees("y1"),
    slicer("s1", 995, 8, 265, 64, "Département", *DEP[:2]),
    *cartes("k1", 80, [("Feux, 2006-2025 (année entière)", F, "Nombre de feux"),
                       ("Hectares, 2006-2025 (année entière)", F, "Surface brûlée (ha)"),
                       ("Feux par an (année entière)", F, "Feux par an"),
                       ("Feux d'été par an (juin à septembre)", F, "Feux d'été par an (moyenne)")]),
    visual("lnTend", "lineStackedColumnComboChart", 20, 205, 640, 510,
           "Le nombre de feux baisse : feux d'été par an de chaque période (pointillé)",
           {"Category": [("annee", "annee", COL)], "Y": [(F, "Feux de l'année", MES)],
            "Series": [("dim_date", "bloc_5_ans", COL)],
            "Y2": [(F, "Feux d'été par an de la période", MES),
                   (F, "Étiquette feux d'été de la période", MES)]},
           ("annee", "annee", COL, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "axisType": lit("'Categorical'")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("false"), "labelDisplayUnits": lit("1D"),
                                          "secShow": lit("false")}}],
            "dataPoint": couleurs("dim_date", "bloc_5_ans",
                                  [("2006-2010", "#0B5E35"), ("2011-2015", "#339A52"),
                                   ("2016-2020", "#78BE6E"), ("2021-2025", "#B5DCA0")])
                         + [{"properties": {"fill": {"solid": {"color": lit(f"'{c}'")}}},
                             "selector": {"metadata": f"fait_feu.{m}"}}
                            for m, c in [("Feux d'été par an de la période", ORANGE),
                                         ("Étiquette feux d'été de la période", ORANGE)]],
            "lineStyles": [{"properties": {"strokeWidth": lit("4D"), "lineChartType": lit("'step'"),
                                           "lineStyle": lit("'dashed'")},
                            "selector": {"metadata": "fait_feu.Feux d'été par an de la période"}},
                           {"properties": {"strokeWidth": lit("0D"), "showMarker": lit("false")},
                            "selector": {"metadata": "fait_feu.Étiquette feux d'été de la période"}}],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("14D"), "labelDisplayUnits": lit("1D"),
                                       "color": {"solid": {"color": lit("'#000000'")}}, "labelPosition": lit("'Above'")}}]
                      + [{"properties": {"showSeries": lit("false")}, "selector": {"metadata": f"fait_feu.{m}"}}
                         for m in ("Feux de l'année", "Feux d'été par an de la période")]
                      + [{"properties": {"showSeries": lit("true")},
                          "selector": {"metadata": "fait_feu.Étiquette feux d'été de la période"}}],
            "legend": [{"properties": {"show": lit("true"), "position": lit("'Top'")}}]}),
    visual("colHa", "lineClusteredColumnComboChart", 675, 205, 585, 510,
           "Hectares brûlés : 3 années font 48 % du total (rouge)",
           {"Category": [("annee", "annee", COL)], "Y": [(F, "Hectares de l'année", MES)],
            "Y2": [(F, "Année des pires étés", MES)]},
           ("annee", "annee", COL, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "axisType": lit("'Categorical'"), "fontSize": lit("9D"),
                                             "innerPadding": lit("10D")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("false"), "labelDisplayUnits": lit("1D"),
                                          "secShow": lit("false")}}],
            "dataPoint": couleurs("annee", "annee", [(an, "#B3261E" if an in ANNEES_ROUGES else "#B5DCA0")
                                                     for an in range(2006, 2026)])
                         + [{"properties": {"fill": {"solid": {"color": lit("'#B3261E'")}}},
                             "selector": {"metadata": "fait_feu.Année des pires étés"}}],
            "lineStyles": [{"properties": {"strokeWidth": lit("0D"), "showMarker": lit("false")},
                            "selector": {"metadata": "fait_feu.Année des pires étés"}}],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("14D"), "labelDisplayUnits": lit("1D"),
                                       "color": {"solid": {"color": lit("'#000000'")}}, "labelPosition": lit("'Above'")}},
                       {"properties": {"showSeries": lit("false")}, "selector": {"metadata": "fait_feu.Hectares de l'année"}},
                       {"properties": {"showSeries": lit("true")}, "selector": {"metadata": "fait_feu.Année des pires étés"}}],
            "legend": [{"properties": {"show": lit("false")}}]}),
]

QS = "q1_serie"
p_q1 = [
    *bandeau("t2", "Q1 · Où partent les feux de l'été en Corse-du-Sud ?",
             "Une liste de 20 communes, fixée avant l'été, retrouve environ 1 feu d'été sur 2.", 980),
    filtre_annees("y2", 995),
    *cartes("k2", 70, [("I1 moyen par été (2016-2025)", QS, "Q1 I1 moyenne par été"),
                       ("Référence 2024-2025", F, "Q1 I1 part des feux dans la liste"),
                       ("Objectif 2027 (provisoire)", F, "Q1 Cible 2027"),
                       ("Hectares dans la liste (2024-2025)", F, "Q1 I2 part des hectares dans la liste")]),
    visual("lnI1", "lineChart", 20, 195, 620, 385,
           "La liste retrouve la moitié des feux, mais I1 bouge jusqu'à 13,0 points d'un été à l'autre",
           {"Category": [(QS, "annee", COL)],
            "Y": [(QS, "Q1 I1 par été", MES), (QS, "Q1 Cible", MES), (QS, "Q1 Référence", MES)],
            "Tooltips": [(QS, "Q1 Feux dans la liste par été", MES), (QS, "Q1 Feux hors liste par été", MES)]},
           (QS, "annee", COL, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "axisType": lit("'Categorical'")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("true"), "titleText": lit("'I1 (%)'"),
                                          "start": lit("0.35D"), "end": lit("0.70D")}}],
            "dataPoint": [{"properties": {"fill": {"solid": {"color": lit(f"'{c}'")}}},
                           "selector": {"metadata": f"{QS}.{m}"}}
                          for m, c in [("Q1 I1 par été", "#2E8B6F"), ("Q1 Cible", "#1F3B2E"),
                                       ("Q1 Référence", "#9AA3A0")]],
            "lineStyles": [{"properties": {"strokeWidth": lit("3D"), "showMarker": lit("true"),
                                           "lineChartType": lit("'straight'")},
                            "selector": {"metadata": f"{QS}.Q1 I1 par été"}},
                           {"properties": {"strokeWidth": lit("2D"), "lineStyle": lit("'dashed'"), "showMarker": lit("false")},
                            "selector": {"metadata": f"{QS}.Q1 Cible"}},
                           {"properties": {"strokeWidth": lit("2D"), "lineStyle": lit("'dashed'"), "showMarker": lit("false")},
                            "selector": {"metadata": f"{QS}.Q1 Référence"}}],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("11D"),
                                       "color": {"solid": {"color": lit("'#1E2A23'")}}}}]
                      + [{"properties": {"showSeries": lit("false")}, "selector": {"metadata": f"{QS}.{m}"}}
                         for m in ("Q1 Cible", "Q1 Référence")],
            "legend": [{"properties": {"show": lit("true"), "position": lit("'Top'")}}]}),
    text("lnI1note", 20, 590, 620, 85,
         ["Chaque été, la liste est faite sur les 10 années d'avant. L'objectif vise +6,8 points, "
          "moins que la variation habituelle (13,0 points) : un seul été ne pourra pas prouver qu'il est atteint."],
         12, False, "#1E2A23", fond="#FFFFFF", bord=True),
    visual("barEte", "barChart", 655, 195, 605, 518,
           "12 des 20 communes : feux 8 étés sur 10 ou plus (vert foncé)",
           {"Category": [("dim_commune", "nom_commune", COL)],
            "Y": [(F, "Étés avec feu : 8 ou plus", MES), (F, "Étés avec feu : moins de 8", MES)],
            "Tooltips": [(F, "Étés avec feu (2016-2025)", MES)]},
           (F, "Étés avec feu (2016-2025)", MES, 2),
           {"labels": [{"properties": {"show": lit("true"), "fontSize": lit("10D"), "labelDisplayUnits": lit("1D"),
                                   "labelPosition": lit("'InsideEnd'"), "color": {"solid": {"color": lit("'#FFFFFF'")}}}}],
            "valueAxis": [{"properties": {"show": lit("false"), "showAxisTitle": lit("false"), "start": lit("0D")}}],
            "categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "fontSize": lit("10D"),
                                             "innerPadding": lit("15D"), "preferredCategoryWidth": lit("14D")}}],
            "legend": [{"properties": {"show": lit("false")}}],
            "dataPoint": [{"properties": {"fill": {"solid": {"color": lit(f"'{c}'")}}},
                                     "selector": {"metadata": f"fait_feu.{m}"}}
                                    for m, c in [("Étés avec feu : 8 ou plus", VERT),
                                                 ("Étés avec feu : moins de 8", "#7F9C89")]]}),
]
p_q2 = [
    *bandeau("t3", "Q2 · Déclencher le renfort au niveau 3 : les bons jours ?",
             "4 jours déclenchés sur 10 n'ont aucun feu, et 9 feux sur 10 partent hors de ces jours.", 980),
    filtre_annees("y3", 995),
    *cartes("k3", 70, [("Jours déclenchés sans feu", DJ, "Q2 I1 jours déclenchés sans feu"),
                       ("Objectif reporté (repère : 33 %)", DJ, "Q2 Cible I1"),
                       ("Feux hors jours de renfort (garde-fou)", DJ, "Q2 I2 feux hors jours de déclenchement"),
                       ("Jours déclenchés (niv. 3)", DJ, "Q2 Jours de déclenchement (niveau 3)")]),
    visual("colNiv", "lineClusteredColumnComboChart", 20, 195, 1240, 395,
           "Plus le niveau monte, plus il y a de jours avec feu, mais jamais à coup sûr",
           {"Category": [NIV], "Y": [(DJ, "Q2 Part des jours avec feu", MES)],
            "Y2": [(DJ, "Q2 Étiquette", MES)]},
           (*NIV, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "innerPadding": lit("25D")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("true"), "titleText": lit("'Jours avec au moins un feu (%)'"),
                                          "start": lit("0D"), "end": lit("1D"), "secShow": lit("false"), "secShowAxisTitle": lit("false"),
                                          "secStart": lit("0D"), "secEnd": lit("1D")}}],
            "dataPoint": couleurs("danger_jour", "libelle_niveau",
                                  [("1 - faible", "#2E8B6F"), ("2 - modéré", "#2E8B6F"),
                                   ("3 - élevé", "#00382B"), ("4 - très élevé", "#00382B")])
                         + [{"properties": {"fill": {"solid": {"color": lit(f"'{c}'")}}},
                             "selector": {"metadata": f"danger_jour.{m}"}}
                            for m, c in [("Q2 Étiquette", "#FFFFFF"), ("Q2 Intervalle haut", "#3C4A44"), ("Q2 Intervalle bas", "#3C4A44"),
                                         ("Q2 Tous niveaux", "#8A938F")]
                                        + [(f"Q2 Trait {k:02d}", "#3C4A44") for k in range(TRAITS)]],
            "lineStyles": [{"properties": {"strokeWidth": lit("0D"), "showMarker": lit("true"),
                                           "markerShape": lit("'longDash'"), "markerSize": lit("12D")},
                            "selector": {"metadata": f"danger_jour.{m}"}}
                           for m in ("Q2 Intervalle haut", "Q2 Intervalle bas")]
                          + [{"properties": {"strokeWidth": lit("2D"), "lineStyle": lit("'dashed'"), "showMarker": lit("false")},
                              "selector": {"metadata": "danger_jour.Q2 Tous niveaux"}},
                             {"properties": {"strokeWidth": lit("0D"), "showMarker": lit("false")},
                              "selector": {"metadata": "danger_jour.Q2 Étiquette"}}]
                          + [{"properties": {"strokeWidth": lit("0D"), "showMarker": lit("true"),
                                             "markerShape": lit("'circle'"), "markerSize": lit("3D")},
                              "selector": {"metadata": f"danger_jour.Q2 Trait {k:02d}"}} for k in range(TRAITS)],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("15D"), "labelPosition": lit("'Above'"), "enableBackground": lit("false"),
                                       "color": {"solid": {"color": lit("'#FFFFFF'")}}}}]
                      + [{"properties": {"showSeries": lit("false")}, "selector": {"metadata": f"danger_jour.{m}"}}
                         for m in ("Q2 Part des jours avec feu", "Q2 Intervalle haut", "Q2 Intervalle bas", "Q2 Tous niveaux",
                                   *[f"Q2 Trait {k:02d}" for k in range(TRAITS)])]
                      + [{"properties": {"showSeries": lit("true")}, "selector": {"metadata": "danger_jour.Q2 Étiquette"}}],
            "legend": [{"properties": {"show": lit("false")}}]}),
    text("colNivNote", 20, 600, 1240, 75,
         ["Étés 2024 et 2025, Corse-du-Sud, jours du 4 juin au 1er octobre. En vert profond : le niveau de "
          "déclenchement. 41,2 % = 7 jours sur 17 ; 90,6 % = 126 feux sur 139. Prudence : 17 jours au niveau 3 "
          "seulement, sur deux étés. Le niveau 4 n'a jamais été annoncé."],
         12, False, "#1E2A23", fond="#FFFFFF", bord=True),
]
SE = ("seuil", "libelle_seuil", COL)
SEUIL_VERT = {"dataPoint": couleurs("seuil", "libelle_seuil", [(f"Dès le niveau {n}", VERT if n == 2 else "#7F9C89")
                                                             for n in range(1, 5)]), **LABELS}
p_q3 = [
    *bandeau("t4", "Q3 · Quel seuil pour couvrir les feux de l'été ?",
             "Au niveau 2, 9 feux sur 10 sont couverts mais le renfort tourne 3 jours sur 4 ; au niveau 3, 9 feux sur 10 passent à côté.", 980),
    filtre_annees("y4", 995),
    *cartes("k4", 70, [("Feux couverts au niveau 2", DJ, "Q3 I1 feux couverts (niveau 2)"),
                       ("Jours déclenchés (niv. 2)", DJ, "Q3 Part des jours déclenchés (niveau 2)"),
                       ("Objectif provisoire : feux couverts", DJ, "Q3 Cible I1"),
                       ("Feux couverts au niveau 3", DJ, "Q3 Feux couverts au niveau 3")]),
    visual("compromis", "clusteredColumnChart", 20, 195, 1240, 380,
           "Le niveau 2 couvre l'objectif de 80 % des feux sans renfort tous les jours, mais il tourne 3 jours sur 4",
           {"Category": [SE], "Y": [(DJ, "Simulation 2A feux couverts", MES),
                                     (DJ, "Simulation 2A part des jours déclenchés", MES)]}, (*SE, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "fontSize": lit("14D")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("false"), "start": lit("0D"), "end": lit("1.1D")}}],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("16D"), "labelDisplayUnits": lit("1D"),
                                       "labelPosition": lit("'OutsideEnd'"),
                                       "color": {"solid": {"color": lit("'#1E2A23'")}}}}],
            "legend": [{"properties": {"show": lit("true"), "position": lit("'Top'"), "fontSize": lit("13D")}}],
            "dataPoint": [{"properties": {"fill": {"solid": {"color": lit(f"'{c}'")}}},
                           "selector": {"metadata": f"danger_jour.{m}"}}
                          for m, c in [("Simulation 2A feux couverts", VERT),
                                       ("Simulation 2A part des jours déclenchés", "#7F9C89")]],
            "y1AxisReferenceLine": [{"properties": {"show": lit("true"), "displayName": lit("'Objectif : 80 % des feux couverts'"),
                                                    "value": lit("0.8D"), "lineColor": {"solid": {"color": lit("'#C25E00'")}},
                                                    "transparency": lit("0D"), "width": lit("1D"), "style": lit("'dashed'"),
                                                    "position": lit("'front'"), "dataLabelShow": lit("true"),
                                                    "dataLabelColor": {"solid": {"color": lit("'#C25E00'")}},
                                                    "dataLabelText": lit("'Name'"), "dataLabelFontSize": lit("13D"),
                                                    "dataLabelHorizontalPosition": lit("'right'"),
                                                    "dataLabelVerticalPosition": lit("'above'")},
                                     "selector": {"id": "1"}}]}),
    text("compromisNote", 20, 585, 1240, 90,
         ["Vert foncé : part des feux de l'été partis un jour où le renfort aurait été déclenché. Gris : part des jours "
          "de l'été où il aurait tourné. Au niveau 2 : 71 jours déclenchés en 2024, 112 en 2025, soit 91,5 par été "
          "(plafond provisoire : 92). Étés 2024-2025, Corse-du-Sud. Feux couverts : 81,6 % en 2024, 100 % en 2025 : "
          "deux étés seulement, intervalle de 84 % à 94 % sur les deux."],
         12, False, "#1E2A23", fond="#FFFFFF", bord=True),
]
G = (Q4, "groupe", COL)
NIV4 = (Q4, "libelle_niveau", COL)
p_q4 = [
    *bandeau("t5", "Q4 · Sur quelles données fixer le seuil du 2A ?",
             "À niveau égal, la Corse-du-Sud a nettement plus de jours avec feu que le reste de la France.", 980),
    filtre_annees("y5", 995),
    *cartes("k5", 70, [("Écart niveau 1 (pts)", Q4, "Q4 I1 écart au niveau 1"),
                       ("Écart niveau 2 (pts)", Q4, "Q4 I1 écart au niveau 2"),
                       ("Rang du 2A (niveau 2)", "carte_dep", "Rang du 2A"),
                       ("Jours du 2A (niv. 2)", Q4, "Q4 Jours 2A au niveau 2")]),
    visual("carte", "tableEx", 20, 195, 520, 480,
           "Part des jours avec feu au niveau 2, par département",
           {"Values": [("carte_dep", "Carte de France", MES)]}, None,
           {"grid": [{"properties": {"imageHeight": lit("345D"), "imageWidth": lit("345D"),
                                     "gridVertical": lit("false"), "gridHorizontal": lit("false")}}],
            "columnHeaders": [{"properties": {"fontSize": lit("1D")}}]}),
    visual("colQ4", "clusteredColumnChart", 555, 195, 705, 360,
           "À niveau égal, le 2A a plus de jours avec feu que la Haute-Corse et le reste de la France",
           {"Category": [NIV4], "Y": [(Q4, "Q4 Part niveaux 1 et 2", MES)], "Series": [G]}, (*NIV4, 1),
           {"categoryAxis": [{"properties": {"showAxisTitle": lit("false"), "fontSize": lit("14D"), "innerPadding": lit("12D")}}],
            "valueAxis": [{"properties": {"showAxisTitle": lit("false"), "start": lit("0D"), "end": lit("0.5D")}}],
            "labels": [{"properties": {"show": lit("true"), "fontSize": lit("14D"), "labelDisplayUnits": lit("1D"),
                                       "color": {"solid": {"color": lit("'#1E2A23'")}}}}],
            "legend": [{"properties": {"show": lit("true"), "position": lit("'Top'"), "fontSize": lit("12D")}}],
            "dataPoint": couleurs("q4_jours", "groupe", [("1 - Corse-du-Sud (2A)", VERT),
                                                        ("2 - Haute-Corse (2B)", "#8CC63F"),
                                                        ("3 - Autres départements", "#A6A6A6")])}),
    text("colQ4note", 555, 565, 705, 110,
         ["Jours de l'été avec au moins un feu, 2024-2025. Le niveau 2 en Corse-du-Sud ressemble au niveau 3 ailleurs : "
          "ailleurs, il faut atteindre le niveau 3 pour arriver à 47,1 % de jours avec feu. Écart au niveau 2 stable : "
          "+19,6 points en 2024, +16,1 en 2025. Niveaux 3 et 4 non lus en Corse (moins de 30 jours)."],
         12, False, "#1E2A23", fond="#FFFFFF", bord=True),
]
COM = ("dim_commune", "nom_commune", COL)
YA = ("annee", "annee", COL)
p_detail = [
    *bandeau("t6", "Où et quand : communes, mois, causes",
             "Quelques communes et l'été (juillet-août) concentrent les feux.", 700),
    filtre_annees("y6"),
    slicer("s6", 995, 8, 265, 64, "Département", *DEP[:2]),
    visual("barCom", "clusteredBarChart", 20, 80, 560, 595, "Feux par commune (classées)",
           {"Category": [COM], "Y": [N]}, (*N, 2), LABELS),
    visual("colMois", "clusteredColumnChart", 595, 80, 665, 290, "Feux par mois",
           {"Category": [("dim_date", "nom_mois", COL)], "Y": [N]}, ("dim_date", "nom_mois", COL, 1), LABELS),
    visual("donCause", "clusteredBarChart", 595, 385, 330, 290, "Cause des feux : 47 % ne sont pas renseignées",
           {"Category": [(F, "cause", COL)], "Y": [N]}, (*N, 2), LABELS),
    visual("donCls", "clusteredBarChart", 935, 385, 325, 290, "Feux par taille",
           {"Category": [(F, "classe_surface", COL)], "Y": [N]}, (F, "classe_surface", COL, 1), LABELS),
    note("n6", 20, 680, 1240, 35, ["Règle D-017 : un clic sur une commune ne filtre pas les causes "
                                   "(aucune case cause × commune n'est affichée)."]),
]
p_liste = [
    *bandeau("t7", "Liste des feux", "Tous les feux de la BDIFF, du plus grand au plus petit, filtrables par année et par département.", 700),
    filtre_annees("s7a"),
    slicer("s7b", 995, 8, 265, 64, "Département", *DEP[:2]),
    visual("tab", "tableEx", 20, 80, 1240, 595, "Feux, du plus grand au plus petit",
           {"Values": [(F, "date_alerte", COL), DEP, COM, (F, "classe_surface", COL),
                       (F, "surface_parcourue_ha", COL)]}, (F, "surface_parcourue_ha", COL, 2)),
    note("n7", 20, 680, 1240, 35, ["La cause n'est pas affichée à la commune (D-017)."]),
]

def methode(vid, x, y, titre, lire, ecart):
    return text(vid, x, y, 615, 305,
                [(titre, 14, True, VERT_FONCE), ("Méthode et limites", 12, True, VERT)] + ["• " + l for l in lire]
                + [("Indicateurs écartés", 12, True, VERT)] + ["• " + l for l in ecart],
                11, False, "#1E2A23", fond="#FFFFFF", bord=True)


p_methode = [
    *bandeau("t9", "Méthode et limites",
             "Ce qu'il faut savoir pour lire chaque indicateur, et ce que le groupe a écarté (fiches de kpi/)."),
    methode("m1", 20, 80, "Q1 · Communes prioritaires (Ahmed Philippe)", [
        "Liste : 20 communes les plus touchées sur les 10 années avant l'été (src/objectif_q1.py).",
        "Référence 53,2 % (étés 2024-2025). Bruit : 13,0 points d'un été à l'autre ; l'objectif (+6,8 points) "
        "est sous le bruit, un seul été ne prouvera rien.",
        "I2 (hectares) n'est pas lu sous 20 ha brûlés dans l'été.",
        "Effet attribuable = évolution dans la liste − évolution hors liste."], [
        "Nombre de feux dans la liste : il suit la sévérité de l'été.",
        "Classement par hectares depuis 2006 : 2 ou 3 très grands feux anciens le font."]),
    methode("m2", 645, 80, "Q2 · Déclencher au niveau 3 (Arouna Touré)", [
        "Niveaux officiels de la Météo des forêts : 1 faible (vert), 2 modéré (jaune), 3 élevé (orange), 4 très élevé (rouge).",
        "Fenêtre : 4 juin - 1er octobre, étés 2024 et 2025 ; niveau prévu la veille. Aucun niveau avant 2024.",
        "Seuil plancher : I1 n'est pas lu sous 10 jours de déclenchement (2024 : 3 jours).",
        "À revoir : la cible de 33 % vient de la Haute-Corse (9 jours), sous ce plancher.",
        "65 feux du 2A en 2024-2025 (32 %) partent hors de la fenêtre et n'ont pas de niveau."], [
        "Part des feux les jours de niveau 1 : elle ne dépend pas du seuil.",
        "Part des jours avec feu au niveau 3 : complément de I1.",
        "Règle à deux jours (niveau_j2) : un seul jour en deux étés."]),
    methode("m3", 20, 400, "Q3 · Seuil et couverture (Biolohf Tchatchoua)", [
        "Référence 89,9 % (125 feux sur 139) : 81,6 % en 2024, 100 % en 2025.",
        "Bruit et seuil d'alerte non estimables (deux saisons) : pas de conclusion sous 10 points d'écart.",
        "Compter une seule fois les alertes simultanées (règle R1) : 89,1 % au lieu de 89,9 %.",
        "La Haute-Corse sert de groupe de comparaison."], [
        "Nombre de feux couverts : il suit la sévérité de l'été.",
        "Part des jours au niveau 3 ou plus : dépend du climat, pas du SDIS."]),
    methode("m4", 645, 400, "Q4 · Comparaison nationale (Saran Diabagate)", [
        "BDIFF France et Météo des forêts, 96 départements, saisons 2024 et 2025 seulement.",
        "Seuil plancher : un niveau n'est pas lu sous 30 jours (2A : niveau 3, 17 jours ; niveau 1 en 2025, 8 jours).",
        "Bruit de l'écart au niveau 2 : 3,5 points ; seuil d'alerte non estimable (une seule variation)."], [
        "Moyenne des proportions par département : dépend du nombre de jours de chacun.",
        "Écart au niveau 3 : intervalle de -11,4 à +31,7 points.",
        "Niveau 4 : jamais atteint en Corse."]),
]

CT = "controles"
p_qualite = [
    *bandeau("t8", "Qualité des données : ce que nos indicateurs peuvent affirmer", "12 contrôles sur les six dimensions du cours : 8 réussis, 4 alertes documentées et tolérées.", 980),
    *cartes("k8", 70, [("Contrôles réussis", CT, "Contrôles réussis"),
                       ("Contrôles en alerte (tolérés)", CT, "Contrôles en alerte")]),
    visual("tabCtl", "tableEx", 20, 195, 1240, 440, "Rapport de qualité : une règle = un test, un seuil, une décision",
           {"Values": [(CT, "ordre", COL), (CT, "dimension", COL), (CT, "regle", COL), (CT, "resultat", COL),
                       (CT, "statut", COL), (CT, "decision", COL)]}, (CT, "ordre", COL, 1),
           largeurs({"controles.ordre": 40, "controles.dimension": 150, "controles.regle": 330,
                     "controles.resultat": 320, "controles.statut": 70, "controles.decision": 290})),
    note("n8", 20, 645, 1240, 70, [
        "Six dimensions du cours : complétude (valeurs, enregistrements, périodes), exactitude, cohérence, validité, "
        "unicité, actualité. Les contrôles sont recalculés par powerbi/generer_powerbi.py à chaque export ; "
        "les règles R1 à R3 du groupe sont dans docs/qualite/regles-et-rapport-qualite.md."]),
]

Q = lambda num, question, kpi, garde, qui: [
    (f"{num} · {question}", 13, True, VERT_FONCE),
    (f"KPI : {kpi}   ·   Garde-fou : {garde}   ·   Responsable : {qui}", 11, False, "#1E2A23")]
p_accueil = [
    *bandeau("t0", "Feux de forêt en Corse-du-Sud · Préparer la saison 2027",
             "Aide à la décision pour la direction du SDIS 2A · HETIC MD5, UE01 · Soutenance du 11 décembre 2026"),
    text("cmd", 20, 80, 700, 235, [
        ("La commande du SDIS 2A", 16, True, VERT_FONCE),
        "Le SDIS attend pour l'été 2027 autant de feux de forêt qu'en 2026, voire davantage. "
        "Le budget ne permet pas de renforcer le dispositif partout, tout l'été.",
        ("Deux arbitrages demandés", 14, True, VERT_FONCE),
        "• Où concentrer les moyens humains et financiers contre les départs de feu ?",
        "• À partir de quel niveau de la Météo des forêts déclencher le dispositif renforcé (patrouilles, guet) ?",
        "La direction veut aussi savoir comment l'indice de danger de la Météo des forêts se comporte en "
        "Corse-du-Sud et dans l'autre département de la région (Haute-Corse), et comment le département "
        "se situe par rapport au reste du territoire national (Q4)."],
        11, False, "#1E2A23", fond="#FFFFFF", bord=True),
    card("a1", 735, 80, 255, 115, "Feux en Corse-du-Sud", DJ, "Feux en Corse-du-Sud"),
    card("a2", 1005, 80, 255, 115, "Communes touchées / 124", DJ, "Communes du 2A touchées"),
    card("a3", 735, 210, 255, 115, "Feux d'été 2024-2025", F, "Q1 Feux de l'été (2024-2025)"),
    card("a4", 1005, 210, 255, 115, "Contrôles réussis / 12", "controles", "Contrôles réussis"),
    text("qs", 20, 330, 1240, 240,
         [("Les quatre questions, une décision chacune", 16, True, VERT_FONCE)]
         + Q("Q1", "Où concentrer patrouilles et guet ?", "part des feux de l'été dans 20 communes prioritaires (53,2 %)",
             "part des hectares (30,2 %)", "Ahmed Philippe")
         + Q("Q2", "Déclencher le renfort au niveau 3 : les bons jours ?", "jours déclenchés sans feu (41,2 %)",
             "feux hors des jours déclenchés (90,6 %)", "Arouna Touré")
         + Q("Q3", "Quel seuil pour couvrir les feux de l'été ?", "feux couverts au niveau 2 (89,9 %)",
             "jours déclenchés par été (91,5)", "Biolohf Tchatchoua")
         + Q("Q4", "Sur quelles données fixer le seuil du 2A ?", "écart avec les autres départements (+14,6 et +17,6 points)",
             "nombre de jours par niveau", "Saran Diabagate"),
         11, False, "#1E2A23", fond="#FFFFFF", bord=True),
    text("lire", 20, 580, 1240, 135, [
        ("Comment lire ce rapport", 14, True, VERT_FONCE),
        "• Filtres Années et Département en haut à droite de chaque page ; ils agissent sur toutes les données.",
        "• « Non lu » : la valeur repose sur trop peu de jours (seuil plancher de la fiche) et n'est pas affichée.",
        "• Niveaux de danger disponibles depuis 2024 seulement (archives de la Météo des forêts) ; feux de 2006 à 2025.",
        "• Sources : BDIFF (feux de forêt, type F), Météo des forêts (Météo-France), Admin Express (IGN). "
        "Calculs : src/ et powerbi/generer_powerbi.py."], 11, False, "#1E2A23", fond="#FFFFFF", bord=True),
]

PAGES = [("accueil", "Accueil", p_accueil, []),
         ("synthese", "Synthèse", p_synthese, []),
         ("q1", "Q1 · Où", p_q1, []),
         ("q2", "Q2 · Niveau 3", p_q2, []),
         ("q3", "Q3 · Seuil et couverture", p_q3, []),
         ("q4", "Q4 · Comparaison", p_q4, []),
         ("detail", "Communes et causes", p_detail,
          [("barCom", "donCause"), ("donCause", "barCom")]),
         ("liste", "Liste des feux", p_liste, []),
         ("qualite", "Qualité des données", p_qualite, []),
         ("methode", "Méthode et limites", p_methode, [])]

rp = ICI / "Feux.Report"
d = rp / "definition"


def ecrire(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, indent=2, ensure_ascii=False), encoding="utf-8")


BASE = "Fluent2-CY26SU11"
ecrire(d / "version.json", {"$schema": SCH + "versionMetadata/1.0.0/schema.json", "version": "2.0.0"})
ecrire(d / "report.json", {
    "$schema": SCH + "report/3.4.0/schema.json",
    "themeCollection": {
        "baseTheme": {"name": BASE, "reportVersionAtImport": {"visual": "2.15.0", "report": "3.4.0", "page": "2.3.1"},
                      "type": "SharedResources"},
        "customTheme": {"name": "FeuxHeticVert.json", "reportVersionAtImport": {"visual": "2.15.0", "report": "3.4.0",
                                                                                 "page": "2.3.1"},
                        "type": "RegisteredResources"}},
    "objects": {"outspacePane": [{"properties": {"expanded": lit("false")}}]},
    "resourcePackages": [
        {"name": "SharedResources", "type": "SharedResources",
         "items": [{"name": BASE, "path": f"BaseThemes/{BASE}.json", "type": "BaseTheme"}]},
        {"name": "RegisteredResources", "type": "RegisteredResources",
         "items": [{"name": "FeuxHeticVert.json", "path": "FeuxHeticVert.json", "type": "CustomTheme"}]}],
    "settings": {"useStylableVisualContainerHeader": True, "exportDataMode": "AllowSummarized",
                 "defaultDrillFilterOtherVisuals": True, "allowChangeFilterTypes": True,
                 "useEnhancedTooltips": True, "useDefaultAggregateDisplayName": True}})
(rp / "StaticResources/SharedResources/BaseThemes").mkdir(parents=True)
shutil.copy(ICI / "theme" / f"{BASE}.json", rp / "StaticResources/SharedResources/BaseThemes")
ecrire(rp / "StaticResources/RegisteredResources/FeuxHeticVert.json", THEME)
ecrire(d / "pages/pages.json", {"$schema": SCH + "pagesMetadata/1.1.0/schema.json",
                                "pageOrder": [p[0] for p in PAGES], "activePageName": PAGES[0][0]})
for pid, nom, vcs, sans_filtre in PAGES:
    page = {"$schema": SCH + "page/2.1.0/schema.json", "name": pid, "displayName": nom,
            "displayOption": "FitToPage", "height": 745, "width": 1280}
    if sans_filtre:
        page["visualInteractions"] = [{"source": a, "target": b, "type": "NoFilter"} for a, b in sans_filtre]
    ecrire(d / f"pages/{pid}/page.json", page)
    for i, vc in enumerate(vcs):
        vc["position"]["z"] = vc["position"]["tabOrder"] = i
        if vc["position"]["y"] >= 60:  # tout ce qui est sous le bandeau descend de 25 px
            vc["position"]["y"] += 25
        ecrire(d / f"pages/{pid}/visuals/{vc['name']}/visual.json", vc)
(rp / "definition.pbir").write_text(json.dumps(
    {"version": "4.0", "datasetReference": {"byPath": {"path": "../Feux.SemanticModel"}}}), encoding="utf-8")
(ICI / "Feux.pbip").write_text(json.dumps(
    {"version": "1.0", "artifacts": [{"report": {"path": "Feux.Report"}}],
     "settings": {"enableAutoRecovery": True}}, indent=2), encoding="utf-8")
print("Projet ecrit :", ICI / "Feux.pbip")
