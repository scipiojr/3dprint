# Geschenkpapier-Schneider: Metallklinge am Klebeband-Abroller

Anpassung des „Gift Wrap Cutter Deluxe – Wrapping Paper Station“ von **Cryostatic** (Lizenz laut 3MF-Metadaten: CC BY). Die gedruckten Abreißzähne am Klebeband-Block sind sehr stumpf, deshalb nimmt der Block jetzt eine **Ersatzklinge für Klebebandabroller** auf (TOMETURE, Edelstahl, 25 mm breit, zwei geprägte Hütchen, Mittelloch Ø 4 mm).

![Schnitt durch die Aufnahme](bilder/schnitt_klingenaufnahme.png)

*Draufsicht und Schnitte, blau = Klinge.*

## Dateien

| Datei | Inhalt |
|---|---|
| `gift_wrap_cutter_blank_klingenaufnahme.3mf` | Unverzierte Version mit Aufnahme, Bambu-Projekt mit den Druckeinstellungen des Originals |
| `stl/gift_wrap_cutter_<variante>_klingenaufnahme.stl` | Verzierte Varianten (Gruss vom Krampus, Merry Christmas, Winter Wonderland, Wrap it Up) mit Aufnahme |
| `stl/klingenaufnahme_teil_verbreiterung.stl` | Korrektur-Teil: Wandstreifen, wird angefügt |
| `stl/klingenaufnahme_negativteil_ausschnitte.stl` | Korrektur-Negativteil: alte Zähne, Tasche, Mulden, Magnet- und Schraublöcher |
| `stl/klingenclip_{locker,std,fest}.stl` | Klingenclip für die Trapezklinge des Papierschneiders (siehe unten) |
| `werkzeuge/erzeuge_modell.py` | Erzeugt Klingenaufnahme und Varianten aus den Originalen in `originale/` (nicht eingecheckt) |
| `werkzeuge/erzeuge_klingenclip.py` | Erzeugt die drei Klingenclips |

Die beiden Korrektur-STLs liegen im Objekt-Koordinatensystem der Blank-3MF. In Bambu Studio: Rechtsklick auf das Objekt → *Teil hinzufügen → Laden* bzw. *Negativteil hinzufügen → Laden*. Die Varianten-STLs sind gegenüber dem Original nur verschoben; das Skript richtet sie automatisch aus und prüft die Lage des Blocks.

## Aufnahme

| Merkmal | Maß |
|---|---|
| Tasche für den flachen Teil | 25,4 mm breit, 0,5 mm tief, Wände hinten und seitlich |
| Biegekante der Klinge | 0,2 mm vor der Blockkante, darunter 45°-Schräge |
| Mulden für die Hütchen | Ø 6,6 × 1,6 mm, Abstand 14,5 mm |
| Schraubloch unter dem Mittelloch | Ø 2,6 × 12 mm für M3 selbstschneidend |
| Magnetlöcher | 2 × Ø 6,2 × 2,05 (Magnet 6 × 2) unter den Mulden, 1 × Ø 4,15 × 2,05 (Magnet 4 × 2) hinter dem Schraubloch |
| Verbreiterung des Blocks | +3,9 mm auf der Außenseite |

Befestigung: **M3 × 8–10 mm mit Unterlegscheibe** durch das Mittelloch (empfohlen), oder Magnete bündig einkleben. Die Hütchen in den Mulden nehmen die Abreißkraft in der Klingenebene auf, die Magnete halten nur gegen Abheben.

## Magnet-Abschätzung

| Größe | Wert |
|---|---|
| Kraft nach oben (Band von der Klinge abziehen) | ca. 2–3 N |
| 2 × 6 × 2 N35 mit ca. 0,5 mm Spalt am Hütchen | je ca. 2 N |
| 1 × 4 × 2 im direkten Kontakt | ca. 2 N |
| Summe | ca. 6 N, rund doppelte Reserve |
| Nur Reibung ohne Formschluss (μ ≈ 0,3) | ca. 2 N, reicht gegen 5–15 N Abreißkraft **nicht** |

Vorher prüfen, ob die Klinge überhaupt magnetisch ist; austenitischer Edelstahl haftet nicht.

## Klingenclip für den Papierschneider

Die Trapezklinge (Cuttermesser-Ersatzklinge) des Papierschneiders wird im Original mit zwei M3-Schrauben befestigt. Der Clip ersetzt sie: eine Klemmplatte, die auf dem Klingenrücken in der 3 mm tiefen Tasche liegt, mit zwei geschlitzten Federstiften, die durch die Kerben der Klinge in die vorhandenen Bohrungen (Ø 2,9 × 5 mm) gedrückt werden. Zum Lösen mit einem kleinen Schlitzschraubendreher an der Fase heraushebeln.

![Schnitt Klingenclip](bilder/schnitt_klingenclip.png)

| Datei | Stift-Ø | Wann |
|---|---|---|
| `klingenclip_std.stl` | 3,1 mm | zuerst probieren |
| `klingenclip_locker.stl` | 2,9 mm | wenn Std nicht hineingeht |
| `klingenclip_fest.stl` | 3,3 mm | wenn Std zu leicht herausfällt |

Platte 20,5 × 8,3 × 2,36 mm, Stifte 5,1 mm lang. Druck: Außenseite auf dem Bett, Stifte oben, keine Stützen; PETG, 0,12–0,16 mm Schicht, 100 % Infill.

## Offen

- Klingenmaße stammen aus dem Produktbild (Maßstab 25 mm Breite); Blechdicke (0,5 mm) und Hütchenhöhe (≤ 1,6 mm) geschätzt. Nach Lieferung nachmessen, Werte oben in `erzeuge_modell.py` anpassen und neu erzeugen.
- Nicht gedruckt erprobt.
