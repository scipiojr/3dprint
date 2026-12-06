# Adventskranz aus KG-Rohren mit flackernden LED-Kerzen

Vier Kerzen aus KG-Rohr DN 90 für einen großen Adventskranz im Freien. Jede Kerze hat eine flackernde COB-Flamme. Ein ESP32 in der Master-Kerze schaltet die Kerzen einzeln, gesteuert über Home Assistant (ESPHome) mit eingebauter Advents-Automatik. Die Deckel mit Wachsrand und die Elektronik-Boxen sind 3D-gedruckt.

**Stand (05.12.2026): konstruiert, noch nichts gedruckt oder gebaut.** Die Buchsenmaße sind aus Produktfotos geschätzt und müssen vor dem Druck nachgemessen werden (siehe „Offene Punkte“).

![Baugruppe](bilder/baugruppe.png)

## Explosionszeichnung und Platzierung (Master-Kerze)

![Explosionszeichnung](bilder/explosion.png)

Blick von oben in die Master-Box (ESP-Platine und Devboard nur als Umriss):

![Platzierung in der Master-Box](bilder/platzierung_master.png)

Erzeugt mit `explosion.scad` (vereinfachte Platzhalter für die Bauteile, ungefähre Maße).

## Aufbau (Variante 2, empfohlen)

- **Rohr:** KG DN 90, gemessen Ø 85,4 innen / Ø 90 außen, unten offen.
- **Deckel mit Stopfen** steckt im Rohr, die Deckelscheibe (Ø 90, 4 mm) liegt auf dem Rohrrand. Er wird mit 4 Schrauben durch die Rohrwand gehalten und hat ein Innengewinde. In der Mitte sitzt eine Tasche für die Flammenplatine, die mit Epoxid vergossen wird.
- **Wachskappe** (separat gedruckt, auf den Deckel geklebt): unregelmäßiger Wachsrand 10–18 mm mit Wulst. An zwei gegenüberliegenden Stellen fällt der Rand organisch bis auf den Wachsspiegel ab. Der Spiegel hat Gefälle nach außen und am Rand zusätzlich zu diesen beiden Stellen hin, sodass das Regenwasser dort über die Kante läuft und außen am Rohr hinunter. In der Mitte sitzt statt eines Lochs ein Schlitz in der Größe des Deckelschlitzes (Flammenmaß + 0,4 mm). Beim Aufkleben die Schlitze von Kappe und Deckel ausrichten, am einfachsten mit eingesteckter Flamme. Mit `wachs_seed` bekommt jede Kerze eine andere Form, `ablauf_winkel` dreht die Abläufe.
- **Wachsläufer** (6 Stück, flach gedruckt): mit Heißluft anwärmen, an Deckel und Rohr andrücken und ankleben, mit etwas Abstand neben den beiden Abläufen, damit es echt aussieht. Weil der Deckel fest bleibt, dürfen sie über die Fuge zwischen Deckel und Rohr laufen.
- **Elektronik-Box** wird von unten in den Deckel geschraubt (Außengewinde). Die Elektronik lässt sich nach unten herausnehmen, die Deko oben bleibt unberührt. Steckverbinder sitzen im Boden der Box und zeigen nach unten. Dort sind sie regengeschützt und brauchen keine IP-Schutzart.
  - **Master-Box (60 mm):** RJ45 1×4 (abgewinkelt, 21 mm) in einem Schacht, die Buchsenplatine steht senkrecht in Führungen. USB-C-PD-Trigger in einer Tasche, Lochraster 4×6 cm quer auf 4 Stützen (23 mm) mit ESP32-Devboard.
  - **Ein- und Ausdrehen:** Im Boden jeder Box sitzen zwei Sacklöcher Ø 4 mm im Abstand von 40 mm, nur von unten offen (innen örtlich verdickt, keine Verbindung nach innen). Dort greift eine Spitzzange oder der gedruckte **Schlüssel**: ein Steg mit zwei Schrauben M3 × 12 als Stahlstifte und einem Sockel für einen Rundstab Ø 16 mm (Baumarkt) als Verlängerung für tiefe Rohre. Der Rundstab wird mit einer Querschraube (M4 oder Holzschraube 4 mm) gesichert. Die seitlichen Griffkerben der Box sind entfallen, weil die Box im Rohr seitlich nicht zu greifen ist.
  - **Slave-Box (30 mm):** RJ45 vertikal auf Adapterplatine, liegt auf einem Schacht und wird mit einem Niederhalter (2 Schrauben) gehalten.

![Wachskappe](bilder/wachskappe.png)

![Schlüssel](bilder/schluessel.png)

![Schnitt](bilder/schnitt.png)

## Dateien

| Datei | Teil | Druck |
|---|---|---|
| `stl/deckel_stopfen.stl` | Deckel mit Stopfen und Innengewinde (4×) | Oberseite aufs Bett, ohne Stützen |
| `stl/box_master.stl` | Master-Box 60 mm (1×) | Boden aufs Bett, ohne Stützen |
| `stl/box_slave.stl` | Slave-Box 30 mm (3×) | Boden aufs Bett, ohne Stützen |
| `stl/niederhalter_slave.stl` | Niederhalter für die Slave-Buchse (3×) | flach |
| `stl/schluessel.stl` | Schlüssel zum Ein- und Ausdrehen der Boxen (1×) | Stiftseite aufs Bett, ohne Stützen |
| `stl/wachskappe.stl` | Wachsrand (4×, für Unikate `wachs_seed` ändern) | Unterseite aufs Bett |
| `stl/wachslaeufer.stl` | 6 Wachsläufer auf einer Platte | flach |
| `stl/gelaender_*.stl` | Geländerhalter: Bodenplatte (Rohrende/Muffe), Klemme, Druckschraube | siehe „Geländerhalter“ |
| `stl/variante1/` | Alternative: Box mit Innengewinde steckt im Rohr, Deckel mit Außengewinde | |
| `adventskerze.scad` | Parametrisches Modell aller Teile | |
| `anleitung_elektronik.md` | Teileliste und Bauanleitung Elektronik | |
| `esphome/adventskranz.yaml` | ESPHome-Firmware mit Advents-Automatik (Sternaufbau) | |
| `anleitung_elektronik_b.md` | Variante B: Teileliste, Aufbau, Flashen, Einrichten | |
| `esphome/kerze_b.yaml`, `esphome/kerze_b.h` | Variante B: Firmware für jede Kerze (ESP-NOW, Leitkerze) | |
| `werkzeuge/strangrechner.html` | Variante B: Spannungsabfall im Strang, Netzteil, Bauteileliste | im Browser öffnen |
| `werkzeuge/teste_kerze_b.cpp` | PC-Test der Kerzen-Logik | `g++ -std=c++17 -I esphome …` |
| `werkzeuge/pruefe_firmware_host.py` | Übersetzt die Firmware B für den PC und lässt sie laufen | |
| `werkzeuge/exportiere.sh` | Erzeugt alle STLs und Bilder neu | |
| `werkzeuge/pruefe_gewinde.py` | Kollisionsprüfung Gewinde Deckel/Box | |
| `werkzeuge/pruefe_advent.py` | Prüft die Advents-Formel der Firmware | |
| `werkzeuge/schaltplan.py` | Zeichnet `bilder/schaltplan(_b).svg/.png` (schemdraw) | |
| `werkzeuge/erzeuge_3mf.py` | Erzeugt die 3MF-Druckplatten unter `3mf/` | |
| `explosion.scad` | Explosionszeichnung und Draufsicht Master-Box | |
| `3mf/` | Druckplatten für Anycubic Slicer Next, weißes PETG | siehe „Drucken“ |

Material: weißes PETG (Entscheidung des Nutzers), kein PLA (Außeneinsatz, UV, Kriechen). Die Teile werden lackiert.

Das Modell braucht OpenSCAD (≥ 2021.01) und die Bibliothek [BOSL2](https://github.com/BelfrySCAD/BOSL2) im Library-Ordner. Ein einzelnes Teil gibt es mit `openscad -o x.stl -D 'teil="box_master"' adventskerze.scad`.

## Fußplatte für Zaunpfosten (optional)

![Fußplatte](bilder/fussplatte.png)

Für Zaunpfosten **60,5 × 42,1 mm** (gemessen). Die Fußplatte wird unten ins Rohr gesteckt, das Rohr steht auf ihrem Flanschring (Ø 90). Nach unten ist sie offen: Für die Stabilität sorgt die Hülse, ein Boden ist nicht nötig. Optional gibt es einen geschlossenen Boden mit nur einer Öffnung (Pfosten + Kabelaussparung 47 × 16,5 mm) und 2 Abflusslöchern Ø 4 (`fuss_boden = true`), z. B. gegen Tiere. Die Kerze wird dann von oben auf den Pfosten gesteckt.

- **Zwei Varianten** (Schalter `anschlag`):
  - **flach, ohne Höhenanschlag** (Standard, 30 mm hoch): Der Pfosten kann durchgehen, die Höhe hält allein die Klemmschraube. Darauf achten, dass der Pfosten nicht an Box oder Stecker stößt.
  - **mit Höhenanschlag** (50 mm hoch): Nasen oben an den Eckwinkeln, der Pfosten geht genau **40 mm** ins Rohr (`anschlag_tiefe`, im CAD geprüft: 40,1 mm).
- **Rahmen:** 4 Eckwinkel führen den Pfosten (0,4 mm Spiel je Seite). Eine Hülse über die ganze Höhe verbindet Winkel und Klemmsteg und führt die Kerze im Rohr. Jeder Schenkel der Eckwinkel hat über seine Länge einen massiven Übergang zur Hülse; auf der Kabelseite nur außerhalb des Kabelkanals (48 mm, `kabel_kanal`). Material ca. 42 cm³ (flach) bzw. 64 cm³ (mit Anschlag), aus dem CAD-Volumen.
- **Leitungen:** Auf der Längsseite ohne Klemmsteg passen **1 × USB (Ø 4,5) und 3 × Netzwerkkabel (Ø 6) und gleichzeitig ein RJ45-Stecker (16 × 15 mm)** durch, in beiden Varianten im CAD geprüft.
- **Klemmung:** Auf der anderen Längsseite sitzt eine M6-Mutter im Steg (von oben eingelegt). Ein Gewindestift M6 × 16 mit Innensechskant drückt den Pfosten gegen die Gegenseite. Gedreht wird mit einem 3-mm-Inbusschlüssel von außen: **Loch Ø 8 ins Rohr, 17 mm über der Rohrunterkante**, auf der Seite der Kerbe im Flansch.
- **Rohrlänge:** Unter dem Deckel brauchen Box (bis ca. 70 mm unter der Oberkante), Steckerbögen (ca. 50 mm) und der Pfosten Platz. Mit Anschlag (40 mm) also mindestens ca. **160 mm** Rohr, flach entsprechend mehr Pfosten möglich, die Klemmhöhe bestimmst du selbst (Schätzung).
- Parameter: `pfosten_x`, `pfosten_y`, `pfosten_spiel`, `fuss_boden`, `kabel_kanal`, `kabel_b`, `kabel_t`, `anschlag`, `anschlag_tiefe`, `fuss_h_flach`, `klemm`, `klemm_z`. Druck: Flansch aufs Bett, ohne Stützen. Dateien: `stl/fussplatte_pfosten.stl` (flach) und `stl/fussplatte_pfosten_anschlag.stl`, je 4 Stück auf `3mf/fussplatten_pfosten.3mf` bzw. `3mf/fussplatten_pfosten_anschlag.3mf`.

### Fußplatte für die Muffenseite

![Fußplatte Muffe](bilder/fussplatte_muffe.png)

Gleicher Aufbau wie oben, aber für Rohre, die unten mit der **Muffe** auf dem Pfosten stehen. Die Hülse passt in den Muffen-Innendurchmesser **91,2 mm** (gemessen, Hülse Ø 90,6 mit 0,6 mm Spiel), der Flansch liegt auf dem Muffenrand.

- `muffe_di` = 91,2 (gemessen). Gilt ohne Dichtring bzw. hinter dem Dichtring. Sitzt ein Dichtring in der Muffe, vorher entfernen oder dort messen.
- `muffe_da` = 99 ist der Flansch-Ø und **geschätzt**. Bitte den Außendurchmesser der Muffe nachmessen und eintragen.
- Dateien: `stl/fussplatte_muffe.stl` (flach), `stl/fussplatte_muffe_anschlag.stl`, je 4 Stück auf `3mf/fussplatten_muffe.3mf` bzw. `3mf/fussplatten_muffe_anschlag.3mf`. In der SCAD: `teil="fussplatte_muffe"`.
- Pfosten, RJ45-Stecker mit 4 Kabeln und Inbuszugang im CAD geprüft.

## Geländerhalter: Bodenplatte zum Festschrauben an einem Geländerstab

| rund (Stab Ø 12) | flach (Flacheisen 40 × 10) |
|---|---|
| ![Geländerhalter rund](bilder/gelaender.png) | ![Geländerhalter flach](bilder/gelaender_flach.png) |

Für **runde** Geländerstäbe Ø 3 bis 20 mm und **flache**, flach liegende Flacheisen bis ca. 20 mm Dicke in beliebiger Breite (bei uns flach, ca. 10 mm dick). Runde Stäbe zieht die Schraube in die 90°-Rille. Ein Flacheisen liegt mit der Oberseite an der ebenen Auflage neben der Rille (12 mm breit) und an der Kante zur Wange an. Wo es breiter als die Klemme ist, ragt es zur offenen Seite hinaus. Drei Druckteile:

- **Bodenplatte** (`stl/gelaender_platte.stl`, Muffenseite `stl/gelaender_platte_muffe.stl`): Das Rohr steht auf der Platte, eine 25 mm hohe Hülse führt es. Gegen Abheben zwei M3-Einschmelzmuttern von außen in der Hülse (Sacklöcher bei ±X, Kerben am Flansch zeigen die Stelle, 12 mm über der Rohrunterkante Ø 3,4 ins Rohr bohren). Kabeldurchlass hinter der Klemme (−Y), so groß wie die Hülse zulässt: Stecker gehen einzeln durch, Wasser läuft dort ab.
- **Klemme** (`stl/gelaender_klemme.stl`): C-Bügel, 50 mm breit, 53 mm hoch, mit 4 × M3 × 10 von oben an die Platte geschraubt (Einschmelzmuttern in der Klemme). Oben eine 90°-Rille längs des Stabs mit ebener Auflage daneben, darunter ein Fenster, das zur +Y-Seite offen ist: Den Stab von der Seite einschieben, hochdrücken, festschrauben. Die Klemmkraft bleibt im Bügel, die Schrauben zur Platte tragen nur das Gewicht der Kerze.
- **Druckschraube** (`stl/gelaender_schraube.stl`): gedruckt, **Ø 16 mm**, Steigung 3, Griffknauf Ø 34. Die kegelige Nase (Ø 6 oben) passt bis in die Spitze der Rille, damit auch ein 3-mm-Draht gefasst wird. Der Knauf stößt an, bevor die Nase ohne Stab in der Rille klemmt.
- **Drucken:** Platte mit der Unterseite aufs Bett. Klemme kopfüber (Anlagefläche zur Platte aufs Bett): Die Rille zeigt dann nach oben, das Gewinde steht senkrecht. **Nur unter der Brücke im Fenster sind Stützen nötig.** Schraube mit dem Knauf aufs Bett. Je 2 Sätze auf `3mf/gelaenderhalter.3mf` bzw. `3mf/gelaenderhalter_muffe.3mf`. Stützen im Slicer für die Klemme einschalten (das 3MF enthält bewusst kein Profil).
- **Im CAD geprüft:** Flacheisen 40 × 10, 60 × 10, 30 × 4 und 50 × 20 lassen sich einschieben und werden von der Schraube erreicht. Stäbe Ø 3, 6, 10, 16 und 20 mm liegen ohne Überschneidung in der Rille, die Schraube erreicht jeden davon und greift dabei voll ins Gewinde der Brücke (in der passenden Drehlage keine Überschneidung). Ein 20-mm-Stab lässt sich bei herausgedrehter Schraube seitlich einschieben und hochdrücken. Platte und Klemme berühren sich nur an der Anlagefläche.
- Hält über Reibung: Bei glatten Edelstahlstäben ein Stück Gummi oder Fahrradschlauch in die Rille legen. In der SCAD: `teil="gel_platte"`, `"gel_platte_muffe"`, `"gel_klemme"`, `"gel_schraube"`, Ansicht `"gel_baugruppe"` mit `gel_stab` (und `gel_flach` = Breite für ein Flacheisen). Parameter im Abschnitt „Geländerhalter“.

## Drucken (3MF für Anycubic Slicer Next, weißes PETG)

Im Ordner `3mf/` liegt **ein 3MF pro Druckplatte** für einen ganzen Kranz (1 Master + 3 Slaves). Die Teile sind gedreht und für das 250 × 250-mm-Bett des **Anycubic Kobra S1** platziert:

| Datei | Inhalt |
|---|---|
| `3mf/platte_1_deckel.3mf` | 4 Deckel mit Stopfen (Oberseite auf dem Bett) |
| `3mf/platte_2_wachskappen.3mf` | 4 Wachskappen, jede mit eigener Form |
| `3mf/platte_3_boxen.3mf` | 1 Master-Box (60 mm) + 3 Slave-Boxen (30 mm) |
| `3mf/platte_4_laeufer_niederhalter.3mf` | 12 Wachsläufer (2 Sätze), 3 Niederhalter, 1 Schlüssel |
| `3mf/kerze_master.3mf` | **alle Teile für eine Master-Kerze** auf einer Platte: Deckel, Wachskappe, Master-Box, Fußplatte (flach), 6 Wachsläufer, Schlüssel |
| `3mf/fussplatten_pfosten.3mf` | 4 Fußplatten für Zaunpfosten, flach ohne Anschlag (optional) |
| `3mf/fussplatten_pfosten_anschlag.3mf` | 4 Fußplatten mit Höhenanschlag 40 mm (optional) |
| `3mf/fussplatten_muffe.3mf`, `3mf/fussplatten_muffe_anschlag.3mf` | dasselbe für die Muffenseite (Muffe innen Ø 91,2) |
| `3mf/gelaenderhalter.3mf`, `3mf/gelaenderhalter_muffe.3mf` | je 2 Geländerhalter (Bodenplatte, Klemme, Druckschraube); Klemme mit Stützen im Fenster |
| `3mf/kerze_slave.3mf` | **alle Teile für eine Slave-Kerze** auf einer Platte: Deckel, Wachskappe, Slave-Box, Fußplatte (flach), 6 Wachsläufer, Niederhalter |

![Druckplatten](bilder/druckplatten.png)

Einzelne Kerze (links Master, rechts Slave), z. B. als Probedruck:

![Einzelne Kerze](bilder/einzelkerze.png)

Die 3MFs enthalten **bewusst kein Slicer-Profil**. Der Anycubic Slicer Next (OrcaSlicer-Basis) füllt fehlende Profilwerte mit Standardwerten auf und würde dabei dein Druckerprofil, etwa die Bettgröße, überschreiben. Geprüft im OrcaSlicer-Quelltext (`Plater.cpp`, `config.apply(FullPrintConfig::defaults())`). So übernimmt der Slicer nur Geometrie und Lage, und du wählst im Slicer:

- **Drucker:** dein Anycubic-Profil (0,4-mm-Düse). Bei Nachfrage, ob angeordnet werden soll: nicht nötig.
- **Filament:** Anycubic PETG bzw. Generic PETG, **weiß**. Richtwerte: Düse 235–245 °C, Bett 70–80 °C, Lüfter 30–50 %, Glattes PEI mit Trennmittel oder Kleber (PETG haftet sonst zu stark).
- **Prozess:** 0,2 mm Schicht, **4 Wände** (die Schrauben schneiden ins Material), 25 % Gyroid, keine Stützen, kein Brim nötig. Für die Gewinde die Option „präzise Wand“ aktivieren und die Maßhaltigkeit am Probering prüfen.
- Die 3MFs neu erzeugen: `python3 werkzeuge/erzeuge_3mf.py`.

## Variante B: seriell, jede Kerze mit eigenem ESP32-C3

Entschieden am 06.12.2026, RGB-Upgrade vertagt. Jede Kerze ist gleich aufgebaut: ESP32-C3 Super Mini (UUID = MAC-Adresse), MP1584 von 12 V auf 5 V, Schottky-Diode als Verpolschutz, 2N2222 für die Flamme. Die Kerzen sind **seriell** an einer zentralen 12-V-Quelle (Netzteil oder USB-C-Ladegerät mit PD-Trigger auf 12 V) angeschlossen. Gesteuert wird per Funk (ESP-NOW): Eine Leitkerze gibt Reihenfolge und Leuchtmuster für alle Stränge vor.

- **Kabel:** Hohlstecker 5,5/2,1. Jede Kerze hat zwei kurze Anschlusskabel: Eingang mit Buchse, Ausgang mit Stecker. Dafür pro Kerze eine kurze DC-Verlängerung halbieren. Zwischen den Kerzen normale Verlängerungen (Stecker auf Buchse).
- **Box B** (`stl/box_b.stl`, 4 Stück auf `3mf/boxen_b.3mf`): 32 mm hoch, schraubt wie bisher in den Deckel-Stopfen. Im Boden zwei Kamine für die Anschlusskabel (Ø 5,5) mit Fenster für einen Kabelbinder als Zugentlastung, Platine 4×6 cm quer auf 5-mm-Stützen, Schlüssellöcher und Kondenswasser-Abläufe wie bisher. Im CAD geprüft: Kabel, Platine und 10 mm Bauraum darüber frei.

![Box B](bilder/box_b.png)

- **Strangrechner** (`werkzeuge/strangrechner.html`, im Browser öffnen): rechnet für Kerzenzahl, Kabellängen, Querschnitt und Speisespannung den Spannungsabfall bis zur letzten Kerze, schlägt das Netzteil vor und erstellt die Bauteileliste mit Filamentbedarf. Strom- und Wandlerwerte sind Schätzwerte, nach dem Bau der ersten Kerze nachmessen und eintragen.
- **Erkenntnis aus dem Rechner:** Im Mittel reichen 12 V für ca. 20 Kerzen (letzte Kerze ca. 10,3 V bei 5 m Zuleitung, 1 m Abstand, 0,5 mm²). Wenn sich aber alle Kerzen gleichzeitig mit dem WLAN verbinden (beim Einschalten), bricht ein so langer Strang ein. Die Firmware muss das WLAN deshalb **gestaffelt** starten; mehr Reserve geben 24 V oder ein dickerer Querschnitt.

![Strangrechner](bilder/strangrechner.png)

- **Firmware** (`esphome/kerze_b.yaml` + `esphome/kerze_b.h`, ESPHome ≥ 2025.8): eine Firmware für alle Kerzen, ID = letzte 6 Zeichen der MAC. Eine Kerze wird per Schalter zur Leitkerze; dort im Web-Interface Reihenfolge (Strang 1–4), Muster (Alle an, Aus, Advent, Lauflicht, Füllen, Abwechselnd, Funkeln, Welle), Tempo und Automatik nach Sonnenstand. Die Leitkerze sendet per ESP-NOW-Broadcast, welche Kerze leuchtet; jede Kerze meldet sich alle 5 s, die Leitkerze zeigt neue und fehlende Kerzen. WLAN-Start je Kerze fest aus der ID um 0–30 s verzögert. Ohne Leitkerze leuchtet jede Kerze ruhig (einstellbar).
- **Schaltplan** [`bilder/schaltplan_b.png`](bilder/schaltplan_b.png) und **Bauanleitung mit Teileliste, Flashen und Einrichten:** [`anleitung_elektronik_b.md`](anleitung_elektronik_b.md).
- **Prüfung:** Logik per PC-Test (`werkzeuge/teste_kerze_b.cpp`), Firmware mit `esphome config` gültig und als PC-Version übersetzt und laufen lassen (`werkzeuge/pruefe_firmware_host.py`). Noch **nicht** für den ESP32-C3 übersetzt und nicht auf Hardware getestet.

## Wichtige Maße

| Was | Wert | Parameter |
|---|---|---|
| Box/Stopfen außen | Ø 84,8 (0,6 Spiel im Rohr) | `spiel_rohr` |
| Gewinde | Ø 80, Steigung 3, 8 mm lang | `gew_d`, `gew_p`, `gew_l`, `gew_slop` (0,2 = 0,8 mm Durchmesser-Spiel) |
| Deckelscheibe | Ø 90, 4 mm | `deckel_t` |
| Stopfen | 17 mm (9 Schraubzone + 8 Gewinde) | `stopf_boss` |
| Schraubenlöcher im Rohr | 4× Ø 3,4 bei 45/135/225/315°, **5,8 mm unter Rohroberkante**. Die Taschen im Stopfen sitzen so tief, wie das Gewinde zulässt: zwischen Taschenunterkante und Gewindeanfang bleiben 1,2 mm Wand (im CAD geprüft). | `schraub_rest` |
| Schrauben (Variante 2) | **Sacklöcher von außen, ohne Verbindung nach innen**, damit kein Wasser am Gewinde entlang zur Elektronik kriecht. Standard: M3-Einschmelzmutter (Bohrung Ø 4,0 × 6,7 tief) + M3 × 8 Edelstahl. Alternativ 3er-Blechschraube direkt (Ø 2,6 × 9). | `befestigung`, `einsatz_d`, `einsatz_t` |
| Kondenswasser-Abläufe | Ø 2 (0 = keine) | `ablauf_d` |

**Gewinde-Prüfung (CAD):** Bei 12 mm Gewindelänge in beiden Varianten gerechnet, in der passenden Drehlage keine Überschneidung. Für die aktuelle Länge von 8 mm (Variante 2) mit `werkzeuge/pruefe_gewinde.py` nachgeprüft: in der Drehlage 300° keine Überschneidung, in den anderen 60°-Schritten Überschneidung. Das ist erwartet, weil das Gewinde nur in einer Lage ineinandergreift. Ein Probedruck steht noch aus.

## Elektronik

Schritt-für-Schritt-Anleitung mit vollständiger Teileliste: [`anleitung_elektronik.md`](anleitung_elektronik.md). Schaltplan: [`bilder/schaltplan.png`](bilder/schaltplan.png) (auch als SVG).

- **Flamme:** Flammen-COB 3 V, max. 20 mA, 1800 K, mit eingebautem Flacker-IC (AliExpress 1005010217684037). Sie flackert selbst und wird nur ein- und ausgeschaltet. Nicht per PWM dimmen. Vorwiderstand an 5 V ca. 100 Ω, am Muster nachmessen.
- **Controller:** ESP32-WROOM-Devboard, in Buchsenleisten auf Lochraster 4×6 cm.
- **Schalter:** 4× 2N2222 (Low-Side), GPIO → 1 kΩ → Basis, 10–47 kΩ Basis → GND. Pinbelegung prüfen: PN2222A im TO-92 meist E–B–C.
- **GPIOs:** 16, 17, 18, 19 (Kerze 1–4). Nicht verwenden: 0, 2, 5, 12, 15 (Strapping), 6–11 (Flash), 34–39 (nur Eingang).
- **Strom:** USB-C-PD-Trigger (AliExpress 1005011592024860, Variante „Low-voltage“). Laut Nutzer ab Werk 5 V, bis 5 A. Vor dem ersten Anschließen mit dem Multimeter nachmessen. Bedarf ca. 0,35 A (ESP32 mit WLAN bis 0,25 A, Flammen 4 × 20 mA). Ein 1–2-A-USB-Netzteil reicht.
- **Verbindungen:** RJ45 und Patchkabel (Outdoor-Netzwerkkabel). Master: RJ45 1×4 abgewinkelt (AliExpress 1005008609600258), Slaves: RJ45-Adapterplatine vertikal (AliExpress 1005011564894097).

**RJ45-Belegung:** nur die Pins 1, 2, 3 und 6. Das sind genau die Adern, die auch 4-adrige 100-Mbit-Kabel haben. Damit funktionieren **normale Patchkabel für 100 Mbit (4 Adern) und Gigabit (8 Adern)**, egal ob nach T568A oder T568B, solange sie 1:1 belegt sind (das sind alle gekauften Patchkabel).

| Pin | Signal |
|---|---|
| 1 | +5 V |
| 2 | SW (geschalteter Minuspol der Flamme) |
| 3 | DATA (für ein späteres RGB-Upgrade) |
| 6 | GND |
| 4, 5, 7, 8 | **nicht anschließen**, auch nicht brücken |

Die Pins 4/5/7/8 bleiben bewusst frei. Bei 20 mA pro Flamme bringen zusätzliche Adern nichts, und bei einem falsch gecrimpten oder gekreuzten Kabel könnte eine Brücke dort +5 V auf GND legen. Spannungsabfall: bei 10 m dünnem Patchkabel (auch CCA) nur einige Hundertstel Volt. **Keine Crossover-Kabel** verwenden. Sie tauschen 1↔3 und 2↔6, dann bleibt die Flamme dunkel; nach einem RGB-Upgrade lägen +5 V an DATA.

**Achtung:** An diesen Buchsen liegen 5 V Gleichspannung. Buchsen und Kabel markieren, damit niemand Netzwerkgeräte ansteckt. Niemals an einen PoE-Switch oder -Injektor anschließen: PoE legt bis zu 57 V auf die Adern.

**Schaltung pro Kerze:**

```
+5V ──100Ω── Flamme(+)   Flamme(−) ── RJ45 Pin 2 ── Kollektor 2N2222
GPIO ──1kΩ──┬── Basis
          10kΩ
GND ────────┴── Emitter
```

**Feuchte:** Die Box ist bewusst nicht dicht. Über die Buchsen tauscht sie ohnehin Luft aus, und Kondenswasser soll unten abtropfen statt sich zu sammeln. Platinen mit Schutzlack (z. B. Plastik 70) einsprühen, Steckkontakte dabei abkleben. Optional ein Silicagel-Beutel. Zwischen Flamme und Box einen JST-Stecker vorsehen, weil sich die Box beim Ein- und Ausschrauben etwa 3 Umdrehungen dreht.

## Firmware (`esphome/adventskranz.yaml`)

- 4 Lichter „Kerze 1–4“ in Home Assistant, einzeln schaltbar.
- Die Advents-Automatik läuft auf dem ESP, nicht in Home Assistant. Ab Sonnenuntergang leuchtet die Anzahl Kerzen des aktuellen Advents, um 23 Uhr geht alles aus, bis 6. Januar bleiben alle vier an der Reihe. Die Zeit kommt per NTP.
- Die Automatik schaltet nur bei einer Änderung des Sollzustands. Von Hand geschaltete Kerzen bleiben bis zum nächsten Wechsel so. Mit dem Schalter „Advents-Automatik“ lässt sie sich ganz abschalten.
- Advents-Formel mit `werkzeuge/pruefe_advent.py` für 2024–2050 gegengeprüft: keine Abweichung.
- Vor dem Aufspielen anpassen: `breite`/`laenge` (Standort) und `secrets.yaml` (WLAN, API-Schlüssel, OTA-Passwort). Das erste Aufspielen per USB außerhalb der Box, danach Updates per WLAN (OTA).
- Mit ESPHome als gültig geprüft, aber noch nicht kompiliert und nicht auf Hardware getestet.

## Entscheidungen des Nutzers (04./05.12.2026)

- Flammen: die Flammen-COBs mit Flacker-IC aus dem Link oben. Halloween-Grün per RGB-LED ist ein späteres Upgrade (DATA-Ader ist vorgesehen).
- Erst die einfache Version nur mit COB-Flammen.
- Rohre ohne Muffe, unten offen. Der Deckel hat denselben Außendurchmesser wie das Rohr.
- Wachsrand 1–2 cm hoch, separat gedruckt, damit der Deckel mit der Oberseite auf dem Bett gedruckt werden kann. Wachsläufer als eigene Druckteile zum Aufkleben.
- Variante 2: Der Deckel steckt im Rohr und hat das Innengewinde, die Box hat das Außengewinde.
- Die Box nur so hoch wie nötig (Master 60 mm wegen der RJ45-Buchse, Slave 30 mm).
- Strom über USB-C-PD-Trigger (5 V), Verbindungen über RJ45.
- Wachskappe mit Schlitz statt Loch für die Flamme.
- Schraubaufnahmen im Deckel-Stopfen ohne Verbindung nach innen (Sacklöcher von außen mit Einschmelzmuttern), damit kein Wasser zur Elektronik gezogen wird.
- Drucker: Anycubic Kobra S1 (Bett 250 × 250 mm).
- Optionale Fußplatte zum Aufstecken auf Zaunpfosten 60,5 × 42,1 mm: unten offen (Boden optional mit Abflusslöchern), Rahmen, optionaler Höhenanschlag 40 mm (ohne Anschlag flacher: 30 statt 50 mm), Platz für 1 × USB, 3 × Netzwerkkabel und jeweils einen Stecker, Klemmung mit M6-Gewindestift und eingelassener Mutter, von außen durchs Rohr bedienbar.
- Box wird über zwei Löcher im Boden mit Spitzzange oder eigenem Schlüssel (mit Rundstab-Verlängerung für tiefe Rohre) gedreht, keine seitlichen Griffkerben.
- Druck in weißem PETG, 3MF je Druckplatte für Anycubic Slicer Next, Teile fertig gedreht und platziert.
- Kondenswasser-Abläufe im Boxboden bleiben, aber nur Ø 2 mm.
- Regenwasser-Ablauf an der Wachskappe: Der Wachswulst fällt organisch auf zwei Öffnungen ab, das Wasser läuft seitlich über die Kerzenaußenwand ab. Daneben werden mit Abstand die senkrechten Wachsläufer aufgeklebt.

## Offene Punkte / nächste Schritte

1. **Nachmessen** und in `adventskerze.scad` eintragen, alle aus Fotos geschätzt:
   - RJ45 1×4: Breite über 4 Ports (`rj4_b` = 64), Höhe der Steckseite (`rj4_h` = 13,5), Tiefe (`rj4_t` = 21)
   - RJ45 vertikal: Buchsenkörper (`rjv_b`/`rjv_l`/`rjv_h` = 16,2 × 16,4 × 14) und Adapterplatine (`rjv_pcb_b`/`rjv_pcb_l` = 30 × 26)
   - PD-Trigger: Dicke inkl. Buchse (`usbc_pl_d` = 4,4). Länge × Breite am Raster im Foto ca. 13,5 × 10 mm.
   - Flammenplatine: `pcb_b`, `pcb_d`, `pcb_tiefe`, `flamme_b`, `flamme_d`
2. Probedruck: einen Gewindering (Deckel + kurzer Boxhals) zur Passungsprüfung, `gew_slop` bei Bedarf anpassen. Die Boxen nach 3–5 mm abbrechen, um die Ausschnitte im Boden zu testen.
3. Helligkeit einer Flamme abends draußen testen (ca. 60 mW pro Flamme).
4. Fußplatte für Zaunpfosten 60,5 × 42,1 ist konstruiert (siehe oben). Befestigung an Stabmattenzaun (Doppeldraht 6/5/6 bzw. 8/6/8) ist noch offen.
