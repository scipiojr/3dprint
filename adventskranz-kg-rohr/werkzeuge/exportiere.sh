#!/usr/bin/env bash
# Exportiert alle STLs und Vorschaubilder aus adventskerze.scad.
# Voraussetzung: OpenSCAD (>= 2021.01), BOSL2 im OpenSCAD-Library-Pfad
#   (z. B. git clone https://github.com/BelfrySCAD/BOSL2 ~/.local/share/OpenSCAD/libraries/BOSL2
#    oder OPENSCADPATH=/pfad/zu/libraries). Für Bilder ohne Bildschirm: xvfb-run.
set -euo pipefail
cd "$(dirname "$0")/.."
SCAD=adventskerze.scad
OS=${OPENSCAD:-openscad}
XV=""; command -v xvfb-run >/dev/null && XV="xvfb-run -a"

stl() { echo "STL  $1"; $OS -o "stl/$1.stl" "${@:2}" $SCAD >/dev/null 2>&1; }
png() { echo "PNG  $1"; $XV $OS -o "bilder/$1.png" --imgsize=900,900 --colorscheme=Tomorrow "${@:2}" $SCAD >/dev/null 2>&1; }

mkdir -p stl/variante1 bilder
# Variante 2 (empfohlen): Deckel steckt im Rohr, Box wird von unten eingeschraubt
stl deckel_stopfen      -D 'teil="deckel"' -D variante=2
stl box_master          -D 'teil="box_master"'
stl box_slave           -D 'teil="box_slave"'
stl niederhalter_slave  -D 'teil="niederhalter"'
stl wachskappe          -D 'teil="wachs"'
stl wachslaeufer        -D 'teil="laeufer"'
stl schluessel          -D 'teil="schluessel"'
stl fussplatte_pfosten  -D 'teil="fussplatte"'
stl fussplatte_pfosten_anschlag -D 'teil="fussplatte"' -D anschlag=true
stl box_b              -D 'teil="box_b"'
stl fussplatte_muffe    -D 'teil="fussplatte_muffe"'
stl fussplatte_muffe_anschlag -D 'teil="fussplatte_muffe"' -D anschlag=true
stl gelaender_klemme        -D 'teil="gel_klemme"'
stl gelaender_schraube      -D 'teil="gel_schraube"'
# Variante 1: Box steckt im Rohr, Deckel wird eingeschraubt
stl variante1/box_innengewinde      -D 'teil="box"' -D variante=1
stl variante1/deckel_aussengewinde  -D 'teil="deckel"' -D variante=1

png baugruppe       -D 'teil="baugruppe"' --camera=0,0,-50,70,0,25,420
png schnitt         -D 'teil="schnitt"'   --camera=0,0,-50,90,0,90,330
png deckel_stopfen  -D 'teil="deckel"' -D variante=2 --camera=0,0,10,50,0,30,220
png box_master      -D 'teil="box_master"' --camera=0,0,20,40,0,200,240
png box_master_unten -D 'teil="box_master"' --camera=0,0,20,210,0,20,240
png box_slave       -D 'teil="box_slave"' --camera=0,0,10,45,0,30,190
png wachskappe      -D 'teil="wachs"' --camera=0,0,0,55,0,25,220
png wachslaeufer    -D 'teil="laeufer"' --camera=40,45,0,40,0,20,200
png gelaender       -D 'teil="gel_baugruppe"' -D gel_stab=12 --camera=0,0,-25,80,0,140,330
png gelaender_flach -D 'teil="gel_baugruppe"' -D gel_stab=10 -D gel_flach=40 --camera=0,0,-25,80,0,140,330
png gelaender_unten -D 'teil="gel_baugruppe"' -D gel_stab=10 -D gel_flach=40 --camera=0,0,-25,235,0,320,360
# Explosionszeichnung und Draufsicht (beschnitten mit Python/PIL)
$XV $OS -o bilder/explosion.png --imgsize=1300,2000 --colorscheme=Tomorrow --projection=ortho -D 'ansicht="explosion"' --camera=40,0,-130,70,0,12,0 --viewall --autocenter explosion.scad >/dev/null 2>&1
$XV $OS -o bilder/platzierung_master.png --imgsize=1800,900 --colorscheme=Tomorrow --projection=ortho -D 'ansicht="draufsicht"' --camera=52,0,0,0,0,0,240 explosion.scad >/dev/null 2>&1
python3 - <<'PY'
from PIL import Image, ImageChops, ImageOps
for f in ['bilder/explosion.png', 'bilder/platzierung_master.png']:
    im = Image.open(f).convert('RGB'); bg = Image.new('RGB', im.size, im.getpixel((0, 0)))
    im = im.crop(ImageChops.difference(im, bg).getbbox())
    ImageOps.expand(im, border=40, fill=bg.getpixel((0, 0))).save(f)
PY
python3 werkzeuge/schaltplan.py
python3 werkzeuge/erzeuge_3mf.py
echo fertig
