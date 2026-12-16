# Weihnachtsbaum-Duschkopf mit Hansgrohe-Schnellkupplung

Der „Xmas tree shower head“ von QuiqueCrimson (MakerWorld, Profil „Decorated“) hat am Griffende einen 1/2"-Außengewindezapfen für den Duschschlauch. In dieser Version ist der Zapfen durch den Stecker der **Hansgrohe-Schnellkupplung (Quick Connect 28346000)** ersetzt, und der eckige Griff ist rund. Der Duschkopf klickt damit direkt in die Kupplung am Schlauch, ohne Zwischenadapter. Gedruckt wird auf einem **Anycubic mit ACE (4 Farben)**.

**Kopf vergrößert (15.12.2026):** Der Baum ist in x/y um den Faktor 1,3 größer als im Original (`KOPF_S`, Aufruf `--kopf=1.3`; `--kopf=1` ergibt die Originalgröße). Vergrößert wird ab der Unterkante des Fußrands, Griff, Hals und Stecker bleiben gleich, die Höhe (21,25 mm) auch. Der Baum wird dadurch etwa 35 mm länger und 25 mm breiter. Kugeln, Linien, Stern, Geschenke (Karton 33,8 mm, Bänder, Schleife, Düsenraster, Zulauf) und das Ende der Bohrung wachsen mit. Die Düsen im Baum werden mit vergrößert (ø 1,5 → 1,95) und dann auf ø 2,0 aufgebohrt.

Es gibt zwei Varianten:

- **Standard:** runder Griff, Schnellkupplung.
- **Mit Geschenken:** zusätzlich links und rechts ein quadratisches Geschenk unter dem Baum: weißer Karton, rote Bänder und eine rote Schleife, die auf dem Baum liegt. Bänder und Schleife stehen leicht erhaben.

**Alle Farben sind eigene Bauteile** (seit 15.12.2026): Baum, Stern, Kugeln rot, Kugeln gold, weiße Linien auf den Rändern der Tannenebenen, Geschenke und Schleifen. Im Slicer bekommt jedes Bauteil sein Filament und lässt sich komplett umfärben, auch Unterseite und Seiten. Malen mit dem Pinsel oder Füllwerkzeug bleibt an der Bauteilgrenze stehen und erfasst nicht mehr die ganze Unterseite des Baums.

![Übersicht](bilder/uebersicht.png)

![Mit Geschenken](bilder/geschenke.png)

| Geschenke unter dem Baum (von oben) | Längsschnitt am Griffende |
|---|---|
| ![Draufsicht Geschenke](bilder/geschenke_draufsicht.png) | ![Schnitt](bilder/schnitt.png) |

Unterseite (Stern und Geschenke ganz in ihrer Farbe):

![Unterseite](bilder/unterseite.png)

Stecker aus `schnellkupplung_stecker.scad`:

![Stecker](bilder/stecker.png)

Eine Variante mit LED-Stern und Wasserturbine im Griff ist in Planung: [`../dusche-weihnachtsbaum-led`](../dusche-weihnachtsbaum-led).

## Fertige Modelle

In [`modelle/`](modelle/) liegen die fertigen Dateien (runder Griff, Schnellkupplung, Düsen ø 2,0 mm, Farben als Bauteile, Stand 15.12.2026). Der Nutzer hat die Erlaubnis zum Einchecken. Die Dateien sind nicht im echten Slicer geprüft.

| Datei | Inhalt |
|---|---|
| `standard_runder_griff.stl` / `.3mf` | Baum ohne Geschenke. 3MF: Bauteile je Farbe und Stützen-Blocker; STL: alles in einem Stück, einfarbig |
| `geschenke_runder_griff_komplett.stl` / `.3mf` | Baum mit Geschenken und Schleifen, ebenso |

## Dateien

| Datei | Inhalt |
|---|---|
| `schnellkupplung_stecker.scad` | Stecker der Schnellkupplung. Profil nach den Messwerten des Nutzers am Original (12.11.2026, Rastnut, Bund, Backentaschen, Ring, O-Ring-Nut 11,3, Länge 30,4; Bohrung ø 7,94), ohne Gewindebuchse; 3 mm Überlappung in den Griff. |
| `werkzeuge/erzeuge_modell.py` | Baut aus der Original-3MF den runden Griff mit Stecker, optional die Geschenke, und schreibt STL und 3MF (Bambu/Orca-Format, öffnet Anycubic Slicer Next). Jede Farbe ist ein eigenes Bauteil (keine Bemalung mehr). STLs je Bauteil und `*_komplett.stl` in einem Stück. |
| `werkzeuge/bilder.py` | Erzeugt die Bilder in `bilder/` (außer `stecker.png`, das kommt direkt aus OpenSCAD). |

**Das Netz des Duschkopfs ist nicht eingecheckt.** Das Original steht unter der *Standard Digital File License* von MakerWorld, die das Weitergeben der Datei und abgeleiteter Dateien nicht erlaubt; das Repository ist öffentlich. Das fertige Modell entsteht lokal aus der heruntergeladenen Original-3MF:

```sh
python3 werkzeuge/erzeuge_modell.py DuchaArbolBolas.3mf ausgabe/              # Standard
python3 werkzeuge/erzeuge_modell.py DuchaArbolBolas.3mf ausgabe/ --geschenke  # mit Geschenken
# je Bauteil eine STL, dazu *_komplett.stl (alles in einem Stück, geschlossen)
python3 werkzeuge/bilder.py ausgabe/ bilder/                                  # braucht beide 3MFs, zeigt die Druckfarben
```

Benötigt: OpenSCAD (getestet 2021.01), Python mit `numpy trimesh manifold3d lxml shapely` (für die Bilder zusätzlich `matplotlib`). Läuft mit manifold3d 3.x und 4.0; die Geschenk-Variante braucht etwa 1–2 GB Speicher.

## Umbau

**Schnellkupplung**
- Der Gewindezapfen (ø ≈ 19,3, 15 mm) fällt weg. Der Stecker beginnt mit der Rastnut direkt an der Stirnfläche des Griffs, genau wie im Adapter über der Gewindebuchse.
- Griffachse: y = 0, z = −0,625 mm in Original-Koordinaten (Mitte des alten 20-mm-Griffs, gemessen an Außenkontur und Bohrung).

**Runder Griff**
- Statt 20 × 20 mm eckig jetzt ein Zylinder mit ø 21,25 mm von der Stirnfläche bis an den Hals (x = −97,5 … −15). Er endet stumpf, die Fase des Originals zum Baum hin entfällt. Die Außenkante der Stirnfläche am Stecker ist 1 mm gefast, die Anlagefläche bleibt also bis ø 19,25 eben.
- Unten ist der Griff auf Bettniveau abgeflacht, die Fläche ist 7,2 mm breit. Oben endet er bei z = 10,0, also unter der Oberkante des Baums.
- Die ø-21,25-Stirnfläche entspricht der ø-21-Schulter des Adapters, an der die Kupplung anliegt.
- Wasserweg: Stecker ø 7,94 → Griffbohrung ø 10 → Hals ø 10 → Duschkopf. Durchgehend geprüft (Strahl entlang der Achse). Die Bohrung ist als **Tropfen** ausgeführt (siehe Innenraum).

**Geschenke** (`KANTE`, `Y_INNEN`, `X_DECKEL`, `schleife()` in `erzeuge_modell.py`)
- Je Seite ein Karton mit 26 × 26 mm Grundfläche, aus Baum-Material.
- **Oberseite gewölbt wie der Baum:** Die Höhe folgt der Wölbung des Baumfußes. Sie wird bei x = −2 abgetastet: am Griff etwa 20 mm über dem Bett, außen bei |y| ≈ 35 nur noch etwa 10,5 mm. Der Übergang zum Baum ist dadurch bündig.
- **Kanten gefast,** damit sich niemand verletzt:
  - Oberseite zu den Außenseiten 1,2 mm.
  - Senkrechte Außenecke 2 mm.
  - Unterkanten am Bett 0,6 mm.
- Halt:
  - Die Deckelseite reicht über die ganze Kartonbreite 1 mm in den vollen Fußrand des Baums (Unterseite x = −3,5; der Hohlraum beginnt erst bei x = +1,75).
  - Die Innenseite liegt 1 mm tief am Griffmantel an, über die ganze Kartonlänge.
  - Es gibt keine frei stehenden Teile.
- Farben (seit 15.12.2026):
  - Karton: der ganze Karton ist das Bauteil `Geschenke` (weiß), auch Seiten, Unterseite und Düsenplatte. Die Grenze zum Baum ist die Oberfläche von Griff und Fußrand.
  - Band über Kreuz (3,2 mm × Kopffaktor breit) und Schleife: Bauteil `Schleifen` (rot). **Die Bänder laufen rundum** (seit 15.12.2026): über die Stirnseite, beide Seitenflächen und die Unterseite, jeweils in den äußeren 0,8 mm (`BAND_T`, `baender_rundum()`; an der Unterseite also rote Streifen in den ersten 4 Lagen). Die obersten 0,8 mm unter dem Band plus eine **leicht erhabene Auflage von 0,5 mm**. Die Kante ist als Viertelkreis gerundet (Radius 0,5, 5 Stufen à 0,1 mm), damit nichts scharf ist (`SCHLEIFE_H`, `SCHLEIFE_STUFEN`, `schleifen_relief()`). Gemessen: Band etwa 0,4–0,5 mm über der Kartonoberseite.
  - Der Knoten sitzt an der Deckelkante, die zwei Schlaufen liegen auf dem untersten Ast. Weil der Ast schräg abfällt, liegt das Rot der Schleife über etwa z = 0 … 10.
- **Duschdüsen in den Geschenken** (`geschenk_hohlraum()`): Jeder Karton hat wie der Baum eine Kammer mit Düsenplatte (12 Düsen ø 1,5, Raster 5,5 mm) und 6 Pfosten ø 1,5. Die Decke folgt der Wölbung, 2,6 mm unter der Oberseite. Der Zulauf ist ein ø-5-Kanal in Tropfenform quer aus der Griffbohrung bei x = −20,5, also ohne Stützen druckbar. Ein zweiter Stützen-Blocker (`Stuetzen-Blocker Geschenke`) liegt über den Kammern.
- **Düsendurchmesser als Parameter (12.11.2026):** `erzeuge_modell.py ... --duesen-d=2.0` (Standard **2,0 mm**). Die 44 Düsen im Baum (Original ø 1,5) werden in der Düsenplatte aufgebohrt, die Düsen der Geschenke entstehen mit diesem Durchmesser (Pfosten bleiben ø 1,5). `--duesen-d=1.5` lässt den Baum wie im Original. Erlaubt sind 1,5 bis 3,0 mm, das Skript bricht ab, wenn der Steg zwischen zwei Düsen unter 1 mm fällt. Grund: Der Nutzer fand die Strahlen bei 14 l/min fast schmerzhaft hart. Gemessener Durchfluss (je ein Versuch): alter Kopf 4,6 l/min, Schlauch ohne Kopf 14,6, Baum ohne Geschenke 14,2 l/min. Strahlgeschwindigkeit bei 14,2 l/min (Näherung): ø 1,5 ≈ 4,3 m/s, ø 2,0 ≈ 2,5 m/s, ø 2,5 ≈ 1,6 m/s. **Mit der echten Original-3MF geprüft (12.11.2026):** 44 Düsen gefunden (x = 3 … 83), kleinster Steg bei ø 2,0 mm 7,4 mm, Ergebnis dicht. Bei ø 2,0 werden **36 Düsen** voll aufgebohrt. **8 Düsen** sitzen dicht an der Kammerwand und bleiben kleiner (6 × ø 1,5, 2 × ø 1,87), sonst würden sie die Wand anschneiden. Das Skript berechnet den Platz je Düse selbst (`duesen_freiraum()`).
- **Durchfluss** (Näherung, Düsenkoeffizient 0,7, Rechnung für ø 1,5 und 8 l/min): Düsenfläche Baum 77,8 mm² (44 Düsen) + Geschenke 42,4 mm² (24 Düsen) = 120 mm². Bei 8 l/min strömt das Wasser mit 1,1 m/s aus den Düsen, der Druckabfall an den Düsen beträgt nur 0,013 bar. Aufteilung nach Fläche: Baum 65 %, je Geschenk 17 %. Rechnerische Düsenkapazität bei 4 bar: 143 l/min, die Düsen drosseln also nichts. Engste Stelle ist die Steckerbohrung (50,9 mm², bei 8 l/min 2,6 m/s). Kammervolumen: Baum 22,9 cm³, beide Geschenke zusammen 11,9 cm³ (inkl. Düsen und Kanal).

**Innenraum (ohne Stützen druckbar)**

![Innenraum](bilder/innenraum.png)

Der Baum liegt beim Drucken flach. Im Inneren gibt es zwei Stellen, an denen ein Slicer mit automatischen Stützen Überhänge findet. Dort wären Stützen nicht mehr zu entfernen. Gemessen wurde lagenweise (Schwelle 30°, 0,2 mm Lagen).

- **Bohrung in Stecker, Griff und Hals:** Eine liegende runde Bohrung hat eine Decke, die oben flach ausläuft. Der Slicer wollte darin über die ganze Länge Stützen setzen. Jetzt ist die Bohrung ein **Tropfen**: Kreis plus Dach, dessen Flanken den Kreis tangential berühren, im Griff mit 40°, im Stecker mit 35° (`DACH_WINKEL` bzw. `dach_winkel` im SCAD). Im Stecker ist die Spitze bei r = 4,45 flach gekappt (`dach_kappe`), weil die neu vermessene O-Ring-Nut (Ø 11,3) sonst nur 0,8 mm Wand ließe; so bleiben 1,2 mm, oben eine 1 mm breite Brücke. Ein dritter Stützen-Blocker (`Stuetzen-Blocker Bohrung`) liegt in der ganzen Bohrung. Damit gibt es über der Achse keine Überhänge mehr. Der Querschnitt wächst von 78,5 auf 82 mm² (Griff) bzw. von 49,5 auf 50,9 mm² (Stecker). Die Tropfenform reicht vom Steckerschaft (x = −94,5) bis zur Kammer (x = 9).
- **Kammer im Baum:** Die Decke ist beim Original parallel zur Außenhaut gewölbt und nur etwa 9° geneigt, am Scheitel waagrecht. Das ist für den Slicer ein Überhang, auch wenn der Entwurf bewusst ohne Stützen auskommt: 29 Pfosten (ø 1,5, Raster 8 × 10 mm, versetzt) tragen die Decke. Alle Pfosten reichen bis ins Dach, der größte Abstand eines Deckenpunkts zum nächsten Pfosten oder zur Wand ist 4,8 mm (Brücken bis etwa 10 mm). Die Kammer ist also konstruktiv in Ordnung und wurde **nicht verändert**. Neu ist ein **Stützen-Blocker** als eigenes Bauteil in der 3MF (`Stuetzen-Blocker Kammer`, Untertyp `support_blocker`, Grundfläche der Kammer von der Düsenplatte bis über die Decke). Der Slicer setzt dort keine Stützen, alle Überhänge der Kammer liegen innerhalb des Blockers (geprüft). Der Blocker wird nicht gedruckt und steckt nicht in den STLs.
- Übrig bleiben außen liegende Überhänge, die sich entfernen lassen: der Stecker (Achse 10 mm über dem Bett) und die 11,5 mm lange Brücke unter dem Hals (Unterseite z = −8, 2,6 mm über dem Bett).

**Farben als Bauteile** (15.12.2026)

Die Bemalung (paint_color) des Originals wird nicht mehr verwendet. Jede Farbe ist ein eigenes Bauteil im selben Objekt, mit eigenem Filament:

| Bauteil | Filament | Geometrie |
|---|---|---|
| Baum | 1 Grün | Baum, Griff, Stecker, Kammern |
| Stern | 3 Gold | die ganze 5-mm-Sternplatte an der Spitze, vom Bett bis oben (Umriss bei z = −5,9 abgenommen) |
| Kugeln rot | 2 Rot | 4 Kugelkappen (r ≈ 2,5) |
| Kugeln gold | 3 Gold | 5 Kugelkappen |
| Linien | 4 Weiß | 1,2 mm breite, 0,6 mm tiefe Linie auf dem Randwulst jeder Tannenebene (Mitte im Original x = −1, 29, 59, mit dem Kopf umgerechnet), über die ganze Breite |
| Geschenke | 4 Weiß | beide Kartons ganz (nur Geschenk-Variante) |
| Schleifen | 2 Rot | Bänder und Schleifen, leicht erhaben (nur Geschenk-Variante) |

- Kugeln: Mittelpunkt und Radius per Kugelfit an der Bemalung des Originals bestimmt (`KUGELN`). Das Bauteil ist die Kugel (+0,1 mm) geschnitten mit dem Baum, unten begrenzt auf 0,8 mm unter dem Mittelpunkt (`KUGEL_TIEFE`), damit sie nicht in die Kammer reicht.
- Linien: Der Randwulst ist oben 3 mm breit. Die Linie liegt mittig in den obersten 0,6 mm (`LINIEN_X`, `LINIE_B`, `LINIE_T`). Wo der Kartonrand oder die Schleife darüberliegt, ist sie unterbrochen.
- Mehr Farbwechsel als vorher: Stern (25 Lagen), Kartons (über die ganze Höhe) und Kugeln liegen jetzt in vielen Lagen neben Grün. Wer Spülmaterial sparen will, kann im Slicer einzelne Bauteile auf Grün setzen.

**Allgemein**
- Die Druckeinstellungen des Originals (Bambu X1C, 19 Filamente) sind nicht in der 3MF. Anycubic Slicer Next nimmt beim Öffnen das eigene Drucker- und Filamentprofil.
- Das Modell ist 278,5 × 110,5 × 21,25 mm groß (Geschenk-Variante oben 0,1 mm mehr durch die erhabene Schleife). **Gerade passt es nicht auf ein 250er-Bett.** Um 45° gedreht braucht es nur 205 × 205 mm und passt auf Kobra 3 / Kobra S1 (250 × 250), mit Platz für den Spülturm. Der Duschkopf ist ein geschlossenes, einteiliges Netz (`*_komplett.stl`), jedes Bauteil für sich ebenfalls geschlossen.

## Druck

**In der 3MF voreingestellt (Objekteinstellungen, 15.12.2026).** Diese Werte gelten nur für dieses Objekt und tauchen im Slicer als geänderte Objekteinstellungen auf. Ob Anycubic Slicer Next sie übernimmt, ist nicht geprüft; sonst bitte von Hand setzen.

| Einstellung | Wert | Zweck |
|---|---|---|
| `enable_support`, `support_type` | an, `tree(auto)` | Stützen wie im Original (Baumstützen) |
| `support_on_build_plate_only` | an | Stützen nur vom Bett, nie auf dem Modell |
| `support_threshold_angle` | 30° | wie im Original |
| `support_filament`, `support_interface_filament` | 1 (Grün) | Stützen brauchen keinen eigenen Farbwechsel |
| `flush_into_infill` | an | Spülmaterial beim Farbwechsel in die Füllung (unsichtbar, vor allem im Griff) |
| `flush_into_support` | an | Spülmaterial in die Stützen |
| `flush_into_objects` | aus | kein Zusatzobjekt zum Spülen |
| `layer_height` | 0,28 mm | weniger Lagen = weniger Farbwechsel (siehe Druckzeit) |
| `top_shell_layers`, `top_shell_thickness` | 6, 1,6 mm | Oberseite tropfte bei 0,28 mm: mehr geschlossene Decklagen |
| `sparse_infill_density` | 20 % | etwas dichtere Füllung unter den Decklagen |

Stützen-Bauteile in der 3MF: **Blocker** in Kammer, Bohrung und Geschenkkammern (dort wären Stützen nicht entfernbar) und ein **Verstärker** (`Stuetzen-Verstaerker Stecker und Hals`, Untertyp `support_enforcer`) unter dem Stecker (Bund 1,65 mm über dem Bett) und unter dem Hals (Unterseite z = −8). Eine lagenweise Überhangprüfung (30°) fand außerhalb der Blocker nur diese beiden Stellen und ein paar mm² am Fußrand.

**Vereinfachte Netze (15.12.2026).** Der Kobra S1 hing sich beim Druck auf; das Modell hatte etwa 360 000 Dreiecke (Original 224 000). Jetzt: Geschenk-Variante etwa 98 000, Standard etwa 74 000 (`VEREINFACHUNG` = 0,01 mm Kantenzusammenlegung, Kugeln mit 32 statt 64 Segmenten, Schleifen-Erhebung in 2 statt 5 Stufen). Nachgemessen gegen die vorige Fassung (je 30 000 Punkte auf beiden Oberflächen): Median 0,001 mm, 99 % unter 0,005 mm; die größten Abweichungen (0,15 mm) liegen nur an der Kante der Schleifen-Erhebung, wo die Stufen absichtlich gröber sind. Zusätzlich im Slicer empfohlen: G-Code-Auflösung etwa 0,05 mm und Bogen-Anpassung (Arc Fitting), falls angeboten. Ob das Aufhängen damit behoben ist, ist nicht geprüft.

**Druckzeit.** Mit 0,2-mm-Lagen dauerte der Druck fast 13 h, davon grob 10 h Farbwechsel: Kugeln, Linien, Schleifen und Kartons liegen auf der schrägen Oberseite und ziehen sich durch fast alle Lagen, in 81 von 107 Lagen sind alle 4 Farben. Gezählte Wechsel: Geschenke 295 → 212, Standard 234 → 169 bei 0,28 mm (geschätzt ~9,5 h). Weitere Hebel: alle Kugeln in einer Farbe (Geschenke 0,28 mm: 170 Wechsel); Spülfaktor im Slicer auf etwa 0,7–0,8 senken (vorsichtig bei Wechseln zu Weiß). Linien weglassen spart fast nichts, weil Weiß durch die Kartons ohnehin in den Lagen ist. Feine Teile bei 0,28 mm: Linien (0,6 mm) und Farbschicht (0,8 mm) bekommen 2–3 Lagen, die 0,5-mm-Erhebung der Schleifen etwa 2 Lagen.

Der **Spülturm** (Prime Tower) und die Spülmengen sind Projekteinstellungen, die eine 3MF ohne Druckerprofil nicht mitbringt. Empfehlung: Spülturm an (im Original 35 mm breit), Spülmengen aus der Tabelle des Slicers. Weil in Füllung und Stützen gespült wird, kann der Slicer einen Teil der Spülmenge dort unterbringen; der Rest geht in den Turm bzw. in den Abfallschacht (Kobra S1).

- Lage wie im Original: flach, Baum liegend, Unterseite aufs Bett, **auf dem Bett um 45° drehen** (sonst zu lang für 250 mm).
- Im Slicer einstellen, weil die Einstellungen nicht mitkommen:
  - Im Projekt 4 Filamente anlegen und den ACE-Slots zuordnen (1 Grün, 2 Rot, 3 Gold, 4 Weiß). Fehlen Filamente, zeigt der Slicer die Bauteile in Filament 1.
  - **Stützen an**: Baum, nur vom Druckbett (in der 3MF als Objekteinstellung gesetzt, siehe unten). In der Kammer verhindert der Blocker aus der 3MF jede Stütze; falls der Slicer den Blocker nicht übernimmt, im Slicer einen Stützen-Blocker über die Kammer legen (x = 7 … 92, y = ±29, z = −8,5 … 4).
    - Die Steckerachse liegt 10 mm über dem Bett, der Bund also 1,65 mm darüber.
    - Der runde Griff steigt seitlich der 7-mm-Auflage flach an.
  - Im Original sind 0,2 mm Lagenhöhe, 2 Wände, 5 obere und 3 untere Lagen eingestellt.
- Die O-Ring-Nut und die Rastnut werden liegend gedruckt. Die Unterseite nach dem Entfernen der Stützen sauber nacharbeiten, sonst dichtet der O-Ring schlecht oder die Kupplung rastet schwer.
- O-Ring wie beim Adapter in die Nut zwischen den beiden ø-14,5-Abschnitten.
- Farbwechsel: siehe „Farben als Bauteile“. Die Kartons sind ganz weiß, das kostet Wechsel über die ganze Höhe.

## Stand

- 09.11.2026: erste Version mit Schnellkupplung.
- 12.11.2026:
  - Griff rund (ø 21,25, unten abgeflacht).
  - Variante mit Geschenken.
  - Die Kugel-Bemalung bleibt jetzt erhalten. In der ersten Version ging sie verloren.
- 12.11.2026, zweite Runde:
  - Je Seite nur noch ein quadratischer Karton.
  - Farbe nur oben aufgebracht, keine frei stehenden Schleifen mehr.
  - Griff ohne Fase.
  - Ausrichtung auf Anycubic/ACE mit 4 Filamenten.
- 12.11.2026, dritte Runde: Geschenke oben gewölbt wie der Baum, Außenkanten gefast; Stirnkante des Griffs 1 mm gefast.
- 12.11.2026, vierte Runde (Innenraum): Bohrung als Tropfen (selbsttragend), Stützen-Blocker für die Kammer in der 3MF. Kammer und Pfosten unverändert (Analyse siehe Innenraum).
- 12.11.2026, abends: Modelle mit dem neu vermessenen Stecker (Commit ed41b63) neu erzeugt; Tropfenspitze im Stecker gekappt, Blocker in der Bohrung.
- 15.12.2026: Farben als eigene Bauteile (Stern, Kugeln rot/gold, Linien, Geschenke ganz, Schleifen leicht erhaben mit gerundeter Kante); Bemalung entfällt. Halsschnitt 0,1 mm verschoben (vorher 12 nicht-mannigfaltige Kanten). Skript läuft mit manifold3d 4.
- 15.12.2026, später: Kopf (Baum ab Fußrand) in x/y um 1,3 vergrößert, Griff unverändert; Kugeln haben Vorrang vor der mitgewachsenen Schleife.
- 15.12.2026, Nachmittag: Bänder rundum um die Kartons; Objekteinstellungen für Stützen und Spülen; Stützen-Verstärker unter Stecker und Hals.
- 15.12.2026: Lagenhöhe 0,28 mm als Objekteinstellung (Druckzeit).
- 15.12.2026: Netze vereinfacht (Kobra S1 hing sich auf), 360 000 → 98 000 Dreiecke.
- 16.12.2026: Oberseite tropfte. Ursache u. a.: Mit dem vergrößerten Kopf waren die Pfostenabstände in der Kammer mitgewachsen (größte freie Deckenspannweite 9,8 statt 4,8 mm). 51 Zusatzpfosten (`zusatz_pfosten()`, Ziel `PFOSTEN_ZIEL` = 4,6 mm, Düsen und Mündung der Bohrung frei), jetzt höchstens 5,1 mm (nur vor der Mündung). Dazu 6 Decklagen und 20 % Füllung als Objekteinstellung.
- Gedruckt (Versuch 15.12.2026): erste Lage mit allen 4 Farben sauber; Abbrüche (Codes 10409/11504) lagen am Farbwechsel des Druckers, nicht an der Datei. Die Steckermaße sind die des vorhandenen Adapters, nur die Drucklage ist anders (liegend statt stehend).
