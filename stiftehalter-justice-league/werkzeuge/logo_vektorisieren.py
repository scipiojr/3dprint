"""Logo-Bilder -> 4-Farb-Vektoren (SVG) fuer OpenSCAD und als Gesamtgrafik.

Aufruf (im Projektordner):  python3 -I werkzeuge/logo_vektorisieren.py [motiv ...]
                            (ohne Angabe: alle Motive in logo/ und privat/logo/)
Benoetigt: potrace (apt), numpy, scipy, pillow.

Ein Motiv ist ein Ordner mit vorlage.jpg und motiv.json (Palette: Bildfarbe(n) je Druckfarbe
weiss/hellrosa/pink/dunkel, z. B. Hauttoene zusaetzlich bei hellrosa, Anzeigefarben, Groesse des Mehrheitsfilters, optional
"umfaerben" in Bildpixeln, siehe vektorisiere()).
Je Motiv entstehen im Motivordner:
  logo_umriss.svg, logo_hellrosa.svg, logo_pink.svg, logo_dunkel.svg   Ebenen fuer OpenSCAD
  <motiv>.svg                                                           Gesamtgrafik in Farbe
Alle SVGs haben eine quadratische Flaeche von 100 x 100 mm, das Logo sitzt mittig und
fuellt sie in seiner groesseren Ausdehnung (OpenSCAD skaliert auf logo_b).
Weiss wird nicht gespeichert: in OpenSCAD ist Weiss = Umriss minus die drei Farben.
Farbinseln unter min_tupfer_mm2 (Standard 0,12 mm²) werden vorher der Umgebung angeglichen;
jede Farbe reicht 0,1 mm unter die hoeheren Farben (nie ins Weiss), damit zwischen zwei Farben
keine weissen Spalten und an Kanten zu Weiss keine Splitter entstehen.
"""
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from motive import motive   # noqa: E402

UNTERLAPP = 2           # Pixel (ca. 0,1 mm), die eine Farbe unter die hoeheren Farben reicht
MIN_TUPFER_MM2 = 0.12   # kleinere Farbinseln (Punkt < ca. 0,4 mm) uebernehmen die Umgebungsfarbe


def tupfer_entfernen(lab, min_mm2, px_je_mm):
    """Farbinseln (8er-Nachbarschaft) unter min_mm2 bekommen die haeufigste Farbe ihres Randes.

    Duenne Linien bleiben, weil sie als Ganzes zusammenhaengen und groesser sind; erkennbare
    Tupfer bleiben, solange sie min_mm2 erreichen. Wiederholt, bis sich nichts mehr aendert."""
    min_px = max(1, int(round(min_mm2 * px_je_mm ** 2)))
    acht = np.ones((3, 3), bool)
    for _ in range(6):
        geaendert = 0
        for farbe in range(len(EBENEN)):
            inseln, n = ndi.label(lab == farbe, acht)
            if n == 0:
                continue
            groesse = np.bincount(inseln.ravel())
            if not (groesse[1:] < min_px).any():
                continue
            for nr, sl in zip(range(1, n + 1), ndi.find_objects(inseln)):
                if groesse[nr] >= min_px or sl is None:
                    continue
                y0, y1 = max(sl[0].start - 1, 0), sl[0].stop + 1
                x0, x1 = max(sl[1].start - 1, 0), sl[1].stop + 1
                fenster = lab[y0:y1, x0:x1]
                insel = inseln[y0:y1, x0:x1] == nr
                rand = ndi.binary_dilation(insel, acht) & ~insel
                werte = fenster[rand]
                werte = werte[werte != farbe]
                if len(werte):
                    fenster[insel] = np.bincount(werte).argmax()
                    geaendert += 1
        if not geaendert:
            break
    return lab


EBENEN = ["weiss", "hellrosa", "pink", "dunkel"]
SVG_MM = 100.0


def vektorisiere(m):
    motiv, cfg, ordner = m["name"], m["cfg"], m["ordner"]
    im = np.array(Image.open(os.path.join(ordner, cfg["quelle"])).convert("RGB")).astype(float)
    # Palette: je Druckfarbe eine Bildfarbe [r, g, b] oder mehrere [[r, g, b], ...]
    farben, ziel = [], []
    for i, eintrag in enumerate(cfg["palette"]):
        for f in (eintrag if isinstance(eintrag[0], list) else [eintrag]):
            farben.append(f)
            ziel.append(i)
    pal = np.array(farben, float)
    lab = np.array(ziel)[((im[:, :, None, :] - pal[None, None]) ** 2).sum(-1).argmin(-1)]

    # JPEG-Rauschen glaetten: Mehrheitsfilter
    onehot = np.stack([(lab == i).astype(float) for i in range(len(EBENEN))], -1)
    for i in range(len(EBENEN)):
        onehot[..., i] = ndi.uniform_filter(onehot[..., i], cfg["filter"])
    lab = onehot.argmax(-1)

    # Gezieltes Umfaerben (motiv.json "umfaerben"), z. B. helle Haare -> Pink wie bei den anderen:
    # im Rechteck werden die zusammenhaengenden Flaechen der Farbe "von" zu "nach", ausser
    #  - Flaechen, die einen der schutz_punkte enthalten (z. B. Gesicht, Hals),
    #  - Flaechen, die ganz in schutz_in_ellipse liegen (Augen, Zaehne),
    #  - Pixel in schutz_polygon (z. B. Stirn, wenn sie farblich mit den Haaren zusammenhaengt).
    for u in cfg.get("umfaerben", []):
        x0, y0, x1, y1 = u["rechteck"]
        von, nach = EBENEN.index(u["von"]), EBENEN.index(u["nach"])
        teil = lab[y0:y1, x0:x1]
        flaechen, n = ndi.label(teil == von)
        aendern = np.zeros(n + 1, bool)
        aendern[1:] = True
        for px, py in u.get("schutz_punkte", []):
            aendern[flaechen[py - y0, px - x0]] = False
        if "schutz_in_ellipse" in u:
            cx, cy, rx, ry = u["schutz_in_ellipse"]
            yy, xx = np.mgrid[y0:y1, x0:x1]
            draussen = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 > 1
            hat_draussen = np.zeros(n + 1, bool)
            hat_draussen[np.unique(flaechen[draussen])] = True
            aendern &= hat_draussen
        aendern[0] = False
        maske = aendern[flaechen]
        if "schutz_polygon" in u:
            bild = Image.new("1", (x1 - x0, y1 - y0), 0)
            ImageDraw.Draw(bild).polygon([(x - x0, y - y0) for x, y in u["schutz_polygon"]], fill=1)
            maske &= ~np.array(bild, bool)
        teil[maske] = nach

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

    # Kleine Farbeinsprengsel entfernen (nach dem Zuschnitt: seite Pixel = 100 mm).
    # Der Umriss (fuss) ist schon fest und bleibt dadurch unveraendert.
    lab = tupfer_entfernen(lab, cfg.get("min_tupfer_mm2", MIN_TUPFER_MM2), seite / SVG_MM)

    # Untergreifen: jede Farbe reicht UNTERLAPP Pixel unter die Farben, die in OpenSCAD ueber ihr
    # liegen (Prioritaet dunkel > pink > hellrosa), aber nie ins Weiss. OpenSCAD zieht die
    # hoeheren Ebenen wieder ab: zwischen zwei Farben bleibt kein weisser Spalt, und jede Kante
    # zu Weiss stammt aus genau einer Kontur (keine Splitter).
    acht = np.ones((3, 3), bool)
    masken = {"weiss": (lab == 0) & fuss}
    for i, n_ in enumerate(EBENEN[1:], start=1):
        eigen = lab == i
        darueber = lab > i
        masken[n_] = (eigen | (ndi.binary_dilation(eigen, acht, iterations=UNTERLAPP) & darueber)) & fuss
    masken["umriss"] = fuss

    def trace(maske):
        with tempfile.NamedTemporaryFile(suffix=".pbm") as f:
            Image.fromarray(((~maske) * 255).astype(np.uint8)).convert("1").save(f.name)
            svg = subprocess.run(["potrace", "-s", "--flat", "-t", "2", "-a", "1.0", "-O", "0.3",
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
