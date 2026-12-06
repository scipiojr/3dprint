"""Erzeugt bilder/buchse.png (Ansichten) und bilder/schnitt.png (bemaßter Schnitt)."""
import sys, os
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
m = trimesh.load("druck/livarno_buchse_m20.stl")

fig = plt.figure(figsize=(10, 4.5))
for k, (el, az, title) in enumerate([(50, 30, "Steckseite (außen)"), (-40, 30, "Rückseite (innen, M20)")]):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    T = m.triangles
    n = m.face_normals
    sh = np.clip(n @ np.array([0.3, 0.3, 0.9]) * (1 if el > 0 else -1), 0.1, 1)
    ax.add_collection3d(Poly3DCollection(T, facecolors=plt.cm.Greys(0.25 + 0.6 * sh), edgecolor="none"))
    ax.set_xlim(-16, 16); ax.set_ylim(-16, 16); ax.set_zlim(-14, 18)
    ax.view_init(el, az); ax.axis("off"); ax.set_title(title)
plt.tight_layout(); plt.savefig("bilder/buchse.png", dpi=110)

# Schnitt in der Ebene y = 0 (durch beide Kontakte)
sec = m.section(plane_origin=[0, 0, 0], plane_normal=[0, 1, 0])
fig, ax = plt.subplots(figsize=(7, 6))
for e in sec.discrete:
    ax.plot(e[:, 0], e[:, 2], "k-", lw=1)
ax.axhline(0, color="tab:blue", lw=0.8, ls="--"); ax.text(14.5, 0.3, "Wand außen (z=0)", color="tab:blue", fontsize=8)
for x in (-3, 3):
    ax.add_patch(plt.Rectangle((x - 1.5, -2.5), 3, 12.5, color="goldenrod", alpha=0.5))
ax.text(0, -4.5, "Goldbuchsen 2 mm, 12,5 lang", ha="center", fontsize=8, color="darkgoldenrod")
ax.annotate("", (-3, 11.0), (3, 11.0), arrowprops=dict(arrowstyle="<->"))
ax.text(0, 11.5, "6,0", ha="center", fontsize=8)
ax.text(9.5, 13, "M17×1,5\nGewinde 9", fontsize=8)
ax.text(9.5, 5, "Schaft 5", fontsize=8)
ax.text(10.5, -7, "M20×1,5\nLänge 12", fontsize=8)
ax.text(-6.5, -9, "Vergusskammer\nø14", fontsize=8, ha="center")
ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.set_xlabel("x [mm]"); ax.set_ylabel("z [mm]")
ax.set_title("Schnitt durch die Kontakte")
plt.tight_layout(); plt.savefig("bilder/schnitt.png", dpi=110)
