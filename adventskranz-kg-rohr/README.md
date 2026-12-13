# Adventskranz aus KG-Rohren mit flackernden LED-Kerzen

Kerzen aus KG-Rohr DN 90 für einen großen Adventskranz im Freien. Jede Kerze hat eine flackernde COB-Flamme unter einem gedruckten Wachsrand. Die Teile sind 3D-gedruckt (weißes PETG), die Steuerung läuft mit ESP32 und ESPHome, wahlweise mit Home Assistant. Die Kerzen lassen sich auf einen Zaunpfosten oder an ein Balkongeländer stecken.

**Stand: konstruiert, noch nichts gedruckt oder gebaut.** Bauteilmaße sind teils aus Produktfotos geschätzt (siehe „Vor dem Bau nachmessen“).

![Baugruppe](bilder/baugruppe.png)

## Übersicht

Alle Kerzen haben dasselbe Außenteil (Deckel, Wachskappe, Wachsläufer, Box mit Gewinde, Fußplatte). Die zwei Varianten unterscheiden sich in Box und Elektronik:

| | Variante 1: RJ45 Stern | Variante 2: ein ESP32 je Kerze |
|---|---|---|
| Idee | Ein ESP32 in der Master-Kerze, drei Slaves hängen sternförmig am Master | Jede Kerze hat ihren eigenen ESP32-C3, alle hängen in Reihe an 12 V |
| Kerzen | 4 (1 Master + 3 Slaves) | bis ca. 20 je Strang, mehrere Stränge |
| Verbindung | Netzwerk-Patchkabel (5 V, Pins 1/2/3/6) | Hohlstecker-Kabel 5,5/2,1 (12 V) |
| Steuerung | Master-ESP32, Advents-Automatik auf dem ESP | Funk (ESP-NOW), eine Leitkerze, Muster und Reihenfolge im Web-Interface |
| Strom | USB-C-PD-Trigger 5 V | zentrales Netzteil 12 V |
| Status | konstruiert | konstruiert, Firmware am PC getestet |

Inhalt dieses Dokuments:

1. [Gemeinsam](#gemeinsam): Kerzenaufbau, gemeinsame Druckteile (Deckel, Wachs, Schlüssel, Fußplatte, Geländerhalter), gemeinsames Material, Maße, Drucken
2. [Variante 1: RJ45 Stern](#variante-1-rj45-stern)
3. [Variante 2: ein ESP32 je Kerze](#variante-2-ein-esp32-je-kerze)
4. [Dateien und Werkzeuge](#dateien-und-werkzeuge)

Hintergründe, Entscheidungen und Arbeitsanweisungen für Agenten: [`hintergrund.md`](hintergrund.md) und [`agent.md`](agent.md).

---

## Gemeinsam

### Aufbau einer Kerze

- **Rohr:** KG DN 90, gemessen Ø 85,4 innen / Ø 90 außen, ohne Muffe, unten offen.
- **Deckel mit Stopfen** steckt im Rohr, die Deckelscheibe (Ø 90, 4 mm) liegt auf dem Rohrrand. Vier Schrauben durch die Rohrwand halten ihn, der Stopfen hat ein Innengewinde. In der Mitte sitzt eine Tasche für die Flammenplatine, die mit Epoxid vergossen wird.
- **Wachskappe** (separat gedruckt, auf den Deckel geklebt): unregelmäßiger Wachsrand 10–18 mm hoch mit Wulst. An zwei gegenüberliegenden Stellen fällt der Rand organisch ab, dort läuft das Regenwasser seitlich am Rohr hinunter. Statt eines Lochs hat sie einen Schlitz für die Flamme. Beim Aufkleben die Schlitze von Kappe und Deckel ausrichten, am einfachsten mit eingesteckter Flamme. Mit `wachs_seed` bekommt jede Kerze eine andere Form, `ablauf_winkel` dreht die Abläufe.
- **Wachsläufer** (6 Stück, flach gedruckt): mit Heißluft anwärmen, an Deckel und Rohr andrücken und ankleben, mit etwas Abstand neben den beiden Abläufen. Sie dürfen über die Fuge zwischen Deckel und Rohr laufen.
- **Box** wird von unten in den Deckel geschraubt (Außengewinde). Die Elektronik lässt sich nach unten herausnehmen, die Deko oben bleibt unberührt. Die Steckverbinder sitzen im Boden der Box und zeigen nach unten, also im Regenschatten.
- **Ein- und Ausdrehen der Box:** Im Boden sitzen zwei Sacklöcher Ø 4 mm im Abstand von 40 mm. Dort greift eine Spitzzange oder der gedruckte **Schlüssel**: ein Steg mit zwei Schrauben M3 × 12 als Stifte und einem Sockel für ein Rundholz Ø 22 mm (gemessen 21,7 mm) als Verlängerung für tiefe Rohre, gesichert mit einer Querschraube (M4 oder Holzschraube 4 mm).
- **Fußplatte** (optional) steckt unten im Rohr und passt auf einen Zaunpfosten oder, mit Geländerhalter, an ein Balkongeländer.

![Schnitt](bilder/schnitt.png)

### Druckteile (gemeinsam)

| Datei | Teil | Stück | Druck |
|---|---|---|
| `stl/deckel_stopfen.stl` | Deckel mit Stopfen und Innengewinde | 1 je Kerze | Oberseite aufs Bett, ohne Stützen |
| `stl/wachskappe.stl` | Wachsrand (für Unikate `wachs_seed` ändern) | 1 je Kerze | Unterseite aufs Bett |
| `stl/wachslaeufer.stl` | 6 Wachsläufer auf einer Platte | 1 Satz je Kerze | flach |
| `stl/schluessel.stl` | Schlüssel zum Ein- und Ausdrehen der Boxen | 1 je Kranz | Stiftseite aufs Bett, ohne Stützen |
| `stl/fussplatte_pfosten.stl`, `…_anschlag.stl` | Fußplatte für Zaunpfosten, flach / mit Höhenanschlag | optional | Flansch aufs Bett, ohne Stützen |
| `stl/fussplatte_muffe.stl`, `…_anschlag.stl` | dasselbe für die Muffenseite | optional | wie oben |
| `stl/gelaender_klemme.stl`, `stl/gelaender_schraube.stl` | Geländerhalter: Klemme und Druckschraube | optional | siehe unten |

![Wachskappe](bilder/wachskappe.png) ![Schlüssel](bilder/schluessel.png)

#### Fußplatte für Zaunpfosten

![Fußplatte](bilder/fussplatte.png)

Für Zaunpfosten **60,5 × 42,1 mm** (gemessen). Die Fußplatte wird unten ins Rohr gesteckt, das Rohr steht auf ihrem Flanschring (Ø 90). Sie ist nach unten offen.

- **Zwei Ausführungen** (Schalter `anschlag`):
  - **flach, ohne Höhenanschlag** (30 mm hoch): Der Pfosten kann durchgehen, die Höhe hält allein die Klemmschraube. Darauf achten, dass der Pfosten nicht an Box oder Stecker stößt.
  - **mit Höhenanschlag** (50 mm hoch): Der Pfosten geht genau **40 mm** ins Rohr (`anschlag_tiefe`).
- **Rahmen:** Vier Eckwinkel führen den Pfosten (0,4 mm Spiel je Seite), eine Hülse führt die Kerze im Rohr. Material ca. 42 cm³ (flach) bzw. 64 cm³ (mit Anschlag).
- **Leitungen:** Neben dem Pfosten gehen **1 × USB (Ø 4,5) und 3 × Netzwerkkabel (Ø 6) und gleichzeitig ein RJ45-Stecker (16 × 15 mm)** durch. Optional gibt es einen geschlossenen Boden mit Öffnung und Abflusslöchern (`fuss_boden = true`).
- **Klemmung:** Eine M6-Mutter sitzt im Steg, ein Gewindestift M6 × 16 mit Innensechskant drückt den Pfosten gegen die Gegenseite. Gedreht wird mit einem 3-mm-Inbusschlüssel von außen: **Loch Ø 8 ins Rohr, 17 mm über der Rohrunterkante**, auf der Seite der Kerbe im Flansch.
- **Rohrlänge:** Unter dem Deckel brauchen Box (bis ca. 70 mm unter der Oberkante), Steckerbögen (ca. 50 mm) und der Pfosten Platz. Mit Anschlag mindestens ca. **160 mm** Rohr (Schätzung).
- Parameter: `pfosten_x`, `pfosten_y`, `pfosten_spiel`, `fuss_boden`, `kabel_kanal`, `anschlag`, `anschlag_tiefe`, `fuss_h_flach`, `klemm`, `klemm_z`.

#### Fußplatte für die Muffenseite

![Fußplatte Muffe](bilder/fussplatte_muffe.png)

Gleicher Aufbau für Rohre, die unten mit der **Muffe** auf dem Pfosten stehen. Die Hülse passt in den Muffen-Innendurchmesser **91,2 mm** (gemessen), der Flansch liegt auf dem Muffenrand. `muffe_da` = 99 (Flansch-Ø) ist **geschätzt** und muss nachgemessen werden. Sitzt ein Dichtring in der Muffe, vorher entfernen. SCAD: `teil="fussplatte_muffe"`.

#### Geländerhalter

| rund (Stab Ø 12) | flach (Flacheisen 40 × 10) | von unten: Kabelschacht |
|---|---|---|
| ![Geländerhalter rund](bilder/gelaender.png) | ![Geländerhalter flach](bilder/gelaender_flach.png) | ![Geländerhalter unten](bilder/gelaender_unten.png) |

Die Fußplatte ist das universelle Unterteil. Sie hat unten in den vier Eckwinkeln Sacklöcher für **M3-Einschmelzmuttern** (bei ±28 / ±27 mm). Für ein Geländer wird die **Klemme** mit 4 × M3 × 10 von unten über die Pfostenöffnung geschraubt.

- **Geländer:** runde Stäbe Ø 3–20 mm (90°-Rille) und flach liegende Flacheisen bis ca. 20 mm Dicke in beliebiger Breite (ebene Auflage neben der Rille). Der Stab läuft quer unter der Kerze, wird von der offenen Seite eingeschoben und mit der **gedruckten Druckschraube** (Ø 16 mm, Steigung 3, Knauf Ø 34) von unten angedrückt.
- **Kabel:** Schacht 40 × 16 mm durch die Wange der Klemme, direkt unter der Pfostenöffnung, auf der vom Geländer abgewandten Seite. Stecker gehen einzeln durch.
- **Rohr sichern:** wie auf dem Pfosten mit dem M6-Gewindestift durchs Rohrloch.
- **Drucken:** Klemme kopfüber mit dem Flansch aufs Bett. **Nur unter der Brücke im Fenster sind Stützen nötig** (im Slicer einschalten). Schraube mit dem Knauf aufs Bett.
- Bei glattem Edelstahl ein Stück Gummi oder Fahrradschlauch zwischenlegen.
- Parameter im Abschnitt „Geländerhalter“ der SCAD: `gel_stab`, `gel_flach` (nur Ansicht), `gel_vorbereitet = false` lässt die Einschmelzmutter-Löcher weg.

### Material und Teilebedarf (gemeinsam)

**Je Kerze:**

| Anzahl | Teil | Wofür |
|---|---|---|
| 1 (+1–2 Reserve je Kranz) | Flammen-COB 3 V mit Flacker-IC, 1800 K, „Upward“ (AliExpress 1005010217684037) | Flamme, max. 20 mA |
| 1 Paar | JST-XH 2-polig, Stecker + Buchse mit Kabel | Flamme ↔ Platine (die Box dreht sich beim Einschrauben) |
| 4 | Gewinde-Einschmelzmutter M3 (ca. Ø 4,6 × 5,7 mm, Bohrung Ø 4,0) | im Deckel-Stopfen |
| 4 | Schraube M3 × 8, Edelstahl, Linsen- oder Flachkopf | Deckel durchs Rohr (ohne Einschmelzmutter: Blechschraube 3 × 10 und `befestigung = "blech"`) |

**Je Kranz:**

| Anzahl | Teil | Wofür |
|---|---|---|
| 2 | Schraube M3 × 12 (Stahl) | Stifte des Schlüssels |
| 1 | Rundholz Ø 22 mm, Länge nach Rohrlänge | Schlüssel-Verlängerung |
| 1 | Schraube M4 × 30 oder Holzschraube 4 × 30 | sichert den Rundstab |

**Mit Fußplatte (je Kerze):** 1 Gewindestift M6 × 16 mit Innensechskant (ISO 4026) + 1 Mutter M6. **Mit Geländerhalter (je Kerze):** 4 Einschmelzmuttern M3 + 4 Schrauben M3 × 10.

**Verbrauchsmaterial:** Epoxid-Gießharz (kein 5-Minuten-Kleber) für die Flammentasche, Schutzlack (z. B. Plastik 70), Heißkleber, Schrumpfschlauch, optional Silicagel-Beutel.

**Werkzeug:** Lötkolben mit feiner Spitze, Multimeter, Bohrer 3,4 mm (und 8 mm mit Fußplatte), Spitze für Einschmelzmuttern (oder alte Lötspitze), Seitenschneider, Abisolierzange, 3-mm-Inbusschlüssel.

**Gemeinsame Hinweise zum Einbau:**

- **Flamme:** nur ein- und ausschalten, nicht per PWM dimmen. Vorwiderstand an 5 V ca. 100 Ω, am Muster nachmessen (Ziel 15–20 mA).
- **Einschmelzmuttern** mit dem Lötkolben (ca. 220 °C) von außen in die Sacklöcher am Stopfen drücken, bündig mit der Oberfläche. Die Sacklöcher haben keine Verbindung nach innen, nicht durchbohren.
- **Rohr:** vier Löcher Ø 3,4 mm bei 45/135/225/315°, **5,8 mm unter der Oberkante** (Umfang 283 mm, also alle 70,7 mm anzeichnen). Deckel so drehen, dass die Einschmelzmuttern hinter den Löchern liegen, dann verschrauben.
- **Feuchte:** Platinen mit Schutzlack einsprühen (Steckkontakte, Buchsen, ESP-Antenne abkleben), optional Silicagel in die Box. Zwischen Flamme und Platine einen JST-Stecker vorsehen.
- **Flammen vergießen:** Flamme von unten durch den Schlitz stecken, bis die LED-Unterkante etwa 0,5 mm unter dem späteren Wachsspiegel (5,2 mm über der Deckeloberseite) liegt, die LED sitzt also im Wachs. Die Flamme reicht 6,9 mm unter die LED, direkt darunter schließt der einzige Chip der Platine nahtlos an. Deckel mit der Oberseite nach unten legen und die Tasche mit Epoxid füllen, der Verguss beginnt ca. 0,6 mm über dem ersten Chip (24 h aushärten). Danach die Wachskappe aufkleben.

### Maße

| Was | Wert | Parameter |
|---|---|---|
| Box/Stopfen außen | Ø 84,8 (0,6 Spiel im Rohr) | `spiel_rohr` |
| Gewinde | Ø 80, Steigung 3, 8 mm lang | `gew_d`, `gew_p`, `gew_l`, `gew_slop` |
| Deckelscheibe | Ø 90, 4 mm | `deckel_t` |
| Stopfen | 17 mm (9 Schraubzone + 8 Gewinde) | `stopf_boss` |
| Schraubenlöcher im Rohr | 4 × Ø 3,4, 5,8 mm unter Oberkante | `schraub_rest` |
| Einschmelzmutter | Bohrung Ø 4,0 × 6,7 tief | `befestigung`, `einsatz_d`, `einsatz_t` |
| Kondenswasser-Abläufe im Boxboden | Ø 2 (0 = keine) | `ablauf_d` |

### Drucken (3MF für Anycubic Slicer Next, weißes PETG)

Im Ordner `3mf/` liegt **ein 3MF pro Druckplatte**, gedreht und für das 250 × 250-mm-Bett des **Anycubic Kobra S1** platziert. Die Dateien enthalten kein Slicer-Profil; Drucker, Filament und Prozess wählst du im Slicer:

- **Drucker:** dein Anycubic-Profil (0,4-mm-Düse). Die Frage nach automatischem Anordnen verneinen.
- **Filament:** PETG, **weiß**. Richtwerte: Düse 235–245 °C, Bett 70–80 °C, Lüfter 30–50 %, Glattes PEI mit Trennmittel oder Kleber.
- **Prozess:** 0,2 mm Schicht, **4 Wände** (die Schrauben schneiden ins Material), 25 % Gyroid, keine Stützen (außer Geländerklemme), kein Brim nötig. Für die Gewinde „präzise Wand“ aktivieren und die Passung am Probering prüfen.

| Datei | Inhalt |
|---|---|
| `3mf/beide_varianten_4_deckel.3mf` | 4 Deckel mit Stopfen |
| `3mf/beide_varianten_4_wachskappen.3mf` | 4 Wachskappen, jede mit eigener Form |
| `3mf/beide_varianten_4_fussplatten_pfosten.3mf`, `…_anschlag.3mf` | 4 Fußplatten für Zaunpfosten, flach / mit Höhenanschlag |
| `3mf/beide_varianten_4_fussplatten_muffe.3mf`, `…_anschlag.3mf` | dasselbe für die Muffenseite |
| `3mf/beide_varianten_2_gelaenderhalter.3mf` | 2 Geländerhalter (Klemme + Druckschraube) |

Die Platten der Varianten stehen in den jeweiligen Abschnitten. Neu erzeugen: `python3 werkzeuge/erzeuge_3mf.py`.

---

## Variante 1: RJ45 Stern

Eine **Master-Kerze** mit ESP32-WROOM-Devboard und vier RJ45-Ports, **drei Slave-Kerzen** sternförmig per Netzwerk-Patchkabel am Master. Über das Kabel gehen 5 V, Masse und der geschaltete Minuspol der Flamme. Die Advents-Automatik läuft auf dem ESP.

![Explosionszeichnung](bilder/explosion.png)

### Druckteile (zusätzlich zu „Gemeinsam“)

| Datei | Teil | Stück | Druck |
|---|---|---|
| `stl/box_master.stl` | Master-Box 60 mm | 1 | Boden aufs Bett, ohne Stützen |
| `stl/box_slave.stl` | Slave-Box 30 mm | 3 | Boden aufs Bett, ohne Stützen |
| `stl/niederhalter_slave.stl` | Niederhalter für die Slave-Buchse | 3 | flach |

- **Master-Box (60 mm):** RJ45 1×4 (abgewinkelt, 21 mm) in einem Schacht, die Buchsenplatine steht senkrecht in Führungen. USB-C-PD-Trigger in einer Tasche, Lochraster 4×6 cm quer auf 4 Stützen (23 mm) mit ESP32-Devboard.
- **Slave-Box (30 mm):** RJ45 vertikal auf Adapterplatine, liegt auf einem Schacht und wird mit dem Niederhalter (2 Schrauben) gehalten.

Platzierung in der Master-Box (Blick von oben, Bauteile nur als Umriss):

![Platzierung in der Master-Box](bilder/platzierung_master.png)

Druckplatten (3MF, weißes PETG):

| Datei | Inhalt |
|---|---|
| `3mf/variante1_boxen_master_slave.3mf` | 1 Master-Box + 3 Slave-Boxen |
| `3mf/variante1_laeufer_niederhalter_schluessel.3mf` | 12 Wachsläufer (2 Sätze), 3 Niederhalter, 1 Schlüssel |
| `3mf/variante1_kerze_master.3mf` | **alle Teile für eine Master-Kerze**: Deckel, Wachskappe, Master-Box, Fußplatte (flach), 6 Wachsläufer, Schlüssel |
| `3mf/variante2_kerze.3mf` | **alle Teile für eine Kerze der Variante 2**: Deckel, Wachskappe, Box B, Fußplatte (flach), 6 Wachsläufer, Schlüssel (nur für die erste Kerze nötig) |
| `3mf/variante1_kerze_slave.3mf` | **alle Teile für eine Slave-Kerze**: Deckel, Wachskappe, Slave-Box, Fußplatte (flach), 6 Wachsläufer, Niederhalter |

![Druckplatten](bilder/druckplatten.png)

### Elektronik

Teilebedarf für 1 Master + 3 Slaves (zusätzlich zu „Material und Teilebedarf (gemeinsam)“, JST-Paare dort je Kerze):

| Anzahl | Teil | Wofür | Bemerkung |
|---|---|---|---|
| 1 | ESP32-WROOM-Devboard (30 oder 38 Pins) | Steuerung | kein WROVER, dort sind GPIO 16/17 belegt |
| 1 | USB-C-PD-Trigger, Variante „Low-voltage“ (AliExpress 1005011592024860) | Stromeingang | ab Werk 5 V, bis 5 A; vor dem Anschließen nachmessen |
| 1 | USB-Netzteil 5 V, ab 1 A, mit USB-C-Kabel | Strom | Bedarf ca. 0,35 A |
| 1 | RJ45-Buchse 1×4, abgewinkelt, 21 mm (AliExpress 1005008609600258) | Master: Abgänge zu den Slaves | |
| 3 | RJ45-Adapterplatine, vertikal (AliExpress 1005011564894097) | Slaves | |
| 3 | Patchkabel CAT5e/6 1:1, Länge nach Kranz | Master ↔ Slaves | draußen: Outdoor-Kabel (PE-Mantel) |
| 4 | Transistor 2N2222 (oder BC337) | Flammen schalten | Pinbelegung prüfen |
| 4 | Widerstand 1 kΩ | Basiswiderstand | |
| 4 | Widerstand 10 kΩ | Basis → GND | |
| 4 | Widerstand 100 Ω | Vorwiderstand je Flamme | nachmessen, Ziel 15–20 mA |
| 1 | Elko 100 µF, ≥ 10 V | Puffer 5 V am Master | |
| 1 | Lochrasterplatine 4×6 cm | Hauptplatine Master | Lochabstand 56 × 36 mm |
| 1 | Lochrasterstreifen ca. 70 × 24 mm | Platine für RJ45 1×4 | steht senkrecht in den Führungen |
| 2 | Buchsenleiste 2,54 mm, passend zum Devboard | ESP32 steckbar | |
| ca. 2 m | Schaltlitze 0,14–0,25 mm² | Verdrahtung | |
| 4 | Blechschraube 2,2 × 6 | Hauptplatine auf die Stützen | |
| 6 | Blechschraube 3 × 12 | Niederhalter der 3 Slave-Boxen (je 2) | |

#### Platine

Zuschnitt **16 × 24 Löcher = 40,6 × 61 mm**, vier Befestigungslöcher Ø 3 mm im Abstand 36 × 56 mm (Schrauben 2,2 × 6 in die Stützen der Box). Der Bestückungsplan mit allen Lötpunkten und Leiterbahnen steht in der Anleitung, die Grafik ist [`bilder/platine_b.png`](bilder/platine_b.png), zum Ausdrucken in Originalgröße [`bilder/platine_b_1zu1.pdf`](bilder/platine_b_1zu1.pdf) (A4, 100 %, mit Kontrolllinie 50 mm), erzeugt von [`werkzeuge/platine_b.py`](werkzeuge/platine_b.py) (prüft dabei Netze, Kollisionen und die Höhen in der Box).

![Platine Variante 2](bilder/platine_b.png)

Rückseite mit den Leiterbahnen (Lötseite, gewendet, Spalte P links, kreuzungsfrei geroutet): [`bilder/platine_b_rueckseite.png`](bilder/platine_b_rueckseite.png), die PDF in Originalgröße enthält sie als Seite 2.

![Platine Variante 2, Rückseite](bilder/platine_b_rueckseite.png)

#### Schaltplan

![Schaltplan Variante 1](bilder/schaltplan.png)

Vektorgrafik: [`bilder/schaltplan.svg`](bilder/schaltplan.svg). Dieselbe Schaltung als Text:

```
                 Master-Box
 USB-C ─ PD-Trigger ─┬─ +5V ───────────────┬──────────┬───────────┐
                     │                     │          │           │
                     └─ GND ─────┬─────────┼─────┐    │           │
                                 │      100µF    │   ESP32 5V/VIN │
                                 │         │     │   ESP32 GND    │
                                 └─────────┴─────┘                │
 pro Kanal (4×):                                                  │
   GPIO ──1kΩ──┬── Basis 2N2222                                   │
             10kΩ                                                 │
   GND ────────┴── Emitter                                        │
                   Kollektor ── SW (zur Flamme, Minuspol)         │
                                                                  │
 Kanal 1 (GPIO16): eigene Flamme:  +5V ─100Ω─ JST(+) Flamme JST(−) ─ SW1
 Kanal 2–4 (GPIO17/18/19): RJ45-Port 1–3, Pin 2 = SW2…SW4
 jeder RJ45-Port: Pin 1 = +5V   Pin 6 = GND   Pin 3 = frei   Pin 4/5/7/8 nicht anschließen

                 Slave-Box (RJ45-Adapterplatine)
   Pin 1 (+5V) ─100Ω─ JST(+) ── Flamme ── JST(−) ── Pin 2 (SW)
   Pin 3 und 6 frei, Pin 4/5/7/8 nicht anschließen
```

**RJ45-Belegung:** Es werden nur die Pins 1, 2, 3 und 6 genutzt. Damit funktionieren **normale Patchkabel für 100 Mbit (4 Adern) und Gigabit (8 Adern)**, egal ob T568A oder T568B, solange sie 1:1 belegt sind.

| Pin | Signal |
|---|---|
| 1 | +5 V |
| 2 | SW (geschalteter Minuspol der Flamme) |
| 3 | frei (reserviert, z. B. für spätere Daten) |
| 6 | GND |
| 4, 5, 7, 8 | **nicht anschließen**, auch nicht brücken |

**Achtung:** An diesen Buchsen liegen 5 V Gleichspannung. Buchsen und Kabel markieren, **keine Crossover-Kabel** verwenden und **nie an einen PoE-Switch oder -Injektor** anschließen (bis 57 V).

GPIOs: 16, 17, 18, 19 (Kerze 1–4). Nicht verwenden: 0, 2, 5, 12, 15 (Strapping), 6–11 (Flash), 34–39 (nur Eingang).

#### Firmware: `esphome/adventskranz.yaml`

- Vier Lichter „Kerze 1–4“ in Home Assistant, einzeln schaltbar.
- **Advents-Automatik** auf dem ESP (auch ohne Home Assistant): Ab Sonnenuntergang leuchtet die Anzahl Kerzen des aktuellen Advents, um 23 Uhr geht alles aus, bis 6. Januar bleiben alle vier an der Reihe. Die Zeit kommt per NTP. Mit dem Schalter „Advents-Automatik“ lässt sie sich abschalten; von Hand geschaltete Kerzen behalten ihren Zustand bis zum nächsten Wechsel.
- Vor dem Aufspielen anpassen: `breite`/`laenge` (Standort) und `secrets.yaml` (WLAN, API-Schlüssel, OTA-Passwort). Erstes Aufspielen per USB vor dem Einbau, danach per WLAN.
- Geprüft: `esphome config` gültig, Advents-Formel mit `werkzeuge/pruefe_advent.py` für 2024–2050. Noch nicht auf Hardware getestet.

**Bauanleitung** (Bauteile prüfen, Platinen löten, Firmware, Einbau, Fehlersuche): [`anleitung_variante1_stern.md`](anleitung_variante1_stern.md).

---

## Variante 2: ein ESP32 je Kerze

Jede Kerze enthält einen eigenen **ESP32-C3 Super Mini**, einen Step-down-Wandler (12 V → 5 V), eine Schottky-Diode als Verpolschutz und einen 2N2222 für die Flamme. Die Kerzen hängen **in Reihe** an einem zentralen 12-V-Netzteil (Hohlstecker 5,5/2,1): jede Kerze reicht die Spannung an die nächste weiter. Die Steuerung läuft per Funk (ESP-NOW). Eine **Leitkerze** gibt Reihenfolge und Leuchtmuster für alle Stränge vor, eingestellt im Web-Interface. Gedacht für bis ca. 20 Kerzen je Strang und mehrere Stränge.

### Druckteile (zusätzlich zu „Gemeinsam“)

| Datei | Teil | Stück | Druck |
|---|---|---|
| `stl/box_b.stl` | Kerzen-Box 32 mm | 1 je Kerze | Boden aufs Bett, ohne Stützen |
| `3mf/variante2_4_boxen.3mf` | 4 Boxen auf einer Platte | | |

![Box der Variante 2](bilder/box_b.png)

Die Box ist 32 mm hoch (inkl. 7 mm Gewindehals) und schraubt wie bei Variante 1 in den Deckel-Stopfen. Im Boden sitzen zwei Kamine für die Anschlusskabel (Ø 5,5) mit einem Fenster für einen Kabelbinder als Zugentlastung. Die Platine (zugeschnitten auf 40,6 × 61 mm, Bestückungsplan unter „Platine“) liegt quer auf 5-mm-Stützen. Schlüssellöcher und Kondenswasser-Abläufe wie bei Variante 1. Wachsläufer und Schlüssel stammen aus den gemeinsamen Teilen (Niederhalter entfallen).

### Elektronik

Teilebedarf **je Kerze** (zusätzlich zu „Material und Teilebedarf (gemeinsam)“):

| Anzahl | Teil | Wofür | Bemerkung |
|---|---|---|---|
| 1 | ESP32-C3 Super Mini | Steuerung | ca. 22,5 × 18 mm, USB-C zum Flashen |
| 1 | Step-down MP1584 (Mini-Modul) | 12 V → 5 V | vor dem Einlöten auf 5,0 V einstellen |
| 1 | Schottky-Diode 1N5819 | Verpolschutz im Abzweig | Strich (Kathode) zum Wandler |
| 1 | Elko 100 µF, ≥ 25 V | Puffer am Wandlereingang | |
| 1 | Transistor PN2222A oder 2N2222A (Plastik, TO-92) | schaltet die Flamme | Pinfolge E-B-C, der Plan ist darauf ausgelegt. Ein BC337 (C-B-E) passt nicht ohne neuen Plan |
| 3 | Widerstand 1/4 W: R1 1 kΩ, R2 10 kΩ, R3 100 Ω | Basis / Basis → GND / Flamme | je 1 Stück; R3 am Muster nachmessen |
| 1 | Lochrasterplatine, **Punktraster** (einzelne Lötpunkte), FR4 1,6 mm, 2,54 mm, Material mind. 45 × 65 mm | wird auf **16 × 24 Löcher** (40,6 × 61 mm) zugeschnitten, liegt quer in der Box. Streifenraster passt nicht zum Plan | |
| 2 | Buchsenleiste 1×8, 2,54 mm, ca. 8,5 mm hoch | ESP32-C3 steckbar | beim Löten dient der ESP als Lehre |
| 1 | JST-XH Stiftleiste 2-polig, 2,5 mm, stehend | Anschluss der Flamme | Typ am Flammenkabel prüfen |
| 1 | Streifen Schaumklebeband, doppelseitig | MP1584 aufkleben | nicht leitend |
| ca. 35 cm | Kupferdraht verzinnt, blank, 0,5 mm | 12 Leiterbahnen auf der Lötseite | |
| 1 | DC-Verlängerung 5,5/2,1, kurz (30–50 cm), mind. 0,5 mm² | wird halbiert: Buchsenende = Eingang, Steckerende = Ausgang | |
| 2 | Kabelbinder 2,5 mm | Zugentlastung in den Kaminen | |
| ca. 20 cm | Schaltlitze 0,25 mm² rot/schwarz | Abzweig zur Platine | |
| 4 | Blechschraube 2,2 × 6 | Platine auf die Stützen | |

Teilebedarf **je Strang:**

| Anzahl | Teil | Bemerkung |
|---|---|---|
| 1 | Netzteil 12 V, Hohlstecker 5,5/2,1, Mitte + | Größe laut Strangrechner; draußen IP67 oder geschützt aufstellen |
| Kerzen − 1 | DC-Verlängerung 5,5/2,1 in der Länge des Kerzenabstands | Querschnitt laut Strangrechner (0,5 mm² für ca. 20 Kerzen bei 1 m Abstand) |
| 1 | DC-Verlängerung als Zuleitung | |
| 1 | Schutzkappe für den Stecker am Ausgang der letzten Kerze | sonst liegt dort blankes +12 V im Nassen |

**Netzteil:** Für vier Kerzen genügt ein Netzteil 12 V / 1 A. Strom je Kerze ca. 55 mA bei 12 V im Mittel (Schätzwert, nach dem Bau der ersten Kerze nachmessen). Für größere Stränge, Kabellängen und den Spannungsabfall bis zur letzten Kerze rechnet der **Strangrechner** (`werkzeuge/strangrechner.html`, im Browser öffnen) das passende Netzteil und die komplette Bauteilliste inklusive Filamentbedarf aus.

![Strangrechner](bilder/strangrechner.png)

#### Schaltplan

![Schaltplan Variante 2](bilder/schaltplan_b.png)

Vektorgrafik: [`bilder/schaltplan_b.svg`](bilder/schaltplan_b.svg). Durchgang Eingang → Ausgang direkt verlöten (trägt den Strom des ganzen Strangs), nur ein dünner Abzweig geht über D1 und C1 zum MP1584. GPIO4 des ESP32-C3 schaltet über R1 den Transistor Q1. Nicht verwenden: GPIO2, GPIO8, GPIO9 (Strapping).

#### Firmware: `esphome/kerze_b.yaml` + `esphome/kerze_b.h`

Eine Firmware für alle Kerzen, ESPHome ab 2025.8.

- **ID:** die letzten 6 Zeichen der MAC-Adresse, im Gerätenamen (`kerze-a1b2c3`).
- **Leitkerze:** Per Schalter im Web-Interface wird eine Kerze zur Leitkerze. Dort stellt man ein: Reihenfolge (Strang 1–4), Muster (Alle an, Aus, Advent, Lauflicht, Füllen, Abwechselnd, Funkeln, Welle), Tempo und eine Automatik nach Sonnenstand. Sie sendet per ESP-NOW, welche Kerze leuchtet; das geht über alle Stränge.
- **Einrichten:** Eingesteckte, noch nicht eingetragene Kerzen erscheinen unter „Neue Kerzen“, ausgefallene unter „Fehlende Kerzen“. Eine ID unter „Kerze suchen“ lässt diese Kerze blinken.
- **Gestaffelter Start:** Jede Kerze schaltet ihr WLAN 0–30 s verzögert ein, damit nicht alle gleichzeitig den hohen Anmeldestrom ziehen.
- **Ohne Leitkerze** leuchtet jede Kerze ruhig (einstellbar: an oder aus). Home Assistant ist nicht nötig.
- **Wichtig:** Alle Kerzen müssen am selben WLAN-Access-Point bzw. Kanal hängen, sonst hören sie die Leitkerze nicht.
- Geprüft: Logik per PC-Test, `esphome config` gültig, als PC-Version übersetzt und gelaufen. **Noch nicht für den ESP32-C3 übersetzt und nicht auf Hardware getestet.**

**Bauanleitung** (Wandler einstellen, Kabel, Platine, Flashen, Einrichten, Fehlersuche): [`anleitung_variante2_esp32_je_kerze.md`](anleitung_variante2_esp32_je_kerze.md).

---

## Dateien und Werkzeuge

| Datei | Zweck |
|---|---|
| `adventskerze.scad` | Parametrisches Modell aller Teile (OpenSCAD ≥ 2021.01 mit [BOSL2](https://github.com/BelfrySCAD/BOSL2)); ein Teil: `openscad -o x.stl -D 'teil="box_master"' adventskerze.scad` |
| `explosion.scad` | Explosionszeichnung und Draufsicht der Master-Box |
| `stl/`, `3mf/`, `bilder/` | Exportierte Druckteile, Druckplatten und Bilder |
| `stl/variante1/` | Nicht empfohlene Gewindeausführung: Box mit Innengewinde steckt im Rohr, Deckel mit Außengewinde |
| `esphome/adventskranz.yaml` | Firmware Variante 1 |
| `esphome/kerze_b.yaml`, `esphome/kerze_b.h` | Firmware Variante 2 |
| `anleitung_variante1_stern.md`, `anleitung_variante2_esp32_je_kerze.md` | Bauanleitungen der Elektronik |
| `werkzeuge/exportiere.sh` | Erzeugt alle STLs und Bilder neu |
| `werkzeuge/erzeuge_3mf.py` | Erzeugt die 3MF-Druckplatten |
| `werkzeuge/schaltplan.py` | Zeichnet die Schaltpläne (`bilder/schaltplan*.svg/.png`, schemdraw) |
| `werkzeuge/strangrechner.html` | Variante 2: Spannungsabfall, Netzteil, Bauteilliste |
| `werkzeuge/pruefe_gewinde.py` | Kollisionsprüfung Gewinde Deckel/Box |
| `werkzeuge/pruefe_advent.py` | Prüft die Advents-Formel der Firmware (Variante 1) |
| `werkzeuge/platine_b.py` | Variante 2: Bestückungsplan der Platine, prüft Netze, Kollisionen und Höhen, zeichnet `bilder/platine_b.png` |
| `werkzeuge/teste_kerze_b.cpp`, `werkzeuge/pruefe_firmware_host.py` | PC-Test der Logik und PC-Build der Firmware (Variante 2) |

## Vor dem Bau nachmessen

Folgende Maße sind aus Produktfotos geschätzt und stehen in `adventskerze.scad`:

- RJ45 1×4: Breite, Höhe der Steckseite, Tiefe; RJ45 vertikal: Buchsenkörper und Adapterplatine (Variante 1)
- PD-Trigger: Dicke inklusive Buchse (Variante 1)
- Flammenplatine (gemessen: 9 mm breit, höchstens 2 mm dick, Flamme 6,9 mm unter der LED, Chip schließt nahtlos an): Gesamtlänge bis zum Platinenende (`pcb_tiefe`)
- Außen-Ø der Muffe `muffe_da` (Fußplatte Muffenseite)
- Bohrung der Einschmelzmutter (`einsatz_d`), Strom der Flamme und Strom je Kerze (Variante 2)

Probedruck vor dem ganzen Satz: ein Gewindering (Deckel + kurzer Boxhals) zur Passungsprüfung, `gew_slop` bei Bedarf anpassen; die Boxen nach 3–5 mm abbrechen, um die Ausschnitte im Boden zu testen.
