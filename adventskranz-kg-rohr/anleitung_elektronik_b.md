# Anleitung Variante B: jede Kerze mit eigenem ESP32-C3, seriell am 12-V-Strang

Stand 06.12.2026, **noch nicht nachgebaut**. Die Firmware ist auf dem PC übersetzt und getestet, aber noch nicht auf einem ESP32-C3 gelaufen (siehe „Was geprüft ist“). Werte, die nicht gemessen sind, stehen als „ca.“ oder „nachmessen“ da.

Schaltplan: [`bilder/schaltplan_b.png`](bilder/schaltplan_b.png) (auch als SVG). Firmware: [`esphome/kerze_b.yaml`](esphome/kerze_b.yaml) mit [`esphome/kerze_b.h`](esphome/kerze_b.h). Mengen für einen ganzen Aufbau rechnet der Strangrechner aus: [`werkzeuge/strangrechner.html`](werkzeuge/strangrechner.html).

![Schaltplan Variante B](bilder/schaltplan_b.png)

## So funktioniert es

- Alle Kerzen hängen hintereinander an einem 12-V-Kabel (Hohlstecker 5,5/2,1). Jede Kerze reicht die 12 V über ihr Ausgangskabel an die nächste weiter und zweigt sich über eine Diode und einen Step-down-Wandler 5 V ab.
- Jede Kerze hat einen ESP32-C3 und dieselbe Firmware. Ihre **ID** sind die letzten 6 Zeichen der MAC-Adresse. ESPHome hängt sie an den Namen: `kerze-a1b2c3` hat die ID `a1b2c3`.
- Eine Kerze wird im Web-Interface zur **Leitkerze**. Dort trägt man ein, in welcher Reihenfolge die Kerzen hängen (bis zu 4 Stränge), und wählt ein Muster. Die Leitkerze sendet zehnmal pro Sekunde per ESP-NOW (Funk über das WLAN-Modul, ohne Router-Umweg), welche Kerze leuchtet. Das klappt über Stranggrenzen hinweg und auch ohne Home Assistant.
- Jede Kerze meldet sich alle 5 s mit einem kurzen „Hallo“. Die Leitkerze zeigt daraus **neue** Kerzen (gehört, aber noch in keinem Strang) und **fehlende** Kerzen (eingetragen, aber seit 30 s still).
- **Gestaffelter Start:** Nach dem Einschalten wartet jede Kerze 0 bis 30 s, bevor sie das WLAN einschaltet. Die Wartezeit steht fest aus der ID, die Kerzen melden sich also immer in derselben, verteilten Reihenfolge an. So ziehen nicht alle gleichzeitig den hohen Anmeldestrom und der Strang bricht nicht ein (siehe Strangrechner).
- **Ohne Leitkerze** (ausgefallen, noch nicht eingerichtet oder Kerze noch beim Starten) macht jede Kerze, was unter „Ohne Leitkerze“ eingestellt ist: an (Werkseinstellung) oder aus. Nach dem Einschalten leuchten die Kerzen also sofort und ruhig, bis die Leitkerze übernimmt.

## Teileliste je Kerze

| Anzahl | Teil | Wofür | Bemerkung |
|---|---|---|---|
| 1 | Flammen-COB 3 V mit Flacker-IC, 1800 K, „Upward“ | Flamme | AliExpress 1005010217684037, 1–2 Reserve kaufen |
| 1 | ESP32-C3 Super Mini | Steuerung | ca. 22,5 × 18 mm, mit USB-C zum Flashen |
| 1 | Step-down MP1584 (Mini-Modul) | 12 V → 5 V | vor dem Einlöten auf 5,0 V einstellen |
| 1 | Schottky-Diode 1N5819 | Verpolschutz im Abzweig | Strich (Kathode) zum Wandler |
| 1 | Elko 100 µF, ≥ 25 V | Puffer am Wandlereingang | |
| 1 | Transistor 2N2222 (oder BC337) | schaltet die Flamme | Pinbelegung prüfen, PN2222A im TO-92 meist E–B–C |
| 1 | Widerstand 1 kΩ | Basiswiderstand | |
| 1 | Widerstand 10 kΩ | Basis → GND, Flamme aus beim Booten | |
| 1 | Widerstand 100 Ω | Vorwiderstand Flamme an 5 V | am Muster nachmessen, Ziel 15–20 mA |
| 1 | Lochrasterplatine 4×6 cm | liegt quer auf den Stützen der Box B | |
| 2 | Buchsenleiste 1×8, 2,54 mm | ESP32-C3 steckbar | optional, sonst direkt einlöten |
| 1 Paar | JST-XH 2-polig, Stecker + Buchse mit Kabel | Flamme ↔ Platine | die Box dreht sich beim Einschrauben |
| 1 | DC-Verlängerung 5,5/2,1, kurz (ca. 30–50 cm), mind. 0,5 mm² | wird halbiert: Buchsenende = Eingang, Steckerende = Ausgang | |
| 2 | Kabelbinder 2,5 mm | Zugentlastung in den Kaminen der Box | |
| ca. 20 cm | Schaltlitze 0,25 mm² rot/schwarz | Abzweig zur Platine | |
| | Schrumpfschlauch | Lötstelle Durchgang | |

Mechanik je Kerze wie beim Sternaufbau (siehe [`anleitung_elektronik.md`](anleitung_elektronik.md)): 4 Einschmelzmuttern M3 + 4 Schrauben M3 × 8 Edelstahl, 4 Blechschrauben 2,2 × 6 für die Platine, Druckteile Deckel, Wachskappe, Wachsläufer und **Box B** (`stl/box_b.stl`).

## Teileliste je Strang

| Anzahl | Teil | Bemerkung |
|---|---|---|
| 1 | Netzteil 12 V, Stecker 5,5/2,1, Mitte + | Größe laut Strangrechner; für draußen IP67 oder geschützt aufstellen |
| Kerzen − 1 | DC-Verlängerung 5,5/2,1 in der Länge des Kerzenabstands | Querschnitt laut Strangrechner (0,5 mm² reicht für ca. 20 Kerzen bei 1 m Abstand) |
| 1 | DC-Verlängerung als Zuleitung | |
| 1 | Schutzkappe für den Stecker am Ausgang der letzten Kerze | sonst liegt dort blankes +12 V im Nassen |

Strom je Kerze ca. 110 mA bei 5 V (ESP32-C3 mit WLAN ohne Stromsparmodus ca. 90 mA, Flamme ca. 18 mA), also ca. 55 mA bei 12 V. Beim Anmelden am WLAN kurz bis ca. 350 mA bei 5 V. **Nach dem Bau der ersten Kerze nachmessen** und im Strangrechner eintragen.

## Werkzeug

Lötkolben, Multimeter, Abisolierzange, Seitenschneider, Heißluft oder Feuerzeug für Schrumpfschlauch, 12-V-Netzteil zum Testen, USB-C-Kabel, PC mit ESPHome.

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

### 4. Platine bestücken

Reihenfolge auf der 4×6-Platine, von einer Schmalseite zur anderen:

1. **Abzweig-Eingang:** rote Litze → D1 1N5819 (Strich zeigt weg vom Kabel) → C1 100 µF (Plus an die Diode) → MP1584 IN+. Schwarze Litze → C1 Minus → MP1584 IN−.
2. **MP1584** flach auflöten (Lötbrücken oder kurze Drahtstücke in die Pads). OUT+ ist ab jetzt **+5 V**, OUT− ist **GND**.
3. **ESP32-C3 Super Mini** in die Buchsenleisten. Pin **5V** an +5 V, **GND** an GND. Nicht an den 3V3-Pin speisen.
4. **Schaltstufe:** GPIO4 → 1 kΩ → Basis Q1. 10 kΩ von der Basis nach GND. Emitter an GND.
5. **Flamme:** +5 V → 100 Ω → JST-Buchse Pin 1 (Flamme +). JST-Buchse Pin 2 (Flamme −) → Kollektor Q1.
6. Platine mit 4 Blechschrauben 2,2 × 6 auf die Stützen der Box schrauben.

Nicht verwenden: GPIO2, GPIO8, GPIO9 (Strapping-Pins, an GPIO8 hängt zudem die blaue LED des Super Mini). Wer einen anderen Pin nimmt, ändert `flamme_pin` in der Firmware.

### 5. Erst testen, dann schützen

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
