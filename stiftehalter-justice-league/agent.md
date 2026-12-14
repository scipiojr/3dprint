# agent.md – Justice-League-Stiftehalter

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**. Anwenderdoku: `README.md`.

## Arbeitsweise

- Projektordner: `stiftehalter-justice-league/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Unterordner nicht anfassen.
- Jede Änderung committen und direkt nach `origin/main` pushen, vorher `git pull --rebase origin main`. Commit-Messages auf Deutsch, Betreff im Imperativ (≤ 72 Zeichen), darunter kurz was und warum.
- Versionierung nur über Git, keine `_v2`-Dateinamen.
- **`stiftehalter.scad` ist die Quelle.** Nach jeder Geometrieänderung: `werkzeuge/export_alle.py`, `werkzeuge/pruefung.py` (muss 0 Fehler melden), `werkzeuge/erzeuge_3mf.py`, `werkzeuge/bilder.py`, alles mitcommitten.
- Werkzeuge: OpenSCAD 2021.01 (CGAL), Python mit numpy, scipy, pillow, trimesh, manifold3d, matplotlib; potrace für das Logo.

## Private Dateien – wichtig

- Die Nutzerin will Logos mit Personen **nicht öffentlich** haben (08.12.2026: „diesen Part aber bitte privat ablegen“). Diese Motive liegen in `privat/` (in `.gitignore`) und dürfen **nie** in `scipiojr/3dprint` (öffentlich) committet, in README/agent.md beschrieben oder als Bild eingecheckt werden.
- Private Motive liegen seit 09.12.2026 im **privaten Repository `scipiojr/3dprint-privat`**, Ordner `stiftehalter-justice-league/` (dort eigene README/agent.md). Es neben `3dprint` klonen; Commits mit privaten Motiven nur dorthin, im öffentlichen Repository nur Werkzeuge/Doku ohne Personenbezug. Neue Repositories kann die Sitzung nicht anlegen (GitHub-API nur für verbundene Repos) – das macht die Nutzerin.
- Vektorisierung: Farbinseln unter 0,12 mm² (`min_tupfer_mm2`) bekommen die Umgebungsfarbe; jede Farbebene reicht 2 px (0,1 mm) unter die höheren Farben, nie ins Weiß. Vorher entstanden zwischen getrennt vektorisierten Ebenen tausende weiße Spalten/Pünktchen (Weiß = Rest).
- `motiv.json` kann mit `umfaerben` gezielt Flächen einer Druckfarbe umfärben (Rechteck, Schutzpunkte, Schutz-Ellipse, Schutz-Polygon in Bildpixeln), z. B. damit Haare in einem Motiv einheitlich aussehen. Die Regeln der privaten Motive stehen nur in deren `motiv.json`.
- Werkzeuge finden Motive über `werkzeuge/motive.py`: `logo/` und der private Ordner – erst `privat/` im Projekt (gitignored), sonst `../../3dprint-privat/<projekt>/`. Ausgaben privater Motive (STL, 3MF, Bilder) gehen dorthin.

## Drucker und Slicer

- **Anycubic Kobra S1** (Bett 250 × 250 × 250) mit **ACE (4 Filamente)**, Slicer schreibt Bambu-Studio-Format (`Application` = `BambuStudio-2.0.0.3`, Profil „Anycubic Kobra S1 0.4 nozzle“, „0.16mm Standard“). Quelle: `biomuell-einsatz/biomuell_system.3mf`.
- Wunsch des Nutzers: **Logo in PLA, Becher in PETG** → zwei Platten in der 3MF.

## Aufbau der Quelle

- `lowpoly()`: je Ring ein `hull()` aus zwei zufällig gejitterten n-Ecken (`lp_scheibe`) plus planen Streifen für die Anlageflächen (`flaechen_streifen`, optional mit z-Bereich), danach alles jenseits der Anlageebenen plan abgeschnitten. Vorderteil hat eigene Ringe (`vorne_lp_*`), damit das Frontfeld oben und unten angeschrägt ausläuft.
- Becher werden lokal mit Anlage bei −Y gebaut und mit `platziere(w, di)` an die Richtung `w` des vorderen Bechers gesetzt. Abstände: `s_vorne_kontakt` (Schienen), `s_becher(di)` (Nut + 2 mm Material), `s_front` (Frontfeld, liegt vor allen Facetten).
- Logo: `<logo_ordner><logo_motiv>/logo_*.svg` (quadratisch 100 × 100 mm, Logo mittig, größere Ausdehnung = `logo_b`), Farbflächen ohne Überlappung in `logo_flaeche()` (Priorität dunkel > pink > hellrosa > weiß; weiß = Umriss minus Rest, 0,02 mm geschrumpft gegen Eck-Berührungen). Steckbar: Druckorientierung Sichtseite unten und gespiegelt, `logo_montiert()` setzt es vor die Front. Graviert: `logo_gravur_ebene()` (0,02 mm aufgeweitet, sonst nicht-mannigfaltige Kanten).
- OpenSCAD 2021: `mirror()` vor einem Teardrop im `difference()` führte zu „mesh not closed“ und fehlenden Löchern → `rotate(180)` verwenden.
- Die gravierte Front rendert in CGAL > 20 min; `export_alle.py` zieht die Relief-Ebenen deshalb mit manifold3d ab und vereinfacht mit `simplify(0.001)`.

## 3MF (`werkzeuge/erzeuge_3mf.py`)

- Struktur wie Bambu Studio: `3D/3dmodel.model` mit Komponenten → `3D/Objects/object_N.model`, `Metadata/model_settings.config` (Objekte, Teile mit `extruder`, Platten mit `model_instance`), `Metadata/project_settings.config` = Vorlage `werkzeuge/vorlage/kobra_s1_project_settings.json` (Kopie aus dem Biomüll-Projekt), auf 5 Filamente erweitert.
- Je-Filament-Schlüssel: Listen mit einem Eintrag, deren Name mit `filament_` beginnt oder in `FILAMENT_SCHLUESSEL_EXTRA` steht (auch `_BRASS`/`_HS`-Varianten). Ohne `Application = BambuStudio-…` lädt der Slicer weder Platten noch Config.
- PLA-Werte: Unterschiede der OrcaSlicer-Presets „Anycubic PLA/PETG @Anycubic Kobra S1 0.4 nozzle“ auf den PETG-Slot des Nutzers angewandt (`PLA_AENDERUNGEN`). `filament_ids` = `GFPLA` ist geraten (Nutzer-PETG hat `GFPETG`).
- Plattenraster: Platte 2 bei x + 314,4 (gemessen aus den Build-Items des Biomüll-Projekts, Spalten = ceil(sqrt(Anzahl))).
- Feste UUIDs (uuid5) und Zeitstempel → bytegleich reproduzierbar.
- Geprüft: XML, ID-Konsistenz, lib3mf (nicht strikt; strikt scheitert auch das echte Bambu-Projekt), Rücklesen als Bild (`bilder/3mf_platten.png`). **Nicht** im echten Slicer geöffnet.

## Druckerfahrung

- 09.12.2026, erster Logo-Druck (privates Motiv, Silk-PLA dabei): Löcher in Gesichtern/Dekolletés, Grundplatte scheint durch. Ursache laut Messung: Elefantenfuß-Kompensation 0,1 mm (Profil) legt in Schicht 1 ca. 14 % der Logofläche frei; dazu viele Flächen schmaler als die 0,5-mm-Erstschichtlinie, klassischer Wandgenerator. → Logo-Objekt in der 3MF: `elefant_foot_compensation` 0, `wall_generator` arachne, `initial_layer_line_width` 0.42. Nicht im Slicer verifiziert, ob alle drei als Objekt-Einstellung greifen.

- 09.12.2026: eigene 3MF nur für die Becher, auf Zeit optimiert (`erzeuge_3mf.py --becher-schnell`, `SCHNELL_PROZESS`): 0,28 mm, 2 Wände, 8 %, Deckschichten 4/3. PETG-Preset: max. 12 mm³/s → Volumen und Schichtzahl bestimmen die Zeit. Schätzung (eigenes Skript aus Querschnitten, nicht im Slicer): 13,6 h → 9,4 h; mit 16 mm³/s ca. 7,3 h (nicht gesetzt, Nutzerin müsste testen).

- 09.12.2026: Sandkammer im vorderen Becher (`ballast`), Bajonett-Deckel mit Münzschlitz und Rastnasen (Parameter `bj_*`, `kammer_h`, `deckel_*`). Geprüft: Deckel frei bei 0° und -bj_dreh, Rastnase greift dazwischen (Federweg bj_rast_h - bj_spiel_z = 0,15 mm). Noch nicht gedruckt; Testring `bajonett_test` dafür.

- 10.12.2026: nach dem ersten Druck „zu wuchtig“: hinterer Becher weg (`mit_mitte = false`), vorderer Becher Ø 96×125 → Ø 80×110 (Logo bleibt 100 mm), Seitenbecher auf 25°/155° (13.12.: weiter außen, nur wenig zurückgesetzt; 10.12. erst 45°/135°). Anlagefelder an beiden Teilen gleich groß (34 mm × Höhe des niedrigeren Teils, Ebenen vor allen Facetten: `lp_rmax`, `s_becher(di, r)`). `lowpoly`: je Feld eigene Hülle mit dem Ring (eine gemeinsame Hülle spannte eine große Ebene zwischen den Feldern). Schätzung schnell 6,4 h (Standard 9,2 h).

## Prüfskript

- `pruefung.py`: leeres OpenSCAD-Ergebnis („top level object is empty“, „Projection() failed“ = Teil hat in der Höhe keinen Querschnitt) zählt als bestanden, jeder andere Fehler bricht ab. Pins werden als 3D-Restvolumen geprüft (`3D:`-Präfix). Prüft je Motiv Kollisionen des Logos, Pins im Loch und Pins auf der Logoplatte.

## Stand (07.12.2026)

- Verlauf mit dem Nutzer: erst Original-Code geprüft (Pins/Löcher passten nicht), dann Sechseck mit Schwalbenschwänzen, dann Low-Poly-Version (Wunsch: innen rund, außen eckig, futuristisch, **ohne** Stern-/§-Gravur), Logo auf verdeckten Pins statt eingeschoben, Frontfeld oben/unten angeschrägt, Logo-Becher vergrößert (Innen-Ø 96, Höhe 125), damit das 100-mm-Logo in die Silhouette passt.
- 08.12.2026: drei weitere, private Logo-Motive (Bilder der Nutzerin) in `privat/`; private 3MF mit einer Platte je Logo + Becher-Platte. Feinheiten: in den Gesichtern sind 2–7 % der Farbflächen schmaler als 0,4 mm und gehen mit 0,4er-Düse verloren.
- Nichts gedruckt. Offen: Passung der Schwalbenschwänze (`sw_spiel`) und Pins (`pin_loch_d`), Rückmeldung, ob der Slicer Platten/Filamente aus der 3MF korrekt übernimmt.
- 13.12.2026: Deckel passte nicht ins Bajonett (45°-Flächen nur 0,21 mm Spiel senkrecht). Nasen-Oberseite um `bj_fase` = 1 mm stärker angefast (Spiel senkrecht jetzt 1,3 mm), dafür vorne_di 80 → 81 (Nasen brauchen die Breite). Rastnase 1,45 mm hoch, ±1,8 mm breit, 4,3° hinter der Nase (bj_rast_h > bj_spiel_z + bj_fase, 0,15 mm Federweg). Prüfung: Deckel frei bei 0° und -35°, Nase kollidiert mit Rastnase zwischen ca. -10° und -28°. Noch nicht gedruckt: zuerst Bajonett-Test drucken.
- 13.12.2026 (2): Rastnase 1,45 war zu hoch (Deckel hätte federn müssen). Jetzt bj_rast_h = 0.8 < bj_spiel_z + bj_fase: Deckel hebt sich nur an, kein Federweg nötig.
- 13.12.2026 (3): Testring schneller: Rohrwand +1,6 statt +2,4 mm (Volumen 23,6 -> 19,5 cm3), in allen 3MFs Objekt-Einstellungen TEST_EINST (0,28 mm Schicht, 2 Waende, 5% Infill, 3 Top/Bottom-Schichten).
- 13.12.2026 (4): Rastnase (Dreieck) war zu kantig/hoch -> weiche Rampe rast_rampe(): sanfter Anstieg (smoothstep) von -11° bis -21,5°, Abfall bis -24° (bj_rast_abfall 2,5°), bj_rast_h 0,6. Lid-Kollisionstest mit Anhebung = Rampenhöhe: bei 0/-8/-14/-20/-26/-30/-35° frei.
- 14.12.2026: Logo-Becher zurück auf die ursprüngliche Fassung (vorne_fassung = "gross": Ø96×125, r 59, Winkel 15°/165°, s_vorne_kontakt 52, s_front 62, logo_z 64, Gravur 82/88×86, volle Feldhöhe, ohne Sandkammer). Seitenbecher unverändert (jüngste Fassung 13.12.): Feld/Nut-Höhe fest über seiten_kontakt_h = 110 statt vorne_h; Schienen am Logo-Becher min(h, vorne_h, seiten_kontakt_h) - sw_rand. "kompakt" schaltet die Fassung 10.–13.12. inkl. Sandkammer wieder ein (Werkzeuge lesen das über motive.ballast()). Hinterer Becher bleibt aus.
- 14.12.2026 (2): neue 3MF stiftehalter_3_logobecher_petg.3mf (erzeuge_3mf.py --drei-mittel): 3 Logo-Becher, 2 + 1 auf zwei Platten (Abstand ca. 7 mm), PETG, 0.16 Standard, 3 Wände. Plattenbild bilder/3mf_3_logobecher.png.
- 14.12.2026 (3): stiftehalter_3_logobecher_petg_schnell.3mf (--drei-mittel --schnell): SCHNELL_PROZESS, Objekt-Einstellung ohne wall_loops (sonst überschreiben die 3 Wände den Prozess).
