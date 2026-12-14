"""Baut die 3MF-Projekte (Bambu-Studio-/Anycubic-Slicer-Next-Format).

Aufruf (im Projektordner, nach export_alle.py):
  python3 -I werkzeuge/erzeuge_3mf.py           -> stiftehalter_logo_pla_becher_petg.3mf
                                                   (nur oeffentliche Logo-Motive aus logo/)
  python3 -I werkzeuge/erzeuge_3mf.py --privat  -> <privater Ordner>/stiftehalter_alle_logos_pla_becher_petg.3mf
                                                   (zusaetzlich alle privaten Motive, siehe motive.py)
  python3 -I werkzeuge/erzeuge_3mf.py --becher-schnell -> stiftehalter_becher_petg_schnell.3mf
                                                   (nur die vier Becher, ein Filament PETG,
                                                   Prozess auf Druckzeit optimiert: SCHNELL_PROZESS)
  python3 -I werkzeuge/erzeuge_3mf.py --drei-mittel -> stiftehalter_3_logobecher_petg.3mf
                                                   (3 Logo-Becher mit Pin-Loechern: 2 + 1 auf zwei Platten,
                                                   PETG, Standard-Prozess)
  python3 -I werkzeuge/erzeuge_3mf.py --drei-mittel --schnell -> stiftehalter_3_logobecher_petg_schnell.3mf
                                                   (dasselbe mit SCHNELL_PROZESS)
Benoetigt: numpy, trimesh.

Inhalt:
  je Logo-Motiv eine Platte "Logo <Motiv>": Logo (steckbare Variante) als ein Objekt mit
                          5 Teilen, Filament 1 Weiss, 2 Hellrosa, 3 Pink, 4 Dunkel (alle PLA)
  Platte "Becher + Deckel PETG": vorderer Becher mit Pin-Loechern, Becher links/rechts, Deckel;
  letzte Platte "Bajonett-Test PETG": Testring fuer die Deckelpassung;
                          Filament 5 (PETG)

Die Druckereinstellungen stammen aus einem echten Projekt der Nutzerin
(biomuell-einsatz/biomuell_system.3mf: Anycubic Kobra S1 0.4, 0.16mm Standard,
Anycubic PETG), Kopie in werkzeuge/vorlage/. Filament 5 ist dieses PETG unveraendert.
Filament 1-4 (PLA) entstehen aus demselben Slot: alle Werte, in denen sich die
Anycubic-Kobra-S1-Presets fuer PLA und PETG unterscheiden (OrcaSlicer-Profile),
werden auf die PLA-Werte gesetzt (Tabelle PLA_AENDERUNGEN).
"""
import json
import math
import os
import sys
import uuid
import zipfile

import numpy as np
import trimesh

HIER = os.path.dirname(os.path.abspath(__file__))
PROJEKT = os.path.dirname(HIER)
sys.path.insert(0, HIER)
from motive import motive, PRIVAT, ballast   # noqa: E402
ZIEL_OEFFENTLICH = os.path.join(PROJEKT, "stiftehalter_logo_pla_becher_petg.3mf")
ZIEL_PRIVAT = os.path.join(PRIVAT, "stiftehalter_alle_logos_pla_becher_petg.3mf") if PRIVAT else None
ZIEL_BECHER_SCHNELL = os.path.join(PROJEKT, "stiftehalter_becher_petg_schnell.3mf")
ZIEL_DREI_MITTEL = os.path.join(PROJEKT, "stiftehalter_3_logobecher_petg.3mf")
ZIEL_DREI_MITTEL_SCHNELL = os.path.join(PROJEKT, "stiftehalter_3_logobecher_petg_schnell.3mf")
VORLAGE = os.path.join(HIER, "vorlage", "kobra_s1_project_settings.json")
APP = "BambuStudio-2.0.0.3"          # Version des Slicers der Nutzerin (aus der Vorlage)

BETT = 250.0                          # Kobra S1: 250 x 250
PLATTEN_ABSTAND_X = 314.4             # Plattenraster im Slicer (aus biomuell_system.3mf gemessen)
PLATTEN_ABSTAND_Y = 328.8


def platten_ursprung(platte, anzahl):
    """Lage von Platte (1-basiert) im Raster des Slicers: Spalten = aufgerundete Wurzel."""
    wurzel = math.sqrt(anzahl)
    spalten = round(wurzel) + (1 if wurzel > round(wurzel) else 0)
    i = platte - 1
    return (i % spalten) * PLATTEN_ABSTAND_X, -(i // spalten) * PLATTEN_ABSTAND_Y

PLA = "Anycubic PLA @Anycubic Kobra S1 0.4 nozzle"
FILAMENTE = [  # (Name fuer README, Farbe, Typ)
    ("Weiss",    "#FFFFFF", "PLA"),
    ("Hellrosa", "#F6A8CD", "PLA"),
    ("Pink",     "#DE2476", "PLA"),
    ("Dunkel",   "#5C0632", "PLA"),
    ("Becher",   "#E8559A", "PETG"),
]

# Unterschiede PLA gegenueber PETG in den Anycubic-Kobra-S1-Presets (OrcaSlicer,
# resources/profiles/Anycubic/filament). Retraktions-Overrides: "nil" = Druckerwert.
PLA_AENDERUNGEN = {
    "filament_type": "PLA",
    "filament_settings_id": PLA,
    "filament_ids": "GFPLA",
    "filament_vendor": "Anycubic",
    "nozzle_temperature": "205",
    "nozzle_temperature_initial_layer": "215",
    "nozzle_temperature_range_low": "190",
    "nozzle_temperature_range_high": "240",
    "hot_plate_temp": "55",
    "hot_plate_temp_initial_layer": "55",
    "textured_plate_temp": "55",
    "textured_plate_temp_initial_layer": "55",
    "cool_plate_temp": "35",
    "cool_plate_temp_initial_layer": "35",
    "temperature_vitrification": "55",
    "filament_flow_ratio": "0.98",
    "pressure_advance": "0.035",
    "filament_density": "1.24",
    "filament_cost": "20",
    "fan_min_speed": "100",
    "fan_max_speed": "100",
    "fan_cooling_layer_time": "100",
    "overhang_fan_speed": "100",
    "overhang_fan_threshold": "50%",
    "close_fan_the_first_x_layers": "1",
    "additional_cooling_fan_speed": "60",
    "slow_down_layer_time": "8",
    "during_print_exhaust_fan_speed": "60",
    "complete_print_exhaust_fan_speed": "80",
    "filament_retraction_length": "nil",
    "filament_retraction_speed": "nil",
    "filament_deretraction_speed": "nil",
    "filament_retraction_minimum_travel": "nil",
    "filament_retract_before_wipe": "nil",
    "filament_wipe_distance": "nil",
}
# Varianten-Schluessel (Duesentyp Messing/gehaertet) bekommen denselben Wert
for basis in ["nozzle_temperature", "nozzle_temperature_initial_layer", "fan_min_speed",
              "fan_max_speed", "fan_cooling_layer_time", "slow_down_layer_time"]:
    for suffix in ["_BRASS", "_HS"]:
        PLA_AENDERUNGEN[basis + suffix] = PLA_AENDERUNGEN[basis]

# Schluessel mit einem Wert je Filament, die nicht mit "filament_" beginnen
FILAMENT_SCHLUESSEL_EXTRA = {
    "activate_air_filtration", "additional_cooling_fan_speed", "chamber_temperatures",
    "close_fan_the_first_x_layers", "complete_print_exhaust_fan_speed", "cool_plate_temp",
    "cool_plate_temp_initial_layer", "default_filament_colour", "during_print_exhaust_fan_speed",
    "eng_plate_temp", "eng_plate_temp_initial_layer", "fan_cooling_layer_time", "fan_max_speed",
    "fan_min_speed", "full_fan_speed_layer", "hot_plate_temp", "hot_plate_temp_initial_layer",
    "nozzle_temperature", "nozzle_temperature_initial_layer", "nozzle_temperature_range_high",
    "nozzle_temperature_range_low", "overhang_fan_speed", "overhang_fan_threshold",
    "pressure_advance", "reduce_fan_stop_start_freq", "required_nozzle_HRC",
    "slow_down_for_layer_cooling", "slow_down_layer_time", "slow_down_min_speed",
    "supertack_plate_temp", "supertack_plate_temp_initial_layer", "temperature_vitrification",
    "textured_cool_plate_temp", "textured_cool_plate_temp_initial_layer", "textured_plate_temp",
    "textured_plate_temp_initial_layer", "enable_pressure_advance", "adaptive_pressure_advance",
    "adaptive_pressure_advance_bridges", "adaptive_pressure_advance_model",
    "adaptive_pressure_advance_overhangs", "idle_temperature", "fan_p2_after_x_layers",
    "fan_p2_before_x_layers", "fan_p2_speed_before_x_layers", "fan_p3_speed", "fan_p4_speed",
    "fan_speed_after_x_layers", "fan_speed_before_x_layers", "internal_bridge_fan_speed",
    "dont_slow_down_outer_wall", "chamber_temperature", "activate_chamber_temp_control",
}
NICHT_JE_FILAMENT = {"filament_map_mode"}


def ist_filament_schluessel(k, v):
    if not isinstance(v, list) or len(v) != 1 or k in NICHT_JE_FILAMENT:
        return False
    basis = k[:-6] if k.endswith("_BRASS") else k[:-3] if k.endswith("_HS") else k
    return k.startswith("filament_") or basis in FILAMENT_SCHLUESSEL_EXTRA


def helligkeit(hexfarbe):
    r, g, b = (int(hexfarbe[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def projekt_config(logo_platten, filamente=None, prozess=None):
    FILAMENTE_ = filamente or FILAMENTE
    c = json.load(open(VORLAGE))
    n = len(FILAMENTE_)
    for k, v in list(c.items()):
        if ist_filament_schluessel(k, v):
            werte = []
            for _, farbe, typ in FILAMENTE_:
                w = v[0]
                if typ == "PLA" and k in PLA_AENDERUNGEN:
                    w = PLA_AENDERUNGEN[k]
                werte.append(w)
            c[k] = werte
    c["filament_colour"] = [f[1] for f in FILAMENTE_]
    c["filament_type"] = [f[2] for f in FILAMENTE_]
    c["filament_map"] = ["1"] * n
    c["different_settings_to_system"] = [c["different_settings_to_system"][0]] + [""] * n + [c["different_settings_to_system"][-1]]
    # Spuelmengen: von dunkel nach hell mehr; PLA <-> PETG nie auf derselben Platte
    matrix = []
    for i, (_, fi, ti) in enumerate(FILAMENTE_):
        for j, (_, fj, tj) in enumerate(FILAMENTE_):
            if i == j:
                matrix.append("0")
            elif ti != tj:
                matrix.append("300")
            else:
                matrix.append(str(int(round(150 + 500 * max(0.0, helligkeit(fj) - helligkeit(fi))))))
    c["flush_volumes_matrix"] = matrix
    c["flush_volumes_vector"] = ["140"] * (2 * n)
    # Spuelturm auf den Logo-Platten in die Ecke hinten links (Logo liegt mittig)
    for i in range(logo_platten):
        c["wipe_tower_x"][i] = "20"
        c["wipe_tower_y"][i] = "200"
    if prozess:   # Prozess-Aenderungen; im Slicer als "geaendert" gegenueber dem Preset markiert
        c.update(prozess)
        alt = [k for k in c["different_settings_to_system"][0].split(";") if k]
        c["different_settings_to_system"][0] = ";".join(sorted(set(alt) | set(prozess)))
    return c


def lade(datei):
    t = trimesh.load(os.path.join(PROJEKT, datei), force="mesh")
    t.merge_vertices()
    assert t.is_watertight, datei + " ist nicht dicht"
    return t


# Objekte: (Name, Platte, Position auf der Platte (Mitte x, y), Einstellungen, [(Teil, Datei, Filament)])
# Logo: Sichtseite = erste Schicht mit vielen kleinen Farbflaechen. Ohne Elefantenfuss-Kompensation
# (sonst schrumpft jede Farbflaeche um 0,1 mm -> Spalten/Loecher), mit Arachne (fuellt schmale
# Stellen mit angepasster Linienbreite) und normaler Linienbreite in Schicht 1 (statt 0,5 mm).
LOGO_EINST = {"enable_support": "0", "layer_height": "0.2", "sparse_infill_density": "100%",
              "elefant_foot_compensation": "0", "wall_generator": "arachne",
              "initial_layer_line_width": "0.42"}
BECHER_EINST = {"enable_support": "0", "wall_loops": "3"}
# Testring: nur Passung pruefen -> grobe Schichten, 2 Waende (Objekt-Einstellungen gelten auch in der Standard-3MF)
TEST_EINST = {"enable_support": "0", "layer_height": "0.28", "wall_loops": "2",
              "sparse_infill_density": "5%", "top_shell_layers": "3", "bottom_shell_layers": "3"}


# Becher auf Druckzeit optimiert. Das PETG-Preset begrenzt den Durchfluss auf 12 mm³/s; die
# Druckzeit haengt deshalb vor allem an der Materialmenge, der Zahl der Schichten (Beschleunigen,
# Lagenwechsel, Mindest-Schichtzeit 12 s beim hohen Becher allein oben) und nicht an den
# eingestellten Geschwindigkeiten. Wandstaerke (>= 3,2 mm) bleibt durch die Geometrie erhalten.
SCHNELL_PROZESS = {
    "layer_height": "0.28",            # max. fuer die 0,4er-Duese laut Druckerprofil (0.16 Standard)
    "wall_loops": "2",                 # statt 3 in der Standard-3MF
    "sparse_infill_density": "8%",     # Wandinneres / Boden; Becher tragen nur Stifte
    "sparse_infill_pattern": "grid",
    "sparse_infill_line_width": "0.5",
    "top_shell_layers": "4",           # 4 x 0,28 = 1,12 mm >= top_shell_thickness 1 mm
    "bottom_shell_layers": "3",
    "enable_support": "0",
    "enable_prime_tower": "0",
}
SCHNELL_FILAMENTE = [("Becher", "#E8559A", "PETG")]


def aufbau_becher_schnell():
    einst = {"enable_support": "0"}
    objekte = [
        ("Becher vorne (Logo)", 1, (68, 72), einst,
         [("Becher vorne", "stl/variante_logo_steckbar/vorne_mit_pinloechern.stl", 1)]),
        ("Becher links", 1, (190, 64), einst, [("Becher links", "stl/gemeinsam/becher_links.stl", 1)]),
        ("Becher rechts", 1, (62, 186), einst, [("Becher rechts", "stl/gemeinsam/becher_rechts.stl", 1)]),
    ]
    if not ballast():
        return objekte, {1: "Becher PETG schnell"}, 0
    objekte += [
        ("Deckel Sandkammer (Muenzschlitz unten)", 1, (188, 186), einst,
         [("Deckel", "stl/gemeinsam/deckel_sandkammer.stl", 1)]),
        ("Bajonett-Test", 2, (125, 125), TEST_EINST, [("Bajonett-Test", "stl/gemeinsam/bajonett_test.stl", 1)]),
    ]
    return objekte, {1: "Becher + Deckel PETG schnell", 2: "Bajonett-Test PETG"}, 0


def aufbau_drei_mittel(schnell=False):
    """Drei Logo-Becher allein: zwei passen nebeneinander aufs Bett (je ca. 117 x 124 mm), der dritte auf Platte 2."""
    teil = [("Becher vorne", "stl/variante_logo_steckbar/vorne_mit_pinloechern.stl", 1)]
    einst = {"enable_support": "0"} if schnell else BECHER_EINST   # schnell: Waende aus dem Prozess (2)
    objekte = [(f"Becher vorne (Logo) {i}", platte, pos, einst, teil)
               for i, (platte, pos) in enumerate([(1, (63, 125)), (1, (187, 125)), (2, (125, 125))], start=1)]
    z = " schnell" if schnell else ""
    return objekte, {1: f"2 Logo-Becher PETG{z}", 2: f"1 Logo-Becher PETG{z}"}, 0


def aufbau(privat):
    """Objekte und Platten: je Logo-Motiv eine Platte, danach die Becher-Platte."""
    logos = [m for m in motive(nur_oeffentlich=not privat)]
    objekte, platten = [], {}
    for nr, m in enumerate(logos, start=1):
        titel = m["name"].capitalize()
        d = m["stl_ordner"]
        teile = [("Logo Grundplatte", f"{d}/logo_basis.stl", 1), ("Logo Weiss", f"{d}/logo_weiss.stl", 1),
                 ("Logo Hellrosa", f"{d}/logo_hellrosa.stl", 2), ("Logo Pink", f"{d}/logo_pink.stl", 3),
                 ("Logo Dunkel", f"{d}/logo_dunkel.stl", 4)]
        name = "Logo (PLA, Sichtseite unten)" if len(logos) == 1 else f"Logo {titel} (PLA, Sichtseite unten)"
        objekte.append((name, nr, (125, 125), LOGO_EINST, teile))
        platten[nr] = "Logo PLA" if len(logos) == 1 else f"Logo {titel} PLA"
    b = len(logos) + 1
    objekte += [
        ("Becher vorne (Logo)", b, (68, 72), BECHER_EINST,
         [("Becher vorne", "stl/variante_logo_steckbar/vorne_mit_pinloechern.stl", 5)]),
        ("Becher links", b, (190, 64), BECHER_EINST, [("Becher links", "stl/gemeinsam/becher_links.stl", 5)]),
        ("Becher rechts", b, (62, 186), BECHER_EINST, [("Becher rechts", "stl/gemeinsam/becher_rechts.stl", 5)]),
    ]
    if not ballast():
        platten[b] = "Becher PETG"
        return objekte, platten, len(logos)
    objekte.append(("Deckel Sandkammer (Muenzschlitz unten)", b, (188, 186), BECHER_EINST,
                    [("Deckel", "stl/gemeinsam/deckel_sandkammer.stl", 5)]))
    platten[b] = "Becher + Deckel PETG"
    objekte.append(("Bajonett-Test", b + 1, (125, 125), TEST_EINST,
                    [("Bajonett-Test", "stl/gemeinsam/bajonett_test.stl", 5)]))
    platten[b + 1] = "Bajonett-Test PETG"
    return objekte, platten, len(logos)

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')


_UUID_ZAEHLER = [0]


def neue_uuid():
    """Feste UUIDs (uuid5 mit Zaehler), damit die 3MF bei gleicher Geometrie bytegleich bleibt."""
    _UUID_ZAEHLER[0] += 1
    return uuid.uuid5(uuid.NAMESPACE_URL, f"scipiojr/3dprint/stiftehalter-justice-league/{_UUID_ZAEHLER[0]}")


def mesh_xml(oid, t):
    v = "\n".join(f'     <vertex x="{x:.6g}" y="{y:.6g}" z="{z:.6g}"/>' for x, y, z in t.vertices)
    f = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in t.faces)
    return (f'  <object id="{oid}" p:UUID="{neue_uuid()}" type="model">\n   <mesh>\n    <vertices>\n{v}\n'
            f'    </vertices>\n    <triangles>\n{f}\n    </triangles>\n   </mesh>\n  </object>\n')


def main(privat=False, becher_schnell=False, drei_mittel=False, schnell=False):
    if privat and not PRIVAT:
        sys.exit("Kein privater Ordner gefunden (privat/ oder ../../3dprint-privat/<projekt>/).")
    if drei_mittel:
        OBJEKTE, PLATTEN, logo_platten = aufbau_drei_mittel(schnell)
        ZIEL, filamente, prozess = ((ZIEL_DREI_MITTEL_SCHNELL, SCHNELL_FILAMENTE, SCHNELL_PROZESS) if schnell
                                    else (ZIEL_DREI_MITTEL, SCHNELL_FILAMENTE, None))
    elif becher_schnell:
        OBJEKTE, PLATTEN, logo_platten = aufbau_becher_schnell()
        ZIEL, filamente, prozess = ZIEL_BECHER_SCHNELL, SCHNELL_FILAMENTE, SCHNELL_PROZESS
    else:
        OBJEKTE, PLATTEN, logo_platten = aufbau(privat)
        ZIEL, filamente, prozess = (ZIEL_PRIVAT if privat else ZIEL_OEFFENTLICH), FILAMENTE, None
    dateien = {}
    haupt_objekte, build, rels, einst_xml, platten_inhalt = [], [], [], [], {p: [] for p in PLATTEN}
    naechste_id = 1
    for nr, (name, platte, (cx, cy), einst, teile) in enumerate(OBJEKTE, start=1):
        netze = [(tn, lade(td), fil) for tn, td, fil in teile]
        alle = np.vstack([t.vertices for _, t, _ in netze])
        lo, hi = alle.min(0), alle.max(0)
        mitte = np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]])
        assert hi[0] - lo[0] < BETT - 10 and hi[1] - lo[1] < BETT - 10, name
        assert cx - (hi[0] - lo[0]) / 2 >= 3 and cx + (hi[0] - lo[0]) / 2 <= BETT - 3, name
        assert cy - (hi[1] - lo[1]) / 2 >= 3 and cy + (hi[1] - lo[1]) / 2 <= BETT - 3, name
        pfad = f"3D/Objects/object_{nr}.model"
        teil_xml, komponenten, teil_ids = "", [], []
        for tn, t, fil in netze:
            tid = naechste_id; naechste_id += 1
            t = t.copy(); t.vertices = t.vertices - mitte
            teil_xml += mesh_xml(tid, t)
            komponenten.append(f'    <component p:path="/{pfad}" objectid="{tid}" p:UUID="{neue_uuid()}" '
                               f'transform="1 0 0 0 1 0 0 0 1 0 0 0"/>')
            teil_ids.append((tid, tn, fil))
        dateien[pfad] = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
                         f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n{teil_xml} </resources>\n'
                         f' <build/>\n</model>\n')
        rels.append(pfad)
        oid = naechste_id; naechste_id += 1
        haupt_objekte.append(f'  <object id="{oid}" p:UUID="{neue_uuid()}" type="model">\n   <components>\n'
                             + "\n".join(komponenten) + "\n   </components>\n  </object>\n")
        ux, uy = platten_ursprung(platte, len(PLATTEN))
        x, y = cx + ux, cy + uy
        build.append(f'  <item objectid="{oid}" p:UUID="{neue_uuid()}" '
                     f'transform="1 0 0 0 1 0 0 0 1 {x:.4f} {y:.4f} 0" printable="1"/>')
        e = [f'  <object id="{oid}">', f'    <metadata key="name" value="{name}"/>',
             f'    <metadata key="extruder" value="{teil_ids[0][2]}"/>']
        e += [f'    <metadata key="{k}" value="{v}"/>' for k, v in einst.items()]
        for tid, tn, fil in teil_ids:
            e += [f'    <part id="{tid}" subtype="normal_part">', f'      <metadata key="name" value="{tn}"/>',
                  '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>',
                  f'      <metadata key="extruder" value="{fil}"/>', '    </part>']
        e.append("  </object>")
        einst_xml.append("\n".join(e))
        platten_inhalt[platte].append(oid)

    titel = ("Justice League Stiftehalter: 3 Logo-Becher PETG" + (" (schnell)" if schnell else "") if drei_mittel else
             "Justice League Stiftehalter: Becher PETG (schnell)" if becher_schnell
             else "Justice League Stiftehalter: Logo PLA, Becher PETG")
    dateien["3D/3dmodel.model"] = (
        f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
        f' <metadata name="Application">{APP}</metadata>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        f' <metadata name="Title">{titel}</metadata>\n <resources>\n' + "".join(haupt_objekte) +
        f' </resources>\n <build p:UUID="{neue_uuid()}">\n' + "\n".join(build) + "\n </build>\n</model>\n")
    dateien["3D/_rels/3dmodel.model.rels"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        + "\n".join(f' <Relationship Target="/{r}" Id="rel-{i}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
                    for i, r in enumerate(rels, 1)) + "\n</Relationships>\n")
    dateien["_rels/.rels"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
        '</Relationships>\n')
    dateien["[Content_Types].xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
        ' <Default Extension="png" ContentType="image/png"/>\n</Types>\n')
    platten_xml, ident = [], 100
    for p, pname in PLATTEN.items():
        x = [f'  <plate>', f'    <metadata key="plater_id" value="{p}"/>', f'    <metadata key="plater_name" value="{pname}"/>',
             '    <metadata key="locked" value="false"/>', '    <metadata key="filament_map_mode" value="Auto For Flush"/>',
             f'    <metadata key="filament_maps" value="{" ".join(["1"] * len(filamente))}"/>']
        for oid in platten_inhalt[p]:
            ident += 1
            x += ['    <model_instance>', f'      <metadata key="object_id" value="{oid}"/>',
                  '      <metadata key="instance_id" value="0"/>', f'      <metadata key="identify_id" value="{ident}"/>',
                  '    </model_instance>']
        x.append("  </plate>")
        platten_xml.append("\n".join(x))
    dateien["Metadata/model_settings.config"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
                                                 + "\n".join(einst_xml) + "\n" + "\n".join(platten_xml) + "\n</config>\n")
    dateien["Metadata/project_settings.config"] = json.dumps(projekt_config(logo_platten, filamente, prozess), indent=4, ensure_ascii=False)

    reihenfolge = ["[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model", "3D/_rels/3dmodel.model.rels"] + rels + \
                  ["Metadata/model_settings.config", "Metadata/project_settings.config"]
    with zipfile.ZipFile(ZIEL, "w", zipfile.ZIP_DEFLATED) as z:
        for name in reihenfolge:
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 7, 0, 0, 0))   # feste Zeit -> reproduzierbar
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, dateien[name])
    print(ZIEL, os.path.getsize(ZIEL) // 1024, "KiB")


if __name__ == "__main__":
    main(privat="--privat" in sys.argv[1:], becher_schnell="--becher-schnell" in sys.argv[1:],
         drei_mittel="--drei-mittel" in sys.argv[1:], schnell="--schnell" in sys.argv[1:])
