#!/usr/bin/env bash
# Erzeugt alle STL und prueft auf Kollisionen. OPENSCAD=<Pfad> setzen, falls nicht im PATH.
set -euo pipefail
cd "$(dirname "$0")/.."
O="${OPENSCAD:-openscad}"
mkdir -p stl/usb stl/netzteil_230v
bau() { "$O" -o "$1" -D "part=\"$2\"" -D "netz=$3" 1wire_dose.scad 2>&1 | grep -E "ECHO|WARNING|ERROR|Simple" | sed "s|^|$1: |"; }
for p in dose deckel passprobe; do bau "stl/usb/$p.stl" "$p" false; done
for p in dose deckel innendeckel passprobe; do bau "stl/netzteil_230v/$p.stl" "$p" true; done
for n in false true; do
  tmp="$(mktemp -d)"
  aus="$("$O" -o "$tmp/k.stl" -D 'part="kollision"' -D "netz=$n" 1wire_dose.scad 2>&1 || true)"
  grep -q "top level object is empty" <<<"$aus" && echo "Kollision netz=$n: keine" || { echo "Kollision netz=$n: FEHLER"; echo "$aus" | tail -5; exit 1; }
done
