# Rocher-Anhänger mit Aufhänge-Öse

Weihnachtsbaum-, Schneeflocken- und Rentier-Anhänger mit Loch für eine Ferrero-Rocher-Kugel („sweetcase“-Modelle), ergänzt um eine Öse zum Aufhängen mit einer Schnur. Ausgelegt für etwa 30 g Gesamtgewicht.

![Übersicht](bilder/uebersicht.png)

## Dateien

| Datei | Original | Öse | Maße B × H × T |
|---|---|---|---|
| `stl/weihnachtsbaum_1.stl` | sweetcase-christmas-tree-rocher-001 | auf der Spitze | 56,0 × 79,2 × 15 mm |
| `stl/weihnachtsbaum_2.stl` | sweetcase-christmas-tree-rocher-002 | über dem Stern | 56,0 × 89,8 × 15 mm |
| `stl/schneeflocke_1.stl` | sweetcase-snowflakes-001-rocher | zwischen zwei Zacken | 79,3 × 69,3 × 15 mm |
| `stl/schneeflocke_2.stl` | sweetcase-snowflakes-002-rocher | zwischen zwei Zacken | 75,4 × 70,4 × 15 mm |
| `stl/schneeflocke_3.stl` | sweetcase-snowflakes-003-rocher | zwischen zwei Zacken | 81,1 × 72,0 × 15 mm |
| `stl/rentier.stl` | Model_Rocher_Rentier | zwischen den Geweihen | 77,3 × 85,4 × 16 mm |
| `werkzeuge/erzeuge_modell.py` | | erzeugt `stl/` aus `originale/` | |
| `werkzeuge/bilder.py` | | erzeugt `bilder/uebersicht.png` | |

Die Originale liegen nicht im Repository (fremde Modelle, Lizenz unklar). Zum Neuerzeugen die Original-STLs unter den Namen aus der Tabelle in `originale/` ablegen (`originale/weihnachtsbaum_1.stl` usw.):

```sh
python3 werkzeuge/erzeuge_modell.py            # alle sechs
python3 werkzeuge/erzeuge_modell.py rentier    # nur eines
python3 werkzeuge/bilder.py
```

Benötigt: Python mit `numpy trimesh manifold3d shapely` (für das Bild zusätzlich `matplotlib`).

## Öse

- Außen Ø 13 mm, Loch Ø 5,5 mm, beide Lochkanten 0,8 mm angefast (schont die Schnur, gleicht den Elefantenfuß aus).
- Über die volle Modellhöhe (15 bzw. 16 mm) und genau über dem Schwerpunkt: Der Anhänger hängt gerade. Bei den Bäumen liegt die Spitze etwa 1 mm neben dem Schwerpunkt, das sind gut 1° Neigung.
- Flach liegend ohne Stützen druckbar. Die Schichten liegen in Zugrichtung, der kleinste tragende Querschnitt ist rund 3 × 15 mm. Für 30 g reicht das um ein Vielfaches.
- Zusatzmaterial 1,5 bis 2,5 cm³ (etwa 2–3 g PLA).

**Weihnachtsbäume:** Ring auf der höchsten Spitze, mit einem kegeligen Hals 5 mm ins Modell hinein.

**Rentier:** Am Geweih würde der Anhänger rund 28 mm neben dem Schwerpunkt hängen und deutlich kippen. Deshalb sitzt die Öse in der V-Lücke zwischen den inneren Sprossen, mit Hals zur Stirn. Abstand zu den Sprossen etwa 4 mm, am Hals etwa 1,5 mm.

**Schneeflocken:** Die Flocken sind gegenüber dem Original um 30° gedreht, damit oben zwei Zacken nach links und rechts zeigen. Die Öse sitzt mittig dazwischen und ist mit beiden Zacken verschmolzen; Spalte unter 3 mm (Radius 1,5) werden zugefüllt. Die Lücke ist unten zu schmal für einen freistehenden Ring.

## Druck

- Flach auf dem Bett liegend, keine Stützen.
- 3 Wandlinien machen die Öse besonders robust; Infill beliebig.
- Nicht gedruckt erprobt.
