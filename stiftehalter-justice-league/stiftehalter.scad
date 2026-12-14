// =====================================================================
// JUSTICE LEAGUE – MODULARER STIFTEHALTER  (LOW-POLY)
// innen rund, außen facettiert · Schwalbenschwanz-Verbindungen
// Logo steckbar (überstehend, AMS) oder als Relief graviert
// =====================================================================
// Benötigt: <logo_ordner><motiv>/logo_umriss.svg, logo_hellrosa.svg, logo_pink.svg, logo_dunkel.svg
// (erzeugt von werkzeuge/logo_vektorisieren.py aus <motiv>/vorlage.jpg)
// Tipp: OpenSCAD 2024+ mit Feature "manifold" rendert in Sekunden.
// =====================================================================

// ---------------- STEUERUNG ----------------
// "logo_steckbar" -> Logo als eigenes Mehrfarbteil, auf 3 verdeckten Pins
// "logo_graviert" -> Logo als Relief in die Frontfläche graviert
variante = "logo_steckbar";

// Logo-Motiv = Ordnername unter logo_ordner ("silhouette" = Heldin mit Umhang).
// Private Motive liegen im privaten Repo 3dprint-privat (nicht im öffentlichen Repo):
//   logo_ordner = "../../3dprint-privat/stiftehalter-justice-league/logo/"; logo_motiv = "<name>";
logo_ordner = "logo/";
logo_motiv  = "silhouette";

// "alles" | "vorne" | "becher_mitte" | "becher_rechts" | "becher_links"
// "deckel"          -> Bajonett-Deckel der Sandkammer (Druck: kopfüber, Münzschlitz unten)
// "bajonett_test"   -> kurzer Ring mit Bajonett zum Testen der Passung (wenige Minuten Druck)
// "logo_basis" | "logo_weiss" | "logo_hellrosa" | "logo_pink" | "logo_dunkel" | "logo_komplett"
part = "alles";

$fn = 120;   // nur für die runden Innenseiten

// ---------------- ALLGEMEIN ----------------
wand   = 3.2;   // minimale Wandstärke
boden  = 4;

// ---------------- TEILE ----------------
// Innen-Ø, Höhe, Facetten-Anzahl, Außenradius (Mittelwert der Facetten), Zufalls-Seed
// Logo-Becher: "gross" = ursprüngliche Fassung (Ø96 x 125, Seitenbecher bei 15°/165°, ohne Sandkammer),
// "kompakt" = Fassung vom 10.–13.12.2026 (Ø81 x 110, 25°/155°, Sandkammer mit Bajonett-Deckel).
// Die Seitenbecher sind in beiden Fassungen dieselben (jüngste Fassung vom 13.12.).
vorne_fassung = "gross";
gross = vorne_fassung == "gross";
vorne_di  = gross ? 96 : 81;  vorne_h  = gross ? 125 : 110; vorne_n  = 9;
vorne_r   = gross ? 59 : 50;  vorne_seed  = 11;
mitte_di  = 80;  mitte_h  = 150; mitte_n  = 9; mitte_r  = 49;   mitte_seed  = 23;
links_di  = 62;  links_h  = 115; links_n  = 8; links_r  = 39.5; links_seed  = 37;
rechts_di = 56;  rechts_h = 90;  rechts_n = 7; rechts_r = 37;   rechts_seed = 41;
mit_links = true;
mit_mitte = false;    // hinterer Becher (seit 10.12.2026 weggelassen: Halter war zu wuchtig)

// Richtung, in der die Becher am vorderen Teil sitzen (0° = rechts, 90° = hinten)
mitte_w  = 90;
rechts_w = gross ? 15 : 25;    // gross: ursprüngliche Winkel; kompakt: weit außen, wenig zurückgesetzt
links_w  = gross ? 165 : 155;

// ---------------- LOW-POLY-FORM ----------------
// Höhenstufen (Anteil der Höhe), Verdrehung je Stufe (Anteil einer Facette),
// Radiusfaktor je Stufe. Zwischen den Stufen entstehen die Dreiecksfacetten.
lp_z     = [0, 0.22, 0.58, 0.85, 1];
lp_dreh  = [0, 0.5, 0.1, 0.55, 0.15];
lp_r     = [0.98, 1.05, 1.0, 1.06, 1.0];
// eigene Stufen für das Vorderteil: Frontfeld liegt im mittleren Ring,
// darüber und darunter laufen die Facetten schräg zurück
vorne_lp_z    = [0, 0.3, 0.75, 1];
vorne_lp_dreh = [0, 0.5, 0.08, 0.55];
vorne_lp_r    = [0.97, 1.04, 1.04, 0.96];
lp_jitter_r = 0.02;   // ±2 % Radius-Zufall je Ecke
lp_jitter_a = 4;      // ±4° Winkel-Zufall je Ecke

// ---------------- KONTAKTFLÄCHEN ----------------
kontakt_b   = 34;     // Breite der planen Anlageflächen zwischen den Teilen
// Höhe von Anlagefeld und Nut an den Seitenbechern (fest, damit die gedruckten Seitenbecher
// zu beiden Fassungen des Logo-Bechers passen; = vorne_h der kompakten Fassung)
seiten_kontakt_h = 110;
// Beide Teile einer Verbindung bekommen ein gleich großes planes Feld: kontakt_b breit,
// so hoch wie das niedrigere Teil. Die Facetten beider Körper bleiben hinter der Ebene
// und laufen ringsum schräg auf das Feld zu.
// Planes Frontfeld (nur so groß wie nötig, ringsum angeschrägt)
front_b_steckbar = 70;  front_h_steckbar = 70;   // trägt die Pins
front_b_graviert = gross ? 88 : 78;  front_h_graviert = gross ? 86 : 76;   // trägt das Relief

// ---------------- SCHWALBENSCHWANZ ----------------
sw_t      = 4.0;      // Tiefe
sw_bb     = 10.0;     // Breite am Fuß
sw_bt     = 13.0;     // Breite außen  (Flanken ca. 20°)
sw_spiel  = 0.20;     // Spiel pro Seite
sw_rand   = 12;       // Abstand Schienenende zur Oberkante des niedrigeren Teils
sw_fase   = 1.5;      // Einführfase unten in der Nut

// Abstände Mitte -> Anlageebene
// größter Radius eines Low-Poly-Körpers (Radiusfaktor + Zufall)
function lp_rmax(r, lr) = r * max(lr) * (1 + lp_jitter_r);
// Anlageebenen liegen vor allen Facetten, damit die Felder genau kontakt_b breit sind
// gross: Werte der ursprünglichen Fassung (breite plane Anlage, Frontfeld bei 62 mm)
s_vorne_kontakt = gross ? vorne_di/2 + wand + 0.8
                        : max(vorne_di/2 + wand + 0.8, lp_rmax(vorne_r, vorne_lp_r) + 0.5);   // Schienen
s_front         = gross ? 62 : ceil(lp_rmax(vorne_r, vorne_lp_r)) + 1;                   // Logo-Frontfeld
function s_becher(di, r) = max(di/2 + wand + sw_t + sw_spiel + 2, lp_rmax(r, lp_r) + 0.5); // Nut

// ---------------- SANDKAMMER (vorderer Becher) ----------------
// Unten im vorderen Becher eine Kammer für Sand o. Ä., innen verschlossen mit einem
// Bajonett-Deckel: 3 Nasen durch 3 Schlitze einsetzen, mit einer Münze im Schlitz
// rechtsherum (im Uhrzeigersinn) drehen, bis er hinter der Rastnase einrastet.
ballast      = !gross;   // Sandkammer nur in der kompakten Fassung
kammer_h     = 26;     // Nutboden über dem Becherboden innen (Kammerhöhe bis Ring ≈ kammer_h - 5)
bj_ring      = 4;      // Ring nach innen: Bohrung = vorne_di - 2*bj_ring
bj_n         = 3;      // Anzahl Nasen
bj_breite    = 20;     // Winkelbreite einer Nase (°)
bj_dreh      = 35;     // Drehweg zum Schließen (°)
bj_nut_h     = 3.5;    // Nuthöhe außen (Decke steigt nach innen mit 45°)
bj_spiel     = 0.35;   // Spiel Deckel–Bohrung und Nase–Nut radial
bj_spiel_z   = 0.3;    // Spiel Nase–Nutdecke senkrecht
bj_fase      = 1.0;    // Zusatzfreiraum an der angefasten Nasen-Oberseite (13.12.: Deckel klemmte im Bajonett)
bj_rast_abfall = 2.5;  // Winkel, auf dem die Rampe hinter dem Kamm abfällt (°)
bj_rast_h    = 0.6;    // Höhe des Rampenkamms im Nutboden (Deckel hebt sich nur an; Nutspiel darüber 1,3)
deckel_t     = 6.5;    // Deckeldicke
muenze_l     = 27;     // Münzschlitz: Länge (2 € = 25,75 mm Ø)
muenze_b     = 2.7;    // Breite (1 € = 2,33 mm, 2 € = 2,2 mm dick)
muenze_t     = 3;      // Tiefe

// ---------------- LOGO ----------------
logo_svg_b  = 100;   // alle Logo-SVGs: 100 x 100 mm, Logo mittig

logo_b        = 100;   // steckbares Logo: größte Ausdehnung (verdeckt das 70-mm-Pinfeld komplett)
logo_z        = gross ? 64 : 57;
logo_farbe_t  = 0.6;
logo_basis_t  = 2.6;
// Unsichtbare Pins auf der Logo-Rückseite: Position [x, y] von vorn gesehen,
// relativ zur Logomitte
logo_pins     = [[0, 24], [-20, -18], [20, -18]];
pin_d         = 5.0;
pin_h         = 6.0;
pin_loch_d    = 5.3;   // Loch als Tropfen (druckt ohne Stützen)
pin_loch_t    = 6.6;

gravur_b      = gross ? 82 : 72;    // graviertes Logo: Breite (passt auf die 78-mm-Frontfläche)
gravur_z      = gross ? 64 : 57;
gravur_dunkel = 1.0;
gravur_pink   = 0.6;
gravur_hell   = 0.3;

// =====================================================================
// SYSTEMSTEUERUNG
// =====================================================================
logo_t = logo_farbe_t + logo_basis_t;

if (part == "alles") {
    color("HotPink")  vorne();
    if (mit_mitte) color("DeepPink") platziere(mitte_w, mitte_di, mitte_r) becher_mitte();
    color("Orchid")   platziere(rechts_w, rechts_di, rechts_r) becher_rechts();
    if (mit_links) color("MediumVioletRed") platziere(links_w, links_di, links_r) becher_links();
    if (variante == "logo_steckbar") logo_montiert() logo_komplett();
    if (ballast) color("Gold") translate([0, 0, boden + kammer_h]) rotate([0, 0, -bj_dreh]) deckel();
}
else if (part == "vorne")         vorne();
else if (part == "deckel")        rotate([180, 0, 0]) translate([0, 0, -deckel_oben]) deckel();
else if (part == "bajonett_test") bajonett_test();
else if (part == "becher_mitte")  becher_mitte();
else if (part == "becher_rechts") becher_rechts();
else if (part == "becher_links")  becher_links();
else if (part == "logo_basis")    logo_basis();
else if (part == "logo_weiss")    logo_schicht("weiss");
else if (part == "logo_hellrosa") logo_schicht("hellrosa");
else if (part == "logo_pink")     logo_schicht("pink");
else if (part == "logo_dunkel")   logo_schicht("dunkel");
else if (part == "logo_komplett") logo_komplett();

// =====================================================================
// LOW-POLY-KÖRPER
// flaechen = [[Winkel, Abstand, Breite], ...] -> plane, senkrechte Flächen
// =====================================================================
module lp_scheibe(r, n, i, z, seed, ld, lr) {
    jr = rands(-lp_jitter_r, lp_jitter_r, n, seed + 100*i);
    ja = rands(-lp_jitter_a, lp_jitter_a, n, seed + 100*i + 50);
    translate([0, 0, z]) linear_extrude(0.01)
        polygon([for (k = [0 : n-1])
            let(a = (k + ld[i]) * 360/n + ja[k], rr = r * lr[i] * (1 + jr[k]))
            [rr * cos(a), rr * sin(a)]]);
}
// f = [Winkel, Abstand, Breite, (z von), (z bis)] – ohne z-Angaben volle Höhe
module flaechen_streifen(flaechen, z0, z1) {
    for (f = flaechen) {
        a = max(z0, len(f) > 3 ? f[3] : z0);
        b = min(z1, len(f) > 4 ? f[4] : z1);
        if (b > a)
            rotate([0, 0, f[0] - 90]) translate([-f[2]/2, f[1] - 0.01, a])
                cube([f[2], 0.01, b - a]);
    }
}
module lp_ring(r, n, i, z0, z1, h, seed, ld, lr, lz) {
    lp_scheibe(r, n, i,   i == 0 ? 0 : z0, seed, ld, lr);
    lp_scheibe(r, n, i+1, i + 1 == len(lz) - 1 ? h - 0.01 : z1, seed, ld, lr);
}
module lowpoly(r, h, n, seed, flaechen, lz = lp_z, ld = lp_dreh, lr = lp_r) {
    difference() {
        for (i = [0 : len(lz) - 2]) {
            z0 = lz[i] * h;  z1 = lz[i+1] * h;
            // Ring ohne Felder, dazu je Feld eine eigene Hülle: jedes Feld erzeugt nur
            // örtliche Schrägen (eine gemeinsame Hülle spannte große Flächen zwischen den Feldern)
            hull() lp_ring(r, n, i, z0, z1, h, seed, ld, lr, lz);
            for (f = flaechen) hull() {
                lp_ring(r, n, i, z0, z1, h, seed, ld, lr, lz);
                flaechen_streifen([f], z0, z1);
            }
        }
        // alles, was über eine Anlageebene hinausragt, plan abschneiden
        for (f = flaechen)
            rotate([0, 0, f[0] - 90]) translate([-200, f[1], -1]) cube([400, 200, h + 2]);
    }
}

// =====================================================================
// SCHWALBENSCHWANZ  (Gelenk-Koordinaten: y=0 Kontaktebene, +y in das Teil mit Nut)
// =====================================================================
module sw_2d() {
    polygon([[-sw_bb/2, -1], [sw_bb/2, -1], [sw_bb/2, 0],
             [sw_bt/2, sw_t], [-sw_bt/2, sw_t], [-sw_bb/2, 0]]);
}
module sw_nut_2d(extra = 0) offset(delta = sw_spiel + extra) sw_2d();
module sw_schiene(z0, z1) translate([0, 0, z0]) linear_extrude(z1 - z0) sw_2d();
module sw_nut_unten_offen(z1) {
    translate([0, 0, -1]) linear_extrude(z1 + 1) sw_nut_2d();
    translate([0, 0, -1]) linear_extrude(1 + sw_fase) sw_nut_2d(0.5);
}

// =====================================================================
// BECHER (Anlagefläche lokal bei -Y)
// =====================================================================
module platziere(w, di, r) {
    translate((s_vorne_kontakt + s_becher(di, r)) * [cos(w), sin(w), 0])
        rotate([0, 0, w - 90]) children();
}
module becher(di, h, n, r, seed) {
    s = s_becher(di, r);
    difference() {
        // Anlagefeld so hoch wie das niedrigere der beiden Teile (gleich groß wie am vorderen Becher)
        lowpoly(r, h, n, seed, [[270, s, kontakt_b, 0, min(h, seiten_kontakt_h)]]);
        translate([0, 0, boden]) cylinder(h = h, d = di);
        translate([0, -s, 0]) sw_nut_unten_offen(min(h, seiten_kontakt_h) - sw_rand + 0.4);
    }
}
module becher_mitte()  becher(mitte_di,  mitte_h,  mitte_n,  mitte_r,  mitte_seed);
module becher_rechts() becher(rechts_di, rechts_h, rechts_n, rechts_r, rechts_seed);
module becher_links()  becher(links_di,  links_h,  links_n,  links_r,  links_seed);

// =====================================================================
// VORDERES TEIL
// =====================================================================
module vorne() {
    becher_liste = concat(mit_mitte ? [[mitte_w, mitte_h]] : [], [[rechts_w, rechts_h]],
                          mit_links ? [[links_w, links_h]] : []);
    steck = variante == "logo_steckbar";
    fb = steck ? front_b_steckbar : front_b_graviert;
    fh = steck ? front_h_steckbar : front_h_graviert;
    fz = steck ? logo_z : gravur_z;
    flaechen = concat([[270, s_front, fb, fz - fh/2, fz + fh/2]],
                      [for (b = becher_liste) gross ? [b[0], s_vorne_kontakt, kontakt_b]   // ursprünglich: volle Höhe
                                                    : [b[0], s_vorne_kontakt, kontakt_b, 0, min(b[1], vorne_h)]]);
    difference() {
        union() {
            lowpoly(vorne_r, vorne_h, vorne_n, vorne_seed, flaechen,
                    vorne_lp_z, vorne_lp_dreh, vorne_lp_r);
            for (b = becher_liste)
                rotate([0, 0, b[0] - 90]) translate([0, s_vorne_kontakt, 0])
                    sw_schiene(0, min(b[1], vorne_h, seiten_kontakt_h) - sw_rand);   // passt in die Nut der Seitenbecher
        }
        translate([0, 0, boden]) cylinder(h = vorne_h, d = vorne_di);
        if (variante == "logo_steckbar")
            for (pp = logo_pins)   // Pin-Löcher in der Front
                translate([pp[0], -s_front - 0.01, logo_z + pp[1]]) rotate([-90, 0, 0])
                    linear_extrude(pin_loch_t + 0.01) rotate(180) tropfen_2d(pin_loch_d); // Spitze oben
        if (variante == "logo_graviert") logo_gravur();
    }
    if (ballast) translate([0, 0, boden + kammer_h]) bajonett_ring();
}

// =====================================================================
// SANDKAMMER: Bajonett-Ring (im vorderen Becher) und Deckel
// Koordinaten: z = 0 auf dem Nutboden; Nase k sitzt beim Einsetzen bei bj_winkel(k)
// und nach dem Schließen bei bj_winkel(k) - bj_dreh (rechtsherum von oben gesehen).
// =====================================================================
bj_rw = vorne_di / 2;            // Becherwand innen
bj_rb = bj_rw - bj_ring;         // Bohrung des Rings
bj_rn = bj_rw - 1;               // Nut-/Schlitzgrund
bj_oben = bj_nut_h + (bj_rn - bj_rb) + 3;   // Ringoberkante über Nutboden
deckel_oben = deckel_t - 1.5;               // Deckel: z von -1,5 bis deckel_oben
function bj_winkel(k) = 90 + k * 360 / bj_n;

module bajonett_ring() {
    difference() {
        // Ring mit 45°-Fasen oben und unten (stützenfrei)
        rotate_extrude($fn = 180) polygon([
            [bj_rw + 0.5, -bj_ring - 1.5], [bj_rw, -bj_ring - 1], [bj_rb, -1],
            [bj_rb, bj_oben], [bj_rw, bj_oben + bj_ring], [bj_rw + 0.5, bj_oben + bj_ring]]);
        for (k = [0 : bj_n - 1]) {
            // senkrechter Einführschlitz, oben offen
            rotate([0, 0, bj_winkel(k) - (bj_breite + 2) / 2])
                rotate_extrude(angle = bj_breite + 2, $fn = 180)
                    polygon([[bj_rb - 1, 0], [bj_rn, 0], [bj_rn, bj_oben + bj_ring + 1], [bj_rb - 1, bj_oben + bj_ring + 1]]);
            // waagerechte Nut, Decke steigt nach innen mit 45°
            rotate([0, 0, bj_winkel(k) - bj_dreh - bj_breite / 2 - 1])
                rotate_extrude(angle = bj_dreh + bj_breite + 2, $fn = 180)
                    polygon([[bj_rb - 1, 0], [bj_rn, 0], [bj_rn, bj_nut_h],
                             [bj_rb, bj_nut_h + (bj_rn - bj_rb)], [bj_rb - 1, bj_nut_h + (bj_rn - bj_rb)]]);
        }
    }
    // Rastrampe auf dem Nutboden (seit 13.12.: sanft ansteigend, hinten kurz abfallend, keine Kante):
    // Die Nase hebt sich beim Schließen langsam an und fällt hinter dem Kamm wieder ab.
    for (k = [0 : bj_n - 1]) rotate([0, 0, bj_winkel(k)]) rast_rampe();
}

// Profil der Rampe in Grad ab Einsetzposition (negativ = Schließrichtung)
rast_ende  = -(bj_dreh - bj_breite / 2 - 1);      // 1° vor der Nasen-Hinterkante in Endstellung
rast_kamm  = rast_ende + bj_rast_abfall;
rast_start = -bj_breite / 2 - 1;                  // hinter der Einführschlitz-Kante
function sm(t) = 3 * t * t - 2 * t * t * t;       // weiche Überblendung
function rast_f(w) =
    w >= rast_start ? 0 :
    w >= rast_kamm  ? bj_rast_h * sm((rast_start - w) / (rast_start - rast_kamm)) :
    w >= rast_ende  ? bj_rast_h * (1 - sm((rast_kamm - w) / (rast_kamm - rast_ende))) : 0;

module rast_scheibe(w, h) {
    rotate([0, 0, w]) rotate_extrude(angle = 0.02, $fn = 360)
        polygon([[bj_rb, -0.01], [bj_rn + 0.01, -0.01], [bj_rn + 0.01, max(h, 0.001)], [bj_rb, max(h, 0.001)]]);
}
module rast_rampe() {
    ws = concat([for (w = [rast_start : -1 : rast_kamm]) w], [for (w = [rast_kamm : -0.5 : rast_ende]) w], [rast_ende]);
    for (i = [0 : len(ws) - 2])
        hull() { rast_scheibe(ws[i], rast_f(ws[i])); rast_scheibe(ws[i + 1], rast_f(ws[i + 1])); }
}

module deckel() {
    rd = bj_rb - bj_spiel;
    difference() {
        union() {
            translate([0, 0, -1.5]) cylinder(h = deckel_t, r = rd, $fn = 180);
            // Nasen: Unterseite flach (liegt auf dem Nutboden), Oberseite 45° parallel zur Nutdecke
            for (k = [0 : bj_n - 1])
                rotate([0, 0, bj_winkel(k) - bj_breite / 2])
                    rotate_extrude(angle = bj_breite, $fn = 120) polygon([
                        [rd - 1, 0], [bj_rn - bj_spiel, 0],
                        [bj_rn - bj_spiel, bj_nut_h + bj_spiel - bj_spiel_z - bj_fase],
                        [bj_rn - (deckel_oben - bj_nut_h + bj_spiel_z + bj_fase), deckel_oben],
                        [rd - 1, deckel_oben]]);
        }
        // Münzschlitz (Sackloch von oben)
        translate([0, 0, deckel_oben - muenze_t + muenze_l]) cube([muenze_l, muenze_b, 2 * muenze_l], center = true);
    }
}

// Testring: Bajonett-Ring in einem kurzen Rohr mit Boden-Flansch, zum Prüfen der Passung
module bajonett_test() {
    translate([0, 0, bj_ring + 1.5]) {
        bajonett_ring();
        difference() {
            translate([0, 0, -bj_ring - 1.5]) cylinder(h = bj_oben + 2 * bj_ring + 1.5, r = bj_rw + 1.6, $fn = 180);
            translate([0, 0, -bj_ring - 2]) cylinder(h = bj_oben + 2 * bj_ring + 3, r = bj_rw, $fn = 180);
        }
    }
}

// =====================================================================
// LOGO
// =====================================================================
module logo_svg(name, breite) {
    scale(breite / logo_svg_b)
        translate([-logo_svg_b/2, -logo_svg_b/2]) import(str(logo_ordner, logo_motiv, "/logo_", name, ".svg"));
}
module logo_flaeche(name, breite) {   // Farbflächen ohne Überlappung
    if (name == "dunkel") logo_svg("dunkel", breite);
    else if (name == "pink") difference() { logo_svg("pink", breite); logo_svg("dunkel", breite); }
    else if (name == "hellrosa") difference() {
        logo_svg("hellrosa", breite); logo_svg("dunkel", breite); logo_svg("pink", breite);
    }
    else if (name == "weiss") offset(delta = -0.02) difference() {   // trennt sich berührende Inseln
        logo_svg("umriss", breite);
        logo_svg("dunkel", breite); logo_svg("pink", breite); logo_svg("hellrosa", breite);
    }
    else if (name == "umriss") logo_svg("umriss", breite);
}

// steckbar – Druckorientierung: Sichtseite unten (gespiegelt), Schiene oben
module logo_schicht(name) linear_extrude(logo_farbe_t) mirror([1, 0]) logo_flaeche(name, logo_b);
module logo_basis() {
    translate([0, 0, logo_farbe_t]) linear_extrude(logo_basis_t)
        mirror([1, 0]) logo_flaeche("umriss", logo_b);
    // Pins auf der Rückseite (zeigen beim Druck nach oben, von vorn unsichtbar)
    for (pp = logo_pins) translate([-pp[0], pp[1], logo_t - 0.01]) {
        cylinder(h = pin_h - 0.8, d = pin_d);
        translate([0, 0, pin_h - 0.8]) cylinder(h = 0.8, d1 = pin_d, d2 = pin_d - 1);
    }
}
// Tropfenform: Kreis mit 45°-Spitze nach oben (+y) -> waagerechtes Loch ohne Stützen
module tropfen_2d(d) {
    hull() { circle(d = d, $fn = 48); translate([0, d/2 / cos(45) ]) square(0.01, center = true); }
}
module logo_komplett() {
    color("White")   logo_basis();
    color("White")   logo_schicht("weiss");
    color("#F6A8CD") logo_schicht("hellrosa");
    color("#DE2476") logo_schicht("pink");
    color("#5C0632") logo_schicht("dunkel");
}
module logo_montiert() {
    multmatrix([[-1, 0, 0, 0], [0, 0, 1, -s_front - logo_t], [0, 1, 0, logo_z], [0, 0, 0, 1]])
        children();
}

// graviert – Relief in der Frontfläche
module logo_gravur() {
    logo_gravur_ebene("dunkel", gravur_dunkel);
    logo_gravur_ebene("pink",   gravur_pink);
    logo_gravur_ebene("hellrosa", gravur_hell);
}
// Eine Relief-Ebene; 0,02 mm aufgeweitet, damit sich keine Flächen nur über Eck berühren
module logo_gravur_ebene(name, tiefe) {
    multmatrix([[1, 0, 0, 0], [0, 0, 1, -s_front - 1], [0, 1, 0, gravur_z], [0, 0, 0, 1]])
        linear_extrude(1 + tiefe) offset(delta = 0.02) logo_flaeche(name, gravur_b);
}
