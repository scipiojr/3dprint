# Anleitung: Elektronik aufbauen

Für 1 Master-Kerze und 3 Slave-Kerzen. Stand 05.12.2026, **noch nicht nachgebaut**. Werte, die nicht gemessen sind, stehen als „ca.“ oder „nachmessen“ da.

## Teileliste

### Elektronik

| Anzahl | Teil | Wofür | Bemerkung |
|---|---|---|---|
| 4 (+1 Reserve) | Flammen-COB 3 V mit Flacker-IC, 1800 K, Variante „Upward“ | Flammen | AliExpress 1005010217684037 |
| 1 | ESP32-WROOM-Devboard (30 oder 38 Pins) | Steuerung | kein WROVER, dort sind GPIO 16/17 belegt |
| 1 | USB-C-PD-Trigger, Variante „Low-voltage“ | Stromeingang 5 V | AliExpress 1005011592024860, ab Werk 5 V |
| 1 | USB-Netzteil 5 V, ab 1 A, mit USB-C-Kabel | Strom | Bedarf ca. 0,35 A |
| 1 | RJ45-Buchse 1×4, abgewinkelt, 21 mm | Master: Abgänge zu den Slaves | AliExpress 1005008609600258 |
| 3 | RJ45-Adapterplatine, vertikal | Slaves | AliExpress 1005011564894097 |
| 3 | Patchkabel CAT5e/6, Länge nach Kranz | Master ↔ Slaves | für draußen: Outdoor-Kabel (PE-Mantel) |
| 4 | Transistor 2N2222 (oder BC337) | Flammen schalten | Pinbelegung prüfen, siehe unten |
| 4 | Widerstand 1 kΩ | Basiswiderstand | |
| 4 | Widerstand 10 kΩ | Basis → GND, Kerzen aus beim Booten | |
| 4 | Widerstand 100 Ω | Vorwiderstand je Flamme | am Muster nachmessen, Ziel 15–20 mA |
| 1 | Elko 100 µF, ≥ 10 V | Puffer 5 V am Master | |
| 1 | Lochrasterplatine 4×6 cm | Hauptplatine Master | Löcher 2 mm, Lochabstand 56 × 36 mm |
| 1 | Lochrasterstreifen ca. 70 × 24 mm (aus 5×7 cm zuschneiden) | Platine für RJ45 1×4 | steht senkrecht in den Führungen |
| 2 | Buchsenleiste 2,54 mm, Länge passend zum Devboard | ESP32 steckbar | |
| 4 Paar | JST-XH 2-polig (Stecker + Buchse) mit Kabel | Flamme ↔ Box | die Box dreht sich beim Einschrauben |
| ca. 2 m | Schaltlitze 0,14–0,25 mm², rot/schwarz/bunt | Verdrahtung | |

### Mechanik und Hilfsmittel

| Anzahl | Teil | Wofür |
|---|---|---|
| 16 | Gewinde-Einschmelzmutter M3 (ca. Ø 4,6 × 5,7 mm, Bohrung laut Hersteller meist Ø 4,0) | im Deckel-Stopfen, 4 pro Kerze |
| 16 | Schraube M3 × 8, Edelstahl, Linsen- oder Flachkopf (alternativ ohne Einschmelzmutter: Blechschraube 3 × 10, dann `befestigung = "blech"`) | Deckel durchs Rohr |
| 4 | Blechschraube 2,2 × 6 oder M2,5 × 6 | Hauptplatine auf die Stützen (Kernloch 2,2) |
| 6 | Blechschraube 3 × 12 | Niederhalter in den Slave-Boxen (Kernloch 2,6) |
| 2 | Schraube M3 × 12 (Stahl) | Stifte des Schlüssels, von der Sockelseite eingedreht |
| 1 | Rundstab Holz Ø 16 mm, Länge nach Rohrlänge | Verlängerung für den Schlüssel |
| 1 | Schraube M4 × 30 oder Holzschraube 4 × 30 | sichert den Rundstab im Schlüssel |
| je Kerze 1 | Gewindestift M6 × 16 mit Innensechskant (ISO 4026) + Mutter M6 | nur mit Fußplatte: klemmt den Pfosten |
| – | Epoxid-Gießharz (kein 5-Minuten-Kleber) | Flammentasche im Deckel vergießen |
| – | Schutzlack, z. B. Plastik 70 | Platinen gegen Kondenswasser |
| – | Heißkleber | PD-Trigger in der Tasche, Kabel fixieren |
| – | Schrumpfschlauch | Lötstellen an den Flammen |
| – | optional Silicagel-Beutel | Feuchte in der Box |

**Werkzeug:** Lötkolben mit feiner Spitze (die Pads am PD-Trigger sind klein), Multimeter, Bohrer 3,4 mm, Lötkolben-Spitze für Einschmelzmuttern (oder alte Spitze), Seitenschneider, Abisolierzange.

## Schaltplan

![Schaltplan](bilder/schaltplan.png)

Als Vektorgrafik: [`bilder/schaltplan.svg`](bilder/schaltplan.svg). Erzeugt mit `werkzeuge/schaltplan.py` (schemdraw). Dieselbe Schaltung als Text:

```
                 Master-Box
 USB-C ─ PD-Trigger ─┬─ +5V ───────────────┬──────────┬───────────┐
                     │                     │          │           │
                     └─ GND ─────┬─────────┼─────┐    │           │
                                 │      100µF    │   ESP32 5V/VIN │
                                 │         │     │   ESP32 GND    │
                                 └─────────┴─────┘                │
 pro Kanal (4×):                                                  │
   GPIO ──1kΩ──┬── Basis 2N2222                                   │
             10kΩ                                                 │
   GND ────────┴── Emitter                                        │
                   Kollektor ── SW (zur Flamme, Minuspol)         │
                                                                  │
 Kanal 1 (GPIO16): eigene Flamme:  +5V ─100Ω─ JST(+) Flamme JST(−) ─ SW1
 Kanal 2–4 (GPIO17/18/19): RJ45-Port 1–3, Pin 2 = SW2…SW4
 jeder RJ45-Port: Pin 1 = +5V   Pin 6 = GND   Pin 3 = frei (DATA, später RGB)   Pin 4/5/7/8 nicht anschließen

                 Slave-Box (RJ45-Adapterplatine)
   Pin 1 (+5V) ─100Ω─ JST(+) ── Flamme ── JST(−) ── Pin 2 (SW)
   Pin 3 und 6 frei (DATA/GND, für später), Pin 4/5/7/8 nicht anschließen
```

Die Patchkabel sind 1:1 belegt (Pin n ↔ Pin n). Deshalb ist es egal, ob T568A oder T568B, und ob es ein 4-adriges 100-Mbit- oder ein 8-adriges Gigabit-Kabel ist: Genutzt werden nur die Pins 1, 2, 3 und 6. Keine Crossover-Kabel, nie an PoE anschließen.

## Bauschritte

### 1. Bauteile prüfen

1. **PD-Trigger:** USB-C-Netzteil anstecken, am Ausgang mit dem Multimeter messen. Es müssen **5,0 V** sein, bevor irgendetwas anderes angeschlossen wird.
2. **Flammen:** jede Flamme einzeln an 5 V über 100 Ω anschließen, flackert sie? Strom messen (Multimeter in Reihe). Ziel 15–20 mA. Bei mehr als 20 mA den Widerstand vergrößern (120–150 Ω).
3. **2N2222:** Pinbelegung mit dem Diodentest bestimmen. Basis → Emitter und Basis → Kollektor zeigen je ca. 0,6–0,7 V. Beim PN2222A im TO-92 meist E–B–C (flache Seite zu dir, Beinchen nach unten), bei BC337/BC547 umgekehrt.
4. **RJ45:** mit einem Patchkabel und dem Durchgangsprüfer herausfinden, welcher Lötpin welcher Kontakt ist (Stecker mit den Kontakten nach oben, Rastnase unten, Kabel von dir weg: Pin 1 ist links; bei durchsichtigen Steckern nach T568B die Ader weiß-orange).

### 2. Flammen in die Deckel einbauen (4×)

1. An jede Flamme ein JST-Kabel (ca. 15 cm) löten, Lötstellen mit Schrumpfschlauch isolieren. **Plus/Minus markieren.**
2. Die Flamme von unten durch den Schlitz im Deckel stecken, bis die Platine an der dünnen Haut anliegt.
3. Deckel mit der Oberseite nach unten auf eine Unterlage mit Loch legen (die Flamme hängt durch). Die Tasche mit Epoxid füllen, bis die Platine und die Lötstellen bedeckt sind. 24 h aushärten lassen.
4. Wachskappe aufkleben, Schlitze dabei mit der Flamme ausrichten.

### 3. Hauptplatine Master (Lochraster 4×6 cm)

Die Platine liegt in der Box **quer**: 40 mm in X, 60 mm in Y (Lochabstand 36 × 56).

1. Zwei Buchsenleisten für das Devboard einlöten.
2. **Zwischen den Buchsenleisten** (unter dem Devboard) die 4 Transistoren mit je 1 kΩ und 10 kΩ einlöten. Dort sind ca. 20 × 50 × 8 mm frei.
3. 100-µF-Elko zwischen +5 V und GND. 100 Ω für die eigene Flamme.
4. Lötpunkte bzw. kurze Kabel für: PD-Trigger (+/−), JST-Buchse eigene Flamme, Leitungen zur RJ45-Platine (+5 V, GND, SW2, SW3, SW4).
5. Leitungen ESP32: 5V/VIN und GND an die 5-V-Schiene, GPIO 16/17/18/19 an die vier 1-kΩ-Widerstände.
6. **Prüfen, bevor das Devboard eingesteckt wird:** 5 V anlegen, an den Pins der Buchsenleiste messen: 5 V nur an 5V/VIN, GND richtig. Kein Kurzschluss zwischen +5 V und GND.

### 4. RJ45-Platine Master

1. Die RJ45-1×4-Buchse auf den Lochrasterstreifen (ca. 70 × 24 mm) löten. Die Steckseite muss mit der Unterkante des Streifens bündig sein oder knapp darüber, damit sie im Boden bündig sitzt.
2. Pro Port Pin 1 an +5 V und Pin 6 an GND. Pin 2 jedes Ports bekommt ein eigenes Kabel (SW2/SW3/SW4). Pin 3 bleibt frei (DATA, später RGB). **Pin 4, 5, 7, 8 nicht anschließen und nicht brücken.** So funktionieren 4-adrige 100-Mbit- und 8-adrige Gigabit-Patchkabel gleichermaßen. Port 4 bleibt als Reserve unbeschaltet oder wird mitverdrahtet.
3. Die Schirmlaschen der Buchse an GND oder frei lassen.

### 5. Slave-Platinen (3×)

1. Auf der RJ45-Adapterplatine: Pin 1 → 100 Ω → JST-Buchse (+), Pin 2 → JST-Buchse (−).
2. Kabel kurz halten, die Platine liegt in der Slave-Box auf dem Schacht und wird vom Niederhalter gehalten.

### 6. Firmware aufspielen und auf dem Tisch testen

1. `esphome/adventskranz.yaml`: Standort (`breite`, `laenge`) eintragen, `secrets.yaml` anlegen (WLAN, API-Schlüssel, OTA-Passwort).
2. Das Devboard **per USB** flashen, solange es noch nicht in der Box steckt.
3. Alles auf dem Tisch zusammenstecken: Master-Platine, RJ45-Platine, Patchkabel, Slaves, Flammen. In Home Assistant Kerze 1–4 einzeln schalten.
4. Spätere Updates gehen per WLAN (OTA).

### 7. Einbauen

1. **Schutzlack:** alle Platinen einsprühen, vorher RJ45-Buchsen, Buchsenleisten, JST- und USB-C-Buchse abkleben.
2. **Master-Box:** PD-Trigger mit der Buchse nach unten in die Tasche stecken und mit Heißkleber fixieren, Kabel durch den Schlitz. RJ45-Platine senkrecht in die Führungen schieben, bis die Buchse bündig im Boden sitzt. Hauptplatine auf die Stützen schrauben. Sie hält die RJ45-Platine von oben.
3. **Slave-Boxen:** Adapterplatine mit der Buchse nach unten in den Schacht setzen, Niederhalter auflegen und mit 2 Schrauben festziehen.
4. Optional einen Silicagel-Beutel in jede Box legen.
5. **Einschmelzmuttern:** vor dem Einsetzen des Deckels die 4 M3-Einschmelzmuttern mit dem Lötkolben (ca. 220 °C) von außen in die Sacklöcher am Stopfen drücken, bündig mit der Oberfläche. Die Sacklöcher haben keine Verbindung nach innen; bitte nicht durchbohren.
6. **Rohre:** 4 Löcher Ø 3,4 mm bei 45/135/225/315°, **4,5 mm unter der Oberkante** bohren. Das ist nah am Rand, also vorsichtig bohren. Die 4 Stellen mit 90° Abstand anzeichnen (Umfang 283 mm, also alle 70,7 mm, z. B. mit einem Papierstreifen). Deckel einsetzen, so drehen, dass die Einschmelzmuttern hinter den Löchern liegen, und mit 4 × M3 × 8 verschrauben.
7. JST-Stecker der Flamme in die Box stecken, Box von unten in den Deckel schrauben (ca. 3 Umdrehungen, das Kabel dreht sich mit, deshalb Spiel lassen). Zum Drehen in die zwei Löcher im Boxboden greifen: mit dem Schlüssel (zwei M3 × 12 als Stifte eindrehen, Rundstab Ø 16 einstecken und mit der Querschraube sichern) oder mit einer Spitzzange. Patchkabel vorher abziehen.
8. **Mit Fußplatte (optional):** M6-Mutter von oben in den Schlitz im Klemmsteg legen, Gewindestift von der Pfostenseite eindrehen, bis er nicht mehr in den Pfostenraum ragt. Ins Rohr ein Loch Ø 8 mm, 17 mm über der Unterkante, auf Höhe der Kerbe im Flansch bohren. Patchkabel unten durch die Öffnung der Fußplatte neben dem Pfosten führen, Kerze auf den Pfosten stecken, mit 3-mm-Inbusschlüssel durch das Loch festklemmen.
9. Patchkabel von unten einstecken, Netzteil anschließen. Das Netzteil muss geschützt stehen (Innenraum oder Außensteckdose mit Deckel).

## Fehlersuche

| Problem | Ursache / Abhilfe |
|---|---|
| ESP startet nicht | Ein GPIO-Strapping-Pin ist belegt? Nur 16/17/18/19 verwenden. 5 V am VIN messen. |
| Eine Flamme bleibt dunkel | Patchkabel / Pin 2 prüfen, JST-Polung, Transistor-Pinbelegung. |
| Eine Flamme leuchtet dauernd | Transistor falsch herum (C und E vertauscht) oder 10 kΩ fehlt. |
| Flamme flackert unruhig oder setzt aus | Zu hoher Strom: Vorwiderstand vergrößern. Nicht per PWM dimmen. |
| Kein Strom über USB-C | Netzteil/Kabel tauschen, am PD-Trigger messen. |
