# Anleitung Variante 2: jede Kerze mit eigenem ESP32-C3, seriell am 12-V-Strang

Stand 06.12.2026, **noch nicht nachgebaut**. Die Firmware ist auf dem PC übersetzt und getestet, aber noch nicht auf einem ESP32-C3 gelaufen (siehe „Was geprüft ist“). Werte, die nicht gemessen sind, stehen als „ca.“ oder „nachmessen“ da.

Schaltplan: [`bilder/schaltplan_b.png`](bilder/schaltplan_b.png) (auch als SVG). Firmware: [`esphome/kerze_b.yaml`](esphome/kerze_b.yaml) mit [`esphome/kerze_b.h`](esphome/kerze_b.h). Mengen für einen ganzen Aufbau rechnet der Strangrechner aus: [`werkzeuge/strangrechner.html`](werkzeuge/strangrechner.html).

![Schaltplan Variante 2](bilder/schaltplan_b.png)

## So funktioniert es

- Alle Kerzen hängen hintereinander an einem 12-V-Kabel (Hohlstecker 5,5/2,1). Jede Kerze reicht die 12 V über ihr Ausgangskabel an die nächste weiter und zweigt sich über eine Diode und einen Step-down-Wandler 5 V ab.
- Jede Kerze hat einen ESP32-C3 und dieselbe Firmware. Ihre **ID** sind die letzten 6 Zeichen der MAC-Adresse. ESPHome hängt sie an den Namen: `kerze-a1b2c3` hat die ID `a1b2c3`.
- Eine Kerze wird im Web-Interface zur **Leitkerze**. Dort trägt man ein, in welcher Reihenfolge die Kerzen hängen (bis zu 4 Stränge), und wählt ein Muster. Die Leitkerze sendet zehnmal pro Sekunde per ESP-NOW (Funk über das WLAN-Modul, ohne Router-Umweg), welche Kerze leuchtet. Das klappt über Stranggrenzen hinweg und auch ohne Home Assistant.
- Jede Kerze meldet sich alle 5 s mit einem kurzen „Hallo“. Die Leitkerze zeigt daraus **neue** Kerzen (gehört, aber noch in keinem Strang) und **fehlende** Kerzen (eingetragen, aber seit 30 s still).
- **Gestaffelter Start:** Nach dem Einschalten wartet jede Kerze 0 bis 30 s, bevor sie das WLAN einschaltet. Die Wartezeit steht fest aus der ID, die Kerzen melden sich also immer in derselben, verteilten Reihenfolge an. So ziehen nicht alle gleichzeitig den hohen Anmeldestrom und der Strang bricht nicht ein (siehe Strangrechner).
- **Ohne Leitkerze** (ausgefallen, noch nicht eingerichtet oder Kerze noch beim Starten) macht jede Kerze, was unter „Ohne Leitkerze“ eingestellt ist: an (Werkseinstellung) oder aus. Nach dem Einschalten leuchten die Kerzen also sofort und ruhig, bis die Leitkerze übernimmt.

Teilebedarf je Kerze und je Strang sowie Werkzeug: siehe [`README.md`](README.md), Abschnitte „Material und Teilebedarf (gemeinsam)“ und „Variante 2“. Die Mengen für einen ganzen Aufbau rechnet [`werkzeuge/strangrechner.html`](werkzeuge/strangrechner.html) aus.

## Aufbau

### 1. Wandler einstellen

1. MP1584 **ohne Last** an 12 V anschließen (IN+ / IN−).
2. Am Ausgang messen und am Poti drehen, bis **5,0 V** anliegen. Die Minimodule stehen ab Werk oft auf 12 V oder mehr, das würde den ESP zerstören.
3. Poti mit einem Tropfen Lack oder Nagellack sichern.

### 2. Anschlusskabel vorbereiten

1. Die kurze DC-Verlängerung in der Mitte durchschneiden. Das **Buchsenende** wird der Eingang, das **Steckerende** der Ausgang.
2. Je Hälfte ca. 3 cm abmanteln. Mit dem Multimeter prüfen, welche Ader zur **Mitte** (+) und welche zum Außenring (−) geht, und markieren. Die Aderfarben sind bei Billigkabeln nicht verlässlich.
3. Beide Kabel von unten durch die Kamine der Box B fädeln und je mit einem Kabelbinder durch das Fenster im Kamin festziehen (Zugentlastung). Erst danach löten.

### 3. Durchgang und Abzweig löten

1. **Eingang + mit Ausgang +** und **Eingang − mit Ausgang −** direkt verlöten. Hier fließt der Strom aller Kerzen dahinter, deshalb nicht über die Lochrasterplatine führen.
2. An beide Lötstellen je eine 0,25-mm²-Litze (rot an +, schwarz an −) als Abzweig zur Platine mitlöten.
3. Lötstellen einzeln mit Schrumpfschlauch isolieren, dann einen gemeinsamen Schrumpfschlauch darüber.

### 4. Platine zuschneiden

Bestückungsplan: [`bilder/platine_b.png`](bilder/platine_b.png) (Spalten A–P von links nach rechts, Zeilen 1–24 von oben nach unten, Ansicht von oben).

![Platine Variante 2](bilder/platine_b.png)

Die Leiterbahnen auf der Lötseite zeigt [`bilder/platine_b_rueckseite.png`](bilder/platine_b_rueckseite.png) (gewendet, Spalte P links, Bahnnummern wie in der Tabelle unten).

1. Eine Lochrasterplatine mit **Punktraster** (einzelne Lötpunkte, keine Streifen), 1,6 mm FR4, 2,54 mm, auf **16 × 24 Löcher** zuschneiden (40,6 × 61 mm). Die Schnittlinie liegt mittig zwischen der letzten Lochreihe und der nächsten. Anritzen und brechen oder mit Feinsäge bzw. Trennscheibe sägen (Staub nicht einatmen, Atemschutz), Kanten feilen. Die Diagonale der Platine ist 73 mm, die Box innen ca. 80 mm.
2. **Befestigungslöcher:** Platine auf die Stützen der gedruckten Box legen, die Kernlöcher der Stützen durch die Platine anzeichnen, dann mit **3 mm** aufbohren. Die Löcher liegen 2,3 mm vom langen Rand und 2,5 mm vom kurzen Rand. Je Loch bleiben die Pads im Umkreis von 2 mm (Schraubenkopf) frei, der Plan nutzt dort nichts.
3. Zur Probe die leere Platine mit den vier Schrauben 2,2 × 6 auf die Box schrauben und prüfen, dass die Ecken nicht an der Wand streifen.

### 5. Platine bestücken

Die Zeilen und Spalten stehen im Plan. Der Plan setzt voraus, dass beim **ESP32-C3 Super Mini mit USB-C nach oben** die Reihe 5V, GND, 3V3, GPIO4, GPIO3, GPIO2, GPIO1, GPIO0 **rechts** liegt (Pinout-Tabellen, nicht an einem Board nachgemessen). **Die Beschriftung steht auf der Unterseite des ESP: vergleiche sie vor dem Löten.** Liegt die Reihe bei deinem Board links, ändere in `werkzeuge/platine_b.py` die Listen `esp_links` und `esp_rechts` und lass den Plan neu erzeugen.

| Bauteil | Lage |
|---|---|
| Buchsenleisten 1×8 für den ESP | Spalte D und Spalte J, je Zeilen 2–9 (Abstand 6 Raster = 15,24 mm; **ESP in die Leisten stecken und so verlöten**, dann passen sie sicher) |
| D1 1N5819 | B13 (Anode) bis F13 (Kathode, Ring nach rechts) |
| C1 100 µF 25 V, stehend | H13 (+) und H14 (−, Streifen) |
| R1 1 kΩ | K5 bis N5 |
| R2 10 kΩ | M9 bis M12 |
| R3 100 Ω | L14 bis O14 |
| Q1 PN2222A | L8 (E), M8 (B), N8 (C); flache Seite zur unteren Platinenkante (Zeile 24) |
| JST-XH Stiftleiste | O10 (−, Pin 2) und O11 (+, Pin 1) |
| MP1584 | flach aufgeklebt (Schaumklebeband) auf E17–O23, IN+ links oben, OUT+ rechts oben |

Reihenfolge:

1. Niedrige Teile zuerst: D1, R1, R2, R3, dann Q1, JST, die Buchsenleisten mit aufgestecktem ESP, zuletzt C1.
2. **Lötbrücken** zwischen je zwei Nachbarpads (schwarze Balken im Plan): A13–B13 (Eingang + zu Anode), J5–K5 (GPIO4 zu R1) und M8–M9 (Basis zu R2).
3. MP1584 aufkleben und seine Anschlüsse IN+, IN− und OUT+ (Beschriftung auf dem Modul) mit kurzen Drähten an E17, E22 und O17 löten. **OUT− ist im Modul mit IN− verbunden** und bleibt frei, das mit dem Multimeter (Durchgang) prüfen.
4. Die Leiterbahnen sind **blanker verzinnter Kupferdraht 0,5 mm**, gerade entlang der Lochreihen auf der Lötseite gelegt. Jede Bahn wird am Anfang, am Ende und an jeder Ecke verlötet, auf dem Weg dazwischen berührt sie nur freie Löcher. Die Bahnen kreuzen sich nicht und berühren kein fremdes Pad (das Skript prüft das). Unter der **ESP-Antenne** (Zeilen 10 und 11, Spalten D–J) verläuft nichts.
5. Die Abzweiglitze vom Durchgang: rot an A13, schwarz an A15.
6. Die Platine liegt später mit der Lötseite zum Boden und die Durchgangsleitung läuft darunter. Lötstellen und Bahnen höchstens 1,5 mm hoch bauen, Beinchen kürzen, und einen Streifen Kaptonband quer über die Bahnen kleben, bevor du die Platine aufschraubst.

| Nr. | Netz | Weg (Eckpunkte) | Länge (mm) |
|---|---|---|---|
| 1 | 12 V hinter D1 | F13 → H13 | 10 |
| 2 | 12 V hinter D1 | F13 → F17 → E17 | 18 |
| 3 | Masse (GND) | J3 → L3 → L8 | 23 |
| 4 | Masse (GND) | L8 → L12 → M12 | 18 |
| 5 | Masse (GND) | L12 → K12 → K14 → H14 | 20 |
| 6 | Masse (GND) | K12 → E12 → E15 → A15 | 38 |
| 7 | Masse (GND) | D15 → D22 → E22 | 25 |
| 8 | Basis Q1 | N5 → M5 → M8 | 15 |
| 9 | Kollektor Q1 / Flamme − | N8 → O8 → O10 | 13 |
| 10 | Flamme + | O14 → O11 | 13 |
| 11 | +5 V | J2 → N2 → N3 → P3 → P15 → L15 → L14 | 66 |
| 12 | +5 V | O15 → O17 | 10 |

Die Längen enthalten 5 mm Zugabe, zusammen ca. 27 cm. Nicht verwenden: GPIO2, GPIO8, GPIO9 (Strapping-Pins, an GPIO8 hängt zudem die blaue LED des Super Mini). Wer einen anderen Pin nimmt, ändert `flamme_pin` in der Firmware und den Plan.

Die Platine ist mit dem ESP 22,4 mm über dem Boden hoch (ESP auf Buchsenleiste, USB-C), C1 21 mm, JST mit Stecker 21 mm. Das passt unter die Schulter der Box (im Modell geprüft). **Den ESP per USB flashen, bevor die Box zugeschraubt wird:** der USB-C-Anschluss liegt danach an der Platinenkante und ist nicht mehr erreichbar, Updates laufen danach per WLAN.

Schrauben: Platine mit 4 Blechschrauben 2,2 × 6 auf die Stützen schrauben, **erst nachdem** die Durchgangsleitung unter der Platine hindurch (5 mm Spalt) verlegt ist.

### 6. Erst testen, dann schützen

1. Ohne ESP: 12 V an den Eingang, an der ESP-Buchsenleiste 5,0 V messen. Am Ausgangsstecker müssen die 12 V mit richtiger Polarität anliegen.
2. Netzteil absichtlich verpolt anstecken: Am Wandler darf keine Spannung ankommen (D1 sperrt). Die Verpolung liegt aber am Ausgang an, die nächste Kerze schützt sich selbst.
3. ESP stecken, Firmware aufspielen (unten), Flamme anstecken. Strom der Flamme messen (Ziel 15–20 mA), sonst R3 anpassen.
4. Gesamtstrom der Kerze am 12-V-Eingang messen und im Strangrechner eintragen.
5. Erst wenn alles läuft: Platine mit Schutzlack sprühen (ESP-Antenne und USB-Buchse aussparen), Elko und Wandler nicht vergießen.

## Firmware

Eine Firmware für alle Kerzen: `esphome/kerze_b.yaml`. Braucht **ESPHome 2025.8 oder neuer** (Komponente `espnow`).

1. `esphome/secrets.yaml` anlegen:
   ```yaml
   wifi_ssid: "MeinWLAN"
   wifi_password: "..."
   api_key: "..."        # 32 Byte Base64, z. B. aus dem ESPHome-Dashboard
   ota_password: "..."
   ap_password: "..."    # Fallback-Hotspot, falls das WLAN nicht geht
   ```
2. In `kerze_b.yaml` den Standort eintragen (`breite`, `laenge`); nur die Leitkerze braucht ihn für den Sonnenuntergang.
3. **Erstes Aufspielen per USB**, jede Kerze einzeln, vor dem Einbau:
   ```
   cd esphome
   esphome run kerze_b.yaml          # USB-Port auswählen
   ```
   Im Log steht danach die ID, z. B. `Kerze a1b2c3: WLAN-Start in 16750 ms`. Die ID mit Folienstift auf die Box schreiben.
4. **Spätere Updates per WLAN.** Weil alle Kerzen dieselbe Konfiguration haben, gibt man die Adresse jeweils mit:
   ```
   esphome compile kerze_b.yaml
   for k in a1b2c3 d4e5f6 112233; do esphome upload kerze_b.yaml --device kerze-$k.local; done
   ```

## Einrichten

1. Eine Kerze auswählen, die gut im WLAN liegt, und ihr Web-Interface öffnen: `http://kerze-a1b2c3.local` (oder IP aus dem Router). Schalter **Leitkerze** einschalten. Es darf nur **eine** Leitkerze geben; eine zweite wird bei allen Kerzen unter „Status“ als Warnung angezeigt.
2. Alle Stränge einstecken. Nach höchstens ca. 35 s stehen die IDs unter **Leitkerze: Neue Kerzen**.
3. Zuordnen: eine ID in **Leitkerze: Kerze suchen** eintragen. Diese Kerze blinkt dann 60 s lang schnell. Alternativ im Web-Interface einer Kerze auf **Identifizieren** drücken (blinkt 10 s).
4. Die IDs in **Leitkerze: Strang 1** bis **Strang 4** eintragen, mit Komma getrennt, in der Reihenfolge, in der die Kerzen am Kabel hängen. Die Leitkerze selbst gehört auch in die Liste. Erlaubt sind auch `kerze-a1b2c3` oder die ganze MAC-Adresse. Je Feld passen 36 Kerzen, insgesamt 240. Die Stränge werden für die Muster hintereinander gezählt: erst Strang 1, dann Strang 2 usw.
5. **Leitkerze: Reihenfolge** zeigt, wie viele Kerzen erkannt sind und ob Einträge unlesbar oder doppelt waren. **Leitkerze: Fehlende Kerzen** sollte „keine“ zeigen. Jede Kerze zeigt unter **Status** ihren Platz, z. B. „folgt a1b2c3, Platz 3 von 20“.
6. Zur Kontrolle das Muster **Lauflicht** wählen: Das Licht muss die Kerzen in der Reihenfolge am Kabel ablaufen.

### Muster (auf der Leitkerze)

| Muster | Was passiert |
|---|---|
| Alle an | alle Kerzen leuchten |
| Aus | alle aus |
| Advent | 1. Advent die erste Kerze, 2. Advent die ersten zwei … Bei mehr als 4 Kerzen anteilig (z. B. 20 Kerzen: je Advent 5 mehr). Vor dem 1. Advent aus, bis 6. Januar alle. |
| Lauflicht | ein Licht läuft durch alle Kerzen |
| Füllen | Kerzen gehen nacheinander an, dann nacheinander wieder aus |
| Abwechselnd | jede zweite Kerze, im Takt wechselnd |
| Funkeln | zufällig ca. 70 % der Kerzen an, wechselt im Takt |
| Welle | drei benachbarte Kerzen leuchten und wandern |

**Leitkerze: Tempo** ist die Dauer eines Schritts (100–5000 ms). **Leitkerze: Kerzen an** schaltet alles an oder aus. **Leitkerze: Automatik** schaltet bei Dunkelheit (Sonne unter −2°) ein und um **Automatik aus um** (Stunde) aus. Sie schaltet nur bei Wechseln; wer zwischendurch von Hand schaltet, behält das bis zum nächsten Wechsel.

### Einstellungen jeder Kerze

| Einstellung | Wirkung |
|---|---|
| Flamme (Licht) | Freigabe dieser Kerze. Aus = diese Kerze bleibt dunkel, egal was die Leitkerze sagt. |
| Betrieb | „Leitkerze folgen“ (Standard) oder „Eigenständig“ (dann nur Flamme an/aus von Hand oder aus Home Assistant). |
| Ohne Leitkerze | „An“ oder „Aus“: was die Kerze tut, solange 10 s nichts von der Leitkerze kommt oder sie in keinem Strang steht. |
| Identifizieren | blinkt 10 s |

### Home Assistant

Jede Kerze erscheint als eigenes ESPHome-Gerät „Kerze a1b2c3“. Die Leitkerzen-Felder (Muster, Tempo, Stränge, Kerzen an, Automatik) gibt es bei jeder Kerze, sie wirken aber nur auf der Leitkerze. Für Automationen in Home Assistant genügen deshalb die Entitäten der Leitkerze. Home Assistant ist nicht nötig: Ohne Verbindung startet keine Kerze neu.

## Wichtig zu ESP-NOW und WLAN

- ESP-NOW funkt auf dem **Kanal des WLANs**. Alle Kerzen müssen sich mit **demselben Access Point bzw. demselben Kanal** verbinden. Bei Mesh-Systemen oder mehreren Access Points mit unterschiedlichen Kanälen hören sich Kerzen an verschiedenen Access Points nicht. Abhilfe: im Router einen festen Kanal für alle Access Points einstellen oder eine eigene SSID nur für die Kerzen an einem Access Point.
- Fällt das WLAN aus, suchen die Kerzen den Kanal neu und hören die Leitkerze nicht mehr zuverlässig. Dann greift nach 10 s „Ohne Leitkerze“.
- Der Stromsparmodus des WLANs ist ausgeschaltet (`power_save_mode: none`), sonst gehen Broadcasts verloren. Das kostet Strom; der Strangrechner rechnet deshalb mit 110 mA bei 5 V je Kerze. Nachmessen.
- ESP-NOW-Pakete sind nicht verschlüsselt. Jemand in Funkreichweite könnte Muster vorgeben, aber nichts anderes auslösen.

## Fehlersuche

| Problem | Ursache / Abhilfe |
|---|---|
| Kerze bleibt nach dem Einstecken dunkel | „Ohne Leitkerze“ steht auf „Aus“ und sie steht in keinem Strang. Oder Flamme verpolt am JST-Stecker. Am ESP prüfen: 5 V zwischen 5V und GND? |
| Kerze taucht nicht unter „Neue Kerzen“ auf | Startverzögerung bis 30 s abwarten. Im Router nachsehen, ob sie im WLAN ist. Anderer Access Point/Kanal als die Leitkerze? |
| Status „Leitkerze … gefunden, diese Kerze steht aber in keinem Strang“ | ID in einem Strang-Feld eintragen; Tippfehler? „Leitkerze: Reihenfolge“ zeigt unlesbare Einträge. |
| Status „keine Leitkerze“ | Leitkerze aus, Schalter „Leitkerze“ aus, oder unterschiedliche WLAN-Kanäle. |
| „Achtung: zweite Leitkerze“ | bei einer der beiden den Schalter „Leitkerze“ ausschalten |
| Hinten im Strang starten Kerzen immer wieder neu | Spannung bricht ein. Im Strangrechner prüfen; höhere Spannung (24 V, Wandler verträgt bis 28 V Eingang, Elko dann ≥ 35 V), dickeres Kabel oder Strang teilen. `start_spanne_ms` vergrößern. |
| Muster ruckelt bei einzelnen Kerzen | schlechter Empfang: „Signal Leitkerze“ ansehen (unter ca. −85 dBm wird es knapp). Leitkerze mittiger stellen. |
| Flamme flackert nicht oder flackert komisch | Flammen-COB wird nur geschaltet, nicht gedimmt. Muster mit sehr kurzem Tempo schalten öfter, als der Flacker-IC mag; Tempo höher stellen. |

## Was geprüft ist und was nicht

- **Geprüft:** Die Logik (`kerze_b.h`) mit dem PC-Test `werkzeuge/teste_kerze_b.cpp`: IDs lesen, Advent-Berechnung, alle Muster, Pakete mit 130 Kerzen (3 Pakete à ≤ 204 Bytes), Empfang, Zuordnung, zweite Leitkerze, Ausfall der Leitkerze, Verteilung der Startverzögerung. Die ganze Firmware mit `esphome config` (gültig, ESPHome 2026.11.2) und als PC-Version (ESPHome-Plattform `host`, ohne ESP-NOW und WLAN) übersetzt und laufen lassen: `werkzeuge/pruefe_firmware_host.py`. Die Leitkerze schaltet dort das Lauflicht im eingestellten Takt.
- **Nicht geprüft:** Übersetzen für den ESP32-C3 (die ESP-IDF-Toolchain ließ sich in der Arbeitsumgebung nicht herunterladen), ESP-NOW auf echter Hardware, Reichweite, tatsächliche Ströme. Beim ersten `esphome run` können also noch Übersetzungsfehler in den ESP-NOW-Teilen auftauchen.
