"""Prüft, ob Deckel-Innengewinde und Box-Außengewinde (Variante 2) kollisionsfrei passen.

Das Gewinde passt in genau einer Drehlage; das Skript dreht die Box in 60°-Schritten,
rendert jeweils die Schnittmenge mit OpenSCAD und misst ihr Volumen.
Erwartung: in mindestens einer Lage Volumen 0 (leer).
Braucht OpenSCAD + BOSL2 und Python mit trimesh. Dauer: einige Minuten.
Aufruf: python3 werkzeuge/pruefe_gewinde.py
"""
import os, subprocess, tempfile
import trimesh

ordner = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scad = os.path.join(ordner, "adventskerze.scad")

for winkel in range(0, 360, 60):
    with tempfile.TemporaryDirectory() as tmp:
        test = os.path.join(tmp, "t.scad")
        with open(test, "w") as f:
            f.write(f'include <{scad}>\n'
                    f'intersection(){{ down(stopf_boss+gew_l+master_h-(gew_l-1)) zrot({winkel}) box2_rumpf(master_h);'
                    f' up(deckel_t) xrot(180) deckel2(); }}\n')
        out = os.path.join(tmp, "t.stl")
        r = subprocess.run(["openscad", "-o", out, "-D", 'teil="keins"', test], capture_output=True, text=True)
        if "Current top level object is empty" in r.stderr or not os.path.exists(out):
            print(f"{winkel:3d}°: keine Überschneidung")
        else:
            print(f"{winkel:3d}°: Überschneidung {abs(trimesh.load(out).volume):.1f} mm³")
