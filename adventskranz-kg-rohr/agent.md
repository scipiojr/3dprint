# agent.md – Adventskranz aus KG-Rohren mit LED-Kerzen

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**.

## Zuerst lesen

1. `README.md` in diesem Ordner: Aufbau, Maße, Elektronik, Entscheidungen des Nutzers, offene Punkte.
   `anleitung_elektronik.md`: Teileliste und Bauschritte der Elektronik. Bei Änderungen an Schaltung oder Teilen mitpflegen.
2. `adventskerze.scad`: alle Teile in einer Datei, Auswahl über `teil` (und `variante` für Deckel/Box).
3. `esphome/adventskranz.yaml`: Firmware mit Advents-Automatik.

## Arbeitsweise

- Projektordner: `adventskranz-kg-rohr/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Ordner nicht ändern.
- Commit-Messages auf Deutsch, Betreff im Imperativ (höchstens 72 Zeichen), darunter kurz was und warum. Vor dem Push `git pull --rebase origin main`.
- Versionierung nur über Git, Dateinamen ohne Versionskennung.
- Werkzeuge:
  - OpenSCAD (≥ 2021.01) mit BOSL2 im Library-Pfad. Für Bilder ohne Bildschirm `xvfb-run`.
  - Python mit `trimesh` für Prüfungen.
- Nach jeder Änderung am Modell `werkzeuge/exportiere.sh` laufen lassen, damit STLs und Bilder zum SCAD passen. Danach die STLs auf Dichtheit prüfen (trimesh `is_watertight` nach `merge_vertices`).
- Nach Änderungen an Gewinde, Deckel oder Box `werkzeuge/pruefe_gewinde.py` laufen lassen. In mindestens einer Drehlage darf es keine Überschneidung geben.
- Nach Änderungen an der Advents-Logik `werkzeuge/pruefe_advent.py` laufen lassen.
- Nach jeder Änderung an Teilen auch `python3 werkzeuge/erzeuge_3mf.py` laufen lassen (3MF je Druckplatte, ohne Slicer-Profil, siehe README) und `explosion.scad` neu rendern (Befehle in `werkzeuge/exportiere.sh`).
- Nach Änderungen an der Schaltung `werkzeuge/schaltplan.py` anpassen und laufen lassen (Python mit `schemdraw`), dazu den Text-Schaltplan in `anleitung_elektronik.md` mitpflegen.
- Zahlen, die nicht gemessen sind, als **Schätzung** kennzeichnen. Die Buchsenmaße im SCAD sind bisher aus Produktfotos geschätzt.
- Schnitte (`difference`) nur so hoch wie nötig machen. Ein Ausschnitt mit Höhe 60 hat einmal den Gewindehals der Master-Box angeschnitten.

## Vorgaben des Nutzers (verbindlich)

- Rohr KG DN 90, gemessen Ø 85,4 innen / Ø 90 außen, ohne Muffe, unten offen.
- Variante 2: Der Deckel steckt im Rohr (Innengewinde), die Box wird von unten eingeschraubt (Außengewinde). Deckelscheibe = Rohraußendurchmesser.
- Der Deckel wird mit der Oberseite auf dem Bett gedruckt. Wachsrand und Wachsläufer sind deshalb eigene Teile.
- Wachsrand 1–2 cm hoch, damit die Flamme nicht verdeckt wird. Regenwasser läuft über zwei organische Abfälle im Rand seitlich ab.
- Boxen nur so hoch wie nötig.
- Fußplatte (optional) für Zaunpfosten 60,5 × 42,1: Flanschring, unten offen, jeder Schenkel der Eckwinkel mit massivem Übergang zur Hülse (nicht vollflächig füllen, Nutzer will es nicht so massiv), Kabelkanal frei (optional `fuss_boden` mit Abflusslöchern), Platz für 1 × USB + 3 × Netzwerkkabel und jeweils einen Stecker gleichzeitig, Rahmen, Höhenanschlag 40 mm optional (`anschlag`), ohne Anschlag flach (30 mm), Klemmung M6 von außen.
- Schraubaufnahmen dürfen keine Verbindung zum Innenraum mit der Elektronik haben (kein Wasserweg). Deshalb Sacklöcher von außen im Deckel-Stopfen.
- Flammen-COB mit eingebautem Flacker-IC: nur schalten, nicht dimmen.
- Material: weißes PETG. Drucker: Anycubic Kobra S1 mit ACE, Anycubic Slicer Next, Bett 250 × 250.
- Strom: USB-C-PD-Trigger 5 V. Verbindungen: RJ45 (Master 1×4 abgewinkelt, Slave vertikal auf Adapterplatine).
- Steuerung: ESP32-WROOM-Devboard mit ESPHome, Home Assistant.
- RJ45: nur Pins 1 (+5 V), 2 (SW), 3 (DATA), 6 (GND) belegen, Pins 4/5/7/8 frei lassen, damit normale 100-Mbit- (4 Adern) und Gigabit-Patchkabel funktionieren.

## Vorgemerkt (06.12.2026): Variante B

Nutzer hat entschieden, als Nächstes **Variante B** zu planen: serielle Verkabelung, jede Kerze mit eigenem ESP32-C3, UUID = MAC, Leitkerze steuert kettenübergreifend (ESP-NOW), Reihenfolge und Leuchtmuster in der Weboberfläche, ca. 20 Kerzen pro Strang. RGB-Upgrade ist vertagt. Kabel: Hohlstecker 5,5/2,1 seriell mit Anschlusskabeln (Eingang Buchse, Ausgang Stecker, halbierte DC-Verlängerung), zentrale 12-V-Quelle. Erledigt: Box B (`teil="box_b"`), Strangrechner `werkzeuge/strangrechner.html` (auch als claude.ai-Artifact veröffentlicht), Firmware `esphome/kerze_b.yaml` + `kerze_b.h` (ESP-NOW, Paketformat im Header beschrieben), Schaltplan `bilder/schaltplan_b.png` (aus `werkzeuge/schaltplan.py`), Anleitung `anleitung_elektronik_b.md`. Tests: `g++ -std=c++17 -I esphome werkzeuge/teste_kerze_b.cpp && ./a.out`; `python3 werkzeuge/pruefe_firmware_host.py` (ESPHome-host-Build mit g++ ohne PlatformIO, weil die Arbeitsumgebung weder dl.espressif.com noch die PlatformIO-Registry erreicht). Offen: ESP32-C3-Build und Hardwaretest, Ströme messen. Der Sternaufbau bleibt als Variante im Repo.

## Geländerhalter (06.12.2026)

Nutzerwunsch: Die Fußplatte bleibt das universelle Unterteil (Pfosten/Muffe); der Geländerhalter wird optional von unten über die Pfostenöffnung geschraubt (4 × M3, Einschmelzmuttern unten in den Eckwinkeln, `gel_vorbereitet`). Klemme = C-Bügel mit 90°-Rille (rund Ø 3–20) und ebener Auflage (Flacheisen flach, bis ca. 20 dick, beliebig breit; beim Nutzer flach, ca. 10 mm), Kabelschacht 40 × 16 in der Wange, Druckschraube Ø 16 gedruckt. Klemme kopfüber drucken (Stützen nur im Fenster), weil eine nach unten offene V-Rille aufrecht nicht stützenfrei druckbar ist. Die frühere eigene Bodenplatte (`gel_platte`) ist entfallen. Prüfung per trimesh wie im README. Schraubtaschen im Deckel-Stopfen (Variante 2) sitzen so tief wie möglich: 5,8 mm unter Rohroberkante, 1,2 mm Restwand zum Gewinde (`schraub_rest`).

## Stand (05.12.2026)

- Alle Teile konstruiert und als STL exportiert. Nichts gedruckt, nichts gebaut.
- Offen: Buchsen und Flammenplatine nachmessen, Probedruck Gewinde, Helligkeitstest, Befestigung am Zaun (siehe README).
