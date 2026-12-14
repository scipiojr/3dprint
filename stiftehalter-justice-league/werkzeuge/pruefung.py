"""Geometrie-Pruefung fuer stiftehalter.scad (Schnitte mit OpenSCAD, Flaechen in Python).

Aufruf (im Projektordner):  python3 -I werkzeuge/pruefung.py [motiv ...]
  ohne Angabe: alles; mit Motivnamen: nur die Logo-Pruefungen dieser Motive (schnell,
  z. B. nach einem neuen Logo - Becher und Grundgeometrie bleiben dann unberuehrt).
Prueft fuer beide Varianten in mehreren Hoehen:
  1. Mindestwand: Ring zwischen Innen-Ø und Innen-Ø + 2*wand liegt ganz im Material.
  2. Kollisionen: keine zwei Teile (inkl. montiertem Logo) ueberlappen.
  3. Pins: die Logo-Pins liegen vollstaendig in ihren Loechern.
Die Gravur wird fuer die Pruefung weggelassen (beruehrt nur die Frontflaeche, 1 mm tief).
Exit-Code 1 bei Fehlern.
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from motive import motive, ballast   # noqa: E402
PROJEKT = os.path.dirname(HIER)
SCAD = os.path.join(PROJEKT, "stiftehalter.scad")
GRENZE = 0.1   # mm²: kleinere Restflaechen sind Rundungssplitter

# Name: (montiert, lokal fuer Wandpruefung, Innen-Ø)
TEILE = {
    "vorne": ("vorne()", "vorne()", "vorne_di"),
    "rechts": ("platziere(rechts_w, rechts_di, rechts_r) becher_rechts()", "becher_rechts()", "rechts_di"),
    "links": ("platziere(links_w, links_di, links_r) becher_links()", "becher_links()", "links_di"),
}
HOEHEN = [2, 15, 40, 64, 90, 110, 122, 140]
MOTIVE = [(m["name"], m["logo_ordner"]) for m in motive()]   # inkl. privat/logo/, falls vorhanden


def flaeche_svg(text):
    """Summe der Polygonflaechen eines OpenSCAD-SVG-Exports (mit Vorzeichen je Kontur)."""
    summe = 0.0
    for d in re.findall(r'd="([^"]+)"', text):
        for teil in re.split(r"(?=M)", d):
            p = [tuple(map(float, x.split(","))) for x in re.findall(r"-?[\d.e+-]+,-?[\d.e+-]+", teil)]
            if len(p) >= 3:
                summe += 0.5 * sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]))
    return abs(summe)


def bibliothek(variante, motiv="silhouette", ordner="logo/"):
    q = open(SCAD).read()
    q = q.replace('variante = "logo_steckbar";', f'variante = "{variante}";', 1)
    q = q.replace('logo_motiv  = "silhouette";', f'logo_motiv  = "{motiv}";', 1)
    q = q.replace('logo_ordner = "logo/";', f'logo_ordner = "{ordner}";', 1)
    q = q.replace('part = "alles";', 'part = "keins";', 1)
    q = q.replace('        if (variante == "logo_graviert") logo_gravur();', "", 1)
    pfad = os.path.join(PROJEKT, f"_pruefung_{variante}_{motiv}.scad")
    open(pfad, "w").write(q)
    return pfad


def flaeche(lib, code, tmp, name):
    drei_d = code.startswith("3D:")          # 3D-Pruefung: Restvolumen (mm³) statt Restflaeche
    code = code[3:] if drei_d else code
    scad = os.path.join(PROJEKT, f"_pruefung_{name}.scad")
    open(scad, "w").write(f"include <{os.path.basename(lib)}>\n{code}\n")
    ziel = os.path.join(tmp, name + (".stl" if drei_d else ".svg"))
    r = subprocess.run(["openscad", "-o", ziel, scad], capture_output=True, text=True, cwd=PROJEKT)
    os.remove(scad)
    # Leeres Ergebnis = nichts ueberlappt / nichts fehlt. "Projection() failed" heisst: das Teil
    # hat in dieser Hoehe keinen Querschnitt (ueber seiner Oberkante), die Schnittmenge ist leer.
    if "top level object is empty" in r.stderr or "Projection() failed" in r.stderr:
        return 0.0
    if r.returncode != 0 or "ERROR" in r.stderr or not os.path.exists(ziel):
        raise RuntimeError(f"OpenSCAD-Fehler bei {name}: {r.stderr[-400:]}")
    if drei_d:
        import trimesh
        return abs(trimesh.load(ziel, force="mesh").volume)
    return flaeche_svg(open(ziel).read())


def schnitt(ausdruck, z):
    return f"projection(cut=true) translate([0, 0, -{z}]) {ausdruck};"


def main():
    fehler = []
    aufgaben = []
    with tempfile.TemporaryDirectory() as tmp:
        try:
            nur = sys.argv[1:]
            for variante in ([] if nur else ["logo_steckbar", "logo_graviert"]):
                lib = bibliothek(variante)
                teile = dict(TEILE)
                if variante == "logo_steckbar":
                    teile["logo"] = ("logo_montiert() logo_basis()", None, None)
                for z in HOEHEN:
                    for name, (_, lokal, di) in TEILE.items():
                        if di:
                            code = (f"difference() {{ difference() {{ circle(d = {di} + 2*wand - 0.2); "
                                    f"circle(d = {di} + 0.05); }} {schnitt(lokal, z)} }}")
                            hoehe = {"vorne": "vorne_h", "mitte": "mitte_h", "rechts": "rechts_h", "links": "links_h"}[name]
                            aufgaben.append((f"Wand {variante} {name} z={z}", lib, code, hoehe, z))
                    namen = list(teile)
                    for i, a in enumerate(namen):
                        for b in namen[i + 1:]:
                            code = f"intersection() {{ {schnitt(teile[a][0], z)} {schnitt(teile[b][0], z)} }}"
                            aufgaben.append((f"Kollision {variante} {a}-{b} z={z}", lib, code, None, z))
                # Sandkammer-Deckel: frei beim Einsetzen (0°) und geschlossen (-bj_dreh)
                for w, name in ([("0", "eingesetzt"), ("-bj_dreh", "geschlossen")] if ballast() else []):
                    code = ("3D:intersection() { vorne(); translate([0, 0, boden + kammer_h]) "
                            f"rotate([0, 0, {w}]) deckel(); }}")
                    aufgaben.append((f"Deckel {name} {variante}", lib, code, None, None))
                if variante == "logo_steckbar":
                    code = ("difference() { logo_montiert() for (pp = logo_pins) "
                            "translate([-pp[0], pp[1], logo_t + 0.1]) cylinder(h = pin_h - 0.1, d = pin_d); "
                            "for (pp = logo_pins) translate([pp[0], -s_front - 0.01, logo_z + pp[1]]) "
                            "rotate([-90, 0, 0]) linear_extrude(pin_loch_t + 0.01) rotate(180) tropfen_2d(pin_loch_d); }")
                    aufgaben.append(("Pins im Loch", lib, f"3D:{code}", None, None))

            for motiv, ordner in [mo for mo in MOTIVE if not nur or mo[0] in nur]:
                lib = bibliothek("logo_steckbar", motiv, ordner)
                for z in HOEHEN:
                    for name, (ausdruck, _, _) in TEILE.items():
                        code = (f"intersection() {{ {schnitt('logo_montiert() logo_basis()', z)} "
                                f"{schnitt(ausdruck, z)} }}")
                        aufgaben.append((f"Kollision logo_{motiv} logo-{name} z={z}", lib, code, None, z))
                code = ("difference() { logo_montiert() for (pp = logo_pins) "
                        "translate([-pp[0], pp[1], logo_t + 0.1]) cylinder(h = pin_h - 0.1, d = pin_d); "
                        "for (pp = logo_pins) translate([pp[0], -s_front - 0.01, logo_z + pp[1]]) "
                        "rotate([-90, 0, 0]) linear_extrude(pin_loch_t + 0.01) rotate(180) tropfen_2d(pin_loch_d); }")
                aufgaben.append((f"Pins im Loch {motiv}", lib, f"3D:{code}", None, None))
                # Pins muessen ganz auf der Logoplatte sitzen
                code = ("difference() { for (pp = logo_pins) translate([-pp[0], pp[1]]) circle(d = pin_d + 2); "
                        "mirror([1, 0]) logo_flaeche(\"umriss\", logo_b); }")
                aufgaben.append((f"Pins auf der Platte {motiv}", lib, code, None, None))

            # Hoehen der Teile fuer die Wandpruefung (oberhalb der Teilhoehe ist der Ring natuerlich leer)
            hoehen = {}
            # Werte von OpenSCAD auswerten lassen (vorne_h haengt von vorne_fassung ab)
            echo = os.path.join(tmp, "hoehen.scad")
            with open(echo, "w") as f:
                f.write(f'include <{SCAD}>\necho(HOEHEN = [vorne_h, rechts_h, links_h]);\n')
            aus = subprocess.run(["openscad", "-D", 'part="keins"', "-o", os.path.join(tmp, "h.echo"), echo],
                                 capture_output=True, text=True)
            werte = re.search(r"HOEHEN = \[([^\]]+)\]", aus.stderr + open(os.path.join(tmp, "h.echo")).read())
            hoehen = dict(zip(["vorne_h", "rechts_h", "links_h"], map(float, werte.group(1).split(","))))

            def lauf(a):
                titel, lib, code, hoehe, z = a
                if hoehe and z >= hoehen[hoehe]:
                    return titel, 0.0
                name = re.sub(r"\W+", "_", titel)
                return titel, flaeche(lib, code, tmp, name)

            with ThreadPoolExecutor() as ex:
                for titel, f in ex.map(lauf, aufgaben):
                    if f > GRENZE:
                        fehler.append(f"{titel}: {f:.2f} mm²")
        finally:
            for f in os.listdir(PROJEKT):
                if f.startswith("_pruefung_"):
                    os.remove(os.path.join(PROJEKT, f))
    print(f"{len(aufgaben)} Pruefungen, {len(fehler)} Fehler")
    for f in fehler:
        print("  FEHLER", f)
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
