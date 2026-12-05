# agent.md – Rocher-Anhänger mit Aufhänge-Öse

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**.

## Arbeitsweise

- Projektordner: `rocher-anhaenger/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Unterordner nicht anfassen.
- Commit-Messages auf Deutsch, Betreff im Imperativ (≤ 72 Zeichen), darunter kurz was und warum. Vor dem Push `git pull --rebase origin main`.
- Versionierung nur über Git, Dateinamen ohne Versionskennung.
- `originale/` ist per `.gitignore` ausgeschlossen (fremde Modelle, Lizenz unklar). Die Ergebnis-STLs in `stl/` werden eingecheckt.
- Nach jeder Änderung `python3 werkzeuge/erzeuge_modell.py` und `python3 werkzeuge/bilder.py` ausführen, beides committen, Maße in der README-Tabelle nachziehen.

## Ziel

Fertige Rocher-Halter (flach, 15–16 mm dick, Durchgangsloch für die Kugel) zum Aufhängen an einer Schnur, ca. 30 g. Öse stabil, ohne Stützen druckbar, Anhänger soll gerade hängen.

## Entscheidungen

- Öse über die volle Modellhöhe statt flacher Lasche: Schwerpunkt liegt in der Mitte der Dicke, eine Lasche auf dem Bett (z. B. 5 mm) ließe den Anhänger ca. 6° kippen. Flache Variante wurde dem Nutzer als Option genannt, nicht gewünscht.
- Ø 13 / Loch Ø 5,5 mm, Fase 0,8 mm an beiden Lochkanten.
- Bäume: Ring auf der höchsten Spitze (Mittel der Vertices im obersten 0,5 mm), Hals als Hülle zu Kreis r 2,5 mm 5 mm unter der Spitze.
- Rentier: Nutzer wünschte zwischen den Geweihen oder an einem Geweih. Am Geweih 28 mm Versatz zum Schwerpunkt → zwischen den Geweihen, auf der Schwerpunktachse, Ring 11 mm über der Stirn, Hals r 3 mm.
- Schneeflocken: zuerst auf den oberen Zacken gesetzt; Nutzer wollte sie danach **zwischen zwei Zacken** (wie beim Rentier). Dafür Drehung um 30° um den Schwerpunkt. Ring so tief wie möglich mit 2,2 mm Wand um das Loch, dann mit den Zacken verschmolzen (morphologisches Schließen r 1,5 mm im Umkreis R+3 mm). Ein langer Hals bis zum Rocher-Ring wurde verworfen: er stieß in Seitenäste und ins Rocher-Loch.
- Booleans über `trimesh.boolean` mit Engine manifold; das Skript prüft `is_watertight` und `body_count == 1`.

## Offen

- Nicht gedruckt erprobt.
