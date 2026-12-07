"""Erzeugt druckfertige 3MF-Dateien (eine pro Druckplatte) für einen ganzen Kranz:
4 Kerzen = 1 Master + 3 Slaves. Teile liegen gedreht und platziert auf einem
250 x 250 mm Bett (Anycubic Kobra 3 / S1), Material weißes PETG.

Bewusst OHNE eingebettetes Slicer-Profil: Der Anycubic Slicer Next (OrcaSlicer-Basis)
füllt fehlende Profilwerte mit Standardwerten auf und würde damit das Druckerprofil
(Bettgröße usw.) überschreiben. Ohne Profil übernimmt er nur die Geometrie und
nutzt die im Slicer gewählten Profile.

Braucht OpenSCAD + BOSL2 (für die Wachskappen-Varianten) und Python mit trimesh.
Aufruf: python3 werkzeuge/erzeuge_3mf.py
"""
import os, subprocess, tempfile, zipfile
import numpy as np
import trimesh

ORDNER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STL = os.path.join(ORDNER, "stl")
AUS = os.path.join(ORDNER, "3mf")
BETT = 250.0
WACHS_SEEDS = [7, 11, 23, 42]          # jede Kerze ein Unikat


def lade(pfad):
    m = trimesh.load(pfad, force="mesh")
    m.merge_vertices()
    return m


def wachs_varianten(tmp):
    teile = []
    for s in WACHS_SEEDS:
        p = os.path.join(tmp, f"wachs_{s}.stl")
        subprocess.run(["openscad", "-o", p, "-D", 'teil="wachs"', "-D", f"wachs_seed={s}",
                        os.path.join(ORDNER, "adventskerze.scad")], check=True, capture_output=True)
        teile.append((f"Wachskappe Kerze {len(teile)+1} (Form {s})", lade(p)))
    return teile


def platziere(mesh, cx, cy, drehung_z=0.0):
    m = mesh.copy()
    if drehung_z:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(drehung_z), [0, 0, 1]))
    lo, hi = m.bounds
    m.apply_translation([cx - (lo[0] + hi[0]) / 2, cy - (lo[1] + hi[1]) / 2, -lo[2]])
    return m


def schreibe_3mf(pfad, titel, teile):
    """teile: Liste (name, mesh) – bereits platziert (Bettkoordinaten 0..BETT)."""
    pruefe_abstaende(teile)
    obj_xml, build_xml = [], []
    for i, (name, m) in enumerate(teile, start=1):
        assert m.is_watertight, f"{name} ist nicht dicht"
        lo, hi = m.bounds
        assert lo[0] >= 2 and lo[1] >= 2 and hi[0] <= BETT - 2 and hi[1] <= BETT - 2, f"{name} ragt über das Bett"
        v = "\n".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in m.vertices)
        t = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in m.faces)
        obj_xml.append(f'<object id="{i}" name="{name}" type="model" pid="1" pindex="0">\n'
                       f'<mesh><vertices>\n{v}\n</vertices><triangles>\n{t}\n</triangles></mesh></object>')
        build_xml.append(f'<item objectid="{i}" printable="1"/>')
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="de-DE" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">\n'
             f'<metadata name="Title">{titel}</metadata>\n'
             '<metadata name="Designer">scipiojr/3dprint – adventskranz-kg-rohr</metadata>\n'
             '<metadata name="Description">Material: PETG weiß. Teile liegen in Druckorientierung, ohne Stützen.</metadata>\n'
             '<resources>\n<basematerials id="1"><base name="PETG weiß" displaycolor="#FFFFFFFF"/></basematerials>\n'
             + "\n".join(obj_xml) + '\n</resources>\n<build>\n' + "\n".join(build_xml) + '\n</build>\n</model>\n')
    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(pfad, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
    print(f"{os.path.basename(pfad)}: {len(teile)} Teile")


def pruefe_abstaende(teile, min_abstand=3.0):
    """Grundrisse (konvexe Hülle in XY) dürfen sich nicht näher als min_abstand kommen."""
    from shapely.geometry import MultiPoint
    umrisse = [(n, MultiPoint(m.vertices[:, :2]).convex_hull) for n, m in teile]
    for i in range(len(umrisse)):
        for j in range(i + 1, len(umrisse)):
            d = umrisse[i][1].distance(umrisse[j][1])
            assert d >= min_abstand, f"{umrisse[i][0]} und {umrisse[j][0]} nur {d:.1f} mm auseinander"


def raster(n, abstand):
    """Mittelpunkte für n Teile im 2x2-Raster um die Bettmitte."""
    c = BETT / 2
    pos = [(-1, 1), (1, 1), (-1, -1), (1, -1)]
    return [(c + dx * abstand / 2, c + dy * abstand / 2) for dx, dy in pos[:n]]


def main():
    os.makedirs(AUS, exist_ok=True)
    deckel = lade(os.path.join(STL, "deckel_stopfen.stl"))
    master = lade(os.path.join(STL, "box_master.stl"))
    slave = lade(os.path.join(STL, "box_slave.stl"))
    nh = lade(os.path.join(STL, "niederhalter_slave.stl"))
    lf = lade(os.path.join(STL, "wachslaeufer.stl"))
    sk = lade(os.path.join(STL, "schluessel.stl"))

    schreibe_3mf(os.path.join(AUS, "beide_varianten_4_deckel.3mf"), "Adventskranz – 4 Deckel",
                 [(f"Deckel Kerze {i+1}", platziere(deckel, x, y)) for i, (x, y) in enumerate(raster(4, 100))])

    with tempfile.TemporaryDirectory() as tmp:
        wachs = wachs_varianten(tmp)
    einzelkerzen(wachs[0][1], wachs[1][1], wachs[2][1])
    fussplatten()
    boxen_b()
    gelaenderhalter()
    schreibe_3mf(os.path.join(AUS, "beide_varianten_4_wachskappen.3mf"), "Adventskranz – 4 Wachskappen",
                 [(n, platziere(m, x, y)) for (n, m), (x, y) in zip(wachs, raster(4, 100))])

    p = raster(4, 98)
    schreibe_3mf(os.path.join(AUS, "variante1_boxen_master_slave.3mf"), "Adventskranz – Master- und Slave-Boxen",
                 [("Box Master", platziere(master, *p[0]))] +
                 [(f"Box Slave {i}", platziere(slave, *p[i])) for i in (1, 2, 3)])

    c = BETT / 2
    klein = [("Wachsläufer Satz 1", platziere(lf, c - 42, c + 25)),
             ("Wachsläufer Satz 2", platziere(lf, c + 42, c + 25))]
    klein += [(f"Niederhalter Slave {i+1}", platziere(nh, c - 20, c - 45 - i * 16)) for i in range(3)]
    klein += [("Schlüssel für die Box", platziere(sk, c + 62, c - 62))]
    schreibe_3mf(os.path.join(AUS, "variante1_laeufer_niederhalter_schluessel.3mf"), "Adventskranz – Wachsläufer, Niederhalter, Schlüssel", klein)


def einzelkerzen(wachs_master, wachs_slave, wachs_b):
    """Je ein 3MF mit allen Teilen für genau eine Kerze, inkl. flacher Fußplatte.
    4 runde Teile im 2x2-Raster, die 6 Wachsläufer einzeln am oberen und unteren Rand,
    Schlüssel bzw. Niederhalter waagerecht in der Mitte (freie Gasse zwischen den runden Teilen)."""
    c = BETT / 2
    deckel = lade(os.path.join(STL, "deckel_stopfen.stl"))
    fuss = lade(os.path.join(STL, "fussplatte_pfosten.stl"))
    laeufer = sorted(lade(os.path.join(STL, "wachslaeufer.stl")).split(only_watertight=True),
                     key=lambda m: -m.extents.max())
    def raender():
        teile, reihen = [], [laeufer[0::2], laeufer[1::2]]       # je 3 Läufer oben und unten
        for y, reihe in zip((13, BETT - 13), reihen):
            breite = sum(m.extents[0] for m in reihe) + 8 * (len(reihe) - 1)
            x = c - breite / 2
            for m in reihe:
                teile.append(("Wachsläufer", platziere(m, x + m.extents[0] / 2, y)))
                x += m.extents[0] + 8
        return teile
    p = raster(4, 102)
    gemeinsam = lambda wachs, box: ([("Deckel", platziere(deckel, *p[0])),
                                     ("Wachskappe", platziere(wachs, *p[1])),
                                     (box[0], platziere(box[1], *p[2])),
                                     ("Fußplatte (flach)", platziere(fuss, *p[3]))] + raender())
    schreibe_3mf(os.path.join(AUS, "variante1_kerze_master.3mf"), "Adventskranz – eine Master-Kerze",
                 gemeinsam(wachs_master, ("Box Master", lade(os.path.join(STL, "box_master.stl")))) +
                 [("Schlüssel für die Box", platziere(lade(os.path.join(STL, "schluessel.stl")), c, c))])
    schreibe_3mf(os.path.join(AUS, "variante1_kerze_slave.3mf"), "Adventskranz – eine Slave-Kerze",
                 gemeinsam(wachs_slave, ("Box Slave", lade(os.path.join(STL, "box_slave.stl")))) +
                 [("Niederhalter", platziere(lade(os.path.join(STL, "niederhalter_slave.stl")), c, c))])
    schreibe_3mf(os.path.join(AUS, "variante2_kerze.3mf"), "Adventskranz Variante 2 – eine komplette Kerze (ESP32 in der Kerze)",
                 gemeinsam(wachs_b, ("Box B", lade(os.path.join(STL, "box_b.stl")))) +
                 [("Schlüssel für die Box", platziere(lade(os.path.join(STL, "schluessel.stl")), c, c))])


def fussplatten():
    for datei, titel, abst in (("fussplatte_pfosten", "flach, ohne Höhenanschlag", 100),
                               ("fussplatte_pfosten_anschlag", "mit Höhenanschlag 40 mm", 100),
                               ("fussplatte_muffe", "Muffenseite, flach, ohne Höhenanschlag", 105),
                               ("fussplatte_muffe_anschlag", "Muffenseite, mit Höhenanschlag 40 mm", 105)):
        fp = lade(os.path.join(STL, datei + ".stl"))
        schreibe_3mf(os.path.join(AUS, "beide_varianten_4_" + datei.replace("fussplatte", "fussplatten") + ".3mf"),
                     f"Adventskranz – 4 Fußplatten für Zaunpfosten, {titel}",
                     [(f"Fußplatte Kerze {i+1}", platziere(fp, x, y)) for i, (x, y) in enumerate(raster(4, abst))])


def boxen_b():
    bb = lade(os.path.join(STL, "box_b.stl"))
    schreibe_3mf(os.path.join(AUS, "variante2_4_boxen.3mf"), "Adventskranz Variante 2 – 4 Kerzen-Boxen",
                 [(f"Box B Kerze {i+1}", platziere(bb, x, y)) for i, (x, y) in enumerate(raster(4, 98))])


def gelaenderhalter():
    kl = lade(os.path.join(STL, "gelaender_klemme.stl"))
    sr = lade(os.path.join(STL, "gelaender_schraube.stl"))
    teile = []
    for i, y in enumerate((70, 180)):
        teile += [(f"Klemme {i+1} (Stützen im Fenster)", platziere(kl, 80, y)),
                  (f"Druckschraube {i+1}", platziere(sr, 180, y))]
    schreibe_3mf(os.path.join(AUS, "beide_varianten_2_gelaenderhalter.3mf"),
                 "Adventskranz – 2 Geländerhalter (Klemme + Druckschraube, unter die Fußplatte schrauben)", teile)


if __name__ == "__main__":
    main()
