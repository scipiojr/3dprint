"""Exportiert alle Druckteile aus stiftehalter.scad nach stl/ (private Logos in den privaten Ordner, siehe motive.py).

Aufruf (im Projektordner):  python3 -I werkzeuge/export_alle.py
Benoetigt: OpenSCAD (2021.01 reicht), Python mit numpy, trimesh, manifold3d.

Die gravierte Front wird nicht in OpenSCAD 2021 (CGAL) gerendert, das dauert mit
dem Logo-Relief ueber 20 Minuten. Stattdessen exportiert OpenSCAD den Koerper
ohne Gravur und die drei Relief-Ebenen getrennt; manifold3d zieht sie ab.
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import trimesh
import manifold3d as m

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from motive import motive, ballast   # noqa: E402
PROJEKT = os.path.dirname(HIER)
SCAD = os.path.join(PROJEKT, "stiftehalter.scad")
STL = os.path.join(PROJEKT, "stl")

TEILE = [
    # (Zieldatei, variante, part)
    ("gemeinsam/becher_links.stl", "logo_steckbar", "becher_links"),
    ("gemeinsam/becher_rechts.stl", "logo_steckbar", "becher_rechts"),
    ("variante_logo_steckbar/vorne_mit_pinloechern.stl", "logo_steckbar", "vorne"),
]
if ballast():   # Sandkammer nur in der kompakten Fassung
    TEILE += [("gemeinsam/deckel_sandkammer.stl", "logo_steckbar", "deckel"),
              ("gemeinsam/bajonett_test.stl", "logo_steckbar", "bajonett_test")]
# Steckbares Logo: je Motiv (logo/ und privat/logo/) Grundplatte mit Pins + 4 Farbschichten.
# Ziel relativ zum Projektordner, damit private Motive in privat/stl/ landen.
LOGO_TEILE = ["logo_basis", "logo_weiss", "logo_hellrosa", "logo_pink", "logo_dunkel"]
TEILE = [("stl/" + t[0],) + t[1:] for t in TEILE]
TEILE += [(f"{mo['stl_ordner']}/{t}.stl", "logo_steckbar", t, mo["name"], mo["logo_ordner"])
          for mo in motive() for t in LOGO_TEILE]


def openscad(scad, ziel, defs=()):
    cmd = ["openscad", "-o", ziel]
    for d in defs:
        cmd += ["-D", d]
    cmd.append(scad)
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=PROJEKT)
    fehler = [z for z in r.stderr.splitlines() if re.search(r"WARNING|ERROR", z)]
    if r.returncode != 0 or fehler:
        raise RuntimeError(f"{ziel}: " + "\n".join(fehler or [r.stderr[-500:]]))
    return ziel


def manifold_aus(pfad):
    t = trimesh.load(pfad, force="mesh")
    t.merge_vertices()
    return m.Manifold(m.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                             tri_verts=np.asarray(t.faces, np.uint32)))


def exportiere_teil(eintrag):
    datei, variante, part = eintrag[:3]
    motiv, ordner = eintrag[3:5] if len(eintrag) > 3 else ("silhouette", "logo/")
    ziel = os.path.join(PROJEKT, datei)
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    openscad(SCAD, ziel, [f'variante="{variante}"', f'part="{part}"', f'logo_motiv="{motiv}"',
                          f'logo_ordner="{ordner}"'])
    return datei


def exportiere_graviert(tmp):
    # Quelle ohne Gravur und ohne Ausgabe (part = "keins")
    quelle = open(SCAD).read()
    quelle = quelle.replace('variante = "logo_steckbar";', 'variante = "logo_graviert";', 1)
    quelle = quelle.replace('part = "alles";', 'part = "keins";', 1)
    zeile = '        if (variante == "logo_graviert") logo_gravur();'
    assert zeile in quelle, "Gravur-Zeile in stiftehalter.scad nicht gefunden"
    quelle = quelle.replace(zeile, "        // Gravur: wird in export_alle.py abgezogen")
    lib = os.path.join(PROJEKT, "_export_graviert_tmp.scad")   # im Projektordner wegen logo/-Pfaden
    open(lib, "w").write(quelle)
    try:
        auftraege = {"koerper": "vorne();"}
        for name, tiefe in [("dunkel", "gravur_dunkel"), ("pink", "gravur_pink"), ("hellrosa", "gravur_hell")]:
            auftraege[name] = f'logo_gravur_ebene("{name}", {tiefe});'
        dateien = {}
        for name, code in auftraege.items():
            scad = os.path.join(PROJEKT, f"_export_graviert_{name}.scad")
            open(scad, "w").write(f"include <{os.path.basename(lib)}>\n{code}\n")
            dateien[name] = (scad, os.path.join(tmp, f"{name}.stl"))
        with ThreadPoolExecutor() as ex:
            list(ex.map(lambda kv: openscad(kv[0], kv[1]), dateien.values()))
    finally:
        for f in os.listdir(PROJEKT):
            if f.startswith("_export_graviert"):
                os.remove(os.path.join(PROJEKT, f))
    k = manifold_aus(dateien["koerper"][1])
    for name in ["dunkel", "pink", "hellrosa"]:
        k = k - manifold_aus(dateien[name][1])
    k = max(k.decompose(), key=lambda c: c.volume())   # volumenlose Splitter weg
    k = k.simplify(0.001)   # Mikro-Kanten < 1 µm entfernen, sonst nach float32-STL nicht dicht
    mesh = k.to_mesh()
    trimesh.Trimesh(np.asarray(mesh.vert_properties[:, :3], float), np.asarray(mesh.tri_verts),
                    process=False).export(os.path.join(STL, "variante_logo_graviert/vorne_logo_graviert.stl"))
    return "variante_logo_graviert/vorne_logo_graviert.stl"


def main():
    for d in ["gemeinsam", "variante_logo_steckbar", "variante_logo_graviert"]:
        os.makedirs(os.path.join(STL, d), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor() as ex:
        jobs = [ex.submit(exportiere_teil, e) for e in TEILE] + [ex.submit(exportiere_graviert, tmp)]
        for j in jobs:
            print("ok", j.result())


if __name__ == "__main__":
    sys.exit(main())
