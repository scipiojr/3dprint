#!/usr/bin/env python3
"""Draufsichten der fertigen Anhänger nach bilder/ (Schnitt auf halber Höhe, Öse rot)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import shapely.geometry as g
import shapely.ops as o
import trimesh

BASIS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMEN = ["weihnachtsbaum_1", "weihnachtsbaum_2", "rentier",
         "schneeflocke_1", "schneeflocke_2", "schneeflocke_3"]


def flaeche(m):
    s = m.section(plane_origin=[0, 0, m.bounds[1, 2] / 2], plane_normal=[0, 0, 1])
    loops = [g.Polygon(e[:, :2]) for e in s.discrete]
    p = g.Polygon()
    for l in sorted(loops, key=lambda q: -q.area):  # gerade/ungerade Verschachtelung
        p = p.symmetric_difference(l)
    return p


def zeichne(ax, p, farbe):
    for q in getattr(p, "geoms", [p]):
        if q.is_empty or q.geom_type != "Polygon":
            continue
        ax.fill(*q.exterior.xy, color=farbe, lw=0)
        for r in q.interiors:
            ax.fill(*r.xy, color="white", lw=0)


fig, axs = plt.subplots(2, 3, figsize=(15, 10))
for ax, n in zip(axs.flat, NAMEN):
    neu = flaeche(trimesh.load(os.path.join(BASIS, "stl", n + ".stl")))
    zeichne(ax, neu, "#2e7d32" if "baum" in n else "#8d6e63" if n == "rentier" else "#1e88e5")
    ax.set_title(n)
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(BASIS, "bilder", "uebersicht.png"), dpi=90)
print("bilder/uebersicht.png")
