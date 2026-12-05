// Explosionszeichnung und Bauteil-Platzierung der Master-Kerze (nur Ansicht, kein Druckteil)
// Bauteile sind vereinfachte Platzhalter mit ungefähren Maßen.
// ansicht = "explosion" | "draufsicht"
include <adventskerze.scad>

ansicht = "explosion";
teil = "keins";            // unterdrückt die Ausgabe von adventskerze.scad
$fn = 64;

// Lage der RJ45-Buchse wie in box_master()
sp_  = 0.4;
yj1_ = sqrt(pow(box_di/2,2) - pow(rj4_b/2+sp_+1.6,2)) - 1.6;
yj0_ = yj1_ - rj4_h - sp_;
zb_  = boden_t + master_stuetz_h;       // Unterseite ESP-Platine

module platine(b, l, t=1.6) color("#C9A36B") cube([b, l, t]);

module rj45_1x4() {
    color("Silver") translate([-rj4_b/2, yj0_+0.2, 0]) cube([rj4_b, rj4_h, rj4_t]);
    for (i=[0:3]) color("#333") translate([-rj4_b/2 + rj4_b/8 + i*rj4_b/4 - 5.8, yj0_+1.5, -0.01]) cube([11.6, 10, 15]);
    translate([-rj4_pcb_b/2, yj0_-1.6-0.2, 0.8]) rotate([90,0,0]) mirror([0,0,1]) platine(rj4_pcb_b, rj4_pcb_h);
}
module pd_trigger() {
    translate([-5, -26-1.6, boden_t]) {
        color("#5B3A8C") cube([10, 1.0, 13.6]);
        color("Silver") translate([0.5, 1.0, -boden_t]) cube([9, 3.2, 7.5]);
    }
}
module hauptplatine() {
    translate([-platine_ly/2-2, -platine_lx/2-2, zb_]) platine(40, 60);
    // Buchsenleisten
    for (x=[-11.4, 11.4]) color("#222") translate([x-1.25, -27, zb_+1.6]) cube([2.5, 50, 8.5]);
    // Transistoren unter dem Devboard
    for (y=[-15, -5, 5, 15]) color("#222") translate([0, y, zb_+1.6]) cyl(h=4.8, d=4.6, anchor=BOT);
    // Elko, JST
    color("#1F4E9C") translate([16.5, -24, zb_+1.6]) cyl(h=11, d=6.3, anchor=BOT);
    color("White") translate([-19, 22, zb_+1.6]) cube([5.8, 7.5, 6]);
}
module devboard() {
    z = zb_ + 1.6 + 8.5;
    color("#1A1A1A") translate([-14, -27.5, z]) cube([28, 55, 1.6]);
    color("Silver") translate([-9, 9, z+1.6]) cube([18, 17.5, 3.2]);
    color("Silver") translate([-4, -28.5, z+1.6]) cube([8, 6, 3]);   // USB
}
module flamme() {
    color("#2E7D32") translate([-4, -0.8, -10]) cube([8, 1.6, 10]);
    color("#FFB300") hull() { cyl(h=0.1, d=6, anchor=BOT); up(14) sphere(d=4); up(20) sphere(d=0.6); }
}
module rohr_stueck(h) color("#8D6E63", 0.35) down(h) tube(h=h, od=rohr_da, id=rohr_di, anchor=BOT);
module schraube() color("#888") { rotate([0,90,0]) cyl(h=10, d=3, anchor=BOT); rotate([0,90,0]) up(10) cyl(h=2, d=5.5, anchor=BOT); }

// ---------------- Explosion ----------------
module beschriftung(z, txt, x0=46, x1=70) {
    color("#444") translate([x0, 0, z]) rotate([0,90,0]) cylinder(h=x1-x0, d=0.6);
    color("Black") translate([x1+2, 0, z-2.5]) rotate([0,0,12]) rotate([90,0,0]) linear_extrude(0.5) text(txt, size=5.2, font="Liberation Sans");
}

if (ansicht=="explosion") {
    B = -330;                         // Unterkante Box
    P = -55;                          // Oberkante Rohr
    D = P + 45;                       // Unterseite Deckelscheibe
    F = D + deckel_t + 28;
    W = D + deckel_t + 60;
    rotate([0,0,180]) {               // Buchsenseite nach vorn drehen
    color("#4F81BD") translate([0,0,B]) box_master();
    translate([0,0,B+70]) rj45_1x4();
    translate([0,0,B+92]) pd_trigger();
    translate([0,0,B+120]) hauptplatine();
    translate([0,0,B+165]) devboard();
    translate([0,0,P]) rohr_stueck(45);
    for (a=[45:90:315]) rotate([0,0,a]) translate([rohr_da/2+18, 0, P-4.5]) rotate([0,180,0]) schraube();
    color("#E07B39") translate([0,0,D]) up(deckel_t) xrot(180) deckel2();
    translate([0,0,F]) flamme();
    color("Ivory") translate([0,0,W]) wachs();
    }

    beschriftung(W+8,  "Wachskappe (aufgeklebt)");
    beschriftung(F+8,  "Flamme, im Deckel vergossen", 8);
    beschriftung(D-6,  "Deckel mit Stopfen + Innengewinde");
    beschriftung(P-20, "KG-Rohr DN 90, 4 Schrauben", 50, 82);
    beschriftung(B+165+zb_+12, "ESP32-Devboard (steckbar)", 30);
    beschriftung(B+120+zb_+3, "Lochraster 4x6 cm, 4x 2N2222, Elko, JST", 22);
    beschriftung(B+70+10, "RJ45 1x4 auf senkrechter Platine", 38);
    beschriftung(B+92+10, "USB-C PD-Trigger (5 V), steht in einer Tasche", 8);
    beschriftung(B+30, "Master-Box (von unten eingeschraubt)");
}

// ---------------- Draufsicht in die Master-Box ----------------
module text_oben(p, txt, s=3.2) color("Black") translate([p[0], p[1], 80]) linear_extrude(0.5) text(txt, size=s, font="Liberation Sans", halign="left", valign="center");
module linie(a, b) color("#444") hull() { translate([a[0],a[1],79]) cylinder(h=0.5, d=0.5); translate([b[0],b[1],79]) cylinder(h=0.5, d=0.5); }

module rahmen(x0, y0, b, l, z, f, w=0.8) color(f) translate([x0, y0, z]) difference() {
    cube([b, l, 0.6]); translate([w, w, -1]) cube([b-2*w, l-2*w, 3]); }

if (ansicht=="draufsicht") {
    color("#4F81BD") difference() { box_master(); translate([0,0,boden_t+master_stuetz_h-6]) cyl(h=100, d=200, anchor=BOT); }
    rj45_1x4(); pd_trigger();
    // ESP-Platine und Devboard nur als Umriss, damit man darunter sieht
    rahmen(-platine_ly/2-2, -platine_lx/2-2, 40, 60, zb_, "#B8860B", 1.0);
    rahmen(-14, -27.5, 28, 55, zb_+10.1, "Black", 0.8);
    for (x=[-11.4, 11.4]) color("#222") translate([x-1.25, -27, zb_+1.6]) cube([2.5, 50, 1]);
    for (y=[-15, -5, 5, 15]) color("#C62828") translate([0, y, zb_+1.6]) cyl(h=4.8, d=4.6, anchor=BOT);
    for (x=[-1,1], y=[-1,1]) color("#B8860B") translate([x*platine_ly/2, y*platine_lx/2, zb_]) cyl(h=1, d=6.5, anchor=BOT);
    linie([30, 12], [50, 30]);   text_oben([51, 30], "RJ45 1x4 (Steckseite im Boden)");
    linie([34, 4],  [50, 20]);   text_oben([51, 20], "senkrechte Buchsenplatine in Führungen");
    linie([19, 0],  [50, 8]);    text_oben([51, 8],  "ESP-Platine 4x6 cm quer auf 4 Stützen");
    linie([2, -15], [50, -2]);   text_oben([51, -2], "4x 2N2222 (rot) unter dem Devboard");
    linie([13, -20],[50, -12]);  text_oben([51, -12], "ESP32-Devboard (Umriss)");
    linie([5, -26], [50, -24]);  text_oben([51, -24], "USB-C PD-Trigger in Tasche");
    linie([30, -20],[50, -34]);  text_oben([51, -34], "Kondenswasser-Ablauf Ø 2");
}
