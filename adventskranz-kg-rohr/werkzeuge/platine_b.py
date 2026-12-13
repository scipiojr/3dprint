"""Bestückungsplan der Platine für Variante 2 (ESP32-C3 Super Mini in jeder Kerze).

Zuschnitt: 16 x 24 Löcher Punktraster (2,54 mm) = 40,6 x 61,0 mm, liegt quer in der Box B
(40 mm in X, 60 mm in Y, Befestigungslöcher 36 x 56 mm). Spalten A..P von links nach rechts,
Zeilen 1..24 von oben (+Y, Rohrmitte weg) nach unten.

Das Skript
  1. prüft die Verdrahtung (jedes Netz zusammenhängend, keine Kurzschlüsse zwischen Netzen),
  2. prüft die Bauteilkörper auf Überschneidungen, Rand und Befestigungsschrauben,
  3. prüft die Höhen gegen box_b.stl (falls trimesh vorhanden),
  4. zeichnet bilder/platine_b.png und schreibt die Tabellen für die Anleitung.

Aufruf: python3 werkzeuge/platine_b.py
"""
import math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

ORDNER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RASTER = 2.54
SPALTEN, ZEILEN = 16, 24
BUCHST = "ABCDEFGHIJKLMNOP"

def loch(c, r):                  # Name wie "J5" (Spalte J, Zeile 5)
    return f"{BUCHST[c]}{r + 1}"

# --- Pads: (c, r) -> Netz --------------------------------------------------------------------------
# ESP32-C3 Super Mini, USB-C nach oben. Linke Reihe: GPIO5 .. GPIO21, rechte Reihe: 5V, GND, 3V3, GPIO4 .. GPIO0
ESP_L, ESP_R = 3, 9
esp_links  = ["GPIO5", "GPIO6", "GPIO7", "GPIO8", "GPIO9", "GPIO10", "GPIO20", "GPIO21"]
esp_rechts = ["5V", "GND", "3V3", "GPIO4", "GPIO3", "GPIO2", "GPIO1", "GPIO0"]
NETZ = {}          # (c, r) -> Netzname
LABEL = {}         # (c, r) -> Beschriftung
def pad(c, r, netz, label):
    assert (c, r) not in NETZ, f"Pad {loch(c, r)} doppelt belegt"
    NETZ[(c, r)], LABEL[(c, r)] = netz, label

for i, n in enumerate(esp_links):
    pad(ESP_L, 1 + i, "-" + n, n)                      # unbenutzt: eigenes Einzelnetz
for i, n in enumerate(esp_rechts):
    pad(ESP_R, 1 + i, {"5V": "V5", "GND": "GND", "GPIO4": "G4"}.get(n, "-" + n), n)

pad(0, 12, "V12E", "Eingang +");  pad(1, 12, "V12E", "D1 Anode")
pad(5, 12, "V12", "D1 Kathode");  pad(7, 12, "V12", "C1 +")
pad(7, 13, "GND", "C1 −");        pad(0, 14, "GND", "Eingang −")
pad(4, 16, "V12", "MP IN+");      pad(4, 21, "GND", "MP IN−")
pad(14, 16, "V5", "MP OUT+")
pad(10, 4, "G4", "R1");           pad(13, 4, "B", "R1")
pad(11, 7, "GND", "Q1 E");        pad(12, 7, "B", "Q1 B");  pad(13, 7, "KOL", "Q1 C")
pad(12, 8, "B", "R2");            pad(12, 11, "GND", "R2")
pad(11, 13, "V5", "R3");          pad(14, 13, "FLP", "R3")
pad(14, 9, "KOL", "JST −");       pad(14, 10, "FLP", "JST +")

# Brücken zwischen Nachbarpads (Lötzinn / Drahtstück) und Drähte (isolierte Schaltlitze auf der Lötseite)
BRUECKEN = [((0, 12), (1, 12)), ((9, 4), (10, 4)), ((12, 7), (12, 8))]
# Leiterbahnen auf der Lötseite: blanker verzinnter Draht 0,5 mm, entlang der Lochreihen gelegt und an den
# Eckpunkten sowie an jedem Pad der Bahn verlötet. Nur Eckpunkte angegeben, die Bahn läuft gerade dazwischen.
# Das Routing ist kreuzungsfrei (einlagig), mit dem Router unten im Skript nachprüfbar.
TRASSEN = {
    "V12": [["F13", "H13"], ["F13", "F17", "E17"]],
    "GND": [["J3", "L3", "L8"], ["L8", "L12", "M12"], ["L12", "K12", "K14", "H14"],
            ["K12", "E12", "E15", "A15"], ["D15", "D22", "E22"]],
    "B":   [["N5", "M5", "M8"]],
    "KOL": [["N8", "O8", "O10"]],
    "FLP": [["O14", "O11"]],
    "V5":  [["J2", "N2", "N3", "P3", "P15", "L15", "L14"], ["O15", "O17"]],
}
NETZNAME = {"V12": "12 V hinter D1", "GND": "Masse (GND)", "B": "Basis Q1", "KOL": "Kollektor Q1 / Flamme −",
            "FLP": "Flamme +", "V5": "+5 V"}
def pos(name):                       # "H14" -> (7, 13)
    return (BUCHST.index(name[0]), int(name[1:]) - 1)
def bahn_knoten(ecken):              # Eckpunkte -> alle Rasterknoten der Bahn
    k = [pos(ecken[0])]
    for e in ecken[1:]:
        a, b = k[-1], pos(e)
        assert a[0] == b[0] or a[1] == b[1], f"Bahn {ecken}: Segment {a}->{b} nicht gerade"
        dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])
        while k[-1] != b:
            k.append((k[-1][0] + dx, k[-1][1] + dy))
    return k
BAHNEN = [(n, e, bahn_knoten(e)) for n, ee in TRASSEN.items() for e in ee]    # Nr. = Index + 1
# Bauteile als Beinchen-Paare (Anschluss zwischen zwei Pads, gehört zu keinem Netz-Kurzschluss)
BEINE = {  # Bauteil: (Pad1, Pad2)
    "D1": ((1, 12), (5, 12)), "C1": ((7, 12), (7, 13)), "R1": ((10, 4), (13, 4)),
    "R2": ((12, 8), (12, 11)), "R3": ((11, 13), (14, 13)),
}

# --- Prüfung 1: Netze ------------------------------------------------------------------------------
SCHRAUBEN = [(0.4, 0.5), (14.6, 0.5), (0.4, 22.5), (14.6, 22.5)]   # Mitte der Befestigungslöcher
KOPF_R = 0.9                                                       # Schraubenkopf 4,2 mm
ANTENNE = (ESP_L - 0.54, 8.93, ESP_R + 0.54, 10.9)                 # hier nichts verlegen
eltern = {}
def finde(p):
    eltern.setdefault(p, p)
    while eltern[p] != p:
        eltern[p] = eltern[eltern[p]]; p = eltern[p]
    return p
def verbinde(a, b):
    eltern[finde(a)] = finde(b)
for a, b in BRUECKEN:
    assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1, "Brücke nur zwischen Nachbarpads"
    verbinde(a, b)
besetzt = {}                          # Rasterknoten -> Netz (Pads und Bahnen)
for pk, n in NETZ.items():
    besetzt[pk] = n
for nr, (netz, ecken, knoten) in enumerate(BAHNEN, 1):
    for k in knoten:
        assert 0 <= k[0] < SPALTEN and 0 <= k[1] < ZEILEN, f"Bahn {nr} verlässt die Platine"
        assert besetzt.get(k, netz) == netz, f"Bahn {nr} ({netz}) berührt {loch(*k)} des Netzes {besetzt[k]}"
        besetzt[k] = netz
        assert not any(math.hypot(k[0] - sx, k[1] - sy) <= KOPF_R + 0.1 for sx, sy in SCHRAUBEN), f"Bahn {nr} liegt unter einem Schraubenkopf ({loch(*k)})"
        assert not (ANTENNE[0] < k[0] < ANTENNE[2] and ANTENNE[1] < k[1] < ANTENNE[3]), f"Bahn {nr} läuft unter der ESP-Antenne ({loch(*k)})"
    for a, b in zip(knoten, knoten[1:]):
        verbinde(a, b)
gruppen = {}
for pk, n in NETZ.items():
    gruppen.setdefault(finde(pk), set()).add(n)
for g, netze in gruppen.items():
    assert len(netze) == 1, f"Kurzschluss zwischen {netze}"
nach_netz = {}
for g, netze in gruppen.items():
    nach_netz.setdefault(next(iter(netze)), []).append(g)
for n, gs in nach_netz.items():
    assert n.startswith("-") or len(gs) == 1, f"Netz {n} ist nicht durchgängig verbunden"
BAHN_LAENGE = lambda knoten: (len(knoten) - 1) * RASTER
# Bauteile dürfen nicht dasselbe Netz an beiden Beinen haben
for b, (p1, p2) in BEINE.items():
    assert NETZ[p1] != NETZ[p2], f"{b}: beide Beine im selben Netz"

# --- Prüfung 2: Körper (in Rastereinheiten, Mitte der Lochreihen = Koordinate) --------------------
KOERPER = {
    "ESP32-C3 Super Mini": ("rect", ESP_L - 0.54, 0.07, ESP_R + 0.54, 8.93),
    "ESP-Antenne (frei)":  ("zone", ESP_L - 0.54, 8.93, ESP_R + 0.54, 10.9),
    "D1":  ("rect", 1.95, 11.45, 4.05, 12.55),
    "C1":  ("circle", 7.0, 12.5, 1.24),
    "R1":  ("rect", 10.3, 3.5, 12.7, 4.5),
    "Q1":  ("rect", 10.9, 6.1, 13.1, 7.9),
    "R2":  ("rect", 11.5, 8.2, 12.5, 10.8),
    "R3":  ("rect", 11.3, 12.5, 13.7, 13.5),
    "JST": ("rect", 12.87, 8.1, 15.13, 10.9),
    "MP1584": ("rect", 4.5, 15.5, 13.17, 22.2),
}
def huelle(k):
    t = KOERPER[k]
    if t[0] == "circle":
        return (t[1] - t[3], t[2] - t[3], t[1] + t[3], t[2] + t[3])
    return t[1:]
def ueberlappt(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
namen = list(KOERPER)
for i in range(len(namen)):
    for j in range(i + 1, len(namen)):
        a, b = namen[i], namen[j]
        if ueberlappt(huelle(a), huelle(b)):
            print("WARNUNG: Überschneidung", a, b)
for k in namen:
    x0, y0, x1, y1 = huelle(k)
    if k != "ESP-Antenne (frei)":
        assert x0 >= -0.5 and x1 <= SPALTEN - 0.5 and y0 >= -0.5 and y1 <= ZEILEN - 0.5, f"{k} ragt über den Rand"
    for sx, sy in SCHRAUBEN:
        assert not ueberlappt((x0, y0, x1, y1), (sx - KOPF_R, sy - KOPF_R, sx + KOPF_R, sy + KOPF_R)), f"{k} liegt unter einem Schraubenkopf"
for p in NETZ:
    for sx, sy in SCHRAUBEN:
        assert math.hypot(p[0] - sx, p[1] - sy) > KOPF_R + 0.1, f"Pad {loch(*p)} liegt unter einem Schraubenkopf"
# --- Prüfung 3: Höhen gegen box_b.stl --------------------------------------------------------------
def mm(c, r):
    return ((c - (SPALTEN - 1) / 2) * RASTER, (((ZEILEN - 1) / 2) - r) * RASTER)
def hoehenpruefung():
    try:
        import trimesh, numpy as np
    except ImportError:
        print("trimesh fehlt, Höhenprüfung übersprungen"); return
    box = trimesh.load(os.path.join(ORDNER, "stl", "box_b.stl"))
    z0 = 2.4 + 5.0                                   # Plattenunterseite (boden_t + b_stuetz_h)
    teile = {
        "Platine": (mm(7.5, 11.5), (SPALTEN * RASTER, ZEILEN * RASTER, 1.6), z0),
        "ESP + Buchsenleiste": (mm(6, 4.5), (18.0, 22.5, 8.5 + 1.6 + 3.3), z0 + 1.6),
        "MP1584": (mm(8.8, 18.85), (22.0, 17.0, 4.2), z0 + 1.6),
        "C1 (Ø6,3 x 12)": (mm(7, 12.5), (6.5, 6.5, 12.0), z0 + 1.6),
        "JST mit Stecker": (mm(14, 9.5), (6.0, 7.4, 7.0 + 5.0), z0 + 1.6),
    }
    for n, (xy, ext, zb) in teile.items():
        m = trimesh.creation.box(extents=ext)
        m.apply_translation([xy[0], xy[1], zb + ext[2] / 2])
        if n == "Platine":
            # Befestigungsstützen sind Auflage; Platine darf sie nur berühren
            pass
        v = trimesh.boolean.intersection([box, m], engine="manifold")
        vol = 0 if v.is_empty else v.volume
        print(f"  {n:22s} Oberkante z = {zb + ext[2]:5.1f} mm   Überschneidung mit Box: {vol:.2f} mm³")
        assert vol < 1.0, f"{n} kollidiert mit der Box"

# --- Zeichnung -------------------------------------------------------------------------------------
FARBE = {"V12E": "#c0392b", "V12": "#c0392b", "V5": "#e67e22", "GND": "#2c3e50", "G4": "#2980b9",
         "B": "#2980b9", "KOL": "#8e44ad", "FLP": "#d4ac0d"}
def zeichne(pfad, eins_zu_eins=False):
    """eins_zu_eins: A4-Seite mit exaktem Maßstab 1:1 (1 Rastereinheit = 2,54 mm) zum Ausdrucken."""
    FS = 0.62 if eins_zu_eins else 1.0
    if eins_zu_eins:
        fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4))
        b_mm, h_mm = (SPALTEN + 1.3) * RASTER, (ZEILEN + 0.6) * RASTER
        ax = fig.add_axes([20 / 210, 1 - (28 + h_mm) / 297, b_mm / 210, h_mm / 297])
    else:
        fig, ax = plt.subplots(figsize=(9.6, 13.6), dpi=110)
    ax.set_xlim(-1.4, SPALTEN - 0.1) if not eins_zu_eins else ax.set_xlim(-0.8, SPALTEN + 0.5); ax.set_ylim(ZEILEN - 0.4, -1.3) if not eins_zu_eins else ax.set_ylim(ZEILEN - 0.4, -0.7); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-0.5, -0.5), SPALTEN, ZEILEN, fc="#e8dfc4", ec="#555", lw=1.6))
    for c in range(SPALTEN):
        for r in range(ZEILEN):
            ax.add_patch(Circle((c, r), 0.17, fc="white", ec="#9a8f6a", lw=0.5))
    for c in range(SPALTEN):
        ax.text(c, -0.95, BUCHST[c], ha="center", va="center", fontsize=9 * FS, color="#444")
    for r in range(ZEILEN):
        ax.text(-1.0, r, str(r + 1), ha="center", va="center", fontsize=8 * FS, color="#444")
    for sx, sy in SCHRAUBEN:
        ax.add_patch(Circle((sx, sy), 0.59, fc="white", ec="#c0392b", lw=1.4, ls="--"))
        ax.add_patch(Circle((sx, sy), KOPF_R, fc="none", ec="#c0392b", lw=0.7, ls=":"))
    farben = {"ESP32-C3 Super Mini": "#bcd9ee", "ESP-Antenne (frei)": "none", "D1": "#8d6e63", "C1": "#90a4ae",
              "R1": "#d7b98e", "Q1": "#444", "R2": "#d7b98e", "R3": "#d7b98e", "JST": "#f5f0dc", "MP1584": "#a5d6a7"}
    for k, t in KOERPER.items():
        if t[0] == "circle":
            ax.add_patch(Circle((t[1], t[2]), t[3], fc=farben[k], ec="#333", lw=1, alpha=0.8))
        else:
            ax.add_patch(Rectangle((t[1], t[2]), t[3] - t[1], t[4] - t[2], fc=farben[k], ec="#c0392b" if k.startswith("ESP-Ant") else "#333",
                                   lw=1, ls="--" if k.startswith("ESP-Ant") else "-", alpha=0.75))
    for k, t in KOERPER.items():
        x, y = (t[1], t[2]) if t[0] == "circle" else ((t[1] + t[3]) / 2, (t[2] + t[4]) / 2)
        txt = {"ESP-Antenne (frei)": "Antenne:\nnichts darunter", "ESP32-C3 Super Mini": "ESP32-C3 · USB-C ↑", "MP1584": "MP1584 (flach aufgeklebt)\nIN+/IN− links, OUT+/OUT− rechts",
               "JST": "JST", "Q1": "Q1", "D1": "D1", "C1": "C1", "R1": "R1", "R2": "R2", "R3": "R3"}[k]
        if k in ("ESP32-C3 Super Mini",):
            x, y = 6.0, 0.5
        if k == "JST":
            y = 8.5
        if k == "D1":
            y = 12.85
        ax.text(x, y, txt, ha="center", va="center", fontsize=(8.5 if len(txt) < 14 else 8) * FS, color="#111", weight="bold" if k != "ESP-Antenne (frei)" else "normal")
    for netz, ecken, knoten in BAHNEN:                                       # Bahnen liegen auf der Rückseite
        ax.plot([k[0] for k in knoten], [k[1] for k in knoten], color=FARBE[netz], lw=1.4, alpha=0.35, ls=(0, (2, 2)), zorder=5)
    for a, b in BRUECKEN:
        ax.plot([a[0], b[0]], [a[1], b[1]], color="#111", lw=5, alpha=0.9, zorder=6, solid_capstyle="round")
    # ESP-Buchsenleisten mit Pinnamen
    for i, n in enumerate(esp_links):
        ax.add_patch(Rectangle((ESP_L - 0.3, 1 + i - 0.3), 0.6, 0.6, fc="#222", ec="#222", zorder=7))
        ax.text(ESP_L + 0.5, 1 + i, n, ha="left", va="center", fontsize=6.5 * FS, color="#333", zorder=8)
    for i, n in enumerate(esp_rechts):
        benutzt = n in ("5V", "GND", "GPIO4")
        ax.add_patch(Rectangle((ESP_R - 0.3, 1 + i - 0.3), 0.6, 0.6, fc=FARBE.get({"5V": "V5", "GND": "GND", "GPIO4": "G4"}.get(n), "#222"), ec="#222", zorder=7))
        ax.text(ESP_R - 0.5, 1 + i, n, ha="right", va="center", fontsize=(6.5 if not benutzt else 7.5) * FS,
                color="#111" if benutzt else "#333", weight="bold" if benutzt else "normal", zorder=8)
    for (c, r), n in NETZ.items():
        if n.startswith("-") or c in (ESP_L, ESP_R):
            continue
        ax.add_patch(Circle((c, r), 0.27, fc=FARBE.get(n, "#777"), ec="#111", lw=0.8, zorder=7))
    # Beschriftung nur an Anschlüssen (Bauteile tragen ihren Namen im Körper)
    TEXT = {(0, 12): ("Eingang +", 0, -0.55, "left"), (0, 14): ("Eingang −", 0, 0.55, "left"),
            (4, 16): ("IN+", -0.45, 0, "right"), (4, 21): ("IN−", -0.45, 0, "right"), (14, 16): ("OUT+", -0.45, 0, "right"),
            (11, 7): ("E", 0, -0.62, "center"), (12, 7): ("B", 0, -0.62, "center"), (13, 7): ("C", 0, -0.62, "center"),
            (14, 9): ("JST −", 0.45, 0, "left"), (14, 10): ("JST +", 0.45, 0, "left")}
    for (c, r), (t, dx, dy, ha) in TEXT.items():
        ax.text(c + dx, r + dy, t, ha=ha, va="center", fontsize=7.5 * FS, color="white" if t in "EBC" else "#111", weight="bold", zorder=9)
    ax.plot([4.0, 4.0], [11.5, 12.5], color="#eee", lw=3, zorder=6)                     # Kathodenring D1
    ax.text(6.3, 11.75, "+", fontsize=11 * FS, weight="bold", zorder=9)                      # C1 Plus
    if eins_zu_eins:
        fig.text(20 / 210, 1 - 12 / 297, "Variante 2: Platine 16 × 24 Löcher, 40,6 × 61 mm, Maßstab 1:1 (Bestückungsseite von oben)", fontsize=11, weight="bold", va="top")
        fig.text(20 / 210, 1 - 19 / 297, "Gestrichelt: Leiterbahnen der Rückseite (Seite 2). Schwarze Balken: Lötbrücke. Rot: Befestigungslöcher Ø 3 mm.", fontsize=8, va="top")
        fig.text(20 / 210, 1 - 280 / 297, "Kontrolle: Diese Linie muss 50,0 mm lang sein, sonst ist der Ausdruck skaliert (Seitenanpassung aus, 100 %).", fontsize=8, va="top")
        fig.add_artist(plt.Line2D([20 / 210, 70 / 210], [1 - 272 / 297] * 2, color="k", lw=1.5))
        fig.add_artist(plt.Line2D([20 / 210] * 2, [1 - 270 / 297, 1 - 274 / 297], color="k", lw=1.5))
        fig.add_artist(plt.Line2D([70 / 210] * 2, [1 - 270 / 297, 1 - 274 / 297], color="k", lw=1.5))
        def zeile(y, spalten, fett=False, gr=8.0):
            for x, t in spalten:
                fig.text(x / 210, 1 - y / 297, t, fontsize=gr, weight="bold" if fett else "normal", va="top")
        y = 98
        fig.text(20 / 210, 1 - y / 297, "Bauteile", fontsize=11, weight="bold", va="top"); y += 8
        zeile(y, [(20, "Bez."), (36, "Bauteil"), (108, "Lage auf der Platine")], fett=True); y += 5.5
        fig.add_artist(plt.Line2D([20 / 210, 192 / 210], [1 - (y - 0.8) / 297] * 2, color="k", lw=0.6))
        TEIL = [
            ("U1", "ESP32-C3 Super Mini auf 2 Buchsenleisten 1×8", "Spalte D und J, Zeilen 2–9; USB-C oben, 5V-Reihe rechts"),
            ("U2", "MP1584 Mini-Step-down, vorher auf 5,0 V eingestellt", "aufgeklebt, E17–O23; IN+ E17, IN− E22, OUT+ O17"),
            ("D1", "Schottky-Diode 1N5819", "B13 (Anode) bis F13 (Kathode, Ring nach rechts)"),
            ("C1", "Elko 100 µF / 25 V, stehend", "H13 (+) und H14 (− Streifen)"),
            ("R1", "Widerstand 1 kΩ (braun-schwarz-rot)", "K5 bis N5"),
            ("R2", "Widerstand 10 kΩ (braun-schwarz-orange)", "M9 bis M12"),
            ("R3", "Widerstand 100 Ω (braun-schwarz-braun)", "L14 bis O14"),
            ("Q1", "Transistor PN2222A oder 2N2222A (TO-92, E-B-C)", "L8 (E), M8 (B), N8 (C); flache Seite zur Kante bei Zeile 24"),
            ("J1", "JST-XH Stiftleiste 2-polig, stehend", "O10 (− Pin 2), O11 (+ Pin 1)"),
            ("", "Lötbrücken zwischen Nachbarpads", "A13–B13, J5–K5, M8–M9"),
            ("", "4 Blechschrauben 2,2 × 6; Löcher Ø 3 mm", "36 × 56 mm Abstand, 2,3 mm / 2,5 mm vom Rand"),
            ("", "Draht verzinnt, blank, 0,5 mm, ca. 30 cm", "12 Leiterbahnen auf der Lötseite, Tabelle unten"),
            ("", "Abzweiglitze 0,25 mm² rot/schwarz", "rot an A13, schwarz an A15"),
        ]
        for b, t, l in TEIL:
            zeile(y, [(20, b), (36, t), (108, l)], gr=7.6); y += 5.2
        y += 6
        fig.text(20 / 210, 1 - y / 297, "Leiterbahnen auf der Lötseite (blanker Draht entlang der Lochreihen, Seite 2)", fontsize=11, weight="bold", va="top"); y += 8
        zeile(y, [(20, "Nr."), (30, "Netz"), (80, "Weg (Eckpunkte, dazwischen gerade)"), (162, "Länge")], fett=True); y += 5.5
        fig.add_artist(plt.Line2D([20 / 210, 190 / 210], [1 - (y - 0.8) / 297] * 2, color="k", lw=0.6))
        for i, (netz, ecken, knoten) in enumerate(BAHNEN, 1):
            zeile(y, [(20, str(i)), (30, NETZNAME[netz]), (80, " → ".join(ecken)), (162, f"{BAHN_LAENGE(knoten) + 5:.0f} mm")], gr=7.6); y += 5.2
        return fig
    ax.set_title("Variante 2: Platine 16 × 24 Löcher (40,6 × 61,0 mm), Ansicht von oben (Bestückungsseite)\n"
                 "Gestrichelt: Leiterbahnen auf der Rückseite, schwarze Balken = Lötbrücke zwischen Nachbarpads",
                 fontsize=9.5, loc="left")
    ax.text(-0.5, ZEILEN - 0.05, "Rot gestrichelt: Befestigungslöcher Ø 3 (2,3 mm vom Rand in X, 2,5 mm in Y), Pads in der Nähe frei lassen.   "
            "Kabel kommen links und rechts auf Höhe Zeile 12/13.", fontsize=7.2, va="top", color="#333")
    fig.savefig(pfad, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def zeichne_rueck(ax, FS=1.0):
    """Lötseite: Platine um die lange Achse gewendet, Spalte P liegt links."""
    mx = lambda c: SPALTEN - 1 - c
    ax.set_xlim(-0.8, SPALTEN + 0.5); ax.set_ylim(ZEILEN - 0.4, -0.7); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-0.5, -0.5), SPALTEN, ZEILEN, fc="#d9c9a0", ec="#555", lw=1.6))
    for c in range(SPALTEN):
        for r in range(ZEILEN):
            ax.add_patch(Circle((mx(c), r), 0.2, fc="#b9a46a", ec="#8a7a48", lw=0.4))      # Lötpads (Kupfer)
            ax.add_patch(Circle((mx(c), r), 0.08, fc="white", ec="none"))
        ax.text(mx(c), -0.55, BUCHST[c], ha="center", va="center", fontsize=9 * FS, color="#444")
    for r in range(ZEILEN):
        ax.text(-0.85, r, str(r + 1), ha="center", va="center", fontsize=8 * FS, color="#444")
    for sx, sy in SCHRAUBEN:
        ax.add_patch(Circle((mx(sx), sy), 0.59, fc="white", ec="#c0392b", lw=1.4, ls="--"))
    x0, y0, x1, y1 = huelle("ESP-Antenne (frei)")
    ax.add_patch(Rectangle((mx(x1), y0), x1 - x0, y1 - y0, fc="none", ec="#c0392b", lw=1, ls="--"))
    ax.text(mx((x0 + x1) / 2), (y0 + y1) / 2, "keine Bahnen\nunter der Antenne", ha="center", va="center", fontsize=7.5 * FS, color="#c0392b")
    # Umrisse der Bauteile auf der Oberseite (gestrichelt, nur zur Orientierung)
    for k, t in KOERPER.items():
        if k.startswith("ESP-Ant"):
            continue
        if t[0] == "circle":
            ax.add_patch(Circle((mx(t[1]), t[2]), t[3], fc="none", ec="#999", lw=0.8, ls=":"))
        else:
            ax.add_patch(Rectangle((mx(t[3]), t[2]), t[3] - t[1], t[4] - t[2], fc="none", ec="#999", lw=0.8, ls=":"))
        cx = (t[1] + t[3]) / 2 if t[0] != "circle" else t[1]
        cy = (t[2] + t[4]) / 2 if t[0] != "circle" else t[2] - t[3] - 0.2
        ax.text(mx(cx), cy, k.split()[0] if k != "ESP32-C3 Super Mini" else "ESP", ha="center", va="center", fontsize=7 * FS, color="#999")
    for a, b in BRUECKEN:
        ax.plot([mx(a[0]), mx(b[0])], [a[1], b[1]], color="#111", lw=5, alpha=0.9, zorder=6, solid_capstyle="round")
    for i, (netz, ecken, knoten) in enumerate(BAHNEN, 1):
        xs, ys = [mx(k[0]) for k in knoten], [k[1] for k in knoten]
        ax.plot(xs, ys, color=FARBE[netz], lw=3.2, alpha=0.95, zorder=5, solid_capstyle="round", solid_joinstyle="round")
        m = len(knoten) // 2                                      # Nummer auf die Mitte der Bahn
        if len(knoten) > 2:
            m = max(1, min(len(knoten) - 2, m))
        ax.add_patch(Circle((xs[m], ys[m]), 0.42, fc="white", ec=FARBE[netz], lw=1, zorder=8))
        ax.text(xs[m], ys[m], str(i), ha="center", va="center", fontsize=7 * FS, weight="bold", zorder=9)
    for (c, r), n in NETZ.items():
        if n.startswith("-"):
            ax.add_patch(Rectangle((mx(c) - 0.22, r - 0.22), 0.44, 0.44, fc="#888", ec="#444", lw=0.6, zorder=7))
            continue
        ax.add_patch(Circle((mx(c), r), 0.3, fc=FARBE.get(n, "#777"), ec="#111", lw=0.9, zorder=7))
        ax.text(mx(c) + (0.42 if c < 8 else -0.42), r - 0.42, loch(c, r), ha="left" if c < 8 else "right", va="center",
                fontsize=5.6 * FS, color="#111", zorder=9)
    for (c, r), l in LABEL.items():
        pass

def zeichne_rueckseite_png(pfad):
    fig, ax = plt.subplots(figsize=(9.6, 13.0), dpi=110)
    zeichne_rueck(ax)
    ax.set_title("Variante 2: Rückseite (Lötseite), Platine um die lange Achse gewendet, Spalte P links\n"
                 "Farbige Linien = Leiterbahnen aus blankem Draht (Nr. wie Tabelle), schwarze Balken = Lötbrücke, graue Quadrate = ESP-Pins ohne Anschluss",
                 fontsize=9.5, loc="left")
    fig.savefig(pfad, bbox_inches="tight", facecolor="white")
    plt.close(fig)

def rueckseite_seite():
    fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4))
    b_mm, h_mm = (SPALTEN + 1.3) * RASTER, (ZEILEN + 0.6) * RASTER
    ax = fig.add_axes([20 / 210, 1 - (28 + h_mm) / 297, b_mm / 210, h_mm / 297])
    zeichne_rueck(ax, 0.62)
    fig.text(20 / 210, 1 - 12 / 297, "Variante 2: Rückseite (Lötseite), Maßstab 1:1", fontsize=11, weight="bold", va="top")
    fig.text(20 / 210, 1 - 19 / 297, "Platine um die lange Achse gewendet: Spalte P liegt links, Zeilen wie auf der Vorderseite (1 oben).", fontsize=8, va="top")
    y = 98
    fig.text(20 / 210, 1 - y / 297, "Verdrahtung auf der Lötseite", fontsize=11, weight="bold", va="top"); y += 8
    for t in ["Leiterbahnen: verzinnter blanker Kupferdraht 0,5 mm, gerade entlang der Lochreihen gelegt und an Anfang, Ende und allen Ecken verlötet.",
              "Die Bahnen kreuzen sich nicht und berühren kein fremdes Pad (vom Skript geprüft). Nr. wie in der Tabelle auf Seite 1.",
              "Schwarze Balken: Lötzinn zwischen zwei Nachbarpads (A13–B13, J5–K5, M8–M9). Graue Quadrate: ESP-Pins ohne Anschluss.",
              "Farben: rot 12 V, orange 5 V, dunkel GND, blau Basis, violett Kollektor, gelb Flamme +. Unter der Antenne bleibt alles frei.",
              "Reihenfolge: erst alle Bauteile einlöten und die Beinchen kürzen, dann Brücken, dann die Bahnen 1 bis 12.",
              "Die Platine liegt später mit der Lötseite zum Boden, die Durchgangsleitung läuft darunter: Bahnen dürfen nicht höher als 1,5 mm bauen,",
              "bei Bedarf einen Streifen Kaptonband quer über die Bahnen kleben. Zum Schluss Durchgang prüfen: 12 V, 5 V und GND nicht untereinander."]:
        fig.text(20 / 210, 1 - y / 297, t, fontsize=8, va="top"); y += 5.4
    y += 6
    fig.text(20 / 210, 1 - y / 297, "Vor dem Löten prüfen", fontsize=11, weight="bold", va="top"); y += 8
    for t in ["1. ESP-Pinreihen: Der Plan nimmt an, dass bei USB-C oben die Reihe 5V, GND, 3V3, GPIO4 … GPIO0 rechts liegt (Spalte J) und der",
              "    Reihenabstand 15,24 mm beträgt. Nach Pinout-Tabellen, nicht am Board gemessen: Beschriftung auf der Unterseite des ESP vergleichen.",
              "2. Transistor: PN2222A / 2N2222A (TO-92) hat E-B-C. Flache Seite zur Kante bei Zeile 24, E links (L8), B Mitte (M8), C rechts (N8).",
              "    Beim BC337 (C-B-E) passt der Plan nicht.",
              "3. MP1584: vorher ohne Last auf 5,0 V stellen. IN+, IN− und OUT+ mit kurzen Drähten an E17, E22, O17. OUT− bleibt frei (im Modul an IN−),",
              "    per Durchgangsprüfung IN− gegen OUT− bestätigen.",
              "4. Bahnen 2 und 6 liegen nur 2,5 mm nebeneinander (Spalte E und F, Zeilen 13 bis 15): sauber löten, danach auf Brücken prüfen.",
              "5. ESP einmal per USB flashen, bevor die Box zugeschraubt wird. Danach ist der USB-Anschluss nicht mehr erreichbar (Updates per WLAN).",
              "6. Die Durchgangsleitung unter der Platine verlegen, bevor die Platine mit den vier Schrauben 2,2 × 6 auf die Stützen kommt.",
              "7. Nach dem Löten ohne ESP: 12 V an den Eingang, an der Buchsenleiste 5,0 V messen (J2 gegen J3). Dann erst den ESP stecken."]:
        fig.text(20 / 210, 1 - y / 297, t, fontsize=7.8, va="top"); y += 5.0
    return fig

def tabellen():
    print("\n| Nr. | Netz | Weg (Eckpunkte) | Länge (mm) |\n|---|---|---|---|")
    for i, (netz, ecken, knoten) in enumerate(BAHNEN, 1):
        print(f"| {i} | {NETZNAME[netz]} | {' → '.join(ecken)} | {BAHN_LAENGE(knoten) + 5:.0f} |")

if __name__ == "__main__":
    print("Netze und Körper geprüft.")
    hoehenpruefung()
    zeichne(os.path.join(ORDNER, "bilder", "platine_b.png"))
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages(os.path.join(ORDNER, "bilder", "platine_b_1zu1.pdf")) as pdf:
        f1 = zeichne(os.path.join(ORDNER, "bilder", "platine_b_1zu1.pdf"), eins_zu_eins=True)
        pdf.savefig(f1, facecolor="white"); plt.close(f1)
        f2 = rueckseite_seite()
        pdf.savefig(f2, facecolor="white"); plt.close(f2)
    zeichne_rueckseite_png(os.path.join(ORDNER, "bilder", "platine_b_rueckseite.png"))
    tabellen()
    print("Summe Bahnen (mm):", sum(BAHN_LAENGE(k) + 5 for _, _, k in BAHNEN))
    print("\nBeinchen:", {k: (loch(*a), loch(*b)) for k, (a, b) in BEINE.items()})
    print("Pads:", {loch(*p): l for p, l in sorted(LABEL.items()) if not NETZ[p].startswith("-")})
