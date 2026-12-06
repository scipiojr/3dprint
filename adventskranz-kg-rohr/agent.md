# agent.md – Adventskranz aus KG-Rohren mit LED-Kerzen

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**.

## Zuerst lesen

1. [`README.md`](README.md): Beschreibung zum Bauen. Aufbau: Übersicht, „Gemeinsam“, Variante 1 (RJ45 Stern), Variante 2 (RJ45 Reihe, noch leer), Variante 3 (ein ESP32 je Kerze), Dateien. Jede Variante hat Druckteile und Elektronik (Teilebedarf, Schaltplan, Firmware).
2. [`hintergrund.md`](hintergrund.md): Entscheidungen des Nutzers, Konstruktions- und Elektronik-Überlegungen, Prüfergebnisse, offene Fragen und Punkte. **Dort** gehören Begründungen und Überlegungen hin, nicht ins README.
3. `anleitung_variante1_stern.md`, `anleitung_variante3_esp32_je_kerze.md`: Bauschritte und Fehlersuche der Elektronik (ohne Teilelisten, die stehen im README).
4. `adventskerze.scad`: alle Teile in einer Datei, Auswahl über `teil`.

## Namen und Begriffe

Das README zählt die Varianten **1, 2, 3** (Elektronik). Im Code und in Dateinamen steht noch Älteres:

| Im README | Im Code / in Dateien |
|---|---|
| Variante 1: RJ45 Stern | `box_master`, `box_slave`, `niederhalter`, `esphome/adventskranz.yaml`, `bilder/schaltplan.*`, `3mf/platte_3_boxen`, `kerze_master`, `kerze_slave` |
| Variante 2: RJ45 Reihe | noch nichts |
| Variante 3: ein ESP32 je Kerze | `teil="box_b"`, `esphome/kerze_b.*`, `bilder/schaltplan_b.*`, `3mf/boxen_b`, `werkzeuge/teste_kerze_b.cpp`, Strangrechner (früher „Variante B“) |
| Gewindeausführung (Stopfen im Rohr) | SCAD-Parameter `variante = 2` (Standard); `variante = 1` ist die nicht empfohlene Ausführung mit Innengewinde in der Box (`stl/variante1/`) |

Der SCAD-Parameter `variante` bedeutet also **nicht** die Elektronik-Variante. Neue Dateien für Variante 2 und 3 mit dem Variantennamen benennen, bestehende Namen nicht ohne Not umbenennen.

## Arbeitsweise

- Projektordner: `adventskranz-kg-rohr/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Ordner nicht ändern.
- Commit-Messages auf Deutsch, Betreff im Imperativ (höchstens 72 Zeichen), darunter kurz was und warum. Vor dem Push `git pull --rebase origin main`.
- Versionierung nur über Git, Dateinamen ohne Versionskennung.
- Werkzeuge:
  - OpenSCAD (≥ 2021.01) mit BOSL2 im Library-Pfad. Für Bilder ohne Bildschirm `xvfb-run`.
  - Python mit `trimesh` (und `manifold3d`) für Prüfungen, `schemdraw` für Schaltpläne, `shapely` für die Plattenabstände.
  - ESPHome (`esphome config`); ohne Zugang zu `dl.espressif.com` und zur PlatformIO-Registry gibt es keinen ESP32-Build, dann `werkzeuge/pruefe_firmware_host.py`.
- Nach jeder Änderung am Modell `werkzeuge/exportiere.sh` laufen lassen, damit STLs und Bilder zum SCAD passen. Danach die STLs auf Dichtheit prüfen (trimesh `is_watertight` nach `merge_vertices`).
- Nach Änderungen an Gewinde, Deckel oder Box `werkzeuge/pruefe_gewinde.py` laufen lassen. In mindestens einer Drehlage darf es keine Überschneidung geben.
- Nach Änderungen an der Advents-Logik von Variante 1 `werkzeuge/pruefe_advent.py`; bei Variante 3 `g++ -std=c++17 -I esphome werkzeuge/teste_kerze_b.cpp -o /tmp/teste && /tmp/teste` und `python3 werkzeuge/pruefe_firmware_host.py`.
- Nach jeder Änderung an Teilen auch `python3 werkzeuge/erzeuge_3mf.py` laufen lassen (3MF je Druckplatte, ohne Slicer-Profil) und `explosion.scad` neu rendern (Befehle in `werkzeuge/exportiere.sh`). Die 3MFs ändern sich bei jedem Lauf (Zeitstempel im ZIP); nicht geänderte Platten mit `git checkout` zurücksetzen.
- Nach Änderungen an der Schaltung `werkzeuge/schaltplan.py` anpassen und laufen lassen, dazu den Text-Schaltplan in der Anleitung mitpflegen. `schaltplan.svg` ändert sich bei jedem Lauf (zufällige IDs); wenn nur das passiert, zurücksetzen.
- Zahlen, die nicht gemessen sind, als **Schätzung** kennzeichnen.
- Schnitte (`difference`) nur so hoch wie nötig machen.
- Dokumentation: Das README beschreibt, **wie gebaut wird** (Druckteile, Teilebedarf, Schemata). Gründe, Alternativen und Prüfberichte kommen in `hintergrund.md`. Keine Stände mit Datum im README; der Projektstand steht unten.
- `-D teil="keins"`, wenn man `adventskerze.scad` mit `include` in ein eigenes Prüfskript holt, sonst überschreibt der Standardwert `teil` die Ausgabe.

## Verbindliche Vorgaben des Nutzers

- Rohr KG DN 90, gemessen Ø 85,4 innen / Ø 90 außen, ohne Muffe, unten offen. Die Fußplatte gibt es auch für die Muffenseite (innen Ø 91,2).
- Gewindeausführung: Deckel mit Stopfen und Innengewinde im Rohr, Box mit Außengewinde von unten. Deckelscheibe = Rohraußendurchmesser, Oberseite beim Druck auf dem Bett, Wachsrand und Wachsläufer eigene Teile.
- Schraubaufnahmen dürfen keine Verbindung zum Innenraum mit der Elektronik haben (kein Wasserweg).
- Flammen-COB mit eingebautem Flacker-IC: nur schalten, nicht dimmen.
- Material weißes PETG, Drucker Anycubic Kobra S1 mit ACE, Anycubic Slicer Next, Bett 250 × 250.
- Fußplatte: nicht vollflächig füllen („viel zu massiv“), Kabelkanal frei, Platz für 1 × USB + 3 × Netzwerkkabel + Stecker, Höhenanschlag 40 mm optional.
- Geländerhalter: Die Fußplatte bleibt das universelle Unterteil; gedruckte Druckschraube mit mindestens 15 mm Durchmesser; Geländer rund (Ø 3–20) oder flach (bei uns flach, ca. 10 mm).
- Variante 1: RJ45 nur Pins 1 (+5 V), 2 (SW), 3 (frei), 6 (GND), damit normale 100-Mbit- und Gigabit-Patchkabel funktionieren.
- Variante 3: seriell, Hohlstecker 5,5/2,1, zentrale Kleinspannungsquelle (12 V), ein ESP32-C3 je Kerze, ID = MAC, Leitkerze, Muster und Reihenfolge im Web-Interface, ca. 20 Kerzen je Strang. RGB ist vertagt.
- Weitere Entscheidungen mit Begründung: `hintergrund.md`.

## Projektstand (06.12.2026)

- Alle Teile konstruiert und als STL und 3MF exportiert. **Nichts gedruckt, nichts gebaut.**
- Variante 1: Konstruktion, Schaltplan, Anleitung und Firmware fertig, Firmware nur mit `esphome config` geprüft.
- Variante 2: **nicht entworfen**; Fragen siehe `hintergrund.md`.
- Variante 3: Box, Schaltplan, Anleitung, Firmware (ESP-NOW, Leitkerze), Strangrechner fertig. Firmware am PC getestet, **kein ESP32-C3-Build, kein Hardwaretest**.
- Offene Punkte (Nachmessen, Probedruck, Helligkeit, Zaunbefestigung, ESP32-C3-Build): `hintergrund.md`, Abschnitt „Offene Punkte“.
