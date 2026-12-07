# agent.md – Justice-League-Stiftehalter

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**. Anwenderdoku: `README.md`.

## Arbeitsweise

- Projektordner: `stiftehalter-justice-league/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Unterordner nicht anfassen.
- Jede Änderung committen und direkt nach `origin/main` pushen, vorher `git pull --rebase origin main`. Commit-Messages auf Deutsch, Betreff im Imperativ (≤ 72 Zeichen), darunter kurz was und warum.
- Versionierung nur über Git, keine `_v2`-Dateinamen.
- **`stiftehalter.scad` ist die Quelle.** Nach jeder Geometrieänderung: `werkzeuge/export_alle.py`, `werkzeuge/pruefung.py` (muss 0 Fehler melden), `werkzeuge/erzeuge_3mf.py`, `werkzeuge/bilder.py`, alles mitcommitten.
- Werkzeuge: OpenSCAD 2021.01 (CGAL), Python mit numpy, scipy, pillow, trimesh, manifold3d, matplotlib; potrace für das Logo.

## Drucker und Slicer

- **Anycubic Kobra S1** (Bett 250 × 250 × 250) mit **ACE (4 Filamente)**, Slicer schreibt Bambu-Studio-Format (`Application` = `BambuStudio-2.0.0.3`, Profil „Anycubic Kobra S1 0.4 nozzle“, „0.16mm Standard“). Quelle: `biomuell-einsatz/biomuell_system.3mf`.
- Wunsch des Nutzers: **Logo in PLA, Becher in PETG** → zwei Platten in der 3MF.

## Aufbau der Quelle

- `lowpoly()`: je Ring ein `hull()` aus zwei zufällig gejitterten n-Ecken (`lp_scheibe`) plus planen Streifen für die Anlageflächen (`flaechen_streifen`, optional mit z-Bereich), danach alles jenseits der Anlageebenen plan abgeschnitten. Vorderteil hat eigene Ringe (`vorne_lp_*`), damit das Frontfeld oben und unten angeschrägt ausläuft.
- Becher werden lokal mit Anlage bei −Y gebaut und mit `platziere(w, di)` an die Richtung `w` des vorderen Bechers gesetzt. Abstände: `s_vorne_kontakt` (Schienen), `s_becher(di)` (Nut + 2 mm Material), `s_front` (Frontfeld, liegt vor allen Facetten).
- Logo: `logo/logo_*.svg` (100 mm breit importiert), Farbflächen ohne Überlappung in `logo_flaeche()` (Priorität dunkel > pink > hellrosa > weiß; weiß = Umriss minus Rest, 0,02 mm geschrumpft gegen Eck-Berührungen). Steckbar: Druckorientierung Sichtseite unten und gespiegelt, `logo_montiert()` setzt es vor die Front. Graviert: `logo_gravur_ebene()` (0,02 mm aufgeweitet, sonst nicht-mannigfaltige Kanten).
- OpenSCAD 2021: `mirror()` vor einem Teardrop im `difference()` führte zu „mesh not closed“ und fehlenden Löchern → `rotate(180)` verwenden.
- Die gravierte Front rendert in CGAL > 20 min; `export_alle.py` zieht die Relief-Ebenen deshalb mit manifold3d ab und vereinfacht mit `simplify(0.001)`.

## 3MF (`werkzeuge/erzeuge_3mf.py`)

- Struktur wie Bambu Studio: `3D/3dmodel.model` mit Komponenten → `3D/Objects/object_N.model`, `Metadata/model_settings.config` (Objekte, Teile mit `extruder`, Platten mit `model_instance`), `Metadata/project_settings.config` = Vorlage `werkzeuge/vorlage/kobra_s1_project_settings.json` (Kopie aus dem Biomüll-Projekt), auf 5 Filamente erweitert.
- Je-Filament-Schlüssel: Listen mit einem Eintrag, deren Name mit `filament_` beginnt oder in `FILAMENT_SCHLUESSEL_EXTRA` steht (auch `_BRASS`/`_HS`-Varianten). Ohne `Application = BambuStudio-…` lädt der Slicer weder Platten noch Config.
- PLA-Werte: Unterschiede der OrcaSlicer-Presets „Anycubic PLA/PETG @Anycubic Kobra S1 0.4 nozzle“ auf den PETG-Slot des Nutzers angewandt (`PLA_AENDERUNGEN`). `filament_ids` = `GFPLA` ist geraten (Nutzer-PETG hat `GFPETG`).
- Plattenraster: Platte 2 bei x + 314,4 (gemessen aus den Build-Items des Biomüll-Projekts, Spalten = ceil(sqrt(Anzahl))).
- Feste UUIDs (uuid5) und Zeitstempel → bytegleich reproduzierbar.
- Geprüft: XML, ID-Konsistenz, lib3mf (nicht strikt; strikt scheitert auch das echte Bambu-Projekt), Rücklesen als Bild (`bilder/3mf_platten.png`). **Nicht** im echten Slicer geöffnet.

## Stand (07.12.2026)

- Verlauf mit dem Nutzer: erst Original-Code geprüft (Pins/Löcher passten nicht), dann Sechseck mit Schwalbenschwänzen, dann Low-Poly-Version (Wunsch: innen rund, außen eckig, futuristisch, **ohne** Stern-/§-Gravur), Logo auf verdeckten Pins statt eingeschoben, Frontfeld oben/unten angeschrägt, Logo-Becher vergrößert (Innen-Ø 96, Höhe 125), damit das 100-mm-Logo in die Silhouette passt.
- Nichts gedruckt. Offen: Passung der Schwalbenschwänze (`sw_spiel`) und Pins (`pin_loch_d`), Rückmeldung, ob der Slicer Platten/Filamente aus der 3MF korrekt übernimmt.
