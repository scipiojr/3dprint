// =====================================================================
//  LED-Adventskerze aus KG-Rohr DN 90  –  parametrisches Modell
//  Teile: Rohreinsatz-Box, Deckel, Wachskappe (Ring), Wachsläufer
//  Benötigt BOSL2 (https://github.com/BelfrySCAD/BOSL2) im Library-Ordner
//
//  Variante 1: Box steckt im Rohr (Innengewinde), Deckel mit Außengewinde wird eingeschraubt
//  Variante 2: Deckel steckt im Rohr (Innengewinde), Box mit Außengewinde wird von unten
//              eingeschraubt – Elektronik kommt nach unten raus, Deko bleibt oben fest
//
//  Teil wählen:  teil = "box_master" | "box_slave" | "niederhalter" | "deckel" | "wachs" | "laeufer"
//                 | "box" (einfache Box) | "baugruppe" | "schnitt"
//  Alle Teile sind bereits in Druckorientierung ausgerichtet
//  (Deckel liegt mit der Oberseite auf dem Bett).
// =====================================================================
include <BOSL2/std.scad>
include <BOSL2/threading.scad>

teil = "baugruppe";      // per -D teil=... überschreibbar
gel_stab = 10;         // nur Ansicht gel_baugruppe: Stab-Ø bzw. Dicke Flacheisen
gel_flach = 0;         // nur Ansicht: Breite Flacheisen (0 = runder Stab)
variante = 2;          // 1 oder 2 (siehe oben)

/* [Rohr] */
rohr_di      = 85.4;   // Innendurchmesser gemessen
rohr_da      = 90.0;   // Außendurchmesser gemessen
spiel_rohr   = 0.6;    // Durchmesser-Spiel Box im Rohr (0.4 = stramm, 0.8 = locker)

/* [Box / Rohreinsatz] */
box_h        = 50;     // Höhe der einfachen Boxen (teil="box")
master_h     = 60;     // Höhe Master-Box (RJ45 4-fach + ESP32)
slave_h      = 30;     // Höhe Slave-Box (RJ45 vertikal)
box_wand     = 2.4;
boden_t      = 2.4;
gew_d        = 80;     // Nenndurchmesser Gewinde
gew_p        = 3;      // Steigung
gew_l        = 8;      // Gewindelänge (8 mm = 2,7 Gänge, reicht für die leichte Box)
gew_slop     = 0.2;    // BOSL2-Spiel: Innengewinde wird um 4*slop größer (0.15 stramm … 0.25 locker)

// Schraubblöcke (4 Stück, von außen durch die Rohrwand)
schraub_abst = 27;     // Lochmitte unter Oberkante Rohr / Box
schraub_loch = 2.6;    // 2.6 = Kernloch für 3er Blechschraube bzw. Durchgang M3-Mutter-Variante
mutter_sw    = 5.8;    // M3-Mutter SW 5.5 + Spiel
mutter_h     = 2.8;    // M3-Mutter 2.4 + Spiel
mit_mutter   = true;   // nur Variante 1: Mutternschlitz von oben einschieben
// Variante 2 (Deckel-Stopfen): Sacklöcher von außen, OHNE Verbindung nach innen (kein Wasserweg zur Elektronik)
befestigung  = "einsatz"; // "einsatz" = Gewinde-Einschmelzmutter M3, "blech" = Blechschraube direkt ins Sackloch
einsatz_d    = 4.0;    // Bohrung für M3-Einschmelzmutter (Herstellerangabe prüfen, oft 4,0–4,2)
einsatz_t    = 6.7;    // Tiefe (Einsatz 5,7 + 1)
blech_d      = 2.6;    // Kernloch 3er Blechschraube
blech_t      = 9;      // Tiefe Sackloch

// Kabeldurchführungen im Boden
kabel_anz    = 2;      // Master-Kerze z. B. 4 (Netzteil + 3 Abgänge)
kabel_d      = 7;      // Loch-Ø (für PG7-Verschraubung: 12.5)
kamin_h      = 6;      // Kragen um das Loch (Tropfschutz innen)
ablauf_d     = 2;      // Kondenswasser-Ablauf (0 = keine Abläufe)

// Lochrasterplatine
platine_lage = "liegend"; // "liegend" = auf 4 Abstandshaltern, "stehend" = Führungsschienen, "keine"
platine_b    = 60;     // liegend: 60x40 (Standard 4x6 cm), stehend: Breite bis 70
platine_l    = 40;
platine_lx   = 56;     // Lochabstand der Befestigungslöcher (4x6-Platine: 56 x 36)
platine_ly   = 36;
platine_t    = 1.6;
stuetz_h     = 10;     // Höhe der Abstandshalter über dem Boden
stuetz_loch  = 2.2;    // Kernloch für M2.5- oder 2,2er Blechschraube

/* [Buchsen – Master (bitte nachmessen!)] */
// RJ45 1x4, abgewinkelt (21 mm). Steckgesicht liegt bündig im Boden, Platine steht senkrecht
rj4_b        = 64.0;   // Breite über 4 Ports
rj4_h        = 13.5;   // Höhe des Steckgesichts (senkrecht zur Platine)
rj4_t        = 21.0;   // Tiefe (Steckrichtung) = ragt so weit in die Box
rj4_pcb_b    = 70;     // Breite der senkrechten Lochrasterplatine für die Buchse
rj4_pcb_h    = 24;     // Höhe dieser Platine (Oberkante wird von der ESP-Platine gehalten)
// USB-C PD-Trigger (ca. 13,5 x 10 mm), steht senkrecht, Buchse nach unten
usbc_pl_b    = 10.4;   // Platinenbreite + Spiel
usbc_pl_d    = 4.4;    // Dicke inkl. Buchse + Spiel
usbc_mund_b  = 9.4;    // Öffnung im Boden (Steckerkragen 8,9 x 3,3)
usbc_mund_d  = 3.8;
usbc_tasche_h= 12;
// ESP-Platine (4x6 cm) liegt quer: Löcher 36 (X) x 56 (Y)
master_stuetz_h = 23;  // Platinenunterseite bei boden_t + 23

/* [Buchse – Slave (bitte nachmessen!)] */
// RJ45 vertikal auf Adapterplatine, Steckgesicht bündig im Boden, Platine liegt oben auf dem Schacht
rjv_b        = 16.2;   // Buchsenkörper X
rjv_l        = 16.4;   // Buchsenkörper Y
rjv_h        = 14.0;   // Höhe Buchsenkörper unter der Adapterplatine
rjv_pcb_b    = 30;     // Adapterplatine X
rjv_pcb_l    = 26;     // Adapterplatine Y
rjv_pcb_t    = 1.6;

/* [Schlüssel zum Ein-/Ausdrehen der Box] */
schl_loch_d  = 4.0;    // 2 Sacklöcher im Boxboden (von unten), auch für Spitzzange
schl_loch_t  = 5;      // Tiefe
schl_abst    = 40;     // Abstand der Löcher
schl_y       = -12;    // Lage der Lochreihe (frei von Buchsen, Tasche und Stützen)
griffstab_d  = 22.0;   // Rundholz (gemessen 21,7 mm) als Verlängerung, 0,3 mm Spiel
schl_stift   = 2.6;    // Kernloch für 2 Schrauben M3 x 12 als Stifte

/* [Fußplatte für Zaunpfosten (optional)] */
pfosten_x    = 60.5;   // Pfosten Außenmaß lange Seite (gemessen)
pfosten_y    = 42.1;   // Pfosten Außenmaß kurze Seite (gemessen)
pfosten_spiel= 0.8;    // Spiel gesamt je Richtung
anschlag     = false;  // optionaler Höhenanschlag (Nasen oben an den Eckwinkeln)
anschlag_tiefe = 40;   // mit Anschlag: so tief geht der Pfosten ins Rohr
fuss_h_flach = 30;     // ohne Anschlag: Höhe der flachen Fußplatte (Führung + Klemmschraube)
fuss_h       = anschlag ? anschlag_tiefe + 10.4 : fuss_h_flach;   // Höhe Rahmen/Hülse
fuss_boden   = false;  // false = unten offen (Hülse trägt); true = geschlossener Boden mit Abflusslöchern
kabel_kanal  = 48;     // freier Kabelkanal neben dem Pfosten (+Y-Seite), dort keine Schenkel-Verstärkung
kabel_b      = 47;     // nur mit Boden: Kabelaussparung neben dem Pfosten (+Y-Seite): Breite
kabel_t      = 16.5;   // ... Tiefe ab Pfostenfläche (RJ45-Stecker 16 x 15 + 3 LAN + 1 USB)
fuss_wand    = 3;      // Wandstärke der Eckwinkel
klemm        = true;   // Klemmschraube M6 (Gewindestift) mit eingelassener Mutter
gel_vorbereitet = true; // 4 Einschmelzmuttern M3 unten in den Eckwinkeln, um optional den Geländerhalter anzuschrauben
klemm_z      = 20;     // Höhe der Klemmschraube über Unterseite Fußplatte
mutter6_sw   = 10.4;   // M6-Mutter SW 10 + Spiel
mutter6_h    = 5.4;    // M6-Mutter 5 + Spiel

/* [Fußplatte für die Muffenseite] */
muffe_di     = 91.2;   // Innen-Ø der Muffe (gemessen; ohne bzw. hinter dem Dichtring)
muffe_da     = 99;     // Außen-Ø der Muffe = Flansch-Ø (GESCHÄTZT, bitte nachmessen)

/* [Geländerhalter: Klemme + Druckschraube, wird unter die Fußplatte geschraubt] */
gel_stab_max = 20;     // dickster runder Stab bzw. dickstes Flacheisen (Dicke), mm
gel_auflage  = 10;     // ebene Auflage für Flacheisen neben der Rille (+Y), mm
gel_stab_min = 3;      // dünnster Geländerstab
gel_breite   = 50;     // Breite der Klemme längs des Stabs
gel_mund     = 14;     // halbe Öffnung der 90°-Rille (Rille ist 2 × gel_mund breit)
gel_ueber    = 3;      // Material über der Rillenspitze
gel_wange    = 10;     // Dicke der Wange (Rücken der Klemme)
gel_bruecke  = 14;     // Dicke der Brücke = tragende Gewindelänge
gel_luft     = 2;      // Luft beim Einfädeln des dicksten Stabs
gel_schr_d   = 16;     // Druckschraube Ø (gedruckt)
gel_schr_p   = 3;      // Steigung
gel_slop     = 0.2;    // Spiel Innengewinde (BOSL2 $slop)
gel_knauf_d  = 34;
gel_knauf_h  = 12;
gel_nase_l   = 10;     // kegelige Nase: passt in die Rille bis zum dünnsten Stab
gel_nase_d   = 6;

/* [Variante 2: Kerzen-Box mit Anschlusskabeln (seriell, 12 V)] */
b_h          = 32;     // Höhe der Box B (inkl. 7 mm Gewindehals)
b_kabel_d    = 5.5;    // Kabeldurchführung für die Anschlusskabel (DC-Kabel ca. 3,5–5 mm)
b_kabel_x    = 29;     // Lage der beiden Durchführungen (±X, neben der quer liegenden Platine)
b_stuetz_h   = 5;      // Abstand Platine 4x6 cm über dem Boden

/* [Deckel] */
deckel_t     = 4;      // Dicke Deckelscheibe (liegt auf Rohrrand)
// Flammenplatine (gemessen 07.12.2026): 9 mm breit, höchstens 2 mm dick. Die Flamme reicht 6,9 mm unter die
// LED, daran schließt nahtlos der einzige Chip der Platine an. haut_t folgt weiter unten (nach spiegel_mitte).
flpl_b       = 9;      // Breite der Flammenplatine
flpl_d       = 2;      // Dicke (max.)
led_h        = 6.9;    // Flamme unter der LED bis zum Chip
led_unter    = 0.5;    // LED-Unterkante liegt so viel unter dem Wachsspiegel, also im Wachs (beim Vergießen einstellen)
verguss_vor  = 0.6;    // Der Verguss beginnt so viel über dem ersten Chip
spiel_schlitz= 0.4;    // Spiel im Schlitz um die Platine (gesamt je Maß)
flamme_b     = flpl_b + spiel_schlitz;      // Schlitz durch die Haut (Deckel; Wachskappe plus schlitz_spiel)
flamme_d     = flpl_d + spiel_schlitz;
pcb_b        = flpl_b + 1;                  // Gießtasche: Platine + Raum für Epoxid
pcb_d        = flpl_d + 1.6;
pcb_tiefe    = 12;     // Taschentiefe (Platinenhöhe + Raum für Verguss)

/* [Variante 2] */
stopf_boss   = 9;      // Zone mit Schraubblöcken direkt unter der Deckelscheibe (min. ~8.5 mit Mutter)
schraub_rest = 1.2;    // Restwand zwischen Schraubtasche und Gewindeanfang; die Taschen sitzen so tief wie damit möglich

/* [Wachskappe] */
wachs_seed   = 7;      // anderer Wert = andere Form, jede Kerze ein Unikat
wachs_hmin   = 10;     // Randhöhe min (über Deckel)
wachs_hmax   = 18;     // Randhöhe max
wachs_wand   = 3;      // Wand unten
spiegel_rand = 1.6;    // Wachsspiegel-Dicke am Rand bei den Abläufen (tiefste Stelle)
spiegel_hub  = 1.4;    // so viel höher liegt der Spiegel am Rand zwischen den Abläufen (Gefälle zu den Abläufen)
spiegel_mitte= 4.6;    // Wachsspiegel-Dicke an der Flamme (Gefälle nach außen)
schlitz_spiel= 0.4;    // Schlitz für die Flamme = Deckelschlitz (flamme_b x flamme_d) + Spiel
// Tiefe des ersten Chips unter der Deckeloberseite und Beginn der Gießtasche (Haut darüber)
chip_tiefe   = led_h - (spiegel_mitte + 0.6) + led_unter;
haut_t       = chip_tiefe - verguss_vor;    // Material über der Gießtasche
assert(haut_t >= 0.4, "Haut zu dünn: led_unter vergrößern oder verguss_vor verkleinern");
ablauf_winkel= 0;      // Lage der beiden Abläufe (0° und 180° + dieser Wert)
ablauf_breite= 11;     // Breite des Abfalls im Rand (Grad, Gauß-Sigma)

/* [Wachsläufer] */
laeufer_seed = 3;

$fn = 120;
eps = 0.01;

box_da = rohr_di - spiel_rohr;
box_di = box_da - 2*box_wand;
// Variante 2: Schraubtaschen im Stopfen so tief wie möglich (Unterkante bleibt schraub_rest über dem Gewinde)
schraub_ld = befestigung=="einsatz" ? einsatz_d : blech_d;
schraub_unter_rand = max(schraub_ld/2 + 1, stopf_boss - schraub_rest - schraub_ld/2);  // Lochmitte unter Rohroberkante

echo(str("Box-Außen-Ø: ", box_da, " mm"));
echo(str("Bohrungen im Rohr: 4x Ø3.4 auf 45/135/225/315°, ",
          variante==1 ? schraub_abst : schraub_unter_rand, " mm unter Rohroberkante"));

// ---------------------------------------------------------------------
//  BOX
// ---------------------------------------------------------------------
module box() {
    difference() {
        union() {
            // Rohrkörper unterhalb Gewindezone
            tube(h=box_h-gew_l, od=box_da, id=box_di, anchor=BOT);
            // Boden
            cyl(h=boden_t, d=box_da, anchor=BOT);
            // massiver Gewindering oben
            up(box_h-gew_l) tube(h=gew_l, od=box_da, id=gew_d-6, anchor=BOT);
            // Übergang unter dem Gewindering (45°, druckbar)
            up(box_h-gew_l-3) tube(h=3, od=box_da, id1=box_di, id2=gew_d-6, anchor=BOT);
            // Schraubblöcke
            for (a=[45:90:315]) zrot(a) schraubblock();
            // Kamine um Kabellöcher
            for (p=kabel_pos()) translate([p.x,p.y,0])
                tube(h=boden_t+kamin_h, od=kabel_d+3.2, id=kabel_d, anchor=BOT);
            // Platinenschienen
            platinenhalter(box_h - schraub_abst - 12);
        }
        // Innengewinde
        up(box_h-gew_l-eps)
            threaded_rod(d=gew_d, l=gew_l+1, pitch=gew_p, internal=true,
                         bevel2=true, $slop=gew_slop, anchor=BOT, $fn=96);
        // Kabellöcher
        for (p=kabel_pos()) translate([p.x,p.y,-1]) cyl(h=50, d=kabel_d, anchor=BOT);
        // Kondenswasser-Ablauf (zwischen den Kabellöchern, am Rand)
        if (ablauf_d>0) for (a=[90,270]) zrot(a) translate([box_di/2-ablauf_d,0,-1]) cyl(h=10, d=ablauf_d, anchor=BOT);
    }
}

// Kabellöcher alle auf der Klemmenseite (+Y) neben der liegenden Platine (max. 4)
function kabel_pos() =
    let(n=min(kabel_anz,4), sp=12)
    [for (i=[0:n-1]) [ (i-(n-1)/2)*sp, 29 ]];

module platinenhalter(hh) {
    if (platine_lage=="liegend")
        for (x=[-1,1], y=[-1,1]) translate([x*platine_lx/2, y*platine_ly/2, 0])
            difference() {
                cyl(h=boden_t+stuetz_h, d=6, anchor=BOT, chamfer2=0.5);
                up(boden_t) cyl(h=stuetz_h+1, d=stuetz_loch, anchor=BOT, $fn=20);
            }
    if (platine_lage=="stehend")
        for (s=[-1,1]) schiene2(s, hh);
}

module schraubblock() {
    bw = 12; bt = 9; bh = 14;
    zc = box_h - schraub_abst;
    difference() {
        union() {
            // Block
            translate([box_di/2 - bt, -bw/2, zc-bh/2]) cube([bt+1, bw, bh]);
            // 45°-Fase darunter (druckbar ohne Stützen)
            translate([box_di/2+1, 0, zc-bh/2])
                rotate([90,0,0]) linear_extrude(height=bw, center=true)
                    polygon([[0,0],[-bt-1,0],[0,-bt-1]]);
        }
        // radiale Bohrung durch Block + Wand
        translate([box_di/2 - bt - 1, 0, zc]) rotate([0,90,0]) cyl(h=bt+box_wand+5, d=schraub_loch, anchor=BOT);
        // Mutternschlitz von oben
        if (mit_mutter)
            translate([box_di/2 - bt/2 - mutter_h/2 + 0.5, -mutter_sw/2, zc - mutter_sw/2/cos(30)])
                cube([mutter_h, mutter_sw, bh]);
    }
}

// ---------------------------------------------------------------------
//  DECKEL  (Druckorientierung: Oberseite unten auf dem Bett)
// ---------------------------------------------------------------------
module deckel() {
    zap = gew_l - 1;              // Zapfenlänge (setzt nicht auf)
    boss_d = max(pcb_b, pcb_d) + 8;
    boss_h = pcb_tiefe + haut_t - deckel_t;
    difference() {
        union() {
            cyl(h=deckel_t, d=rohr_da, anchor=BOT, chamfer1=0.6);
            // Gewindezapfen (hohl)
            up(deckel_t-eps) difference() {
                threaded_rod(d=gew_d, l=zap, pitch=gew_p, bevel=true, anchor=BOT, $fn=96);
                down(1) cyl(h=zap+2, d=gew_d-2*(1.7+2.2), anchor=BOT);
            }
            // Dom für die Flammentasche
            if (boss_h>0) up(deckel_t-eps) cyl(h=boss_h, d=boss_d, anchor=BOT, chamfer2=1);
        }
        // Tasche (von "unten" = im Druck von oben offen)
        up(haut_t) cuboid([pcb_b, pcb_d, pcb_tiefe+10], anchor=BOT);
        // Schlitz für den Flammenkörper durch die Haut
        down(1) cuboid([flamme_b, flamme_d, haut_t+2], anchor=BOT);
        // Griffkerben am Zapfen fürs Werkzeug (2x)
    }
}

// ---------------------------------------------------------------------
//  WACHSKAPPE (separater Druck, wird auf den Deckel geklebt)
// ---------------------------------------------------------------------
R  = rohr_da/2;
NA = 240;                      // Winkelschritte
rw = rands(0, 360, 12, wachs_seed);
function wel(t, o) =           // glatte, periodische Unregelmäßigkeit −1..1
    ( sin(2*t+rw[o]) + 0.7*sin(3*t+rw[o+1]) + 0.45*sin(5*t+rw[o+2]) + 0.3*sin(9*t+rw[o+3]) ) / 2.45;
function wdiff(a, b) = let(d = ((a-b) % 360 + 540) % 360 - 180) d;     // −180..180
// 1 an den Abläufen, sonst 0 (zwei Gauß-Glocken gegenüber)
function abfall(t) = max(exp(-pow(wdiff(t, ablauf_winkel)/ablauf_breite, 2)),
                         exp(-pow(wdiff(t, ablauf_winkel+180)/ablauf_breite, 2)));
// Spiegelhöhe am Rand: an den Abläufen am tiefsten
function zrand(t) = spiegel_rand + spiegel_hub*(1 - pow(cos(wdiff(t, ablauf_winkel)), 2));

KB = 16;                       // Punkte auf Wulst/Kante
NF = 7;                        // Punkte auf dem Wachsspiegel
rh = 0.6;                      // kleine Mittelbohrung, wird vom Schlitz geschluckt

// Wachsspiegel von außen (r = R-8) zur Flamme
function spiegel(t) = let(zf = zrand(t))
    [for (i=[0:NF-1]) let(f = i/(NF-1),
        r = (R-8) - f*((R-8) - (rh+2)),
        z = zf + 0.25 + (spiegel_mitte - zf - 0.25)*pow(f, 0.8) + (i==NF-1 ? 0.6 : 0))
     [r, z]];

// Profil mit vollem Wachsrand
function profil_rand(t) =
    let(zf = zrand(t),
        h  = zf + (wachs_hmin+wachs_hmax)/2 - spiegel_rand + (wachs_hmax-wachs_hmin)/2*wel(t,0),
        rb = 2.4 + 1.3*(wel(t,4)+1)/2,
        wd = wachs_wand + 0.8*(wel(t,8)+1)/2,
        ri = R - wd,
        cx = R - rb, cz = h - rb,
        bogen = [for (k=[0:KB-1]) let(a = k*225/(KB-1)) [cx + rb*cos(a), cz + rb*sin(a)]],
        p225 = bogen[KB-1],
        dz   = max(0, ri - p225.x),
        zc   = max(zf + 1, p225.y - dz))
    concat([[rh, 0], [R, 0]], bogen, [[ri, zc], [ri, zf]]);

// Profil am Ablauf: kein Rand, Spiegel läuft mit gerundeter Kante über den Rand
function profil_ablauf(t) =
    let(zf = zrand(t), rr = 1.2,
        ecke = [for (k=[0:6]) let(a = k*15) [R - rr + rr*cos(a), zf - rr + rr*sin(a)]],
        oben = [for (k=[1:KB-7]) [R - rr - k*(5.5-rr)/(KB-7), zf]])
    concat([[rh, 0], [R, 0]], ecke, oben, [[R-6, zf], [R-7, zf]]);

function profil(t) =
    let(d = abfall(t), p = profil_rand(t), q = profil_ablauf(t))
    concat([for (i=[0:len(p)-1]) p[i]*(1-d) + q[i]*d], spiegel(t),
           [[rh, spiegel_mitte+0.6]]);   // Innenkante senkrecht bei rh, liegt ganz im Schlitz

module wachs() {
    np = len(profil(0));
    pts = [for (i=[0:NA-1]) let(t=i*360/NA) for (p=profil(t)) [p.x*cos(t), p.x*sin(t), p.y]];
    faces = [for (i=[0:NA-1]) let(j=(i+1)%NA) for (k=[0:np-1]) let(k2=(k+1)%np)
                [i*np+k, i*np+k2, j*np+k2, j*np+k]];
    difference() {
        polyhedron(points=pts, faces=faces, convexity=8);
        // Schlitz für den Flammenkörper, gleiche Lage wie im Deckel (lange Seite in X)
        down(1) cuboid([flamme_b+schlitz_spiel, flamme_d+schlitz_spiel, 20], anchor=BOT);
        // leichte Fase oben am Schlitz
        up(spiegel_mitte+0.6) cuboid([flamme_b+schlitz_spiel+1.6, flamme_d+schlitz_spiel+1.6, 1.6],
                                     anchor=CENTER, chamfer=0.8, edges=BOT);
    }
}

// ---------------------------------------------------------------------
//  WACHSLÄUFER (flach, 6 Stück auf einer Platte; Rückseite flach)
//  Tipp: nach dem Druck mit Heißluft kurz erwärmen und ans Rohr andrücken
// ---------------------------------------------------------------------
module laeufer(L, w0, seed) {
    r = rands(0, 1, 8, seed);
    n = 10;
    stat = [for (i=[0:n]) let(f=i/n,
                x = f*L,
                y = 1.6*sin(f*200 + r[0]*360)*f,
                w = (i==n) ? 6.5 + 2*r[1] : w0*(1-0.62*pow(f,0.8)) + 1.2*sin(f*540+r[2]*360)*(1-f),
                t = (i==n) ? 2.8 : (i==0 ? 0.9 : 2.2 - 0.6*f))
            [x, y, max(w,3), t]];
    intersection() {
        union() for (i=[0:n-1]) hull() for (s=[stat[i], stat[i+1]])
            translate([s[0], s[1], 0]) scale([s[0]==0 ? 0.6 : max(s[2]*0.35,1.5), s[2]/2, s[3]]) sphere(r=1, $fn=24);
        translate([-20,-20,0]) cube([L+40, 40, 10]);
    }
}

module laeufer_platte() {
    lens = [28, 40, 55, 34, 68, 46];
    for (i=[0:len(lens)-1])
        translate([0, i*18, 0]) laeufer(lens[i], 11 + (i%3), laeufer_seed+i*11);
}

// ---------------------------------------------------------------------
//  VARIANTE 2: DECKEL MIT STOPFEN + INNENGEWINDE  (Druck: Oberseite auf dem Bett)
// ---------------------------------------------------------------------
module deckel2() {
    stopf_h = stopf_boss + gew_l;
    ri      = (gew_d-6)/2;                 // Innenradius Stopfen in der Schraubzone
    boss_d  = max(pcb_b, pcb_d) + 8;
    boss_h  = pcb_tiefe + haut_t - deckel_t;
    zs      = deckel_t + schraub_unter_rand;  // Höhe Schraubenachse (so tief wie das Gewinde zulässt)
    difference() {
        union() {
            cyl(h=deckel_t, d=rohr_da, anchor=BOT, chamfer1=0.6);
            up(deckel_t-eps) tube(h=stopf_h, od=box_da, id=gew_d-6, anchor=BOT, chamfer2=0.5);
            // Schraubblöcke nach innen (nur in der Schraubzone, Box kommt nicht so weit)
            for (a=[45:90:315]) zrot(a)
                translate([ri-6, -6, deckel_t-eps]) cube([7, 12, stopf_boss]);
            if (boss_h>0) up(deckel_t-eps) cyl(h=boss_h, d=boss_d, anchor=BOT, chamfer2=1);
        }
        // Innengewinde (freies Ende = Einführseite der Box)
        up(deckel_t+stopf_boss)
            threaded_rod(d=gew_d, l=gew_l+1, pitch=gew_p, internal=true,
                         bevel2=true, $slop=gew_slop, anchor=BOT, $fn=96);
        // Sacklöcher von außen (enden in der Wand bzw. im Schraubblock, keine Verbindung nach innen)
        for (a=[45:90:315]) zrot(a) {
            lt = befestigung=="einsatz" ? einsatz_t : blech_t;
            ld = befestigung=="einsatz" ? einsatz_d : blech_d;
            translate([box_da/2+1, 0, zs]) yrot(-90) cyl(h=lt+1, d=ld, anchor=BOT, $fn=32);
            translate([box_da/2+1, 0, zs]) yrot(-90) cyl(h=1.5, d1=ld+1, d2=ld, anchor=BOT, $fn=32);  // kleine Einführfase (Oberfläche Ø ld+1 = 5 mm)
        }
        // Flammentasche + Schlitz
        up(haut_t) cuboid([pcb_b, pcb_d, pcb_tiefe+10], anchor=BOT);
        down(1) cuboid([flamme_b, flamme_d, haut_t+2], anchor=BOT);
    }
}

// ---------------------------------------------------------------------
//  VARIANTE 2: BOX MIT AUSSENGEWINDE-HALS (Druck: Boden auf dem Bett)
// ---------------------------------------------------------------------
module box2() {
    hals_l  = gew_l - 1;                   // Schulter liegt am Stopfen an
    hals_di = gew_d - 2*(1.9+2.2);
    kh      = box_h - hals_l;              // Höhe Grundkörper
    difference() {
        union() {
            tube(h=kh, od=box_da, id=box_di, anchor=BOT);
            cyl(h=boden_t, d=box_da, anchor=BOT);
            // 45°-Schulter innen zum Hals (druckbar)
            up(kh-(box_di-hals_di)/2) tube(h=(box_di-hals_di)/2, od=box_da, id1=box_di, id2=hals_di, anchor=BOT);
            // Gewindehals
            up(kh-eps) difference() {
                threaded_rod(d=gew_d, l=hals_l, pitch=gew_p, bevel=true, anchor=BOT, $fn=96);
                down(1) cyl(h=hals_l+2, d=hals_di, anchor=BOT);
            }
            for (p=kabel_pos()) translate([p.x,p.y,0])
                tube(h=boden_t+kamin_h, od=kabel_d+3.2, id=kabel_d, anchor=BOT);
            platinenhalter(kh-(box_di-hals_di)/2-4);
        }
        for (p=kabel_pos()) translate([p.x,p.y,-1]) cyl(h=50, d=kabel_d, anchor=BOT);
        if (ablauf_d>0) for (a=[90,270]) zrot(a) translate([box_di/2-ablauf_d,0,-1]) cyl(h=10, d=ablauf_d, anchor=BOT);
    }
}

module schiene2(s, hh) {
    x0 = platine_b/2;
    mirror([s<0?1:0,0,0]) difference() {
        translate([x0-3, -4, 0]) cube([box_di/2 + 1 - (x0-3), 8, hh]);
        translate([x0-4, -(platine_t+0.4)/2, boden_t]) cube([4.6, platine_t+0.4, hh]);
    }
}

// ---------------------------------------------------------------------
//  VARIANTE 2 – MASTER- UND SLAVE-BOX MIT BUCHSEN IM BODEN
// ---------------------------------------------------------------------
module box2_rumpf(h) {
    hals_l  = gew_l - 1;
    hals_di = gew_d - 2*(1.9+2.2);
    kh      = h - hals_l;
    difference() {
        union() {
            tube(h=kh, od=box_da, id=box_di, anchor=BOT);
            cyl(h=boden_t, d=box_da, anchor=BOT);
            up(kh-(box_di-hals_di)/2) tube(h=(box_di-hals_di)/2, od=box_da, id1=box_di, id2=hals_di, anchor=BOT);
            up(kh-eps) difference() {
                threaded_rod(d=gew_d, l=hals_l, pitch=gew_p, bevel=true, anchor=BOT, $fn=96);
                down(1) cyl(h=hals_l+2, d=hals_di, anchor=BOT);
            }
        }
    }
}

module innen() { cyl(h=200, d=box_di+1.5, anchor=BOT); }   // Einbauten dürfen in die Wand laufen

module box_master() {
    sp   = 0.4;
    yj1  = sqrt(pow(box_di/2,2) - pow(rj4_b/2+sp+1.6,2)) - 1.6;   // äußere Kante (+Y), so weit an die Wand wie möglich
    yj0  = yj1 - rj4_h - sp;                 // Buchse von yj0..yj1
    yp1  = yj0;  yp0 = yp1 - 1.6 - 0.5;      // Platinenschlitz
    zt   = rj4_t - 4;                        // Schachthöhe
    difference() {
        union() {
            box2_rumpf(master_h);
            schl_verdickung();
            intersection() {
                innen();
                union() {
                    // Schacht um die Buchse (3 Seiten)
                    translate([-(rj4_b/2+sp/2+1.6), yj0, 0]) cube([rj4_b+sp+3.2, yj1-yj0+1.6+5, zt]);
                    // Führungen für die senkrechte Buchsenplatine
                    for (s=[-1,1]) translate([s>0 ? rj4_pcb_b/2-3 : -rj4_pcb_b/2-3, yp0-2, 0]) cube([6, yj1-yp0+2, rj4_pcb_h]);
                }
            }
            // USB-C-Tasche
            translate([0, -26, 0]) cuboid([usbc_pl_b+3.2, usbc_pl_d+3.2, boden_t+usbc_tasche_h], anchor=BOT);
            // Stützen für die ESP-Platine (quer)
            for (x=[-1,1], y=[-1,1]) translate([x*platine_ly/2, y*platine_lx/2, 0])
                difference() {
                    cyl(h=boden_t+master_stuetz_h, d=6.5, anchor=BOT, chamfer2=0.5);
                    up(boden_t) cyl(h=master_stuetz_h+1, d=stuetz_loch, anchor=BOT, $fn=20);
                }
        }
        // Buchse (Steckgesicht durch den Boden)
        translate([-(rj4_b+sp)/2, yj0, -1]) cube([rj4_b+sp, rj4_h+sp, zt+2]);
        translate([-(rj4_b+sp)/2-0.8, yj0-0.8, -1]) cube([rj4_b+sp+1.6, rj4_h+sp+1.6, 1.6]); // Fase unten
        // Platinenschlitz (Platine steht auf 0.8 mm Absatz)
        translate([-(rj4_pcb_b+0.6)/2, yp0, 0.8]) cube([rj4_pcb_b+0.6, yp1-yp0+eps, rj4_pcb_h+1]);
        // USB-C
        translate([0, -26, boden_t]) cuboid([usbc_pl_b, usbc_pl_d, usbc_tasche_h+1], anchor=BOT);
        translate([0, -26, -1]) cuboid([usbc_mund_b, usbc_mund_d, 10], anchor=BOT, rounding=1.2, edges="Z");
        translate([0, -26-(usbc_pl_d+3.2)/2, boden_t+usbc_tasche_h-5]) cuboid([5, 4, 10], anchor=BOT); // Kabelschlitz
        schl_loecher();
        // Kondenswasser-Abläufe
        if (ablauf_d>0) for (x=[-1,1]) translate([x*30, -20, -1]) cyl(h=10, d=ablauf_d, anchor=BOT);
    }
    echo(str("Master: Buchsenschacht Y ", yj0, " .. ", yj1, ", Platinenschlitz Y ", yp0, " .. ", yp1));
}

module box_slave() {
    sp = 0.4;
    zt = rjv_h;                              // Platine liegt auf dem Schacht
    py = rjv_pcb_b/2 + 4.5;                  // Pfosten für Niederhalter
    difference() {
        union() {
            box2_rumpf(slave_h);
            schl_verdickung();
            cuboid([rjv_b+sp+3.2, rjv_l+sp+3.2, zt], anchor=BOT);
            for (s=[-1,1]) translate([s*py, 0, 0]) cyl(h=zt+rjv_pcb_t-0.3, d=8, anchor=BOT);
        }
        down(1) cuboid([rjv_b+sp, rjv_l+sp, 60], anchor=BOT);
        down(1) cuboid([rjv_b+sp+1.6, rjv_l+sp+1.6, 1.6], anchor=BOT);   // Fase unten
        for (s=[-1,1]) translate([s*py, 0, boden_t]) cyl(h=40, d=2.6, anchor=BOT, $fn=20);
        schl_loecher();
        if (ablauf_d>0) for (s=[-1,1]) translate([0, s*30, -1]) cyl(h=10, d=ablauf_d, anchor=BOT);
    }
}


// Schlüssellöcher im Boden: nur von unten offen, innen örtlich verdickt
module schl_verdickung() {
    for (x=[-1,1]) translate([x*schl_abst/2, schl_y, 0])
        cyl(h=schl_loch_t+1.6, d=schl_loch_d+5, anchor=BOT, chamfer2=1);
}
module schl_loecher() {
    for (x=[-1,1]) translate([x*schl_abst/2, schl_y, -1]) {
        cyl(h=schl_loch_t+1, d=schl_loch_d, anchor=BOT, $fn=32);
        cyl(h=1.6, d1=schl_loch_d+1.2, d2=schl_loch_d, anchor=BOT, $fn=32);   // Einführfase
    }
}

// Schlüssel: Steg mit 2 Stiften (Schrauben M3 x 12 von der Sockelseite eingedreht)
// und Sockel für einen Rundstab als Verlängerung. Druck: Stiftseite auf dem Bett, keine Stützen.
module schluessel() {
    sl = schl_abst + 18;
    sh = griffstab_d + 9;
    difference() {
        union() {
            cuboid([sl, 14, 6], anchor=BOT, rounding=3, edges="Z");
            cyl(h=32, d=sh, anchor=BOT, chamfer2=1);
        }
        for (x=[-1,1]) translate([x*schl_abst/2, 0, -1]) cyl(h=40, d=schl_stift, anchor=BOT, $fn=24);
        up(32-26) cyl(h=40, d=griffstab_d, anchor=BOT);                          // Rundstab-Sockel
        translate([0, 0, 32-13]) xrot(90) cyl(h=40, d=4.2, anchor=CENTER, $fn=24); // Querschraube M4 / Holzschraube
    }
}

// Fußplatte: Flanschring, auf dem das Rohr steht (optional geschlossener Boden). Pfosten geht nach oben durch,
// daneben eine Aussparung für die Kabel. 4 Eckwinkel führen ihn, optional mit Höhenanschlag (sonst flach, die Klemmschraube hält). Eine Hülse über die ganze Höhe verbindet alles. Leitungen laufen auf der +Y-Seite
// zwischen Pfosten und Rohrwand (auch RJ45-Stecker passen durch). Auf der −Y-Seite drückt
// ein Gewindestift M6 den Pfosten gegen die +Y-Winkel. Druck: Flansch auf dem Bett, ohne Stützen.
module fuss_oeffnung(px, py, hd=box_da) {
    square([2*px, 2*py], center=true);
    intersection() {
        circle(r=hd/2 - 2.2, $fn=96);
        translate([0, py - 1 + (kabel_t+1)/2]) offset(r=3) offset(delta=-3) square([kabel_b, kabel_t+1], center=true);
    }
}

// hd = Außen-Ø der Hülse (steckt im Rohr bzw. in der Muffe), fd = Ø des Flanschs (liegt auf dem Rohr-/Muffenrand)
module fussplatte(hd=box_da, fd=rohr_da) {
    px = (pfosten_x + pfosten_spiel)/2;
    py = (pfosten_y + pfosten_spiel)/2;
    w  = fuss_wand;
    fl = 3;                               // Flanschdicke
    wy0 = -(py + 11); wy1 = -(py + 2.6);  // Klemmsteg in Y
    ktop = klemm_z + mutter6_sw/2/cos(30) + 4;
    difference() {
        union() {
            if (fuss_boden)   // geschlossener Boden: nur Öffnung für Pfosten + Kabelaussparung, 2 Abflusslöcher
                difference() {
                    cyl(h=fl, d=fd, anchor=BOT, chamfer1=0.5);
                    down(1) linear_extrude(fl+2) fuss_oeffnung(px, py, hd);
                    for (x=[-1,1]) translate([x*36, -6, -1]) cyl(h=fl+2, d=4, anchor=BOT, $fn=24);
                }
            else              // nur Flanschring, das Rohr steht darauf; Stabilität kommt von der Hülse
                tube(h=fl, od=fd, id=hd-3.2, anchor=BOT, chamfer1=0.5);
            // Hülse über die ganze Höhe: verbindet Winkel und Klemmsteg, führt die Kerze im Rohr
            up(fl-eps) tube(h=fuss_h-fl, od=hd, id=hd-3.2, anchor=BOT, chamfer2=0.5);
            intersection() {
                cyl(h=fuss_h+10, d=hd, anchor=BOT);
                union() {
                    for (mx=[0,1], my=[0,1]) mirror([mx,0,0]) mirror([0,my,0]) {
                        // Eckwinkel
                        translate([px-10, py, 0]) cube([10+w, w, fuss_h]);
                        translate([px, py-9, 0]) cube([w, 9+w, fuss_h]);
                        // jeder Schenkel bekommt über seine Länge einen massiven Übergang zur Hülse
                        // (auf der Kabelseite +Y nur außerhalb des Kabelkanals)
                        xs = (my==0) ? max(px-10, kabel_kanal/2) : px-10;
                        translate([xs, py, 0]) cube([px+20-xs, 20, fuss_h]);      // Schenkel längs X + Ecke
                        translate([px, py-9, 0]) cube([20, 9+20, fuss_h]);        // Schenkel längs Y
                        // optionaler Höhenanschlag: Nase mit schräger Unterseite (druckbar),
                        // die Pfostenecke stößt ca. 10,4 mm unter der Oberkante an
                        if (anschlag) hull() {
                            translate([px-6, py-6, fuss_h-2]) cube([6+w, 6+w, 2]);
                            translate([px, py, fuss_h-11]) cube([w, w, 11]);
                        }
                    }
                    if (klemm) translate([-26, wy0, 0]) cube([52, wy1-wy0, ktop]);
                }
            }
        }
        if (gel_vorbereitet) gel_anschluss_loecher();
        if (klemm) {
            // Gewindestift-Bohrung in Y und Mutterschlitz von oben
            translate([0, wy0-10, klemm_z]) xrot(-90) cyl(h=30, d=6.5, anchor=BOT, $fn=32);
            translate([0, -fd/2-2, klemm_z]) xrot(-90) cyl(h=fd/2+2+wy0-0.5, d=8, anchor=BOT, $fn=32); // Zugang Inbus durch die Hülse
            translate([-mutter6_sw/2, (wy0+wy1)/2 - mutter6_h/2, klemm_z - mutter6_sw/2/cos(30)])
                cube([mutter6_sw, mutter6_h, 40]);
            // Markierung am Flansch: hier das Loch ins Rohr bohren
            translate([0, -fd/2, -1]) zrot(45) cuboid([3, 3, 10], anchor=BOT);
        }
    }
    echo(str("Fußplatte: Zugangsloch fürs Rohr bei −Y (Kerbe am Flansch), ",
             klemm_z - fl, " mm über der Rohrunterkante, Ø 7–8 mm"));
}

// ---------------------------------------------------------------------
//  GELÄNDERHALTER (Zusatz zur Fußplatte)
//  Die Fußplatte (Pfosten oder Muffe) bleibt das universelle Unterteil. Für ein Geländer wird die
//  Klemme von unten mit 4 × M3 über die Pfostenöffnung geschraubt (Einschmelzmuttern unten in den
//  Eckwinkeln der Fußplatte). Die Kabel laufen durch einen Schacht in der Wange der Klemme nach unten,
//  auf der dem Geländer abgewandten Seite.
//  C-Bügel mit 90°-Rille (runde Stäbe) und ebener Auflage (Flacheisen, liegt flach, beliebig breit).
//  Stab läuft längs X, wird von +Y eingeschoben, die Druckschraube drückt ihn von unten an.
//  Koordinaten Klemme (Einbaulage): z = 0 Oberseite = Unterseite Fußplatte, z < 0 nach unten.
// ---------------------------------------------------------------------
gel_schacht_y= 16;     // Kabelschacht in der Wange: Tiefe (Y)
gel_schacht_x= 40;     //   Breite (X)  -> RJ45, USB-C, Hohlstecker einzeln
gel_wand     = 3;      // Wände um den Schacht
gel_flansch  = 4;      // Flansch zum Anschrauben an die Fußplatte
gel_anschluss= [for (x=[-1,1], y=[-1,1]) [x*28, y*27]];     // M3-Punkte (Eckwinkel der Fußplatte)
gel_y0       = -(pfosten_y + pfosten_spiel)/2 - gel_wand;   // Rückseite Wange: Schacht beginnt an der Pfostenkante
gel_sy0      = gel_y0 + gel_wand;                           // Schacht Y von .. bis
gel_sy1      = gel_sy0 + gel_schacht_y;
gel_rille_y  = gel_sy1 + 4 + gel_mund;                      // Rillenmitte = Schraubenachse
gel_y1       = gel_rille_y + gel_mund + gel_auflage;        // Vorderkante Rillenblock
gel_mund_z   = -(gel_ueber + gel_mund);                     // Unterkante Rille
gel_fenster_z= gel_mund_z - gel_stab_max - gel_luft;        // Oberseite Brücke
gel_unten_z  = gel_fenster_z - gel_bruecke;                 // Unterseite Klemme
function gel_stab_unten(d) = -gel_ueber - d/2*sqrt(2) - d/2;  // Unterkante eines Stabs in der Rille

module gel_klemme_einbau() {
    L = gel_breite;
    yr = gel_rille_y;
    difference() {
        union() {
            translate([-L/2, yr-gel_mund, gel_mund_z]) cube([L, gel_y1-yr+gel_mund, -gel_mund_z]);   // Rillenblock + Auflage
            translate([-L/2, gel_y0, gel_unten_z]) cube([L, yr-gel_mund-gel_y0, -gel_unten_z]);       // Wange mit Schacht
            translate([-L/2, gel_y0, gel_unten_z]) cube([L, yr+gel_mund-gel_y0, gel_bruecke]);        // Brücke
            // Flansch zur Fußplatte
            translate([0, 0, -gel_flansch]) linear_extrude(gel_flansch) intersection() {
                circle(r=44, $fn=120);
                translate([-34, gel_y0-6]) square([68, 27+5+6-gel_y0]);
            }
        }
        // 90°-Rille längs X
        translate([0, yr, 0]) rotate([90,0,90]) linear_extrude(100, center=true)
            polygon([[0, -gel_ueber], [-gel_mund-5, gel_mund_z-5], [gel_mund+5, gel_mund_z-5]]);
        // Kabelschacht senkrecht durch Flansch und Wange
        translate([-gel_schacht_x/2, gel_sy0, gel_unten_z-1]) cube([gel_schacht_x, gel_schacht_y, -gel_unten_z+2]);
        // Innengewinde in der Brücke
        translate([0, yr, gel_unten_z-1])
            threaded_rod(d=gel_schr_d, l=gel_bruecke+2, pitch=gel_schr_p, internal=true,
                         bevel=true, $slop=gel_slop, anchor=BOT, $fn=64);
        // Durchgangslöcher M3 im Flansch (Schraubenkopf von unten)
        for (p=gel_anschluss) translate([p[0], p[1], -gel_flansch-1]) cyl(h=gel_flansch+2, d=3.4, anchor=BOT, $fn=20);
    }
}
// Druck: kopfüber, Flansch aufs Bett. Stützen nur im Fenster unter der Brücke.
module gel_klemme() { xrot(180) gel_klemme_einbau(); }

// Druck: Knauf aufs Bett
module gel_schraube() {
    lt = (gel_stab_unten(gel_stab_min) - gel_nase_l) - gel_unten_z + 1.6;  // Gewindelänge: Knauf stößt knapp unter der Brücke an
    cyl(h=gel_knauf_h, d=gel_knauf_d, anchor=BOT, chamfer=1, $fn=72);
    up(gel_knauf_h-eps) threaded_rod(d=gel_schr_d, l=lt, pitch=gel_schr_p, bevel=false, anchor=BOT, $fn=64);
    up(gel_knauf_h+lt-eps) cyl(h=gel_nase_l, d1=gel_schr_d-4, d2=gel_nase_d, anchor=BOT, chamfer2=0.5, $fn=48);
}
function gel_schraube_l() = gel_knauf_h + (gel_stab_unten(gel_stab_min) - gel_nase_l) - gel_unten_z + 1.6 + gel_nase_l;
module gel_knauf_mulden() {
    for (a=[0:30:330]) zrot(a) translate([gel_knauf_d/2+1.2, 0, -1]) cyl(h=gel_knauf_h+2, d=5, anchor=BOT, $fn=24);
}
module gel_schraube_mit_mulden() { difference() { gel_schraube(); gel_knauf_mulden(); } }

// Einschmelzmuttern M3 unten in den Eckwinkeln der Fußplatte (für die Klemme)
module gel_anschluss_loecher() {
    for (p=gel_anschluss) translate([p[0], p[1], -1]) {
        cyl(h=einsatz_t+1, d=einsatz_d, anchor=BOT, $fn=24);
        cyl(h=1.5, d1=einsatz_d+1, d2=einsatz_d, anchor=BOT, $fn=24);
    }
}

module gel_baugruppe(stab=10, flach=0) {
    zs = flach > 0 ? gel_mund_z - stab : gel_stab_unten(stab);
    color("Peru") fussplatte();
    color("LightGray") gel_klemme_einbau();
    color("SteelBlue") translate([0, gel_rille_y, zs - gel_schraube_l()]) gel_schraube_mit_mulden();
    if (flach > 0) color("DimGray") translate([-80, gel_rille_y - gel_mund + 1, gel_mund_z - stab]) cube([160, flach, stab]);
    else color("DimGray") translate([0, gel_rille_y, -gel_ueber - stab/2*sqrt(2)]) yrot(90) cyl(h=160, d=stab, center=true, $fn=48);
    color("SaddleBrown", 0.35) up(3) tube(h=120, od=rohr_da, id=rohr_di, anchor=BOT);
    echo(str("Geländerhalter: Stäbe Ø ", gel_stab_min, "–", gel_stab_max, " mm, Flacheisen bis ",
             -(gel_fenster_z - gel_mund_z) - 1, " mm dick. Schraube ", gel_schraube_l(), " mm, Klemme ",
             -gel_unten_z, " mm hoch, Rillenmitte bei Y = ", gel_rille_y));
}

// Variante 2: eine Box für jede Kerze. ESP32-C3, MP1584, Transistor auf Lochraster 4x6 (quer),
// zwei Anschlusskabel (Eingang Buchse, Ausgang Stecker) durch Kamine im Boden mit Kabelbinder-Zugentlastung.
module box_b() {
    kd = b_kabel_d;
    kh = kd + 4.5;                 // Kamin-Außen-Ø
    kz = boden_t + 9;              // Kaminhöhe
    difference() {
        union() {
            box2_rumpf(b_h);
            schl_verdickung();
            for (x=[-1,1]) translate([x*b_kabel_x, 0, 0]) cyl(h=kz, d=kh, anchor=BOT, chamfer2=0.6);
            for (x=[-1,1], y=[-1,1]) translate([x*platine_ly/2, y*platine_lx/2, 0])
                difference() {
                    cyl(h=boden_t+b_stuetz_h, d=6.5, anchor=BOT, chamfer2=0.5);
                    up(boden_t) cyl(h=b_stuetz_h+1, d=stuetz_loch, anchor=BOT, $fn=20);
                }
        }
        schl_loecher();
        for (x=[-1,1]) translate([x*b_kabel_x, 0, 0]) {
            down(1) cyl(h=kz+2, d=kd, anchor=BOT, $fn=32);
            down(1) cyl(h=1.6, d1=kd+1.5, d2=kd, anchor=BOT, $fn=32);            // Fase unten
            // Fenster für einen Kabelbinder quer durch den Kamin (Zugentlastung)
            translate([0, 0, kz-4]) cuboid([3.2, kh+2, 1.8], anchor=BOT);
        }
        if (ablauf_d>0) for (x=[-1,1]) translate([x*30, -20, -1]) cyl(h=10, d=ablauf_d, anchor=BOT);
    }
}

module niederhalter() {
    py = rjv_pcb_b/2 + 4.5;
    difference() {
        cuboid([2*py+10, 10, 3], anchor=BOT, rounding=2, edges="Z");
        for (s=[-1,1]) translate([s*py, 0, -1]) cyl(h=10, d=3.3, anchor=BOT, $fn=20);
    }
}

// ---------------------------------------------------------------------
//  Ausgabe
// ---------------------------------------------------------------------
module rohr_stummel() { color("SaddleBrown", 0.35) down(160) tube(h=160, od=rohr_da, id=rohr_di, anchor=BOT); }

if (teil=="box")      { if (variante==1) box(); else box2(); }
if (teil=="deckel")   { if (variante==1) deckel(); else deckel2(); }
if (teil=="wachs")    wachs();
if (teil=="laeufer")  laeufer_platte();
if (teil=="box_master")  box_master();
if (teil=="box_slave")   box_slave();
if (teil=="niederhalter") niederhalter();
if (teil=="box_b")        box_b();
if (teil=="schluessel")   schluessel();
if (teil=="fussplatte")   fussplatte();
if (teil=="fussplatte_muffe") fussplatte(hd=muffe_di-spiel_rohr, fd=muffe_da);
if (teil=="gel_klemme")       gel_klemme();
if (teil=="gel_schraube")     gel_schraube_mit_mulden();
if (teil=="gel_baugruppe")    gel_baugruppe(gel_stab, gel_flach);
if (teil=="baugruppe" || teil=="schnitt") {
    difference() {
        union() {
            if (variante==1) {
                color("LightGray") down(box_h) box();
                color("Peru") up(deckel_t) xrot(180) deckel();
            } else {
                color("LightGray") down(stopf_boss+gew_l+master_h-(gew_l-1)) box_master();
                color("Peru") up(deckel_t) xrot(180) deckel2();
            }
            color("Ivory") up(deckel_t) wachs();
            rohr_stummel();
        }
        if (teil=="schnitt") translate([0,-100,-300]) cube([200,200,400]);
    }
}
