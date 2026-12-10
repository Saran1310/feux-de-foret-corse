"""Convertit les contours des departements (GeoJSON) en traces SVG legers pour la carte du rapport.

Source : france-geojson (Gregoire David), departements-version-simplifiee.geojson, issu
d'Admin Express (IGN) et de data.gouv.fr, Licence Ouverte 2.0 :
https://github.com/gregoiredavid/france-geojson

Usage : python powerbi/preparer_carte.py <chemin du geojson>
Sortie : powerbi/geo/departements_svg.csv (code, nom, trace SVG), lu par generer_powerbi.py.
Le trace est projete (equirectangulaire corrige a 46,5 degres de latitude), simplifie
(Douglas-Peucker) et ecrit en coordonnees entieres dans un cadre de 600 x 600.
"""
import csv
import json
import math
import sys
from pathlib import Path

TAILLE, MARGE, TOLERANCE = 600, 10, 0.9
COS = math.cos(math.radians(46.5))


def simplifier(points, tol):
    if len(points) < 3:
        return points
    (x1, y1), (x2, y2) = points[0], points[-1]
    dx, dy = x2 - x1, y2 - y1
    norme = math.hypot(dx, dy) or 1e-9
    dmax, imax = 0, 0
    for i, (x, y) in enumerate(points[1:-1], 1):
        d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / norme
        if d > dmax:
            dmax, imax = d, i
    if dmax <= tol:
        return [points[0], points[-1]]
    return simplifier(points[:imax + 1], tol)[:-1] + simplifier(points[imax:], tol)


def anneaux(geom):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    for poly in polys:
        yield poly[0]  # contour exterieur seulement (aucune enclave visible a cette echelle)


src = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
tous = [(lon * COS, lat) for f in src["features"] for a in anneaux(f["geometry"]) for lon, lat in a]
xmin, xmax = min(p[0] for p in tous), max(p[0] for p in tous)
ymin, ymax = min(p[1] for p in tous), max(p[1] for p in tous)
echelle = (TAILLE - 2 * MARGE) / max(xmax - xmin, ymax - ymin)


def proj(lon, lat):
    return ((lon * COS - xmin) * echelle + MARGE, (ymax - lat) * echelle + MARGE)


lignes = []
for f in src["features"]:
    traces = []
    for a in anneaux(f["geometry"]):
        brut = [proj(lon, lat) for lon, lat in a]
        mi = len(brut) // 2  # contour ferme : on simplifie chaque moitie separement
        pts = simplifier(brut[:mi + 1], TOLERANCE)[:-1] + simplifier(brut[mi:], TOLERANCE)
        pts = [(round(x), round(y)) for x, y in pts]
        pts = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
        if len(pts) < 3:
            continue
        x0, y0 = pts[0]
        rel = " ".join(f"{x - px} {y - py}" for (px, py), (x, y) in zip(pts, pts[1:]))
        traces.append(f"M{x0} {y0}l{rel}z")
    lignes.append((f["properties"]["code"], f["properties"]["nom"], "".join(traces)))

sortie = Path(__file__).resolve().parent / "geo" / "departements_svg.csv"
sortie.parent.mkdir(exist_ok=True)
with open(sortie, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["departement", "nom", "trace"])
    w.writerows(sorted(lignes))
total = sum(len(t) for *_, t in lignes)
print(f"{len(lignes)} departements, {total} caracteres de trace, cadre {TAILLE} x {TAILLE}")
