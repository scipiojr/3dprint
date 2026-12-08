"""Findet die Logo-Motive: Ordner mit motiv.json unter logo/ (oeffentlich) und
privat/logo/ (private Motive, von Git ignoriert, z. B. Bilder mit Personen).

Jedes Motiv: name, ordner (absolut), logo_ordner (fuer OpenSCAD, relativ zum Projekt,
mit Schraegstrich), stl_ordner (relativ zum Projekt), privat (bool), cfg (motiv.json).
"""
import json
import os

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUELLEN = [("logo", "stl/logos", False), ("privat/logo", "privat/stl/logos", True)]


def motive(nur_oeffentlich=False):
    liste = []
    for basis, stl, privat in QUELLEN:
        if privat and nur_oeffentlich:
            continue
        wurzel = os.path.join(PROJEKT, basis)
        if not os.path.isdir(wurzel):
            continue
        for name in sorted(os.listdir(wurzel)):
            datei = os.path.join(wurzel, name, "motiv.json")
            if os.path.exists(datei):
                liste.append({"name": name, "ordner": os.path.join(wurzel, name),
                              "logo_ordner": basis + "/", "stl_ordner": f"{stl}/{name}",
                              "privat": privat, "cfg": json.load(open(datei))})
    return liste
