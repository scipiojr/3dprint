# agent.md – Livarno-Buchse

Arbeitsanweisung für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**. Anwenderdoku: `README.md`.

## Arbeitsweise

- Projektordner `livarno-buchse/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Ordner nicht anfassen.
- Jede Änderung committen und nach `origin/main` pushen, ohne Rückfrage; vorher `git pull --rebase origin main`. Commit-Messages auf Deutsch, Betreff im Imperativ.
- **Die SCAD-Datei ist die Quelle.** Nach jeder Geometrieänderung `werkzeuge/export_alle.sh` und `python3 -I werkzeuge/bilder.py`, STL und Bilder mitcommitten. Keine `_v2`-Dateien, Versionierung über Git.
- Werkzeuge: OpenSCAD 2021.01 (Buchse ca. 35 s, Gewindetest ca. 60 s), Python mit `trimesh`, `numpy`, `matplotlib`, `manifold3d`.

## Stand (06.12.2026)

- 07.12.2026: Schaft 5 mm (ø 15,5) zwischen Flansch und Gewinde ergänzt, Bohrung und D-Steg entsprechend tiefer (Hinweis des Nutzers zum Original).
- Gewinde als ein Polyeder (`aussengewinde()`), Profil 25 % Grund, Flanken, 12,5 % Spitze, 1 mm Fase am freien Ende. Die M20-Rückseite ist dasselbe Modul gespiegelt.
- Annahmen, die der Nutzer noch bestätigen muss: Steigung M17 = 1,5 (Messung: ca. 6 Gänge auf 8,2 mm, Gewindetest liegt bei), Steg-Höhe 7 mm (Pin-Überstand ungemessen), Kontaktbohrung 3,05 für RC-Goldbuchsen (Außendurchmesser je nach Hersteller 2,5–3 mm).
- Zugehöriges Elektronikprojekt: `scipiojr/weihnachtsbeleuchtung-steuerung` (Rechner, ESPHome). 31-V- und 5-V-Ketten haben denselben Stecker; 5-V-Buchsen sollen farblich unterschieden werden.
