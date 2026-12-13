# Dose für Wemos D1 mini mit sechs 1-Wire-Sensoren

Gedruckte Anschlussdose für einen **Wemos D1 mini** (Micro-USB, 34,2 × 25,6 mm), sechs DS18B20-Sensoren mit Kabel und sechs 5er-Hebelklemmen (30 × 20 × 19 mm). Je Farbe liegen sich zwei Klemmen gegenüber und sind mit einem kurzen Draht verbunden.

| Variante | Versorgung | Außenmaß |
|---|---|---|
| `usb` | 5 V von außen über Micro-USB | 167,4 × 89 × 36,8 mm |
| `netzteil_230v` | 230 V, Netzteilmodul in eigener Kammer mit Innendeckel | 219,8 × 89 × 36,8 mm |

**Stand: 13.12.2026, nicht gedruckt.** Im Modell auf Kollisionen geprüft. Zuerst die Passproben drucken.

![USB-Variante](bilder/usb.png)

![230-V-Variante offen](bilder/netzteil_230v.png)

![230-V-Variante mit Innendeckel (orange) und Deckel](bilder/netzteil_230v_deckel.png)

## Dateien

| Datei | Inhalt |
|---|---|
| `1wire_dose.scad` | Parametrisches Modell (Quelle), Variante über `netz`, Teil über `part` |
| `3mf/*.3mf` | Druckprojekte für Anycubic Slicer Next (Kobra S1, 0,4er-Düse, PETG), eine Datei je Druckplatte |
| `stl/` | Einzelteile je Variante |
| `werkzeuge/export_alle.sh` | Erzeugt alle STL und prüft auf Kollisionen |
| `werkzeuge/erzeuge_3mf.py` | Baut die 3MF aus den STL |

## Druck

PETG, 0,2 mm, 4 Wandlinien, ohne Stützen. Alle Teile liegen druckfertig, Deckel mit der Außenseite nach unten. Deckel: Senkkopfschrauben M3 × 12 (4 Stück, bei 230 V 6 Stück, dazu 4 für den Innendeckel), direkt ins Plastik geschraubt.

Nachmessen und bei Bedarf oben in der `.scad` anpassen: `kl_rast` (Höhe der Gehäusekante, über die die Rasthaken der Klemmen greifen) und `ps_l`, `ps_b`, `ps_h` (Netzteilmodul).

## Verdrahtung

| Klemmenpaar | Wemos |
|---|---|
| Rot | 3V3 |
| Weiß (Daten) | D2 (GPIO4) |
| Schwarz | G |

Von den 10 Plätzen je Paar sind 6 für Sensoren, 1 für den Wemos und 2 für die Brücke. In die freien Plätze von Rot und Weiß kommt der **4,7-kΩ-Widerstand**. Aderfarben am Sensor prüfen, sie sind nicht genormt. Stiftleisten am Wemos nach oben (ESP-Seite) einlöten.

## 230-V-Variante

> **Lebensgefahr.** Netzspannung nur anschließen, wer dafür qualifiziert ist. Die Dose ist ein ungeprüfter Eigenbau: kein VDE-/CE-Nachweis, gedrucktes PETG ist normalerweise nicht flammhemmend (nicht UL94 V-0). Nur trockene Innenräume, nicht unbeaufsichtigt in Betrieb nehmen, bevor eine Elektrofachkraft geprüft hat. Im Zweifel die USB-Variante mit einem geprüften Steckernetzteil nehmen.

**Aufbau:** Eine durchgehende Trennwand (2,4 mm) trennt Netz- und Kleinspannungsseite. Der Innendeckel ist mit vier Schrauben befestigt und deckt die Netzkammer ab, auch wenn der große Deckel offen ist. Seine Stege halten Modul und Klemmen unten. Lüftungsschlitze gibt es nur über dem Wemos. Der USB-Ausschnitt entfällt.

**Netzteil:** Platz für ein Modul 30 × 20 × 18 mm, passend zur verbreiteten Bauform „AC-DC 5 V / 700 mA / 3,5 W“. Händler nennen 29–30 × 20 × 15–18 mm, deshalb am eigenen Teil nachmessen. Diese Module sind offene Platinen ohne belegte Prüfung der Isolation. Besser ist ein vergossenes Modul mit Prüfzeichen aus zuverlässiger Quelle, etwa ein Hi-Link HLK-PM01 (nach Datenblatt/Messung `ps_l`, `ps_b`, `ps_h` anpassen, es ist länger als 30 mm).

**Zusätzlich nötig:**

- Kabelverschraubung M16 × 1,5 mit Gegenmutter, passend zum Kabeldurchmesser, als Zugentlastung
- Netzkabel mit Stecker, doppelt isoliert, z. B. H05VV-F 2 × 0,75 mm²
- träge Feinsicherung in L vor dem Modul (Wert nach Datenblatt des Moduls), berührungssicher isoliert
- zwei 2er-Verbindungsklemmen für L und N (Platz für je 13,1 × 18,6 × 8,3 mm, z. B. WAGO 221-412)

**Zusammenbau:**

1. Wemos vorher per USB flashen, danach nur noch per WLAN (OTA).
2. Netzseite des Moduls zeigt zur Kabelverschraubung (Prägung „~ 230 V“), die 5-V-Seite zur vorderen Wand (Prägung „5 V =“). Modul mit neutralvernetzendem Silikon sichern.
3. Nur die 5-V-Leitung durch das 3,5-mm-Loch in der Trennwand führen, an **5V** und **G** des Wemos. Auf beiden Seiten gegen Herausrutschen sichern und von allen Netzadern fernhalten.
4. Netzadern so kurz führen und fixieren, dass eine gelöste Ader die 5-V-Seite nicht erreicht.
5. Innendeckel verschrauben, erst danach Netzspannung anlegen. 5 V messen, bevor der Wemos angeschlossen wird.
6. Niemals USB und Netzteil gleichzeitig anschließen.

Versagt die Isolation des Moduls, liegt Netzspannung an den Sensorleitungen. Sensoren in Wasser, an Rohren oder in Reichweite von Personen deshalb nicht an einem ungeprüften Modul betreiben.
