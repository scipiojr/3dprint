# Buchse für Livarno-Lichterketten (Gehäuseeinbau)

Gedruckte **Einbaubuchse** für die Stecker der Lidl-/Livarno-Lichterketten: zwei Rundstifte ø 2 mm, D-Kodierung, Überwurfmutter auf ein M17-Außengewinde. Die Buchse bildet den Ausgang der Original-Netzteile nach, damit die Ketten direkt an einem Steuerkasten hängen können statt an ihrem Steckernetzteil.

Den passenden Steuerkasten (Netzteile, H-Brücken, ESP32, Leistungsmessung) samt Dimensionierungsrechner gibt es im Repository [weihnachtsbeleuchtung-steuerung](https://github.com/scipiojr/weihnachtsbeleuchtung-steuerung).

**Stand: 06.12.2026, nicht gedruckt.** Front und Gewinde sind nach Messungen am Stecker konstruiert, die Steigung ist noch eine Annahme (Gewindetest drucken).

> **Achtung:** Derselbe Stecker kommt bei **31-V-Ketten** (Sanshan 26S0360G310W2D, 3,6 W, mit Umpolung für zwei Stränge) und bei **5-V-Ketten** (Linked L012B0502400E, 12 W) vor. Eine 5-V-Kette an einem 31-V-Ausgang ist sofort zerstört. Buchsen für 5 V deshalb in einer anderen Farbe drucken und beschriften.

![Ansichten](bilder/buchse.png)

![Schnitt](bilder/schnitt.png)

## Dateien

| Datei | Inhalt |
|---|---|
| `livarno_buchse.scad` | Parametrisches Modell (Quelle). `teil = "buchse"` oder `"gewindetest"`, `rueckseite = "m20"` oder `"zapfen16"`. |
| `druck/livarno_buchse_m20.stl` | Buchse mit **M20×1,5** auf der Rückseite, für Standardbohrungen ø 20,5 (Kabelverschraubung) mit Kunststoff-Gegenmutter M20. |
| `druck/livarno_buchse_zapfen16.stl` | Buchse mit glattem Zapfen ø 16 zum Einkleben in eine 16-mm-Bohrung. |
| `druck/gewindetest_m17.stl` | Drei Stummel M17 mit Steigung 1,25 / 1,5 / 1,75 (1, 2, 3 Punkte auf dem Fuß). Der Stummel, auf den die Überwurfmutter der Kette leicht über mehrere Umdrehungen geht, gibt `gew_steigung`. |
| `werkzeuge/export_alle.sh` | Erzeugt alle STL in `druck/` (OpenSCAD 2021.01, danach binär mit trimesh). |
| `werkzeuge/bilder.py` | Erzeugt `bilder/buchse.png` und `bilder/schnitt.png`. |

## Maße (gemessen am Stecker der Kette)

| Maß | Wert | Parameter |
|---|---|---|
| Steckerfront außen | ø 12,5 | `kragen_id` = 13,0 |
| Gewinde (Original-Netzteil) | Spitzen ø 17, Grund ca. ø 16, ca. 6 Gänge auf 8,2 mm | `gew_spitze_d` = 16,8, `gew_tiefe` = 0,65, `gew_steigung` = 1,5 (Annahme) |
| Schaft zwischen Gehäuse und Gewinde | ca. 5 mm, Innenleben entsprechend tiefer | `schaft_h` = 5, `schaft_d` = 15,5 |
| Pins | ø 2, außen 8 → Mitte-Mitte 6 | `pin_abstand` = 6 |
| D-Kodierung | ø 11, gerade Kante bis Bogen 9 | `d_breite`, `d_hoehe`, `d_spiel` = 0,15 |
| Lage der Pins | auf der Kreismittelachse, parallel zur geraden Kante | |
| Pin-Überstand | **nicht gemessen** | `steg_h` = 7 (Annahme) |

z = 0 ist die Anlagefläche des Flanschs an der Gehäusewand, +z die Steckseite. Wie beim Original sitzt zwischen Flansch und Gewinde ein glatter Schaft von 5 mm; die Bohrung für die Steckerfront geht durch Schaft und Gewinde, der D-Steg steht auf ihrem Boden. Das Innenleben liegt damit 5 mm tiefer als das Gewinde.

## Kontakte

Die Pins der Kette sind geschlitzt und federn, eine starre Hülse reicht. In die Bohrungen (`kontakt_d` = 3,05) kommen:

- **2-mm-Goldkontakt-Buchsen aus dem RC-Modellbau** (weiblicher „Bullet Connector“, ca. 12,5 mm lang, Lötkelch). Empfohlen. Bezugsquellen, Beispiele:
  - Amazon: [Boladge 20 Paar 2 mm Bullet](https://www.amazon.de/Boladge-vergoldete-Bananenstecker-Kugelstecker-M%C3%A4nnlicher/dp/B07GNQZ6Y1), [FLY RC 20 Paar 2 mm](https://www.amazon.de/FLY-RC-Vergoldete-Bananenstecker-Rundstecker/dp/B08KGK6QRH), [10 Paar 2 mm mit Schrumpfschlauch](https://www.amazon.de/Goldkontaktstecker-Stecker-Buchse-Schrumpfschlauch-Schwarz/dp/B00NY4MW6O)
  - eBay: [100 Stück 2 mm Gold Bullet](https://www.ebay.com/itm/265694092002), [G2.0 Goldkontakt 2 mm](https://www.ebay.de/p/1017623392)
  - AliExpress: [Suche „2mm gold bullet connector“](https://de.aliexpress.com/w/wholesale-2mm-gold-bullet-connector.html)
  - Markenteil: Amass GC2011-F, z. B. bei [LCSC](https://www.lcsc.com/product-detail/C99896.html)
- **Alternative:** Messingrohr 3 × 0,5 mm (innen 2 mm), 12 mm lang abgelängt und entgratet.

Der Außendurchmesser der Goldbuchsen schwankt je nach Hersteller (Amass gibt 2,5 mm an, andere liegen um 3 mm). **Gekaufte Buchse messen** und `kontakt_d` auf Außendurchmesser + 0,05 setzen (Presssitz), dann neu exportieren.

## Zusammenbau

1. Litze (0,5 mm² für 31-V-Ketten, 0,75–1 mm² für 5-V-Ketten) an die Goldbuchse löten.
2. Buchse von hinten einpressen, bis sie vorne bündig mit dem D-Steg ist. Der Lötkelch steht etwa 2,5 mm in die Vergusskammer.
3. Polarität festlegen: Kette einstecken, mit einem Labornetzteil (ca. 30 V, Strom auf 50 mA begrenzt) beide Richtungen prüfen. Die Marke auf dem Flansch liegt auf der +x-Seite; dort sinnvoll **+** anschließen (bei einsträngigen Ketten die Richtung, in der sie leuchtet).
4. Kammer mit Epoxid oder 2K-Verguss füllen (FDM-Drucke sind nicht dicht).
5. Von außen durch die Gehäusebohrung stecken, Flachdichtring M20 unter den Sechskant, innen Gegenmutter M20×1,5. Buchsen möglichst **unten** am Gehäuse, Steckseite nach unten (die Ketten sind nur IP44).

## Drucken

- PETG oder ASA (UV- und witterungsbeständig), kein PLA.
- Stehend auf dem Ende des M20-Gewindes, ohne Stützen. Gewinde mit 0,12–0,16 mm Schichthöhe.
- Erst `gewindetest_m17.stl` drucken und die Steigung bestätigen.

## Offen

- Gewindesteigung (Test), Pin-Überstand und damit `steg_h`.
- Außendurchmesser der gekauften Goldbuchsen → `kontakt_d`.
- Gewindeeingriff M20 in eine handelsübliche Gegenmutter (bei Bedarf `m20_spitze_d` um 0,1–0,2 verringern).
