"""Dossier de ROI de l'objectif de rang 1 (Q1, liste de 20 communes prioritaires).

Refait tous les chiffres de kpi/05_roi.md :
- le plafond du bénéfice, calculé sur la couche que lit l'indicateur de la Q1
  (export BDIFF de la Corse-du-Sud, couche bronze, mêmes règles que src/objectif_q1.py) ;
- les coûts et les bénéfices des trois scénarios, l'échéancier et le délai de retour ;
- la sensibilité (un paramètre à la fois) et l'hypothèse critique.

Usage :
    python src/roi_q1.py data/raw/bdiff_2A_2006_2025.csv

Statut des paramètres (voir kpi/05_roi.md, section 2) :
    S = sourcé (établi), E = estimé (calcul écrit à partir d'un chiffre sourcé), H = hypothèse.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from objectif_q1 import TAILLE_LISTE, classement, lire_bdiff  # noqa: E402

PREMIER_ETE, DERNIER_ETE = 2016, 2025  # étés de l'historique de la Q1 (D-018)
HORIZON = (2027, 2028, 2029)           # trois saisons après la décision

# --- Paramètres sourcés (S) ---
COUT_POINT_JOUR = 510      # S : € par point de surveillance et par jour, convention État - Collectivité de Corse 2026
AGENTS_PAR_PATROUILLE = 2  # S : « a minima deux agents » par patrouille, même convention
SERVICES_HA_AN = 970       # S : € par hectare de forêt et par an, Centre d'analyse stratégique (2009)
ANNEES_RECONSTITUTION = 10  # S : « 10 ans après l'incendie, l'ambiance forestière réapparaît » (ONF)
RESTAURATION_HA = {"bas": 5_000, "haut": 10_000}  # S : € par hectare à restaurer, ministère, juillet 2026

# --- Paramètres estimés (E) ---
COUT_JOUR_AGENT = COUT_POINT_JOUR / AGENTS_PAR_PATROUILLE  # E : 255 € par jour et par agent
SERVICES_PERDUS_HA = SERVICES_HA_AN * ANNEES_RECONSTITUTION  # E : 9 700 € par hectare

# --- Paramètres hypothèses (H) : jours de travail ajoutés par la recommandation ---
JOURS_INITIAUX = {
    "concertation SDIS 2A, DDT et forestiers-sapeurs pour inscrire la liste dans l'ordre d'opérations": 6,
    "consignes aux chefs de patrouille (19 patrouilles, 2 agents, un quart de journée)": 9.5,
}
JOURS_RECURRENTS = {
    "recalcul de la liste avant le 1er juin": 1,
    "mesure d'octobre (I1, I2, feux dans et hors liste) et confirmation BDIFF": 2,
    "saisie et transmission des feux de la saison par le SDIS 2A": 1,
}
MONTEE_EN_CHARGE = {2027: 0.5, 2028: 1.0, 2029: 1.0}  # H : première saison à moitié (liste nouvelle)

# --- Scénarios (H sauf la valeur de l'hectare, qui combine S et E) ---
SCENARIOS = {
    "prudent": {"effet": 0.01, "valeur_ha": SERVICES_PERDUS_HA, "report": 0.02},
    "central": {"effet": 0.05, "valeur_ha": (RESTAURATION_HA["bas"] + RESTAURATION_HA["haut"]) / 2
                + SERVICES_PERDUS_HA, "report": 0.01},
    "optimiste": {"effet": 0.10, "valeur_ha": RESTAURATION_HA["haut"] + SERVICES_PERDUS_HA, "report": 0.0},
}
# effet : part des hectares brûlés dans la liste que le meilleur placement évite (H)
# report : part des hectares brûlés hors liste ajoutée parce que les patrouilles quittent ces communes (H)


def plafond(chemin):
    """Feux et hectares d'été dans et hors liste, été par été (liste des 10 années précédentes)."""
    df = lire_bdiff(chemin)
    ete = df[df["ete"]]
    lignes = []
    for annee in range(PREMIER_ETE, DERNIER_ETE + 1):
        liste = classement(df, range(annee - 10, annee)).index[:TAILLE_LISTE]
        e = ete[ete["Année"] == annee]
        dans = e["Code INSEE"].isin(liste)
        juin = e.loc[dans & (e["date"].dt.month == 6), "ha"].sum()
        lignes.append((annee, int(dans.sum()), e.loc[dans, "ha"].sum(), int((~dans).sum()),
                       e.loc[~dans, "ha"].sum(), juin))
    return lignes


def couts(scenario, ha_hors, annee):
    """Coûts initiaux, récurrents et cachés de l'année (en €)."""
    initial = sum(JOURS_INITIAUX.values()) * COUT_JOUR_AGENT if annee == HORIZON[0] else 0.0
    recurrent = sum(JOURS_RECURRENTS.values()) * COUT_JOUR_AGENT
    cache = scenario["report"] * ha_hors * scenario["valeur_ha"] * MONTEE_EN_CHARGE[annee]
    return initial, recurrent, cache


def benefice(scenario, ha_dans, annee):
    return scenario["effet"] * ha_dans * scenario["valeur_ha"] * MONTEE_EN_CHARGE[annee]


def echeancier(scenario, ha_dans, ha_hors):
    lignes, cumul = [], 0.0
    for annee in HORIZON:
        ini, rec, cac = couts(scenario, ha_hors, annee)
        ben = benefice(scenario, ha_dans, annee)
        net = ben - ini - rec - cac
        cumul += net
        lignes.append((annee, ini, rec, cac, ben, net, cumul))
    return lignes


def roi(lignes):
    total_couts = sum(l[1] + l[2] + l[3] for l in lignes)
    total_ben = sum(l[4] for l in lignes)
    return (total_ben - total_couts) / total_couts, total_ben, total_couts


def retour(lignes):
    for l in lignes:
        if l[6] >= 0:
            return l[0]
    return None


def euros(x):
    return f"{x:,.0f} €".replace(",", " ")


def main(chemin):
    lignes = plafond(chemin)
    n = len(lignes)
    ha_dans = sum(l[2] for l in lignes) / n
    ha_hors = sum(l[4] for l in lignes) / n
    print(f"=== Plafond du bénéfice (étés {PREMIER_ETE}-{DERNIER_ETE}, liste des 10 années précédentes) ===")
    for annee, f_d, h_d, f_h, h_h, _ in lignes:
        print(f"  {annee} : dans la liste {f_d} feux, {h_d:.1f} ha ; hors liste {f_h} feux, {h_h:.1f} ha")
    print(f"  Moyenne par été : {ha_dans:.1f} ha dans la liste, {ha_hors:.1f} ha hors liste")
    total, juin = sum(l[2] for l in lignes), sum(l[5] for l in lignes)
    print(f"  Hectares de juin dans la liste (hors période des patrouilles) : {juin:.1f} sur {total:.1f}, "
          f"{100 * juin / total:.1f} %")
    sans_2017 = [l[2] for l in lignes if l[0] != 2017]
    print(f"  Sans l'été 2017 : {sum(sans_2017):.1f} ha, {sum(sans_2017) / len(sans_2017):.1f} ha par été")
    bas = [l[0] for l in lignes if l[2] < 16.1]
    print(f"  Étés sous 16,1 ha dans la liste (seuil de bascule) : {bas}")
    print(f"  Coût d'un jour-agent : {COUT_JOUR_AGENT:.0f} € ; services perdus par hectare : {euros(SERVICES_PERDUS_HA)}")
    for nom, sc in SCENARIOS.items():
        print(f"  Plafond monétaire ({nom}, valeur {euros(sc['valeur_ha'])} par ha) : "
              f"{euros(ha_dans * sc['valeur_ha'])} par été")

    print("\n=== Coûts ajoutés ===")
    print(f"  Initiaux : {sum(JOURS_INITIAUX.values())} jours-agent, "
          f"{euros(sum(JOURS_INITIAUX.values()) * COUT_JOUR_AGENT)}")
    print(f"  Récurrents : {sum(JOURS_RECURRENTS.values())} jours-agent par an, "
          f"{euros(sum(JOURS_RECURRENTS.values()) * COUT_JOUR_AGENT)} par an")

    print(f"\n=== Échéancier par scénario (horizon {HORIZON[0]}-{HORIZON[-1]}) ===")
    for nom, sc in SCENARIOS.items():
        ech = echeancier(sc, ha_dans, ha_hors)
        r, b, c = roi(ech)
        print(f"  {nom} : effet {sc['effet']:.0%}, report {sc['report']:.0%}")
        for annee, ini, rec, cac, ben, net, cum in ech:
            print(f"    {annee} : initiaux {euros(ini)}, récurrents {euros(rec)}, cachés {euros(cac)}, "
                  f"bénéfices {euros(ben)}, net {euros(net)}, cumul {euros(cum)}")
        rt = retour(ech)
        print(f"    ROI {r:.1%} (bénéfices {euros(b)}, coûts {euros(c)}), "
              f"retour : {rt if rt else 'pas dans l horizon'}")

    print("\n=== Sensibilité autour du scénario central (un paramètre à la fois) ===")
    base = SCENARIOS["central"]
    r0 = roi(echeancier(base, ha_dans, ha_hors))[0]
    print(f"  ROI central : {r0:.1%}")
    for param in ("effet", "valeur_ha", "report"):
        for facteur in (0.5, 1.5):
            sc = dict(base)
            sc[param] = base[param] * facteur
            print(f"  {param} x{facteur} : ROI {roi(echeancier(sc, ha_dans, ha_hors))[0]:.1%}")
    # Plafond des hectares dans la liste (un été calme ou sévère)
    for facteur in (0.5, 1.5):
        print(f"  hectares dans la liste x{facteur} : "
              f"ROI {roi(echeancier(base, ha_dans * facteur, ha_hors))[0]:.1%}")

    print("\n=== Bascule : variation qui ramène le ROI central à zéro ===")
    # ROI = 0 quand bénéfices = coûts. Effet, valeur et report sont linéaires : on résout directement.
    ech = echeancier(base, ha_dans, ha_hors)
    ben = sum(l[4] for l in ech)
    fixes = sum(l[1] + l[2] for l in ech)
    cache = sum(l[3] for l in ech)
    effet_zero = base["effet"] * (fixes + cache) / ben
    report_zero = base["report"] * (ben - fixes) / cache
    # valeur de l'hectare : bénéfice et coût caché varient ensemble
    valeur_zero = base["valeur_ha"] * fixes / (ben - cache)
    ha_zero = ha_dans * (fixes + cache) / ben
    for nom, v0, v in (("effet", base["effet"], effet_zero), ("report", base["report"], report_zero),
                       ("valeur_ha", base["valeur_ha"], valeur_zero), ("ha_dans", ha_dans, ha_zero)):
        print(f"  {nom} : {v0:.4g} -> {v:.4g} ({100 * (v - v0) / v0:+.0f} %)")
    # jours de travail : initiaux et récurrents ensemble, comparés au total de l'horizon
    jours_total = sum(JOURS_INITIAUX.values()) + len(HORIZON) * sum(JOURS_RECURRENTS.values())
    jours_zero = (ben - cache) / COUT_JOUR_AGENT
    print(f"  jours de travail (initiaux et récurrents) : {jours_total:.4g} -> {jours_zero:.4g} "
          f"({100 * (jours_zero - jours_total) / jours_total:+.0f} %)")

    print("\n=== Lien avec l'attribution ===")
    f_dans = sum(l[1] for l in lignes) / n
    print(f"  Feux d'été dans la liste : {f_dans:.1f} par été en moyenne")
    for nom, sc in SCENARIOS.items():
        print(f"  {nom} : hectares évités par été (saison pleine) {sc['effet'] * ha_dans:.1f} ha ; "
              f"si l'effet portait sur le nombre de feux, {sc['effet'] * f_dans:.1f} feux évités "
              f"({100 * sc['effet']:.0f} % des feux de la liste)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
