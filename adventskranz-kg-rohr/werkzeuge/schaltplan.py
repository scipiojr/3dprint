"""Zeichnet die Schaltpläne der Kerzen-Elektronik:
bilder/schaltplan.svg/.png (Sternaufbau) und bilder/schaltplan_b.svg/.png (Variante 2, je Kerze).

Braucht Python mit schemdraw und matplotlib (pip install schemdraw matplotlib).
Aufruf: python3 werkzeuge/schaltplan.py
"""
import os
import schemdraw
import schemdraw.elements as elm

ordner = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bilder")
schemdraw.config(fontsize=11, unit=2.2)

with schemdraw.Drawing(show=False) as d:
    # ---------------- Stromversorgung ----------------
    d += elm.Label().at((0, 11.2)).label("Master-Box: Stromversorgung und ESP32", loc="center", halign="left", fontsize=13)
    pd = elm.Ic(pins=[elm.IcPin(name="GND", side="right", pinlblsize=10),
                      elm.IcPin(name="+5V", side="right", pinlblsize=10)],
                size=(3.4, 2.4), label="USB-C\nPD-Trigger\n5 V", lblsize=10, lblofst=(-0.5, 0))
    d += pd.at((0, 6.5)).theta(0)
    d += elm.Line().right(1.2).at(pd.absanchors["+5V"])
    p5 = d.here
    d += elm.Vdd().label("+5V")
    d += elm.Line().right(1.2).at(pd.absanchors["GND"])
    d += elm.Ground()
    # Elko
    d += elm.Capacitor(polar=True).down().at((p5[0] + 2.4, p5[1] + 0.9)).label("C1\n100 µF", loc="bottom", ofst=0.2)
    d += elm.Ground()
    d += elm.Vdd().at((p5[0] + 2.4, p5[1] + 0.9)).label("+5V")

    esp = elm.Ic(pins=[elm.IcPin(name="GND", side="left", pinlblsize=10),
                       elm.IcPin(name="5V/VIN", side="left", pinlblsize=10),
                       elm.IcPin(name="GPIO19", side="right", pinlblsize=10),
                       elm.IcPin(name="GPIO18", side="right", pinlblsize=10),
                       elm.IcPin(name="GPIO17", side="right", pinlblsize=10),
                       elm.IcPin(name="GPIO16", side="right", pinlblsize=10)],
                 size=(5.4, 4.0), label="ESP32-WROOM\nDevboard", lblsize=11, lblofst=(-0.6, 0))
    d += esp.at((11.0, 4.6)).theta(0)
    d += elm.Line().left(1).at(esp.absanchors["5V/VIN"])
    d += elm.Vdd().label("+5V")
    d += elm.Line().left(1).at(esp.absanchors["GND"])
    d += elm.Ground()
    for g, k in (("GPIO16", "K1"), ("GPIO17", "K2"), ("GPIO18", "K3"), ("GPIO19", "K4")):
        d += elm.Line().right(1.2).at(esp.absanchors[g])
        d += elm.Dot(open=True).label(f"→ {g}", loc="right")

    # ---------------- Schaltkanäle ----------------
    d += elm.Label().at((0, 1.4)).label("Master-Box: 4 Schaltkanäle (2N2222, Low-Side)", halign="left", fontsize=13)
    kanaele = [("GPIO16", "Flamme 1\n(eigene Kerze)"),
               ("GPIO17", "RJ45 Port 1\nPin 2 (SW)"),
               ("GPIO18", "RJ45 Port 2\nPin 2 (SW)"),
               ("GPIO19", "RJ45 Port 3\nPin 2 (SW)")]
    for i, (gpio, last) in enumerate(kanaele):
        x0 = 1.2 + i * 6.0
        y0 = -6.0
        d += elm.Dot(open=True).at((x0, y0)).label(gpio, loc="left")
        d += elm.Resistor().right(2.0).label("1 kΩ")
        b = d.here
        q = elm.BjtNpn(circle=True).anchor("base").at(b).label(f"Q{i+1}", loc="right", ofst=(0.2, 0))
        d += q
        d += elm.Resistor().down(2.0).at(b).label("10 kΩ", loc="top")
        d += elm.Ground()
        d += elm.Line().down(0.9).at(q.emitter)
        d += elm.Ground()
        d += elm.Line().up(0.6).at(q.collector)
        if i == 0:
            d += elm.LED().up(1.8).reverse().label("Flamme\n(JST)", loc="bottom", ofst=0.15)
            d += elm.Resistor().up(1.8).label("100 Ω", loc="bottom")
            d += elm.Vdd().label("+5V")
        else:
            d += elm.Line().up(0.8)
            d += elm.Dot(open=True).label(last, loc="top")

    # ---------------- RJ45 Master und Slave ----------------
    yr = -13.0
    d += elm.Label().at((0, yr + 2.6)).label("Master: RJ45-Port 1–3 (je gleich)", halign="left", fontsize=13)
    hdr = elm.Header(rows=8, pinsleft=[str(n) for n in range(1, 9)]).anchor("pin1").at((0.4, yr))
    d += hdr
    belegung = {1: "+5V", 2: "SW (Kollektor Q2/Q3/Q4)", 3: "DATA – frei (später RGB)",
                4: "nicht anschließen", 5: "nicht anschließen", 6: "GND", 7: "nicht anschließen", 8: "nicht anschließen"}
    for n in range(1, 9):
        d += elm.Line().right(0.8).at(hdr.absanchors[f"pin{n}"])
        d += elm.Label().label(belegung[n], loc="right", halign="left")

    xs = 13.5
    d += elm.Label().at((xs, yr + 2.6)).label("Slave: RJ45-Adapterplatine (je Slave)", halign="left", fontsize=13)
    hs = elm.Header(rows=8, pinsleft=[str(n) for n in range(1, 9)]).anchor("pin1").at((xs + 0.4, yr))
    d += hs
    p1 = hs.absanchors["pin1"]; p2 = hs.absanchors["pin2"]
    d += elm.Line().right(0.8).at(p1)
    d += elm.Resistor().right(2.4).label("100 Ω")
    xr, y1 = d.here
    ybot = p2[1] - 1.8
    d += elm.LED().at((xr, y1)).to((xr, ybot)).label("Flamme\n(JST)", loc="bottom", ofst=0.15)
    d += elm.Line().at((xr, ybot)).to((p2[0] + 0.8, ybot))
    d += elm.Line().at((p2[0] + 0.8, ybot)).to((p2[0] + 0.8, p2[1]))
    d += elm.Line().at((p2[0] + 0.8, p2[1])).to(p2)
    d += elm.Label().at((xs + 2.0, yr - 5.0)).label("Pin 3/6 frei (DATA/GND, später), 4/5/7/8 nicht anschließen", halign="left", fontsize=10)

    d += elm.Label().at((0, yr - 6.0)).label(
        "Patchkabel 1:1, 100 Mbit (4 Adern) oder Gigabit: nur Pin 1/2/3/6 genutzt.  Vorwiderstand 100 Ω am Muster nachmessen, Ziel 15–20 mA.  "
        "GPIO 0/2/5/12/15 nicht verwenden.", halign="left", fontsize=10)

    d.save(os.path.join(ordner, "schaltplan.svg"))
    d.save(os.path.join(ordner, "schaltplan.png"), dpi=150)
print("gespeichert:", os.path.join(ordner, "schaltplan.svg/.png"))

# ======================================================================= Variante 2 (je Kerze)
with schemdraw.Drawing(show=False) as d:
    d += elm.Label().at((0, 9.6)).label("Variante 2: Elektronik jeder Kerze (ESP32-C3, Strang 12 V)", halign="left", fontsize=13)
    # Durchgang Eingang -> Ausgang (oben +12 V, unten GND)
    yp, yg = 8.0, 2.0
    d += elm.Dot(open=True).at((0, yp)).label("Eingang +12 V\n(Buchse 5,5/2,1)", loc="left", halign="right")
    d += elm.Line().right(15.0)
    d += elm.Dot(open=True).label("Ausgang +12 V\n(Stecker 5,5/2,1)\n→ nächste Kerze", loc="right", halign="left")
    d += elm.Dot(open=True).at((0, yg)).label("Eingang GND", loc="left", halign="right")
    d += elm.Line().right(15.0)
    d += elm.Dot(open=True).label("Ausgang GND", loc="right", halign="left")
    d += elm.Label().at((7.5, yp + 0.7)).label("Durchgang: Litze direkt verlöten, trägt den Strom des ganzen Strangs", fontsize=10)
    # Abzweig: Diode, Elko, Wandler
    d += elm.Dot().at((2.0, yp))
    d += elm.Diode().down(2.0).at((2.0, yp)).label("D1 1N5819\nVerpolschutz", loc="bottom", ofst=0.2)
    ka = d.here
    d += elm.Line().right(3.0)
    cin = d.here
    d += elm.Dot()
    d += elm.Capacitor(polar=True).down(2.0).at(cin).label("C1 100 µF/25 V", loc="bottom", ofst=0.2)
    d += elm.Line().toy(yg)
    d += elm.Dot()
    mp = elm.Ic(pins=[elm.IcPin(name="IN+", side="left", pinlblsize=10),
                      elm.IcPin(name="GND", side="bottom", pinlblsize=10),
                      elm.IcPin(name="OUT+", side="right", pinlblsize=10)],
                size=(4.4, 2.2), label="MP1584\n→ 5,0 V", lblsize=10, lblofst=(0, 0.5))
    d += mp.theta(0).anchor("IN+").at((cin[0] + 2.5, cin[1]))
    d += elm.Line().at(cin).to(mp.absanchors["IN+"])
    d += elm.Line().at(mp.absanchors["GND"]).toy(yg)
    d += elm.Dot()
    d += elm.Line().right(1.5).at(mp.absanchors["OUT+"])
    d += elm.Vdd().label("+5V")
    d += elm.Line().down(0.8).at((14.0, yg))
    d += elm.Ground()
    d += elm.Dot().at((14.0, yg))

    esp = elm.Ic(pins=[elm.IcPin(name="GND", side="left", pinlblsize=10),
                       elm.IcPin(name="5V", side="left", pinlblsize=10),
                       elm.IcPin(name="GPIO4", side="right", pinlblsize=10)],
                 size=(4.2, 2.6), label="ESP32-C3\nSuper Mini", lblsize=11, lblofst=(-0.4, 0))
    d += esp.at((2.2, -6.5)).theta(0)
    d += elm.Line().left(1).at(esp.absanchors["5V"])
    d += elm.Vdd().label("+5V")
    d += elm.Line().left(1).at(esp.absanchors["GND"])
    d += elm.Ground()
    d += elm.Line().right(1.0).at(esp.absanchors["GPIO4"])
    d += elm.Resistor().right(2.2).label("R1 1 kΩ")
    b = d.here
    q = elm.BjtNpn(circle=True).anchor("base").at(b).label("Q1\n2N2222", loc="right", ofst=(0.2, 0))
    d += q
    d += elm.Resistor().down(2.0).at(b).label("R2\n10 kΩ", loc="top")
    d += elm.Ground()
    d += elm.Line().down(0.9).at(q.emitter)
    d += elm.Ground()
    d += elm.Line().up(0.4).at(q.collector)
    d += elm.LED().up(1.8).reverse().label("Flamme COB\n(JST-XH)", loc="bottom", ofst=0.15)
    d += elm.Resistor().up(1.8).label("R3 100 Ω", loc="bottom")
    d += elm.Vdd().label("+5V")

    d += elm.Label().at((0, -10.6)).label(
        "MP1584 vor dem Einlöten ohne Last auf 5,0 V einstellen.  R3 am Muster nachmessen, Ziel 15–20 mA.  "
        "GPIO2/8/9 sind Strapping-Pins, nicht verwenden.", halign="left", fontsize=10)
    d += elm.Label().at((0, -11.4)).label(
        "Die Leitung bis zur letzten Kerze trägt den Strom aller Kerzen dahinter: Querschnitt mit dem Strangrechner prüfen.",
        halign="left", fontsize=10)
    d.save(os.path.join(ordner, "schaltplan_b.svg"))
    d.save(os.path.join(ordner, "schaltplan_b.png"), dpi=150)
print("gespeichert:", os.path.join(ordner, "schaltplan_b.svg/.png"))
