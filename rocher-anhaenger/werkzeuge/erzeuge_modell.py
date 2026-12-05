#!/usr/bin/env python3
"""Ergänzt die Rocher-Anhänger (Weihnachtsbäume, Schneeflocken, Rentier) um eine Aufhänge-Öse.

Eingabe:  originale/<name>.stl  (nicht im Repo, siehe README)
Ausgabe:  stl/<name>.stl

Benötigt: numpy trimesh manifold3d shapely
"""
import argparse
import os

import manifold3d as mf
import numpy as np
import shapely.geometry as g
import shapely.ops as o
import trimesh

# ---------------------------------------------------------------- Parameter
R_AUSSEN = 6.5   # Außenradius der Öse (Ø 13 mm)
R_LOCH = 2.75    # Lochradius (Ø 5,5 mm)
FASE = 0.8       # Fase an beiden Lochkanten
WAND_MIN = 2.2   # Schneeflocke: Mindestwand zwischen Loch und Modell
SCHLIESSEN = 1.5 # Schneeflocke: Radius, mit dem Spalte zwischen Öse und Zacken gefüllt werden

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Art der Öse je Modell
MODELLE = {
    "weihnachtsbaum_1": "spitze",
    "weihnachtsbaum_2": "spitze",
    "schneeflocke_1": "zwischen_zacken",
    "schneeflocke_2": "zwischen_zacken",
    "schneeflocke_3": "zwischen_zacken",
    "rentier": "zwischen_geweih",
}


def zu_trimesh(m):
    q = m.to_mesh()
    return trimesh.Trimesh(q.vert_properties[:, :3], q.tri_verts)


def loch(x, y, h):
    """Durchgangsloch mit Fase oben und unten."""
    return (mf.Manifold.cylinder(h + 2, R_LOCH, R_LOCH, 64).translate((x, y, -1))
            + mf.Manifold.cylinder(FASE + 0.01, R_LOCH + FASE, R_LOCH, 64).translate((x, y, -0.01))
            + mf.Manifold.cylinder(FASE + 0.01, R_LOCH, R_LOCH + FASE, 64).translate((x, y, h - FASE)))


def oese_mit_hals(x, y_ring, y_hals, r_hals, h):
    ring = mf.CrossSection.circle(R_AUSSEN, 96).translate((x, y_ring))
    hals = mf.CrossSection.circle(r_hals, 48).translate((x, y_hals))
    return mf.Manifold.extrude(mf.CrossSection.batch_hull([ring, hals]), h)


def querschnitt(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    return o.unary_union([g.Polygon(e[:, :2]) for e in s.discrete]).buffer(0)


def zu_crosssection(poly):
    loops = []
    for p in getattr(poly, "geoms", [poly]):
        p = g.polygon.orient(p, 1)
        loops.append(list(p.exterior.coords)[:-1])
        loops += [list(r.coords)[:-1] for r in p.interiors]
    return mf.CrossSection(loops)


def spitze(m):
    """Öse auf der höchsten Spitze (Weihnachtsbaum)."""
    h, ty = m.bounds[1, 2], m.bounds[1, 1]
    v = m.vertices
    x = v[v[:, 1] > ty - 0.5][:, 0].mean()
    y = ty + 4.0  # Loch beginnt 1,25 mm über der Spitze
    zusatz = oese_mit_hals(x, y, ty - 5, 2.5, h)
    return m, zusatz, (x, y)


def zwischen_geweih(m):
    """Rentier: Öse in der V-Lücke zwischen den Geweihen, Hals zur Stirn."""
    h = m.bounds[1, 2]
    x = m.center_mass[0]
    p = querschnitt(m, h / 2)
    # Stirn: oberster Punkt der Kopfkontur auf der Mittelachse unterhalb der Lücke
    strahl = g.LineString([(x, m.center_mass[1]), (x, m.bounds[1, 1] + 1)]).intersection(p)
    stirn = min(q.bounds[3] for q in getattr(strahl, "geoms", [strahl]))
    y = stirn + 11.0
    zusatz = oese_mit_hals(x, y, stirn - 2.5, 3.0, h)
    return m, zusatz, (x, y)


def zwischen_zacken(m):
    """Schneeflocke um 30° drehen, Öse mittig zwischen den beiden oberen Zacken."""
    h = m.bounds[1, 2]
    c = m.center_mass.copy()
    c[2] = 0
    m = m.copy()
    m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(30), [0, 0, 1], c))
    p = querschnitt(m, h / 2)
    x, y = c[0], c[1] + 20
    while g.Point(x, y).buffer(R_LOCH + WAND_MIN).intersects(p):
        y += 0.1
    ring = g.Point(x, y).buffer(R_AUSSEN, 128)
    zone = g.Point(x, y).buffer(R_AUSSEN + 3, 128)
    flaeche = (p.intersection(zone).union(ring)
               .buffer(SCHLIESSEN, 64).buffer(-SCHLIESSEN, 64)
               .intersection(zone.buffer(-0.01)).union(ring)
               .difference(g.Point(x, y).buffer(R_LOCH + 0.3, 64)))
    zusatz = mf.Manifold.extrude(zu_crosssection(flaeche), h)
    return m, zusatz, (x, y)


VERFAHREN = {"spitze": spitze, "zwischen_geweih": zwischen_geweih, "zwischen_zacken": zwischen_zacken}


def erzeuge(name):
    m = trimesh.load(os.path.join(BASIS, "originale", name + ".stl"))
    vol0 = m.volume
    m, zusatz, (x, y) = VERFAHREN[MODELLE[name]](m)
    h = m.bounds[1, 2]
    neu = trimesh.boolean.union([m, zu_trimesh(zusatz)], engine="manifold")
    neu = trimesh.boolean.difference([neu, zu_trimesh(loch(x, y, h))], engine="manifold")
    assert neu.is_watertight and neu.body_count == 1, name
    os.makedirs(os.path.join(BASIS, "stl"), exist_ok=True)
    neu.export(os.path.join(BASIS, "stl", name + ".stl"))
    e = neu.extents
    print(f"{name:18s} {e[0]:5.1f} x {e[1]:5.1f} x {e[2]:4.1f} mm  "
          f"Öse +{(neu.volume - vol0) / 1000:.2f} cm³  "
          f"Schwerpunkt-Versatz x {neu.center_mass[0] - x:+.2f} mm")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("namen", nargs="*", default=list(MODELLE))
    for n in ap.parse_args().namen:
        erzeuge(n)
