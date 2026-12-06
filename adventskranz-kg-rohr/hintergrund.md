# Hintergründe und Entscheidungen

Für Agenten und zum Nachvollziehen. Die Beschreibung für den Bau steht in [`README.md`](README.md), die Arbeitsanweisung in [`agent.md`](agent.md). Hier stehen die Gründe hinter den Entscheidungen, Prüfergebnisse und offene Fragen. Daten: 04.–06.12.2026.

## Entscheidungen des Nutzers

### Grundaufbau (04./05.12.2026)

- Flammen: Flammen-COB mit eingebautem Flacker-IC (AliExpress 1005010217684037). Grüne Halloween-Flammen per RGB-LED sind ein späteres Upgrade und **vertagt**; erst die einfache Version nur mit COB-Flammen.
- Rohre ohne Muffe, unten offen. Der Deckel hat denselben Außendurchmesser wie das Rohr.
- Wachsrand 1–2 cm hoch, separat gedruckt, damit der Deckel mit der Oberseite auf dem Bett gedruckt werden kann. Wachsläufer sind eigene Druckteile zum Aufkleben.
- Der Deckel steckt im Rohr und hat das Innengewinde, die Box hat das Außengewinde (bessere Kraftübertragung bei tiefen Rohren, Drehen mit Spitzzange).
- Boxen nur so hoch wie nötig.
- Wachskappe mit Schlitz statt Loch für die Flamme.
- Schraubaufnahmen im Deckel-Stopfen ohne Verbindung nach innen (Sacklöcher von außen mit Einschmelzmuttern), damit kein Wasser zur Elektronik gezogen wird.
- Box wird über zwei Löcher im Boden mit Spitzzange oder eigenem Schlüssel gedreht, keine seitlichen Griffkerben. Gedruckte Stifte am Schlüssel wurden verworfen (nicht stabil genug), der Schlüssel nutzt M3-Schrauben als Stahlstifte.
- Kondenswasser-Abläufe im Boxboden bleiben, aber nur Ø 2 mm. Ein dichter, geschlossener Kasten wurde erwogen und verworfen.
- Regenwasser-Ablauf an der Wachskappe: Der Wachswulst fällt organisch auf zwei Öffnungen ab, das Wasser läuft seitlich über die Kerzenaußenwand ab. Daneben werden mit Abstand die senkrechten Wachsläufer aufgeklebt.
- Drucker: Anycubic Kobra S1 (Bett 250 × 250 mm), Anycubic Slicer Next, weißes PETG. 3MF je Druckplatte, Teile fertig gedreht und platziert.
- Variante 1: Strom über USB-C-PD-Trigger (5 V), Verbindungen über RJ45.

### Fußplatte (05.12.2026)

- Für Zaunpfosten 60,5 × 42,1 mm: unten offen. Ein Boden ist für die Stabilität nicht nötig; optional gibt es einen Boden mit Abflusslöchern.
- Höhenanschlag 40 mm optional; ohne Anschlag ist die Platte flacher (30 statt 50 mm), die Höhe hält dann die Klemmschraube.
- Nur die Schenkel der Eckwinkel bekommen einen massiven Übergang zur Hülse. Vollflächiges Füllen zwischen Wänden und Ecken war dem Nutzer „viel zu massiv“.
- Platz für 1 × USB, 3 × Netzwerkkabel und jeweils einen Stecker gleichzeitig.
- Klemmung mit M6-Gewindestift und eingelassener Mutter, von außen durchs Rohr bedienbar.
- Zusätzliche Ausführung für die Muffenseite (Muffe innen Ø 91,2).

### Variante 3 und Geländerhalter (06.12.2026)

- Serielle Verkabelung, jede Kerze mit eigenem ESP32-C3, ID = MAC. Eine Leitkerze steuert kettenübergreifend per ESP-NOW, Reihenfolge und Muster im Web-Interface, ca. 20 Kerzen je Strang.
- RGB-Upgrade vertagt (vereinfacht das Design).
- Kabel Hohlstecker 5,5/2,1, zentrale 12-V-Quelle. Je Kerze zwei kurze Anschlusskabel, gebaut aus einer halbierten DC-Verlängerung. Die Verlängerungen im Handel sind Buchse auf Stecker, deshalb wird eine halbiert: Buchsenende = Eingang, Steckerende = Ausgang.
- Geländerhalter: Die Fußplatte bleibt das universelle Unterteil; der Halter wird optional von unten über die Pfostenöffnung geschraubt. Gedruckte Druckschraube mit mindestens 15 mm Durchmesser. Geländer rund oder flach, bei uns flach und ca. 1 cm dick.

## Konstruktionsüberlegungen

- **Gewinde:** BOSL2 `threaded_rod` Ø 80, Steigung 3, 8 mm lang, `gew_slop` 0,2. Das Gewinde greift nur in einer Drehlage ineinander. Mit `werkzeuge/pruefe_gewinde.py` nachgeprüft: In der Drehlage 300° keine Überschneidung, in den anderen 60°-Schritten Überschneidung. Das ist erwartet. Ein Probedruck steht aus.
- **Schraubtaschen im Stopfen:** So tief wie möglich, 5,8 mm unter Rohroberkante; zwischen Taschenunterkante und Gewindeanfang bleiben 1,2 mm Wand (`schraub_rest`, im CAD ohne Überschneidung geprüft).
- **Wachskappe:** Die Öffnung für die Flamme ist ein senkrechter Schlitz; ein kegeliges Loch hinterließ eine runde Vertiefung in den Schlitzwänden. Der Wachsspiegel hat Gefälle nach außen und am Rand zu den beiden Abläufen.
- **Feuchte:** Die Box ist bewusst nicht dicht. Über die Buchsen tauscht sie ohnehin Luft aus, und Kondenswasser soll unten abtropfen statt sich zu sammeln. Die Steckverbinder zeigen nach unten und sitzen im Regenschatten, deshalb brauchen sie keine IP-Schutzart.
- **Master-Box:** Der RJ45-Ausschnitt (Höhe 60) hat einmal den Gewindehals angeschnitten. Schnitte deshalb nur so hoch wie nötig machen.
- **JST-Stecker zwischen Flamme und Platine:** Die Box dreht sich beim Einschrauben etwa 3 Umdrehungen, das Flammenkabel dreht mit, deshalb Spiel lassen.
- **Geländerklemme:** Wird kopfüber gedruckt, weil eine nach unten offene V-Rille aufrecht nicht stützenfrei druckbar ist (nur das Fenster unter der Brücke braucht Stützen). Die Klemmkraft bleibt im Bügel, die Schrauben zur Fußplatte tragen nur das Gewicht der Kerze. Die Nase der Schraube liegt unter dem Kern-Ø des Gewindes, damit sie bei dicken Flacheisen nicht an der Brücke anstößt.
- **Prüfungen am Modell (trimesh):**
  - Fußplatte und Muffe: Pfosten, RJ45-Stecker mit 4 Kabeln und Inbuszugang frei.
  - Geländerhalter: Stäbe Ø 3, 6, 10, 16, 20 und Flacheisen 40 × 10, 60 × 10, 30 × 4, 50 × 20 liegen ohne Überschneidung an, die Schraube erreicht jeden davon und greift in jeder passenden Drehlage ins Gewinde; ein 20-mm-Stab lässt sich seitlich einschieben; Stecker 14 × 12 geht durch Pfostenöffnung und Schacht; Einschmelzmutter-Löcher haben ≥ 1 mm Wand.
  - Box der Variante 3: Kabel, Platine und 10 mm Bauraum darüber frei.

## 3MF ohne Slicer-Profil

Die 3MFs sind einfache 3MF-Dateien mit Geometrie, Lage auf dem 250 × 250-Bett und dem Material-Eintrag „PETG weiß“, bewusst **ohne Slicer-Profil**. Im OrcaSlicer-Quelltext (`Plater.cpp`, `config.apply(FullPrintConfig::defaults())`) füllt der Slicer fehlende Profilwerte mit Standardwerten auf und würde dabei das Druckerprofil des Nutzers, etwa die Bettgröße, überschreiben. Der Anycubic Slicer Next hat dieselbe Basis. Die Abstände zwischen den Teilen auf einer Platte werden beim Erzeugen auf mindestens 3 mm geprüft.

## Elektronik

- **RJ45-Pins (Variante 1):** Es werden nur die Pins 1 (+5 V), 2 (SW), 3 (frei, vorgesehen als DATA für ein RGB-Upgrade) und 6 (GND) belegt. Das sind genau die Adern, die auch 4-adrige 100-Mbit-Kabel haben, daher funktionieren normale Patchkabel für 100 Mbit und Gigabit. Pins 4/5/7/8 bleiben frei: Bei 20 mA je Flamme bringen zusätzliche Adern nichts, und bei einem falsch gecrimpten Kabel könnte eine Brücke dort +5 V auf GND legen. Spannungsabfall bei 10 m dünnem Patchkabel (auch CCA): nur einige Hundertstel Volt. Crossover-Kabel tauschen 1↔3 und 2↔6, dann bleibt die Flamme dunkel; bei einem späteren RGB-Upgrade läge +5 V an DATA.
- **PD-Trigger:** Das Modul ist ein USB-C-PD-Trigger, laut Nutzer ab Werk auf 5 V bei bis zu 5 A.
- **Flamme:** Max. 20 mA bei 3 V, 1800 K, Flacker-IC eingebaut, wird nur geschaltet. Dimmen per PWM stört den Flacker-IC. Bei ca. 60 mW je Flamme ist ein Helligkeitstest abends draußen noch offen.
- **Low-Side-Schaltung:** GPIO → 1 kΩ → Basis, 10 kΩ Basis → GND (Kerzen bleiben beim Booten aus). Der PN2222A im TO-92 hat meist E–B–C, BC337/BC547 umgekehrt.
- **Wandler Variante 3:** MP1584 von 12 V auf 5 V. Die Minimodule stehen ab Werk oft auf 12 V oder mehr und zerstören den ESP, deshalb vor dem Einlöten ohne Last einstellen. Eingang bis 28 V, bei 24 V Elko ≥ 35 V.

## Variante 3: Rechnung und Firmware-Entwurf

- **Strangrechner:** Rechnet mit konstanten Leistungen, Kupfer 0,0175 Ω·mm²/m und einer gedämpften Fixpunkt-Iteration, die den Zusammenbruch der Spannung erkennt (Schätzwerte: 110 mA im Mittel und 350 mA Spitze je Kerze bei 5 V, Wandlerwirkungsgrad 85 %, Mindesteingang 6,5 V). Netzteilvorschlag: Strom im Mittel × 1,3 plus der Spitzenstrom für bis zu drei gleichzeitig sendende Kerzen. Auch als claude.ai-Artifact veröffentlicht (Stand vor der Umbenennung der Varianten).
- **Erkenntnis:** Im Mittel reichen 12 V für ca. 20 Kerzen (letzte Kerze ca. 10,3 V bei 5 m Zuleitung, 1 m Abstand, 0,5 mm²). Verbinden sich alle Kerzen gleichzeitig mit dem WLAN, bricht ein so langer Strang ein. Deshalb startet die Firmware das WLAN gestaffelt (0–30 s, aus der ID abgeleitet). Mehr Reserve geben 24 V oder ein dickerer Querschnitt. Für vier Kerzen reicht ein 12-V-Netzteil mit 1 A (Rechnung: ca. 0,22 A im Mittel, ca. 0,65 A mit Spitzen).
- **ESP-NOW:** Funkt auf dem Kanal des WLANs; `channel` ist mit `wifi:` nicht einstellbar. Alle Kerzen müssen am selben Access Point (bzw. Kanal) hängen. Bei Mesh-Systemen im Router einen festen Kanal einstellen. `power_save_mode: none`, sonst gehen Broadcasts verloren. Pakete sind unverschlüsselt. Referenz: <https://esphome.io/components/espnow/>.
- **Paketformat** (Version 1, Big Endian), beschrieben im Kopf von `esphome/kerze_b.h`: STATUS von der Leitkerze mit Reihenfolge und Zuständen (höchstens 60 Kerzen je Paket, 204 Bytes) und HALLO von jeder Kerze alle 5 s. Zweite Leitkerze wird erkannt und ignoriert; die zuerst gehörte gilt.
- **Ohne Leitkerze:** Nach 10 s ohne STATUS-Paket oder wenn die Kerze in keinem Strang steht, gilt „Ohne Leitkerze“ (Werkseinstellung: an).
- **Prüfstand:** `werkzeuge/teste_kerze_b.cpp` testet die Logik (IDs lesen, Advents-Formel, alle Muster, 130 Kerzen in 3 Paketen, Empfang, Zuordnung, zweite Leitkerze, Ausfall, Verteilung der Startverzögerung). `werkzeuge/pruefe_firmware_host.py` übersetzt die ganze Firmware mit der ESPHome-Plattform `host` und g++ ohne PlatformIO; ESP-NOW, WLAN, Web-Server und OTA fehlen dort. Das Übersetzen für den ESP32-C3 scheiterte in der Arbeitsumgebung, weil `dl.espressif.com` und die PlatformIO-Registry nicht erreichbar waren. Beim ersten `esphome run` können in den ESP-NOW-Teilen noch Übersetzungsfehler auftreten.

## Variante 2: RJ45 Reihe (offen)

Der Nutzer hat die Variante benannt, es gibt aber noch keinen Entwurf. Fragen, die vor einem Entwurf zu klären sind:

- Soll jede Kerze eigene Elektronik bekommen (wie Variante 3, nur mit Netzwerkkabel statt Hohlstecker) oder bleibt ein zentraler ESP32 und die Kerzen werden nur in Reihe verkabelt?
- Bei zentralem ESP32 stehen auf den Kabeln nur zwei Signaladern zur Verfügung (Pins 1/2/3/6 wegen der 100-Mbit-Kompatibilität: +5 V, GND und zwei weitere). Jede Kerze einzeln zu schalten braucht dann eine Adressierung (Schieberegister, kleiner Mikrocontroller oder Datenprotokoll in jeder Kerze).
- Zwei RJ45-Buchsen je Kerze (Eingang/Ausgang) bräuchten eine neue Box.

## Offene Punkte

- Nachmessen (alle Maße aus Produktfotos geschätzt, in `adventskerze.scad`): RJ45 1×4 (`rj4_b` = 64, `rj4_h` = 13,5, `rj4_t` = 21), RJ45 vertikal (`rjv_b`/`rjv_l`/`rjv_h` = 16,2 × 16,4 × 14, Adapterplatine `rjv_pcb_b`/`rjv_pcb_l` = 30 × 26), PD-Trigger (`usbc_pl_d` = 4,4; Länge × Breite ca. 13,5 × 10), Flammenplatine (`pcb_b`, `pcb_d`, `pcb_tiefe`, `flamme_b`, `flamme_d`), Muffen-Außen-Ø (`muffe_da` = 99), Einschmelzmutter-Bohrung.
- Probedruck des Gewinderings, Test der Boxausschnitte.
- Helligkeit der Flamme abends draußen.
- Befestigung an Stabmattenzaun (Doppeldraht 6/5/6 bzw. 8/6/8) ist offen.
- Variante 3: Build für den ESP32-C3, Hardwaretest, Strom der Kerze nachmessen.
- Variante 2: Entwurf (siehe oben).
