# agent.md – Geschenkpapier-Schneider mit Metallklinge am Klebeband-Block

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**.

## Arbeitsweise

- Projektordner: `geschenkpapier-schneider/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Unterordner nicht anfassen.
- Commit-Messages auf Deutsch, Betreff im Imperativ (≤ 72 Zeichen), darunter kurz was und warum. Vor dem Push `git pull --rebase origin main`.
- `originale/` ist per `.gitignore` ausgeschlossen (fremdes Modell). Benötigt: `Gift+Wrap+Cutter+Deluxe+(Blank).3mf` und die Varianten-STLs `Gift+Wrap+Cutter+(<Name>).stl`. Ergebnis-STLs in `stl/` und die Blank-3MF werden eingecheckt.
- Nach jeder Änderung `python werkzeuge/erzeuge_modell.py` ausführen (trimesh, manifold3d, numpy) und die README-Tabelle nachziehen.

## Ziel

Die gedruckten Abreißzähne (12 Zähne, Raster 2 mm, nur ca. 0,5 mm hoch) an der Oberkante des Klebeband-Blocks durch eine gekaufte Abrollerklinge ersetzen, auswechselbar, wahlweise geschraubt oder mit Magneten.

## Entscheidungen

- Koordinaten = Objektkoordinaten der Blank-3MF. Block: x −15,6…4,5, y 22,1…45,5, Oberseite z = 26,65; Zähne lagen an der Kante x = 4,5 / z = 26,65.
- Klinge liegt flach auf der Blockoberseite, Zahnleiste steht über die Vorderkante. Block um 3,9 mm in +y verbreitert, damit die 25-mm-Klinge Seitenwände hat.
- Erste Fassung (flache Platte ohne Löcher, Eckanschlag vorn, 2 × Ø 8 Magnete, Klemmleiste mit 2 Schrauben) verworfen, als das Produktbild Hütchen und Mittelloch zeigte.
- Magnetrechnung: ohne Formschluss reicht Reibung nicht (≈ 2 N gegen 5–15 N Abreißkraft). Formschluss über die Hütchen in Mulden, Magnete nur gegen Abheben.
- Vorhandene Magnete des Nutzers: 3 × 2, 4 × 2, 6 × 2 (N35), 8 × 1 selbstklebend, 10 × 2, 15 × 3. Gewählt 6 × 2 unter den Mulden + 4 × 2 hinter der Schraube; 15 × 3 ist breiter als der flache Teil.
- Varianten sind gegenüber dem Blank nur verschoben (Abweichung ≤ 0,001 mm). Das Skript nimmt den Versatz aus den Bounding-Box-Mitten und prüft ihn an den Blockecken. Keine Verzierung liegt näher als 3,1 mm an der Änderung.
- Wrap it Up hat schon im Original nicht-mannigfaltige Kanten (398, nach Boolean 271); Bambu repariert beim Laden.

## Klingenclip (Papierschneider)

- Trapezklinge sitzt in einer 3 mm tiefen Tasche in der Fläche y = −52,51, Boden y = −49,49; zwei Bohrungen Ø 2,9 × 5 mm bei (x, z) = (−40,55 | −61,9) und (−35,55 | −65,9), 3,0 mm über der Unterkante der Tasche = Klingenrücken. Beschreibung des Originals nennt „3x4-6mm screws“, also M3 (der Nutzer sprach von M4).
- Statt Schrauben: Platte 2,36 mm auf dem Klingenrücken (sitzt auf der 0,6-mm-Klinge, außen ~bündig), geschlitzte Stifte (Schlitz 0,8 × 3,6 mm, Spitze gefast). Drei Ø-Varianten wegen Drucktoleranz. Lokales Koordinatensystem (t, v, s) ist gegenüber dem Modell gespiegelt; das Skript dreht in eine echte Bewegung um.
- Kollisionsprüfung: Überschneidung mit dem Griff nur in den Bohrungen (gewollte Klemmung).

## Offen

- Echte Klinge nachmessen: Blechdicke, Hütchenhöhe und -abstand, Lage des Mittellochs, Richtung der Abkantung.
- Nicht gedruckt erprobt; Bambu-CLI-Slice scheitert schon am unveränderten Original („Invalid parameter value(s)“), daher keine Slicer-Prüfung.
