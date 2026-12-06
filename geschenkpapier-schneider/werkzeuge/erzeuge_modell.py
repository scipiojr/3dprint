"""Klingenaufnahme für die Abrollerklinge am Klebeband-Block des Gift Wrap Cutter.

Erzeugt aus den Originalen in ../originale/:
  stl/klingenaufnahme_teil_verbreiterung.stl      Teil (wird angefügt)
  stl/klingenaufnahme_negativteil_ausschnitte.stl Negativteil (wird abgezogen)
  stl/gift_wrap_cutter_<variante>_klingenaufnahme.stl  fertige Varianten
  gift_wrap_cutter_blank_klingenaufnahme.3mf      Blank-Projekt mit Druckeinstellungen

Beide Korrektur-STLs liegen im Objekt-Koordinatensystem der Blank-3MF.
Aufruf: python werkzeuge/erzeuge_modell.py  (pip install trimesh manifold3d numpy)
"""
import pathlib
import re
import zipfile

import manifold3d as mf
import numpy as np
import trimesh

HIER = pathlib.Path(__file__).resolve().parent.parent
ORIG = HIER / "originale"
BLANK_3MF = ORIG / "Gift+Wrap+Cutter+Deluxe+(Blank).3mf"

# --- Klebeband-Block im Original (gemessen) ---
TOP = 26.65      # Oberseite des Blocks
XFACE = 4.5      # Vorderkante, an der früher die Zähne saßen

# --- Klinge (aus Produktbild, Maßstab 25 mm Breite) ---
W = 25.0                      # Breite entlang der Zähne
FLAT = 10.5                   # flacher Teil bis zur Biegekante
T_SHEET = 0.5                 # Blechdicke (geschätzt)
HOLE_X, HOLE_D = 6.9, 4.0     # Mittelloch: Abstand zur Oberkante, Durchmesser
DIMP_X, DIMP_DY, DIMP_D = 4.0, 7.25, 6.0  # Hütchen: Abstand Oberkante, ±y zur Mitte, Ø
BEND_OUT = 0.2                # Biegekante so weit vor der Blockkante

# --- Aufnahme ---
CL = 0.2                      # Spiel je Seite
WALL = 1.8                    # Seitenwand auf der verbreiterten Seite
Y0 = 22.2                     # Taschenbeginn auf der Griffseite
REC_D, REC_H = DIMP_D + 0.6, 1.6   # Mulde für Hütchen
MAG6_D, MAG6_H = 6.2, 2.05         # Magnet 6 x 2 unter jeder Mulde
MAG4_D, MAG4_H = 4.15, 2.05        # Magnet 4 x 2 hinter dem Schraubloch
SCREW_D, SCREW_DEPTH = 2.6, 12.0   # M3 selbstschneidend

Y1 = Y0 + W + 2 * CL
YC = (Y0 + Y1) / 2
XTOP = XFACE + BEND_OUT - FLAT
PZ = TOP - T_SHEET


def to_manifold(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                               tri_verts=np.asarray(m.faces, np.uint32)))


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts))


def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl(x, y, z0, h, d):
    return mf.Manifold.cylinder(h, d / 2, d / 2, 64).translate([x, y, z0])


def prism_xz(poly, y0, y1):
    """Polygon in (x, z), gegen den Uhrzeigersinn, entlang y extrudiert."""
    p = mf.Manifold.extrude(mf.CrossSection([poly]), y1 - y0)
    return p.rotate([90, 0, 0]).translate([0, y1, 0])


def korrekturkoerper():
    add = prism_xz([[-15.6, 9.5], [XFACE, 9.5], [XFACE, TOP], [-15.6, TOP]], 45.3, Y1 + WALL)
    teile = [
        box(XFACE - 0.05, 7, Y0 - 0.05, 46, 24, 29),                 # alte Zähne
        box(XTOP - CL, XFACE + 5, Y0, Y1, PZ, TOP + 5),             # Tasche
        prism_xz([[XFACE, PZ - 2.2], [XFACE + 1, PZ - 2.2],         # Schräge unter Biegung
                  [XFACE + 1, PZ + 0.01], [XFACE - 1.2, PZ + 0.01]], Y0, Y1),
    ]
    for s in (-1, 1):
        x, y = XTOP + DIMP_X, YC + s * DIMP_DY
        teile += [cyl(x, y, PZ - REC_H, REC_H + 0.01, REC_D),
                  cyl(x, y, PZ - REC_H - MAG6_H, MAG6_H + 0.01, MAG6_D)]
    teile.append(cyl(XTOP - CL + MAG4_D / 2 + 0.3, YC, PZ - MAG4_H, MAG4_H + 0.01, MAG4_D))
    teile.append(cyl(XTOP + HOLE_X, YC, TOP - SCREW_DEPTH, SCREW_DEPTH + 0.5, SCREW_D))
    sub = teile[0]
    for t in teile[1:]:
        sub = sub + t
    return add, sub


def lade_blank():
    with zipfile.ZipFile(BLANK_3MF) as z:
        name = next(n for n in z.namelist() if n.startswith("3D/Objects/") and n.endswith(".model"))
        txt = z.read(name).decode("utf8")
    v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', txt), float)
    f = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', txt), int)
    return trimesh.Trimesh(v, f, process=True)


def schreibe_3mf(mesh, ziel):
    vs = "".join(f'<vertex x="{x:.5f}" y="{y:.5f}" z="{z:.5f}"/>' for x, y, z in mesh.vertices)
    ts = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in mesh.faces)
    with zipfile.ZipFile(BLANK_3MF) as zin, zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            d = zin.read(it.filename)
            if it.filename.startswith("3D/Objects/") and it.filename.endswith(".model"):
                t = d.decode("utf8")
                t = re.sub(r"<vertices>.*?</vertices>", lambda _: f"<vertices>{vs}</vertices>", t, flags=re.S)
                t = re.sub(r"<triangles>.*?</triangles>", lambda _: f"<triangles>{ts}</triangles>", t, flags=re.S)
                d = t.encode("utf8")
            zout.writestr(it, d)


def main():
    out_stl = HIER / "stl"
    out_stl.mkdir(exist_ok=True)
    add, sub = korrekturkoerper()
    to_trimesh(add).export(out_stl / "klingenaufnahme_teil_verbreiterung.stl")
    to_trimesh(sub).export(out_stl / "klingenaufnahme_negativteil_ausschnitte.stl")

    blank = lade_blank()
    blank_mod = to_trimesh((to_manifold(blank) + add) - sub)
    assert blank_mod.is_watertight and blank_mod.body_count == 1
    schreibe_3mf(blank_mod, HIER / "gift_wrap_cutter_blank_klingenaufnahme.3mf")
    dv_ref = blank_mod.volume - blank.volume
    print(f"blank: Volumenänderung {dv_ref:+.1f} mm³")

    # Prüfpunkte: Ecken des Klebeband-Blocks im Original
    v = blank.vertices
    probe = v[(v[:, 0] > -17) & (v[:, 0] < 6) & (v[:, 1] > 20) & (v[:, 1] < 47) & (v[:, 2] > 8) & (v[:, 2] < 28)]

    for f in sorted(ORIG.glob("Gift+Wrap+Cutter+(*).stl")):
        variante = f.stem.split("(")[1].rstrip(")").replace("+", "_").lower()
        m = trimesh.load(f)
        t = m.bounds.mean(0) - blank.bounds.mean(0)    # Varianten sind nur verschoben
        _, d, _ = trimesh.proximity.closest_point(m, probe + t)
        if d.max() > 0.01:
            raise SystemExit(f"{variante}: Block passt nicht zum Original (max {d.max():.3f} mm)")
        res = (to_manifold(m) + add.translate(t.tolist())) - sub.translate(t.tolist())
        if str(res.status()) != "Error.NoError":
            raise SystemExit(f"{variante}: Boolean fehlgeschlagen ({res.status()})")
        dv = res.volume() - to_manifold(m).volume()
        assert abs(dv - dv_ref) < 1.0, (variante, dv, dv_ref)
        to_trimesh(res).export(out_stl / f"gift_wrap_cutter_{variante}_klingenaufnahme.stl")
        print(f"{variante}: Versatz {np.round(t, 3)}, Volumenänderung {dv:+.1f} mm³")


if __name__ == "__main__":
    main()
