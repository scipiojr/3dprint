"""Findet die Logo-Motive: Ordner mit motiv.json unter logo/ (oeffentlich) und im privaten
Ordner (private Motive, z. B. Bilder mit Personen).

Privater Ordner, erster vorhandener:
  1. <projekt>/privat/                         (Ordner oder Link, in .gitignore)
  2. ../../3dprint-privat/<projektname>/       (privates Repository neben 3dprint geklont)

Jedes Motiv: name, ordner (absolut), logo_ordner (fuer OpenSCAD, relativ zum Projekt,
mit Schraegstrich), stl_ordner (relativ zum Projekt), privat (bool), cfg (motiv.json).
"""
import json
import os

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_KANDIDATEN = [os.path.join(PROJEKT, "privat"),
               os.path.join(PROJEKT, "..", "..", "3dprint-privat", os.path.basename(PROJEKT))]
PRIVAT = next((os.path.normpath(k) for k in _KANDIDATEN if os.path.isdir(k)), None)   # absolut oder None
PRIVAT_REL = os.path.relpath(PRIVAT, PROJEKT) if PRIVAT else None                     # z. B. ../../3dprint-privat/...


def motive(nur_oeffentlich=False):
    quellen = [("logo", "stl/logos", False)]
    if PRIVAT and not nur_oeffentlich:
        quellen.append((f"{PRIVAT_REL}/logo", f"{PRIVAT_REL}/stl/logos", True))
    liste = []
    for basis, stl, privat in quellen:
        wurzel = os.path.normpath(os.path.join(PROJEKT, basis))
        if not os.path.isdir(wurzel):
            continue
        for name in sorted(os.listdir(wurzel)):
            datei = os.path.join(wurzel, name, "motiv.json")
            if os.path.exists(datei):
                liste.append({"name": name, "ordner": os.path.join(wurzel, name),
                              "logo_ordner": basis + "/", "stl_ordner": f"{stl}/{name}",
                              "privat": privat, "cfg": json.load(open(datei))})
    return liste


def ballast():
    """True, wenn der Logo-Becher die Sandkammer hat (vorne_fassung = "kompakt" in stiftehalter.scad)."""
    import re
    scad = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "stiftehalter.scad")
    return re.search(r'^vorne_fassung = "(\w+)"', open(scad, encoding="utf-8").read(), re.M).group(1) != "gross"
