# Justice-League-Stiftehalter (Low-Poly, modular)

Stiftehalter aus drei Bechern: innen rund, außen facettiert im Low-Poly-Look. Die Becher werden über Schwalbenschwänze zusammengesteckt. Vorne sitzt das Logo, wahlweise als eigenes Mehrfarbteil auf verdeckten Pins oder als Relief in die Front graviert.

![Übersicht](bilder/uebersicht.png)

*Links: Logo auf Pins (steckbar) · Mitte: von vorn · Rechts: Logo graviert*

## Eckdaten

| Teil | Innen-Ø | Höhe | Facetten | Sitzt am vorderen Becher |
|---|---|---|---|---|
| Becher vorne (Logo) | 81 mm | 110 mm | 9 | – (außen ca. 103 mm breit, so breit wie das Logo) |
| Becher links | 62 mm | 115 mm | 8 | seitlich links, wenig zurückgesetzt (155°) |
| Becher rechts | 56 mm | 90 mm | 7 | seitlich rechts, wenig zurückgesetzt (25°) |

Grundfläche mit Logo ca. 212 × 166 mm. Bis 09.12.2026 gab es zusätzlich einen hohen Becher hinten (Ø 80 × 150 mm) und einen größeren vorderen Becher (Ø 96 × 125 mm); nach dem ersten Druck war das zu wuchtig. Wieder einschalten: `mit_mitte = true` (dann `rechts_w`/`links_w` z. B. 15/165).

- **Anlageflächen:** An jeder Verbindung haben beide Becher ein gleich großes, planes Feld (34 mm breit, so hoch wie der niedrigere Becher). Beide Körper bleiben hinter dieser Ebene und laufen ringsum schräg auf das Feld zu, so dass die Übergänge auf beiden Seiten gleich aussehen.

- **Wand:** mindestens 3,2 mm (geprüft), Boden 4 mm.
- **Schwalbenschwanz:** 4 mm tief, 10 → 13 mm breit (Flanken ca. 20°), Spiel 0,2 mm pro Seite. Die Schienen sitzen am vorderen Becher, die Nuten in den anderen Bechern. Die Nuten sind unten offen und oben geschlossen: Becher von oben aufschieben.
- **Logo steckbar:** 100 × 96 mm, 3,2 mm dick (0,6 mm Farbschicht + 2,6 mm Grundplatte). Drei Pins Ø 5 × 6 mm auf der Rückseite, Löcher Ø 5,3 mm tropfenförmig (Spitze oben, druckt ohne Stützen). Das plane Pinfeld (70 × 70 mm) liegt komplett hinter dem Logo und ist ringsum angeschrägt.
- **Logo graviert:** 72 mm breit, Relief in drei Tiefen (Dunkel 1,0 / Pink 0,6 / Hellrosa 0,3 mm) auf einem 78 × 76 mm großen, angeschrägten Frontfeld.

## Druckdateien

| Datei | Inhalt |
|---|---|
| `stiftehalter_logo_pla_becher_petg.3mf` | **Druckfertiges Projekt** für den Anycubic Kobra S1 (Bambu Studio / Anycubic Slicer Next), Variante „Logo steckbar“: Platte 1 Logo in PLA (4 Farben), Platte 2 die drei Becher und der Deckel in PETG, Platte 3 Bajonett-Testring |
| `stiftehalter_becher_petg_schnell.3mf` | **Nur die Becher** (mit Deckel) in PETG, auf Druckzeit optimiert (siehe unten) |
| `stl/gemeinsam/becher_links.stl`, `becher_rechts.stl` | seitliche Becher (beide Varianten) |
| `stl/gemeinsam/deckel_sandkammer.stl` | Bajonett-Deckel der Sandkammer im vorderen Becher (kopfüber, Münzschlitz unten) |
| `stl/gemeinsam/bajonett_test.stl` | kurzer Ring mit dem Bajonett, um die Passung vorab zu testen |
| `stl/variante_logo_steckbar/vorne_mit_pinloechern.stl` | vorderer Becher mit Pin-Löchern |
| `stl/logos/silhouette/logo_basis.stl` + `logo_weiss/hellrosa/pink/dunkel.stl` | Logo: Grundplatte mit Pins + 4 Farbschichten (zusammen als **ein** Objekt mit mehreren Teilen laden) |
| `stl/variante_logo_graviert/vorne_logo_graviert.stl` | vorderer Becher mit Logo-Relief |
| `logo/silhouette/silhouette.svg` | Logo als Vektorgrafik (4 Farben) |

Alle STL-Dateien sind nach dem Neuladen wasserdicht.

## Sandkammer im vorderen Becher

Damit der Halter nicht rutscht, hat der vordere Becher unten eine Kammer für Ballast: **ca. 105 cm³**, also rund **160 g trockener Sand** (mit Stahlkugeln ca. 490 g). Verschlossen wird sie von innen mit einem **Bajonett-Deckel ohne Gewinde**:

![Schnitt](bilder/sandkammer_schnitt.png)

1. Ballast einfüllen (Deckel offen, Bohrung Ø 72 mm).
2. Deckel mit dem Münzschlitz nach oben so einsetzen, dass die drei Nasen in die drei Schlitze des Rings fallen.
3. Mit einer Münze (1 € oder 2 €) im Schlitz **rechtsherum** drehen (ca. 35°), bis er hinter den Rastnasen hörbar einrastet. Öffnen: kräftig linksherum.

- Ring mit 45°-Fasen, Nutdecke 45°, Deckel wird kopfüber gedruckt: alles **ohne Stützen**.
- Rastung: Auf dem Nutboden liegt je Nase eine weiche Rampe (0,6 mm hoch, steigt über ca. 10° an, fällt hinter dem Kamm kurz ab). Der Deckel hebt sich beim Drehen nur an (Nutspiel darüber 1,3 mm), federn muss nichts. Hält zu schwach: `bj_rast_h` höher (bis ca. 1,1). Zu schwer/kantig: niedriger oder `bj_rast_abfall` größer.
- Erst **`bajonett_test.stl`** mit dem Deckel drucken (beide auf der Platte „Deckel + Bajonett-Test“) und die Passung prüfen, bevor der große Becher läuft.
- Feiner Sand kann durch den Spalt am Deckel (0,35 mm) rieseln, wenn der Halter gekippt wird: Sand in einen kleinen Beutel füllen, groben Quarzsand (1–2 mm) oder Stahlkugeln nehmen.
- Ohne Kammer: `ballast = false`.

## Die 3MF (Logo PLA, Becher PETG)

![Platten](bilder/3mf_platten.png)

| Filament | Farbe | Material | Preset | Verwendung |
|---|---|---|---|---|
| 1 | Weiß `#FFFFFF` | PLA | Anycubic PLA @Kobra S1 0.4 | Logo-Grundplatte + weiße Flächen |
| 2 | Hellrosa `#F6A8CD` | PLA | Anycubic PLA @Kobra S1 0.4 | Logo |
| 3 | Pink `#DE2476` | PLA | Anycubic PLA @Kobra S1 0.4 | Logo |
| 4 | Dunkel `#5C0632` | PLA | Anycubic PLA @Kobra S1 0.4 | Logo |
| 5 | Pink `#E8559A` | PETG | Anycubic PETG @Kobra S1 0.4 | alle Becher |

- **Platte 1 „Logo PLA“:** Logo mit der Sichtseite auf dem Bett, Pins zeigen nach oben, keine Stützen. Objekt-Einstellungen: Schichthöhe 0,2 mm (die erste Schicht ist 0,2 mm, damit liegen die 0,6 mm Farbschicht genau in 3 Schichten), Füllung 100 % (steife Platte), Spülturm hinten links.
  - Für die vielen kleinen Farbflächen auf der Sichtseite außerdem: **Elefantenfuß-Kompensation 0** (sonst schrumpft jede Farbfläche in Schicht 1 um 0,1 mm, durch die Spalten scheint die Grundplatte – beim ersten Druck rund 14 % der Fläche), **Wandgenerator Arachne** (füllt schmale Stellen mit angepasster Linienbreite) und **Linienbreite erste Schicht 0,42 mm** statt 0,5 mm. Falls der Slicer eine dieser Objekt-Einstellungen nicht übernimmt: beim Logo im Prozess von Hand setzen.
  - Silk-PLA fließt schlechter: eher 10–15 °C wärmer (ca. 220–225 °C) und die erste Schicht langsam (≤ 30 mm/s).
- **Platte 2 „Becher + Deckel PETG“:** die drei Becher aufrecht und der Deckel der Sandkammer (kopfüber), keine Stützen, 3 Wandlinien.
- **Platte 3 „Bajonett-Test PETG“:** der Testring – zuerst drucken.
- PLA und PETG liegen auf **getrennten Platten**, jede Platte ist ein eigener Druckauftrag. Für Platte 1 die vier PLA-Farben im ACE, für Platte 2 das PETG.
- **Drucker- und Prozesseinstellungen** stammen aus dem eigenen Projekt `biomuell-einsatz/biomuell_system.3mf` (Kobra S1 0.4, 0.16mm Standard). Das PETG ist dort übernommen. Die PLA-Werte entstehen aus dem PETG-Slot, wo sich die Kobra-S1-Presets für PLA und PETG unterscheiden: 205/215 °C, Bett 55 °C, Lüfter 100 % u. a. (OrcaSlicer-Profile). Falls die PLA-Slots im Slicer als „geändert“ erscheinen: im Filament-Dropdown das Preset „Anycubic PLA @Anycubic Kobra S1 0.4 nozzle“ neu wählen, dann gelten die eigenen Werte.
- Spülmengen sind grob vorbelegt (dunkel → hell mehr). Im Slicer über „Spülmengen“ neu berechnen lassen.

## Logo-Motive und private Dateien

Jedes Logo-Motiv ist ein Ordner mit `vorlage.jpg` (Bild) und `motiv.json` (welche Bildfarbe zu welcher der vier Druckfarben gehört). `werkzeuge/logo_vektorisieren.py` erzeugt daraus die SVG-Ebenen. Alle Werkzeuge finden die Motive selbst:

- `logo/<motiv>/` – öffentlich, hier nur `silhouette`.
- **Private Motive** (z. B. Bilder mit Personen) liegen im privaten Repository `scipiojr/3dprint-privat`, Ordner `stiftehalter-justice-league/`. Beide Repositories nebeneinander klonen, dann finden die Werkzeuge die privaten Motive selbst (`../../3dprint-privat/stiftehalter-justice-league/`) und schreiben die Ausgaben dorthin (`stl/logos/`, `bilder/`, `stiftehalter_alle_logos_pla_becher_petg.3mf` mit einer Platte je Logo). Alternativ geht ein Ordner oder Link `privat/` hier im Projekt; er steht in `.gitignore`.

Alle Motive nutzen dieselben vier PLA-Farben (Weiß, Hellrosa, Pink, Dunkel), passen also ohne Umstecken in den ACE. In OpenSCAD wählt man ein Motiv mit `logo_motiv` (und für private Motive `logo_ordner = "../../3dprint-privat/stiftehalter-justice-league/logo/"`).

## Die schnelle Becher-3MF

`stiftehalter_becher_petg_schnell.3mf`: eine Platte mit den drei Bechern und dem Deckel (zweite Platte: Bajonett-Test), ein Filament (dein Anycubic-PETG-Preset unverändert), Prozess gegenüber 0.16mm Standard geändert:

| Einstellung | Standard-3MF | schnell |
|---|---|---|
| Schichthöhe | 0,16 mm | **0,28 mm** (Maximum der 0,4er-Düse im Druckerprofil) |
| Wandlinien | 3 | **2** |
| Füllung | 15 % | **8 %** Gitter, Linienbreite 0,5 mm |
| Deckschichten oben / unten | 6 / 4 | **4 / 3** (oben 1,12 mm) |
| Spülturm, Stützen | – | aus |

Die Wand bleibt durch die Geometrie mindestens 3,2 mm dick. Geschätzt (aus den Schichtquerschnitten, nicht im Slicer): **ca. 6,4 h statt 9,2 h** und ca. 310 g statt 445 g PETG. Das PETG-Preset begrenzt den Durchfluss auf 12 mm³/s – das bremst stärker als die eingestellten Geschwindigkeiten. Wer sein PETG bei ca. 240–245 °C mit 16 mm³/s sauber drucken kann (vorher testen), kommt auf ca. 5,0 h.

Bei 0,28 mm sind die Schichtlinien auf den Facetten deutlicher sichtbar als bei 0,16 mm.

![Schnelle Becher-Platte](bilder/3mf_becher_schnell.png)

## Zusammenbau

1. Becher links und rechts jeweils von oben auf die Schienen des vorderen Bechers schieben, bis sie auf dem Tisch stehen.
2. Logo gerade auf das Pinfeld drücken. Zu locker: ein Tropfen Sekundenkleber ins Loch. Zu stramm: `pin_loch_d` auf 5.4 erhöhen.

## Hinweise

- **Noch nicht gedruckt.** Erst ein kurzes Schienen-/Nutstück und das Logo als Test drucken. Ist die Passung zu stramm oder locker, `sw_spiel` anpassen (Standard 0,2 mm pro Seite).
- Die 3MF ist mit lib3mf gelesen und aus der Datei zurückgelesen geprüft (Bild oben), im echten Slicer aber nicht geöffnet. Platte 2 liegt im Plattenraster rechts neben Platte 1 (Abstand 314,4 mm, gemessen im Biomüll-Projekt).
- Low-Poly-Form ändern: `*_seed` (andere zufällige Facettierung), `*_n` (Facetten rundum), `lp_*` bzw. `vorne_lp_*` (Ringe). Danach `pruefung.py` laufen lassen, sie prüft die Mindestwand.

## Neu erzeugen

```
pip install --break-system-packages numpy scipy pillow trimesh manifold3d matplotlib
apt install openscad potrace xvfb
python3 -I werkzeuge/logo_vektorisieren.py   # nur wenn sich ein Logo ändert (alle Motive)
python3 -I werkzeuge/export_alle.py          # stl/ (und privat/stl/)
python3 -I werkzeuge/pruefung.py             # Wand, Kollisionen, Pins (pruefung.py <motiv>: nur ein Logo)
python3 -I werkzeuge/erzeuge_3mf.py          # 3MF (--privat: mit allen Logos; --becher-schnell: nur Becher, schnell)
python3 -I werkzeuge/bilder.py               # bilder/ (--privat: auch privat/bilder/)
```

`stiftehalter.scad` ist die Quelle für alle Teile (Parameter am Anfang der Datei, `variante` und `part` wählen die Ausgabe).
