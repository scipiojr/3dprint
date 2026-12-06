// Buchse für Livarno-Lichterketten (Stecker mit 2 Rundstiften, D-Kodierung,
// Überwurfmutter auf M17-Außengewinde) zum Einbau in Gehäuse.
//
// Nachbau des Ausgangs der Original-Netzteile (Sanshan 31 V, Linked 5 V):
// glatter Schaft 5 mm, darüber Gewindekragen M17 x 1,5 (Annahme, siehe README), innen hohl für die
// 12,5-mm-Front des Steckers, mittig ein D-Steg mit zwei Kontaktbohrungen.
// Kontakte: 2-mm-Goldkontakt-Buchsen (RC-Modellbau) oder Messingrohr 3 x 0,5.
//
// z = 0 ist die Anlagefläche des Flanschs an der Gehäusewand,
// +z zeigt nach außen (Steckseite), -z ins Gehäuse.

/* [Auswahl] */
teil = "buchse"; // [buchse, gewindetest]
// Rückseite: M20-Gewinde für Standardbohrungen (Kabelverschraubung) oder glatter Zapfen
rueckseite = "m20"; // [m20, zapfen16]

/* [Front: Gewinde für die Überwurfmutter] */
gew_steigung = 1.5;     // Steigung; im Gewindetest 1,25 / 1,5 / 1,75
gew_spitze_d = 16.8;    // Außendurchmesser Gewindespitzen (Original 17,0, 0,2 Spiel)
gew_tiefe    = 0.65;    // Profiltiefe radial (Original-Kern ca. 16)
kragen_h     = 9;       // Gewindelänge
schaft_h     = 5;       // glatter Schaft zwischen Flansch und Gewinde (wie Original)
schaft_d     = 15.5;    // ca. Gewindegrund, damit die Mutter bis zum Ende des Gewindes läuft
kragen_id    = 13.0;    // innen: Steckerfront 12,5 + Spiel

/* [Front: D-Kodierung und Kontakte] */
d_breite   = 11.0;      // Durchmesser des D (gemessen)
d_hoehe    = 9.0;       // gerade Kante bis Bogen (gemessen)
d_spiel    = 0.15;      // je Seite
steg_h     = 7;         // Höhe des D-Stegs über dem Kragenboden (Annahme)
pin_abstand = 6.0;      // Mitte-Mitte (gemessen: außen 8, Pin 2)
kontakt_d  = 3.05;      // Bohrung für Goldbuchse/Messingrohr, Presssitz

/* [Rückseite] */
flansch_h   = 3;
flansch_sw  = 27;       // Sechskant über Ecken
m20_spitze_d = 19.8;    // M20 x 1,5 mit 0,2 Spiel
m20_tiefe    = 0.85;
rueck_l      = 12;      // Gewinde-/Zapfenlänge (Wand bis ca. 5 mm + Mutter)
zapfen_d     = 16;      // Variante zapfen16
kammer_d     = 14;      // Vergusskammer (bei zapfen16: 12)
boden_t      = 3;       // massiver Boden zwischen Kammer und Flansch

$fn = 96;

// ---------------------------------------------------------------- Gewinde
// Außengewinde als ein Polyeder: Radius r(phi, z) mit Trapezprofil,
// oben 1 mm Fase. Profil: Grund 25 %, Flanke, Spitze 12,5 %, Flanke, Grund.
function _prof(t) =
    t < 0.25   ? 0 :
    t < 0.4375 ? (t - 0.25) / 0.1875 :
    t < 0.5625 ? 1 :
    t < 0.75   ? 1 - (t - 0.5625) / 0.1875 : 0;
function _frac(x) = x - floor(x);

module aussengewinde(spitze_d, tiefe, steigung, h, nphi = 120, fase = 1.0) {
    rmax = spitze_d / 2;
    rmin = rmax - tiefe;
    nz = ceil(h / steigung * 24) + 1;
    function r(i, j) = let(z = h * j / (nz - 1), phi = 360 * i / nphi,
                            t = _frac((z - steigung * phi / 360) / steigung),
                            rr = rmin + tiefe * _prof(t),
                            lim = z > h - fase ? rmax - (z - (h - fase)) * (rmax - rmin + 0.1) / fase : rmax)
                        min(rr, lim);
    pts = concat(
        [for (j = [0 : nz - 1]) for (i = [0 : nphi - 1])
            let(phi = 360 * i / nphi, rr = r(i, j))
            [rr * cos(phi), rr * sin(phi), h * j / (nz - 1)]],
        [[0, 0, 0], [0, 0, h]]);
    function id(i, j) = j * nphi + (i % nphi);
    bot = nz * nphi; top = bot + 1;
    faces = concat(
        [for (j = [0 : nz - 2]) for (i = [0 : nphi - 1]) each [
            [id(i, j), id(i, j + 1), id(i + 1, j + 1)],
            [id(i, j), id(i + 1, j + 1), id(i + 1, j)]]],
        [for (i = [0 : nphi - 1]) [bot, id(i, 0), id(i + 1, 0)]],
        [for (i = [0 : nphi - 1]) [top, id(i + 1, nz - 1), id(i, nz - 1)]]);
    polyhedron(pts, faces, convexity = 6);
}

module d_form(b, hh, t) {
    // Kreis ø b, gerade Kante parallel zur x-Achse bei y = hh - b/2
    intersection() {
        cylinder(d = b, h = t);
        translate([-b, -b, -1]) cube([2 * b, b + (hh - b / 2), t + 2]);
    }
}

// ---------------------------------------------------------------- Teile
// Schaft + Gewinde; die Bohrung für die Steckerfront geht durch beide, der
// D-Steg steht auf dem Boden. Dadurch sitzt das Innere wie beim Original
// um schaft_h tiefer als das Gewinde.
module front() {
    difference() {
        union() {
            cylinder(d = schaft_d, h = schaft_h + 0.01);
            translate([0, 0, schaft_h]) aussengewinde(gew_spitze_d, gew_tiefe, gew_steigung, kragen_h);
        }
        translate([0, 0, -0.01]) cylinder(d = kragen_id, h = schaft_h + kragen_h + 1);
    }
    d_form(d_breite - 2 * d_spiel, d_hoehe - 2 * d_spiel, steg_h);
}

module rueckteil() {
    kd = rueckseite == "m20" ? kammer_d : 12;
    difference() {
        if (rueckseite == "m20")
            translate([0, 0, 0]) mirror([0, 0, 1])
                aussengewinde(m20_spitze_d, m20_tiefe, 1.5, rueck_l);
        else
            translate([0, 0, -rueck_l]) cylinder(d = zapfen_d, h = rueck_l + 0.01);
        translate([0, 0, -rueck_l - 0.01]) cylinder(d = kd, h = rueck_l - boden_t);
    }
}

module buchse() {
    difference() {
        union() {
            rueckteil();
            cylinder(d = flansch_sw, h = flansch_h, $fn = 6);
            translate([0, 0, flansch_h]) front();
        }
        // Kontaktbohrungen durchgehend, Pins auf der Kreismittelachse
        for (x = [-pin_abstand / 2, pin_abstand / 2])
            translate([x, 0, -rueck_l - 1]) cylinder(d = kontakt_d, h = 60, $fn = 32);
        // Polaritätsmarke (Punkt) auf dem Flansch auf der +x-Seite
        translate([flansch_sw / 2 - 3.5, 0, flansch_h - 0.6]) cylinder(d = 1.6, h = 1, $fn = 16);
    }
}

// Drei kurze Stummel mit 1,25 / 1,5 / 1,75 Steigung, 1-3 Punkte auf dem Fuß
module gewindetest() {
    for (k = [0 : 2]) translate([k * 30, 0, 0]) difference() {
        union() {
            cylinder(d = 26, h = 3, $fn = 6);
            translate([0, 0, 3])
                aussengewinde(gew_spitze_d, gew_tiefe, [1.25, 1.5, 1.75][k], 9);
        }
        translate([0, 0, -1]) cylinder(d = 11, h = 20);
        for (p = [0 : k]) rotate(30 + p * 15)
            translate([11, 0, 2.4]) cylinder(d = 2, h = 1, $fn = 16);
    }
}

if (teil == "buchse") buchse();
else if (teil == "gewindetest") gewindetest();
