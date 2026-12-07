"""Logo -> 4-Farb-Vektor (SVG) fuer OpenSCAD und als Gesamtgrafik.

Aufruf (im Projektordner):  python3 -I werkzeuge/logo_vektorisieren.py logo/logo_vorlage.jpg logo
Benoetigt: potrace (apt), numpy, scipy, pillow.
Erzeugt logo_umriss/hellrosa/pink/dunkel.svg (je 100 mm breit) und justice_league_logo.svg.
"""
import subprocess, re, sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

SRC = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

im = np.array(Image.open(SRC).convert("RGB")).astype(float)
H, W, _ = im.shape

# Palette (Reihenfolge = Label)
PAL = {
    "weiss":     (250, 250, 250),
    "hellrosa":  (246, 168, 205),
    "pink":      (222, 36, 118),
    "dunkel":    (92, 6, 50),
}
HEX = {"weiss": "#FFFFFF", "hellrosa": "#F6A8CD", "pink": "#DE2476", "dunkel": "#5C0632"}
names = list(PAL)
pal = np.array([PAL[n] for n in names], float)
d = ((im[:, :, None, :] - pal[None, None]) ** 2).sum(-1)
lab = d.argmin(-1)

# JPEG-Rauschen glaetten: Mehrheitsfilter
onehot = np.stack([(lab == i).astype(float) for i in range(len(names))], -1)
for i in range(len(names)):
    onehot[..., i] = ndi.uniform_filter(onehot[..., i], 5)
lab = onehot.argmax(-1)

# Hintergrund = Weiss, das mit dem Bildrand verbunden ist
white = lab == 0
cc, _ = ndi.label(white)
border = set(np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))) - {0}
bg = np.isin(cc, list(border))
foot = ndi.binary_fill_holes(~bg)
# kleine Fremdinseln entfernen, nur groesste Komponente
cf, n = ndi.label(foot)
sizes = ndi.sum(foot, cf, range(1, n + 1))
foot = cf == (1 + int(np.argmax(sizes)))
# Rand ("Sticker-Kante") + Glaettung
r = 14
yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
disk = xx**2 + yy**2 <= r * r
foot = ndi.binary_closing(foot, disk, iterations=2)
foot = ndi.binary_dilation(foot, disk)
foot = ndi.binary_fill_holes(foot)

ys, xs = np.nonzero(foot)
pad = 4
x0, x1, y0, y1 = xs.min() - pad, xs.max() + pad, ys.min() - pad, ys.max() + pad
crop = lambda a: a[y0:y1 + 1, x0:x1 + 1]
foot = crop(foot); lab = crop(lab)
h, w = foot.shape
print("crop", w, h)

masks = {}
for i, n_ in enumerate(names):
    m = (lab == i) & foot
    m = ndi.binary_opening(m, iterations=1)
    masks[n_] = m
masks["umriss"] = foot

MM_W = 100.0  # SVG-Breite in mm (OpenSCAD skaliert spaeter)
MM_H = MM_W * h / w

def trace(mask, name):
    pbm = f"/tmp/{name}.pbm"
    Image.fromarray(((~mask) * 255).astype(np.uint8)).convert("1").save(pbm)
    svg = subprocess.run(["potrace", "-s", "--flat", "-t", "25", "-a", "1.0", "-O", "0.3",
                          "-o", "-", pbm], capture_output=True, text=True, check=True).stdout
    g = re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>', svg, re.S)
    return g.group(1), g.group(2).strip()

paths = {k: trace(v, k) for k, v in masks.items()}

def svg_doc(body):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{MM_W:.3f}mm" height="{MM_H:.3f}mm" '
            f'viewBox="0 0 {w} {h}">\n{body}\n</svg>\n')

def grp(name, fill):
    tr, p = paths[name]
    p = re.sub(r"<path ", f'<path fill="{fill}" fill-rule="evenodd" ', p)
    return f'<g id="{name}" transform="{tr}">{p}</g>'

# Einzel-Layer fuer OpenSCAD
for k in ["umriss", "hellrosa", "pink", "dunkel"]:   # Weiss ergibt sich in OpenSCAD als Rest
    open(f"{OUT}/logo_{k}.svg", "w").write(svg_doc(grp(k, "#000000")))

# Gesamtgrafik (Ebenen von hinten nach vorn)
body = "\n".join([grp("umriss", HEX["weiss"]), grp("hellrosa", HEX["hellrosa"]),
                  grp("pink", HEX["pink"]), grp("dunkel", HEX["dunkel"])])
open(f"{OUT}/justice_league_logo.svg", "w").write(svg_doc(body))
print("MM_H", MM_H)
