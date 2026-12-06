#!/bin/sh
# Erzeugt alle Druckdateien in druck/ aus livarno_buchse.scad (OpenSCAD 2021.01).
set -e
cd "$(dirname "$0")/.."
openscad -o druck/livarno_buchse_m20.stl     -D 'teil="buchse"' -D 'rueckseite="m20"'      livarno_buchse.scad
openscad -o druck/livarno_buchse_zapfen16.stl -D 'teil="buchse"' -D 'rueckseite="zapfen16"' livarno_buchse.scad
openscad -o druck/gewindetest_m17.stl         -D 'teil="gewindetest"'                        livarno_buchse.scad
# ASCII-STL von OpenSCAD in binäre STL umwandeln (ca. 1/5 der Größe)
python3 -I -c "
import sys, trimesh
for f in sys.argv[1:]:
    trimesh.load(f).export(f)
" druck/*.stl
