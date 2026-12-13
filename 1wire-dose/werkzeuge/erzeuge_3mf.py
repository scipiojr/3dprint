"""Baut je Druckplatte ein 3MF-Projekt fuer Anycubic Slicer Next (Kobra S1, 0,4er-Duese, PETG).

Aufruf nach export_alle.sh:  python3 werkzeuge/erzeuge_3mf.py      (benoetigt numpy, trimesh)
Drucker- und Filamentwerte: Vorlage ../stiftehalter-justice-league/werkzeuge/vorlage/.
Bewusst ohne <plate>-Abschnitt in model_settings.config: damit stuerzt die Kommandozeile
von Anycubic Slicer Next 2.0.0.7 ab; ohne ihn laedt und sliced sie die Dateien.
"""
import json, os, uuid, zipfile
import numpy as np
import trimesh

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VORLAGE = os.path.join(PROJEKT, "..", "stiftehalter-justice-league", "werkzeuge", "vorlage", "kobra_s1_project_settings.json")
BETT = 250.0
PROZESS = {"layer_height": "0.2", "wall_loops": "4", "sparse_infill_density": "25%",
           "enable_support": "0", "enable_prime_tower": "0"}
# Datei -> [(Objekt, STL, Mitte x, Mitte y)]
PROJEKTE = {
    "3mf/usb_1_passprobe.3mf": [("Passprobe", "stl/usb/passprobe.stl", 125, 125)],
    "3mf/usb_2_dose_deckel.3mf": [("Dose", "stl/usb/dose.stl", 125, 75), ("Deckel", "stl/usb/deckel.stl", 125, 175)],
    "3mf/netzteil_230v_1_passproben_innendeckel.3mf": [
        ("Passprobe Klemme und Wemos", "stl/usb/passprobe.stl", 125, 60),
        ("Passprobe Netzteil", "stl/netzteil_230v/passprobe.stl", 80, 165),
        ("Innendeckel 230 V", "stl/netzteil_230v/innendeckel.stl", 165, 165)],
    "3mf/netzteil_230v_2_dose_deckel.3mf": [
        ("Dose", "stl/netzteil_230v/dose.stl", 125, 75), ("Deckel", "stl/netzteil_230v/deckel.stl", 125, 175)],
}
XML = '<?xml version="1.0" encoding="UTF-8"?>\n'
NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
REL = "http://schemas.openxmlformats.org/package/2006/"
TYP = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"


def baue(ziel, teile):
    n = [0]
    def uid():
        n[0] += 1
        return uuid.uuid5(uuid.NAMESPACE_URL, f"scipiojr/3dprint/1wire-dose/{ziel}/{n[0]}")
    meta = lambda k, v, e: f'{e}<metadata key="{k}" value="{v}"/>\n'
    dateien, objekte, items, konfig, rels, oid = {}, "", "", "", "", 0
    belegt = []
    for name, stl, cx, cy in teile:
        t = trimesh.load(os.path.join(PROJEKT, stl), force="mesh"); t.merge_vertices()
        assert t.is_watertight, stl
        lo, hi = t.bounds
        t.apply_translation([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
        x0, y0, x1, y1 = cx + t.bounds[0][0], cy + t.bounds[0][1], cx + t.bounds[1][0], cy + t.bounds[1][1]
        assert min(x0, y0) >= 5 and max(x1, y1) <= BETT - 5, f"{name} ragt ueber das Bett"
        assert all(x0 > b[2] + 4 or x1 < b[0] - 4 or y0 > b[3] + 4 or y1 < b[1] - 4 for b in belegt), f"{name} ueberlappt"
        belegt.append((x0, y0, x1, y1))
        tid, oid = oid + 1, oid + 2
        pfad = f"3D/Objects/object_{oid // 2}.model"
        v = "\n".join(f'<vertex x="{a:.6g}" y="{b:.6g}" z="{c:.6g}"/>' for a, b, c in t.vertices)
        f = "\n".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in t.faces)
        dateien[pfad] = (f'{XML}<model unit="millimeter" xml:lang="en-US" {NS}>\n<metadata name="BambuStudio:3mfVersion">1</metadata>\n<resources>\n'
                         f'<object id="{tid}" p:UUID="{uid()}" type="model"><mesh><vertices>\n{v}\n</vertices><triangles>\n{f}\n</triangles></mesh></object>\n</resources>\n<build/>\n</model>\n')
        rels += f'<Relationship Target="/{pfad}" Id="rel-{oid // 2}" Type="{TYP}"/>\n'
        objekte += (f'<object id="{oid}" p:UUID="{uid()}" type="model"><components><component p:path="/{pfad}" objectid="{tid}" '
                    f'p:UUID="{uid()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/></components></object>\n')
        items += (f'<item objectid="{oid}" p:UUID="{uid()}" transform="1 0 0 0 1 0 0 0 1 {cx:.4f} {cy:.4f} 0" printable="1"/>\n')
        konfig += (f'  <object id="{oid}">\n' + meta("name", name, "    ") + meta("extruder", 1, "    ") + f'    <part id="{tid}" subtype="normal_part">\n'
                   + meta("name", name, "      ") + meta("matrix", "1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1", "      ") + '    </part>\n  </object>\n')
    c = json.load(open(VORLAGE, encoding="utf-8"))
    c.update(PROZESS); c["filament_colour"] = ["#D9D9D9"]
    d = c["different_settings_to_system"]
    d[0] = ";".join(sorted({k for k in d[0].split(";") if k} | set(PROZESS)))
    kopf = {
        "[Content_Types].xml": f'{XML}<Types xmlns="{REL}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                               '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>\n',
        "_rels/.rels": f'{XML}<Relationships xmlns="{REL}relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="{TYP}"/></Relationships>\n',
        "3D/3dmodel.model": f'{XML}<model unit="millimeter" xml:lang="en-US" {NS}>\n<metadata name="Application">BambuStudio-2.0.0.3</metadata>\n<metadata name="BambuStudio:3mfVersion">1</metadata>\n'
                            f'<metadata name="Title">1-Wire-Dose Wemos D1 mini</metadata>\n<resources>\n{objekte}</resources>\n<build p:UUID="{uid()}">\n{items}</build>\n</model>\n',
        "3D/_rels/3dmodel.model.rels": f'{XML}<Relationships xmlns="{REL}relationships">\n{rels}</Relationships>\n',
        "Metadata/model_settings.config": f"{XML}<config>\n{konfig}</config>\n",
        "Metadata/project_settings.config": json.dumps(c, indent=4, ensure_ascii=False)}
    with zipfile.ZipFile(os.path.join(PROJEKT, ziel), "w") as z:
        for name, inhalt in {**kopf, **dateien}.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 13, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, inhalt)
    print(ziel, "ok")


os.makedirs(os.path.join(PROJEKT, "3mf"), exist_ok=True)
for ziel, teile in PROJEKTE.items():
    baue(ziel, teile)
