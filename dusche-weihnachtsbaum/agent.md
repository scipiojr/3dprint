# agent.md – Weihnachtsbaum-Duschkopf mit Schnellkupplung

Arbeitsanweisung und Projektstand für KI-Agenten. Sprache mit dem Nutzer: **Deutsch**.

## Arbeitsweise

- Projektordner: `dusche-weihnachtsbaum/` im Repository `scipiojr/3dprint` (Branch `main`). Andere Unterordner nicht anfassen.
- Commit-Messages auf Deutsch, Betreff im Imperativ (≤ 72 Zeichen), darunter kurz was und warum. Vor dem Push `git pull --rebase origin main`.
- Versionierung nur über Git, Dateinamen ohne Versionskennung.
- **Kein Netz des Duschkopfs (STL/3MF) einchecken:** Das Original (QuiqueCrimson, MakerWorld) steht unter der Standard Digital File License, das Repo ist öffentlich. Eingecheckt werden nur SCAD, Skripte und Bilder; das Modell erzeugt `werkzeuge/erzeuge_modell.py` aus der Original-3MF.
- Nach Geometrieänderungen beide Varianten erzeugen (mit und ohne `--geschenke`) und Bilder neu erzeugen (`werkzeuge/bilder.py <ausgabe> bilder`, `stecker.png` mit `xvfb-run openscad --render -o bilder/stecker.png --imgsize=900,600 --camera=0,0,12,60,0,30,90 --colorscheme=Tomorrow --viewall --autocenter schnellkupplung_stecker.scad`).

## Ziel

Der 1/2"-Gewindezapfen des Weihnachtsbaum-Duschkopfs wird durch den Stecker der Hansgrohe-Schnellkupplung 28346000 ersetzt. Vorlage für den Stecker ist der vorhandene Adapter `hansgrohe_shower_quick_connect_adapter.scad` des Nutzers (Gewindebuchse + Stecker).

## Entscheidungen

- Drucker: **Anycubic mit ACE (4 Filamente)**, Anycubic Slicer Next (Orca-basiert). Die 3MF hat Bambu/Orca-Format (Bauteile in model_settings.config, Bemalung als paint_color), aber kein project_settings.config. Die Bambu-Profile des Originals passen nicht.
- Filamente: 1 Grün, 2 Rot, 3 Gold, 4 Weiß. Die Bemalung im Original nutzt die Bambu-Slots 4 (Gold), 5 (Rot) und 6 (Grün). `umnummerieren()` schreibt die paint_color-Bäume um. Kontrolle mit Zählung der Zustände: 2 → 27934, 3 → 50640 Teil-Dreiecke.
- Schnitt bei x = −97,5 (Original-Netzkoordinaten), Achse y = 0, z = −0,625. Ergebnis wird um den Ursprung zentriert (Verschiebung x + 6,35).
- Steckergeometrie nach Messwerten des Nutzers (12.11.2026), Profil im Kopf von `schnellkupplung_stecker.scad`. Die frühere Geometrie aus dem Adapter hielt in der Kupplung nicht (O-Ring-Nut 1 mm zu flach).
- Griff rund: ø 21,25, bis an den Hals (x = −15), **ohne Fase** zum Baum (Wunsch des Nutzers). Stirnkante am Stecker 1 mm gefast (`FASE_GRIFF`). Unten bei z = −10,625 abgeflacht (7,2 mm). Die Bohrung ø 10 ist um 0,37° gegen die Originalbohrung verdreht, damit keine Ecken zusammenfallen.
- Geschenke:
  - Je Seite **ein quadratischer** Karton 26 × 26, Baum-Material, angebunden an Fußrand und Griffmantel.
  - Oberseite folgt der Wölbung des Baumfußes (`woelbung()`: Strahlen von oben bei x = −2). Kanten gefast (`FASE_OBEN`, `FASE_ECKE`, `FASE_BETT`). Das linke Geschenk ist das gespiegelte rechte.
  - Zwischen Geschenk und Hals bleibt ein Spalt von etwa 2–3 mm (Hals schmaler als Griff). Bisher nicht beanstandet.
  - **Farbe nur aufgebracht**, wie die übrige Deko: Die oberste Haut von 0,8 mm (`haut_oben`) wird je nach 2D-Fläche zum Bauteil Weiß oder Rot. Keine frei stehenden Schleifen (der Nutzer fand sie instabil), keine Farbe über die volle Höhe (zu viele Farbwechsel).
  - Volumenlose Splitter entfernt `saeubern()`.
- Innenraum (4. Runde): Der Slicer wollte in der Bohrung und in der Kammer Stützen setzen. Bohrung = Tropfen (`bohrung_dach()`, 40° im Griff; im SCAD `dach_winkel` 35° im Stecker), von x = −94,5 bis 9. Kammer des Originals unverändert (29 Pfosten ø 1,5, alle bis ins Dach, max. Abstand 4,8 mm); stattdessen `kammer_blocker()` als Bauteil mit `subtype="support_blocker"` in der 3MF (nicht in den STLs; bei Zentrierung ausgenommen, in `bilder.py` ausgeblendet). Analyse: lagenweise Überhangprüfung (Schicht für Schicht, Versatz 0,2/tan 30°). Wurde nicht im echten Anycubic Slicer geprüft.
- Düsen in Geschenken (5. Runde, Nutzerwunsch): `geschenk_hohlraum()`/`geschenk_blocker()`, Parameter `WAND_G, DACH_G, DUESEN_X/Y, PFOSTEN_X/Y, KANAL_X`. Geprüft: Düsen durchgängig, Kanal frei. Geschenke sind jetzt wasserführend (frühere Vorgabe „nicht Teil des Wassersystems“ ersetzt). Durchflussrechnung im README.
- Stecker neu vermessen (ed41b63): O-Ring-Nut Ø 11,3 → Tropfen im SCAD bei `dach_kappe` = 4,45 gekappt (Wand 1,2 mm). `Stuetzen-Blocker Bohrung` (Ø 7,6 im Stecker, 9,6 im Griff) in der 3MF.
- Düsen (12.11.2026): `--duesen-d=` (Standard 2,0 mm) bohrt die 44 Baum-Düsen auf (`baum_duesen()`, `duesen_aufbohren()`), setzt die Geschenk-Düsen (`DUESE_D`), Pfosten bleiben `PFOSTEN_D` = 1,5. Mit der Original-3MF geprüft: 44 Düsen, bei ø 2,0 sind 36 voll aufgebohrt, 8 durch Platz begrenzt (`duesen_freiraum()`), Teile dicht. Bilder (`bilder.py`) noch nicht neu erzeugt. Die Teile der Geschenk-Variante sind einzeln nicht dicht (Farbaufteilung), das war schon vorher so.
- Bemalung (paint_color) wird über `face_id` von manifold3d auf die Dreiecke des Ergebnisses übertragen.

## Offen

- Der Nutzer sollte bestätigen, dass Anycubic Slicer Next den Blocker aus der 3MF übernimmt (sonst manuell setzen, Maße im README) und dass in der Kammer keine Stützen mehr erscheinen. Falls doch Stützen erscheinen, Screenshot anfordern: dann Pfostenraster/Decke gezielt ändern.
- Brücke unter dem Hals (x = −8,5 … 3, z = −10,6 … −8) und der schwebende Stecker brauchen weiterhin (außen liegende) Stützen; Hals nach unten bis zum Bett füllen wäre möglich, wurde nicht gemacht.

- Nicht geprüft, ob Anycubic Slicer Next Bauteil-Filamente und Bemalung aus der 3MF übernimmt. Andernfalls im Slicer zuweisen bzw. die STLs nutzen.

- Nicht gedruckt erprobt. Liegender Druck von O-Ring- und Rastnut könnte nacharbeiten erfordern; Alternative wäre ein separat stehend gedruckter Stecker zum Einkleben.

## 15.12.2026: Farben als Bauteile

- Nutzerwunsch: Stern und Geschenke auch von unten färben, ohne dass das Füllwerkzeug die ganze Baumunterseite erfasst; danach auch Kugeln trennen, feine weiße Linien am unteren Rand jeder Tannenebene, Schleifen leicht erhaben mit weichen Kanten (Verletzungsgefahr vermeiden).
- Umsetzung in `main()`: `stern_bereich()`, `KUGELN`/`kugel_bereich()`, `linien()`, `schleifen_relief()`. Bauteile: Baum (1), Stern (3), Kugeln rot (2), Kugeln gold (3), Linien (4), Geschenke (4, ganzer Karton), Schleifen (2). Die Bemalung (paint_color) wird nicht mehr geschrieben; `umnummerieren()`/Teil-Bemalung sind noch im Code, aber ungenutzt.
- manifold3d 4.0: `decompose()` liefert leere Splitter und braucht bei vielen Splittern GB-weise Speicher (OOM). `stuecke()`/`saeubern()` arbeiten daher über trimesh-Komponenten (`_koerper()`). Abzüge für den Baum werden Schritt für Schritt ausgewertet. Relief nur im Geschenkbereich gerechnet (Speicher).
- Halsschnitt bei `X_HALS + 0.1` (vorher genau X_HALS → 12 nicht-mannigfaltige Kanten, Punktberührung Schnittebene/Zylinder/Halsflanke).
- Geprüft: alle STLs dicht, Baum einteilig, Kugeln 4 + 5 Körper, Düsen und Wasserweg frei. Nicht im Slicer geprüft.
- Kopf vergrößert (Nutzer: „Kopf, nicht Griff, ca. 3 cm in x/y größer“): `KOPF_S = 1.3`, `kopf_skalieren()` skaliert den Baum ab `X_FUSS` (-3,5) in x/y, Hals davor bleibt (0,5 mm Überlappung in den Fußrand). `konstanten_skalieren()` rechnet X_DECKEL, X_PROFIL, X_BOHR_ENDE, LINIEN_X, KUGELN (Kugeln → Ellipsoide s,s,1), DUESE_D_ORIGINAL, Geschenkmaße/-raster, Schleife und die Sternfläche um. Linie Ebene 1 spart |y| < 8 aus (Bohrung). Kugeln haben Vorrang vor Schleife/Karton (Schleife reicht bis an eine Kugel). Ergebnis 278,5 × 110,5 mm, passt nur 45° gedreht auf 250er-Bett (205 × 205).
- Bänder rundum (`baender_rundum()`, Schicht `BAND_T` = 0,8 über Erosion des vollen Kartons per 6 Achsverschiebungen), Teil von `Schleifen`. Objekteinstellungen `OBJEKT_EINSTELLUNGEN` (Stützen tree/auto, nur Bett, 30°, Stützen-Filament 1, flush_into_infill/support an) werden als `<metadata key=… value=…>` ins Objekt von model_settings.config geschrieben (Format wie Bambu, Werte aus project_settings des Originals). `stuetz_verstaerker()` als `support_enforcer`. Nicht im Anycubic Slicer geprüft, ob er die Objekt-Metadaten übernimmt.
- Vereinfachung: `VEREINFACHUNG` = 0,01 (`Manifold.simplify`) auf das geladene Original und jedes Farbteil; Kugeln 32 Segmente, `SCHLEIFE_STUFEN` = 2. Grund: Kobra S1 hing sich auf (Ursache nicht bestätigt; Nutzer nach Fehlercode/Stelle fragen, falls es wieder passiert). Abweichung zur Vorversion gemessen: 99 % < 0,005 mm, max 0,15 mm an der Schleifenkante.
- 16.12.2026: `zusatz_pfosten()` nach `duesen_aufbohren()` (Greedy: schlechtester Deckenpunkt -> Pfosten in ≤2,5 mm, Düsenabstand ≥2,2, Wand ≥2,5, Bohrungsmündung |y|<6 & 9 mm frei; Höhe per Strahl bis Decke+0,6, max. Oberseite-0,5). Objekteinstellungen + top_shell_layers 6, top_shell_thickness 1.6, sparse_infill_density 20%. Farbwechsel-Rechnung (0,28 mm, Geschenke): jetzt 212; Stern/Geschenke/Bänder nur oben 168; + ohne Linien 134; + Kugeln alle rot 96. Nur-Haut-Färben (nicht massiv) spart 0, weil Seitenwände in jeder Lage sichtbar sind. Drucker-Abbrüche 15.12. waren Gerät (10409/11504 beim Wechsel).
