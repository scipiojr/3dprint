"""Erzeugt die Bilder in bilder/.

Aufruf (im Projektordner):  python3 -I werkzeuge/bilder.py [--privat]
Benoetigt: OpenSCAD + xvfb-run, Python mit numpy, matplotlib, pillow.

  uebersicht.png   Gesamtansicht beider Varianten und das Vorderteil (OpenSCAD-Vorschau)
  logo_rueckseite.png  Logo-Grundplatte mit den drei Pins
  3mf_platten.png  Draufsicht der Druckplatten, direkt aus der 3MF gelesen
                   (Farbe = zugewiesenes Filament)
Mit --privat zusaetzlich in <privater Ordner>/bilder/ (siehe motive.py): logos.png (alle Motive als Vektorgrafik) und
3mf_platten.png der privaten 3MF.
"""
import sys
import json
import math
import os
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from PIL import Image, ImageChops

HIER = os.path.dirname(os.path.abspath(__file__))
PROJEKT = os.path.dirname(HIER)
SCAD = os.path.join(PROJEKT, "stiftehalter.scad")
BILDER = os.path.join(PROJEKT, "bilder")
DREI_MF = os.path.join(PROJEKT, "stiftehalter_logo_pla_becher_petg.3mf")
sys.path.insert(0, HIER)
from motive import motive, PRIVAT, ballast   # noqa: E402
DREI_MF_PRIVAT = os.path.join(PRIVAT, "stiftehalter_alle_logos_pla_becher_petg.3mf") if PRIVAT else None
NS = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02",
      "p": "http://schemas.microsoft.com/3dmanufacturing/production/2015/06"}


def render(ziel, defs, kamera, groesse="1200,1000", stl=None):
    cmd = ["xvfb-run", "-a", "openscad", "--preview", "-o", ziel, f"--imgsize={groesse}",
           "--colorscheme=Tomorrow", f"--camera={kamera}", "--viewall", "--autocenter"]
    for d in defs:
        cmd += ["-D", d]
    cmd.append(stl or SCAD)
    subprocess.run(cmd, check=True, capture_output=True, cwd=PROJEKT)


def zuschneiden(bild):
    hg = Image.new(bild.mode, bild.size, bild.getpixel((0, 0)))
    bb = ImageChops.difference(bild, hg).getbbox()
    return bild.crop((bb[0] - 25, bb[1] - 25, bb[2] + 25, bb[3] + 25))


def nebeneinander(pfade, ziel):
    bilder = [zuschneiden(Image.open(p).convert("RGB")) for p in pfade]
    h = max(b.height for b in bilder)
    bilder = [b.resize((int(b.width * h / b.height), h)) for b in bilder]
    gesamt = Image.new("RGB", (sum(b.width for b in bilder), h), bilder[0].getpixel((0, 0)))
    x = 0
    for b in bilder:
        gesamt.paste(b, (x, 0))
        x += b.width
    gesamt.save(ziel)


def uebersicht(tmp):
    a, b, c = (os.path.join(tmp, n) for n in ["a.png", "b.png", "c.png"])
    render(a, ['variante="logo_steckbar"'], "0,0,0,74,0,335,0")
    render(b, ['variante="logo_steckbar"'], "0,0,0,85,0,0,0", "1000,1000")
    render(c, ['variante="logo_graviert"'], "0,0,0,74,0,335,0")
    nebeneinander([a, b, c], os.path.join(BILDER, "uebersicht.png"))
    d = os.path.join(tmp, "d.png")
    render(d, ['part="logo_basis"'], "0,0,0,40,0,20,0", "900,700")
    zuschneiden(Image.open(d).convert("RGB")).save(os.path.join(BILDER, "logo_rueckseite.png"))


def platten_aus_3mf(datei):
    z = zipfile.ZipFile(datei)
    cfg = json.loads(z.read("Metadata/project_settings.config"))
    farben = cfg["filament_colour"]
    typen = cfg["filament_type"]
    ms = ET.fromstring(z.read("Metadata/model_settings.config"))
    teil_fil, obj_name = {}, {}
    for o in ms.findall("object"):
        obj_name[o.get("id")] = o.find("metadata[@key='name']").get("value")
        for p in o.findall("part"):
            teil_fil[(o.get("id"), p.get("id"))] = int(p.find("metadata[@key='extruder']").get("value"))
    platte_von = {}
    for p in ms.findall("plate"):
        pid = int(p.find("metadata[@key='plater_id']").get("value"))
        pname = p.find("metadata[@key='plater_name']").get("value")
        for mi in p.findall("model_instance"):
            platte_von[mi.find("metadata[@key='object_id']").get("value")] = (pid, pname)
    haupt = ET.fromstring(z.read("3D/3dmodel.model"))
    lage = {it.get("objectid"): np.array(list(map(float, it.get("transform").split())))[9:12]
            for it in haupt.iter("{%s}item" % NS["m"])}
    netze = {}
    for o in haupt.iter("{%s}object" % NS["m"]):
        for c in o.iter("{%s}component" % NS["m"]):
            pfad = c.get("{%s}path" % NS["p"]).lstrip("/")
            if pfad not in netze:
                netze[pfad] = {x.get("id"): x for x in ET.fromstring(z.read(pfad)).iter("{%s}object" % NS["m"])}
            sub = netze[pfad][c.get("objectid")]
            v = np.array([[float(e.get(k)) for k in "xyz"] for e in sub.iter("{%s}vertex" % NS["m"])])
            f = np.array([[int(e.get(k)) for k in ("v1", "v2", "v3")] for e in sub.iter("{%s}triangle" % NS["m"])])
            yield (platte_von[o.get("id")], obj_name[o.get("id")], teil_fil[(o.get("id"), c.get("objectid"))],
                   v + lage[o.get("id")], f, farben, typen)


def platten_bild(datei, ziel):
    from matplotlib.patches import Rectangle
    daten = list(platten_aus_3mf(datei))
    from erzeuge_3mf import platten_ursprung
    platten = sorted({d[0] for d in daten})
    spalten = min(len(platten), 3)
    zeilen = math.ceil(len(platten) / spalten)
    fig, achsen = plt.subplots(zeilen, spalten, figsize=(7 * spalten, 7.4 * zeilen), squeeze=False)
    achsen = achsen.ravel()
    for ax in achsen[len(platten):]:
        ax.axis("off")
    for ax, (pid, pname) in zip(achsen, platten):
        x0, y0 = platten_ursprung(pid, len(platten))
        ax.add_patch(Rectangle((0, 0), 250, 250, fill=False, lw=1.5, ec="0.3"))
        genutzt = set()
        # Platte mit Logo von unten zeigen (Sichtseite liegt auf dem Bett): tiefste Flaechen zuletzt,
        # x gespiegelt, damit das Logo lesbar ist. Sonst normale Draufsicht.
        von_unten = any(d[1].startswith("Logo") for d in daten if d[0][0] == pid)
        for (p, _), name, fil, v, f, farben, typen in sorted(
                (d for d in daten if d[0][0] == pid), key=lambda d: d[3][:, 2].max(), reverse=von_unten):
            tri = v[f].copy()
            tri[:, :, 0] -= x0
            tri[:, :, 1] -= y0
            if von_unten:
                tri[:, :, 0] = 250 - tri[:, :, 0]
            hoehe = tri[:, :, 2].mean(1)
            ordnung = np.argsort(-hoehe if von_unten else hoehe)
            poly = tri[ordnung][:, :, :2]
            ax.add_collection(PolyCollection(poly, facecolors=farben[fil - 1], edgecolors="none"))
            genutzt.add(fil)
            if not von_unten:
                ax.text(v[:, 0].mean() - x0, min(v[:, 1].max() - y0 + 3, 247), name, ha="center", va="bottom", fontsize=9)
        legende = [f"F{i}: {typen[i - 1]} {farben[i - 1]}" for i in sorted(genutzt)]
        sicht = " – von unten (Sichtseite auf dem Bett)" if von_unten else " – Draufsicht"
        ax.set_title(f"Platte {pid} „{pname}“{sicht}\n" + ", ".join(legende), fontsize=10)
        ax.set_xlim(-5, 255)
        ax.set_ylim(-5, 255)
        ax.set_aspect("equal")
        ax.set_facecolor("#E8E8E8")
        ax.set_xlabel("x [mm]")
        ax.set_ylabel("y [mm]")
    trenner = "\n" if spalten == 1 else ", "
    fig.suptitle(f"{os.path.basename(datei)}{trenner}aus der Datei zurückgelesen (Bett 250 × 250 mm, Farbe = Filament)",
                 fontsize=11 if spalten == 1 else 12)
    fig.tight_layout()
    fig.savefig(ziel, dpi=110)


def sandkammer_schnitt(ziel):
    """Senkrechter Schnitt durch eine Bajonett-Nase in Endstellung (Becher + Deckel)."""
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    quelle = open(SCAD).read().replace('part = "alles";', 'part = "keins";', 1)
    lib = os.path.join(PROJEKT, "_bilder_schnitt_lib.scad")
    open(lib, "w").write(quelle)
    teile = {"becher": "vorne();",
             "deckel": "translate([0, 0, boden + kammer_h]) rotate([0, 0, -bj_dreh]) deckel();"}
    fig, ax = plt.subplots(figsize=(11, 7))
    try:
        with tempfile.TemporaryDirectory() as tmp:
            for name, farbe, beschr in [("becher", "#E8559A", "Becherwand + Ring"), ("deckel", "#E0B000", "Deckel mit Nase")]:
                scad = os.path.join(PROJEKT, f"_bilder_schnitt_{name}.scad")
                open(scad, "w").write(
                    f"include <{os.path.basename(lib)}>\nw = bj_winkel(0) - bj_dreh;\n"
                    "projection(cut = true) rotate([90, 0, 0]) rotate([0, 0, -w]) intersection() {\n"
                    f"  {teile[name]}\n  translate([0, -100, 0]) cube([200, 200, 60]);\n}}\n")
                svg = os.path.join(tmp, name + ".svg")
                subprocess.run(["openscad", "-o", svg, scad], check=True, capture_output=True, cwd=PROJEKT)
                os.remove(scad)
                for d in re.findall(r'd="([^"]+)"', open(svg).read()):
                    punkte, codes = [], []
                    for teil in re.split(r"(?=M)", d):
                        p = [tuple(map(float, x.split(","))) for x in re.findall(r"-?[\d.e+-]+,-?[\d.e+-]+", teil)]
                        if len(p) < 3:
                            continue
                        punkte += p + [p[0]]
                        codes += [Path.MOVETO] + [Path.LINETO] * (len(p) - 1) + [Path.CLOSEPOLY]
                    ax.add_patch(PathPatch(Path(punkte, codes), facecolor=farbe, edgecolor="k", lw=0.4, label=beschr))
                    beschr = None
    finally:
        os.remove(lib)
    ax.set_xlim(25, 62)
    ax.set_ylim(0, 45)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left")
    ax.annotate("Sandkammer", (35, 14), fontsize=11)
    ax.annotate("Stifte", (35, 40), fontsize=11)
    ax.set_xlabel("Abstand von der Bechermitte [mm]")
    ax.set_ylabel("Höhe über Tisch [mm]")
    ax.set_title("Sandkammer: Schnitt durch eine Bajonett-Nase in Endstellung")
    fig.tight_layout()
    fig.savefig(ziel, dpi=110)


def logo_bild(ziel):
    """Alle Motive als Vektorgrafik nebeneinander (Anzeigefarben aus motiv.json)."""
    with tempfile.TemporaryDirectory() as tmp:
        pfade = []
        for m in motive():
            png = os.path.join(tmp, m["name"] + ".png")
            subprocess.run(["rsvg-convert", "-w", "700", "-b", "#BBBBBB", "-o", png,
                            os.path.join(m["ordner"], m["name"] + ".svg")], check=True)
            pfade.append(png)
        nebeneinander(pfade, ziel)


def main(privat=False):
    os.makedirs(BILDER, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        uebersicht(tmp)
    platten_bild(DREI_MF, os.path.join(BILDER, "3mf_platten.png"))
    if ballast():
        sandkammer_schnitt(os.path.join(BILDER, "sandkammer_schnitt.png"))
    platten_bild(os.path.join(PROJEKT, "stiftehalter_3_logobecher_petg.3mf"),
                 os.path.join(BILDER, "3mf_3_logobecher.png"))
    platten_bild(os.path.join(PROJEKT, "stiftehalter_becher_petg_schnell.3mf"),
                 os.path.join(BILDER, "3mf_becher_schnell.png"))
    print("Bilder in", BILDER)
    if privat:
        ordner = os.path.join(PRIVAT, "bilder")
        os.makedirs(ordner, exist_ok=True)
        logo_bild(os.path.join(ordner, "logos.png"))
        platten_bild(DREI_MF_PRIVAT, os.path.join(ordner, "3mf_platten.png"))
        print("Private Bilder in", ordner)


if __name__ == "__main__":
    main(privat="--privat" in sys.argv[1:])
