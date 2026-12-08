"""Logo-Bilder -> 4-Farb-Vektoren (SVG) fuer OpenSCAD und als Gesamtgrafik.

Aufruf (im Projektordner):  python3 -I werkzeuge/logo_vektorisieren.py [motiv ...]
                            (ohne Angabe: alle Motive in logo/ und privat/logo/)
Benoetigt: potrace (apt), numpy, scipy, pillow.

Ein Motiv ist ein Ordner mit vorlage.jpg und motiv.json (Palette: Bildfarbe je Druckfarbe
weiss/hellrosa/pink/dunkel, Anzeigefarben, Groesse des Mehrheitsfilters).
Je Motiv entstehen im Motivordner:
  logo_umriss.svg, logo_hellrosa.svg, logo_pink.svg, logo_dunkel.svg   Ebenen fuer OpenSCAD
  <motiv>.svg                                                           Gesamtgrafik in Farbe
Alle SVGs haben eine quadratische Flaeche von 100 x 100 mm, das Logo sitzt mittig und
fuellt sie in seiner groesseren Ausdehnung (OpenSCAD skaliert auf logo_b).
Weiss wird nicht gespeichert: in OpenSCAD ist Weiss = Umriss minus die drei Farben.
"""
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from motive import motive   # noqa: E402

EBENEN = ["weiss", "hellrosa", "pink", "dunkel"]
SVG_MM = 100.0


def vektorisiere(m):
    motiv, cfg, ordner = m["name"], m["cfg"], m["ordner"]
    im = np.array(Image.open(os.path.join(ordner, cfg["quelle"])).convert("RGB")).astype(float)
    pal = np.array(cfg["palette"], float)
    lab = ((im[:, :, None, :] - pal[None, None]) ** 2).sum(-1).argmin(-1)

    # JPEG-Rauschen glaetten: Mehrheitsfilter
    onehot = np.stack([(lab == i).astype(float) for i in range(len(EBENEN))], -1)
    for i in range(len(EBENEN)):
        onehot[..., i] = ndi.uniform_filter(onehot[..., i], cfg["filter"])
    lab = onehot.argmax(-1)

    # Hintergrund = Weiss, das mit dem Bildrand verbunden ist
    cc, _ = ndi.label(lab == 0)
    rand = set(np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))) - {0}
    fuss = ndi.binary_fill_holes(~np.isin(cc, list(rand)))
    cf, n = ndi.label(fuss)                                  # nur die groesste Flaeche
    fuss = cf == (1 + int(np.argmax(ndi.sum(fuss, cf, range(1, n + 1)))))
    r = 14                                                   # Sticker-Kante + Glaettung
    yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
    scheibe = xx**2 + yy**2 <= r * r
    fuss = ndi.binary_closing(fuss, scheibe, iterations=2)
    fuss = ndi.binary_fill_holes(ndi.binary_dilation(fuss, scheibe))

    # quadratischer Ausschnitt, Logo mittig
    ys, xs = np.nonzero(fuss)
    seite = max(xs.max() - xs.min(), ys.max() - ys.min()) + 9
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    x0, y0 = int(round(cx - seite / 2)), int(round(cy - seite / 2))
    rahmen = lambda a: np.pad(a, seite)[y0 + seite:y0 + 2 * seite, x0 + seite:x0 + 2 * seite]
    fuss, lab = rahmen(fuss), rahmen(lab)

    masken = {n_: ndi.binary_opening((lab == i) & fuss, iterations=1) for i, n_ in enumerate(EBENEN)}
    masken["umriss"] = fuss

    def trace(maske):
        with tempfile.NamedTemporaryFile(suffix=".pbm") as f:
            Image.fromarray(((~maske) * 255).astype(np.uint8)).convert("1").save(f.name)
            svg = subprocess.run(["potrace", "-s", "--flat", "-t", "25", "-a", "1.0", "-O", "0.3",
                                  "-o", "-", f.name], capture_output=True, text=True, check=True).stdout
        g = re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>', svg, re.S)
        return g.group(1), g.group(2).strip()

    pfade = {k: trace(m) for k, m in masken.items() if k != "weiss"}

    def dokument(inhalt):
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{SVG_MM:.3f}mm" height="{SVG_MM:.3f}mm" '
                f'viewBox="0 0 {seite} {seite}">\n{inhalt}\n</svg>\n')

    def gruppe(name, farbe):
        tr, p = pfade[name]
        p = re.sub(r"<path ", f'<path fill="{farbe}" fill-rule="evenodd" ', p)
        return f'<g id="{name}" transform="{tr}">{p}</g>'

    for k in ["umriss", "hellrosa", "pink", "dunkel"]:
        open(os.path.join(ordner, f"logo_{k}.svg"), "w").write(dokument(gruppe(k, "#000000")))
    farben = dict(zip(EBENEN, cfg["anzeige"]))
    inhalt = "\n".join([gruppe("umriss", farben["weiss"])] + [gruppe(k, farben[k]) for k in ["hellrosa", "pink", "dunkel"]])
    open(os.path.join(ordner, f"{motiv}.svg"), "w").write(dokument(inhalt))
    breite, hoehe = (xs.max() - xs.min()) / seite * SVG_MM, (ys.max() - ys.min()) / seite * SVG_MM
    print(f"{motiv}: Logo {breite:.1f} x {hoehe:.1f} mm von {SVG_MM:.0f} mm Flaeche")


if __name__ == "__main__":
    for m in motive():
        if not sys.argv[1:] or m["name"] in sys.argv[1:]:
            vektorisiere(m)
