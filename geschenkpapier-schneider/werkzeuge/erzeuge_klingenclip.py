"""Klingenclip: Klemmplatte mit zwei geschlitzten Federstiften statt der M3-Schrauben
an der Trapezklinge des Papierschneiders.

Erzeugt stl/klingenclip_{locker,std,fest}.stl (Stift-Ø 2,9 / 3,1 / 3,3 mm), druckfertig:
Außenseite auf dem Bett, Stifte nach oben.
Aufruf: python werkzeuge/erzeuge_klingenclip.py  (pip install trimesh manifold3d numpy)
"""
import pathlib

import manifold3d as mf
import numpy as np
import trimesh

HIER = pathlib.Path(__file__).resolve().parent.parent

# --- Klingentasche im Original (Objektkoordinaten der Blank-3MF, Tasche in der Fläche y = -52,51) ---
P0 = np.array([-45.0, -62.13])   # Unterkante der Tasche (Klingenrücken) in x/z
P1 = np.array([-27.79, -75.89])
HOLES = [np.array([-40.55, -61.9]), np.array([-35.55, -65.9])]  # Bohrungen Ø 2,9, 5 mm tief
Y_FACE, Y_FLOOR, Y_HOLE_BOT = -52.51, -49.49, -44.49
BLADE = 0.60                       # Klingendicke

# --- Clip ---
PLATE_T0, PLATE_T1 = 1.0, 0.5      # Abstand zu den Taschenenden
PLATE_V0, PLATE_V1 = 0.2, 8.5      # Band über dem Klingenrücken
CHAMFER = 1.2                      # Hebelfase an der oberen Längskante
SLOT, SLOT_LEN = 0.8, 3.6          # Schlitz der Federstifte
VARIANTEN = {"locker": 2.90, "std": 3.10, "fest": 3.30}

u = (P1 - P0) / np.linalg.norm(P1 - P0)
n = np.array([-u[1], u[0]])
if n[1] < 0:
    n = -n


def local(p):
    d = p - P0
    return d @ u, d @ n


def clip(pin_d):
    dicke = (Y_FLOOR - BLADE) - (Y_FACE + 0.06)        # sitzt auf der Klinge, außen ~bündig
    stift = (Y_HOLE_BOT - 0.5) - (Y_FLOOR - BLADE)
    laenge = np.linalg.norm(P1 - P0)
    t0, t1, v0, v1 = PLATE_T0, laenge - PLATE_T1, PLATE_V0, PLATE_V1
    teil = mf.Manifold.extrude(mf.CrossSection([[[t0, v0], [t1, v0], [t1, v1], [t0, v1]]]), dicke)
    keil = [[t, vv, ss] for t in (t0 - 1, t1 + 1)
            for vv, ss in ((v1 + 0.01, -0.01), (v1 - CHAMFER, -0.01), (v1 + 0.01, CHAMFER))]
    teil = teil - mf.Manifold.hull_points(keil)
    r = pin_d / 2
    for h in HOLES:
        t, v = local(h)
        p = (mf.Manifold.cylinder(stift - 0.5, r, r, 64).translate([0, 0, dicke])
             + mf.Manifold.cylinder(0.5, r, r - 0.45, 64).translate([0, 0, dicke + stift - 0.5]))
        p = p - mf.Manifold.cube([pin_d + 1, SLOT, SLOT_LEN]).translate(
            [-(pin_d + 1) / 2, -SLOT / 2, dicke + stift - SLOT_LEN + 0.01])
        teil = teil + p.translate([t, v, 0])
    g = teil.to_mesh()
    m = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts))
    # (t, -v, s) ist eine echte Bewegung des Bauteils (t, v, s) -> Modell ist gespiegelt
    m = trimesh.Trimesh(m.vertices * [1, -1, 1], m.faces[:, ::-1])
    m.apply_translation(-m.bounds[0])
    assert m.is_watertight
    return m


def main():
    (HIER / "stl").mkdir(exist_ok=True)
    for name, d in VARIANTEN.items():
        m = clip(d)
        m.export(HIER / "stl" / f"klingenclip_{name}.stl")
        print(f"{name}: Stift Ø {d} mm, {np.round(m.extents, 2)} mm, {m.volume:.1f} mm³")


if __name__ == "__main__":
    main()
