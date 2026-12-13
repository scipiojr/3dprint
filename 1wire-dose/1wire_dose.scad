// Installationsdose: Wemos D1 mini + 6x 1-Wire-Sensor + 6x 5er-Hebelklemme
// Alle Masse in mm. Ursprung = innere linke vordere Ecke, z=0 = Oberseite Boden.
// netz=false: Versorgung ueber USB.  netz=true: zusaetzliche, abgeschottete 230-V-Kammer mit Netzteilmodul.
// part: "dose" | "deckel" | "innendeckel" | "passprobe" | "zusammenbau" | "geschlossen" | "kollision"
part = "zusammenbau";
netz = false;

/* [Klemmen] */
kl_b = 30;  kl_t = 20;  kl_h = 19;   // Breite (5 Pole), Tiefe, Hoehe inkl. Hebel
kl_spiel = 0.6;                      // Gesamtspiel je Richtung
kl_rast = kl_h;                      // Hoehe der Kante, ueber die die Rasthaken greifen
kl_haken = 0.8;                      // Ueberdeckung Haken/Klemme
kanal = 40;                          // Verdrahtungsraum zwischen den Klemmenreihen

/* [Sensorkabel] */
n_kabel = 6;  kabel_loch = 5.5;  kabel_abst = 9;  kabel_d = 4;

/* [Wemos D1 mini, ESP oben, USB-Buchse unten] */
w_b = 25.6;  w_l = 34.2;  w_t = 1.2;
w_z = 7;                             // Unterkante Platine ueber Boden
usb_dz = -1.35;                      // Mitte Buchse relativ zur Platinenunterkante
usb_b = 13;  usb_h = 10;             // Ausschnitt fuer das Steckergehaeuse

/* [230-V-Kammer, nur netz=true] */
ps_l = 30;  ps_b = 20;  ps_h = 18;   // Netzteilmodul (Laenge, Breite, Hoehe) - am Teil nachmessen!
ps_spiel = 1;  ps_z = 3;             // Spiel; Hoehe der Auflage (Platz fuer Loetstellen)
kammer = 50;                         // lichte Breite der Kammer
k_h = 26;                            // Unterkante Innendeckel
nk_b = 13.1;  nk_t = 18.6;  nk_h = 8.3; // 2 Verbindungsklemmen fuer L und N (z. B. WAGO 221-412)
pg_d = 16.4;  pg_z = 13;             // Bohrung Kabelverschraubung M16x1,5
dc_loch = 3.5;                       // Durchfuehrung der 5-V-Leitung in der Trennwand

/* [Gehaeuse] */
wand = 2.4;  boden = 2.4;  decke = 2.4;  h = 32;
rippe = 3.2;  zone_kabel = 20;  zone_wemos = 38;  pfosten = 8;
schraube_kern = 2.6;                 // M3 selbstschneidend

$fn = 48;  e = 0.01;
px = kl_b + kl_spiel;  py = kl_t + kl_spiel;  nase = 1.5;
L = zone_kabel + rippe + 3*(px + rippe) + zone_wemos;
B = 2*(py + nase) + kanal;
function kx(i) = zone_kabel + rippe + i*(px + rippe);   // linke Kante Fach i
wx = L - pfosten - 0.5 - w_b/2;                         // Wemos-Mittelachse
wy = 0.4;                                               // Abstand Platine-Wand
ky = [for (i=[0:n_kabel-1]) B/2 + (i-(n_kabel-1)/2)*kabel_abst];
Lg = netz ? L + wand + kammer : L;                      // Innenlaenge gesamt
nx = L + wand;  ncx = nx + kammer/2;                    // Kammer: linke Innenkante, Mitte
ps_y = 6;  nk_y = 43;                                   // Modul bzw. Netzklemmen: vordere Kante
ecken = [for (x = netz ? [pfosten/2, L-pfosten/2, Lg-pfosten/2] : [pfosten/2, L-pfosten/2], y=[pfosten/2, B-pfosten/2]) [x,y]];
ipf = [for (x=[nx+pfosten/2, Lg-pfosten/2], y=[22, 64]) [x,y]];   // Schrauben Innendeckel
echo(aussen=[Lg+2*wand, B+2*wand, h+boden+decke]);

module rund(x0,y0,x1,y1,r,hh) linear_extrude(hh) translate([x0+r,y0+r]) offset(r) square([x1-x0-2*r,y1-y0-2*r]);

// Federnder Haken, greift in -x ueber die Klemme; obere Verlaengerung zum Loesen
module rasthaken() {
    v = kl_haken + kl_spiel/2;  z = kl_rast + 0.3;
    translate([0,0,-e]) cube([1.6,5,z+4]);
    hull() { translate([-v,0,z]) cube([v+e,5,0.5]); translate([0,0,z]) cube([e,5,0.5+1.5*v]); }
}

module klemmenfaecher() for (s=[0,1]) translate([0, s*B, 0]) mirror([0,s,0]) for (i=[0:3]) {
    x = kx(i) - rippe;
    difference() {
        translate([x,-e,-e]) cube([rippe, py+nase, 10]);
        if (i>0) translate([x-1,2.5,0]) cube([rippe+2,6,11]);      // Freiraum zum Federn
        if (i<3) translate([x-1,11.5,0]) cube([rippe+2,6,11]);
    }
    if (i>0) translate([x,3,0]) rasthaken();                       // haelt linke Klemme
    if (i<3) translate([x+rippe,12,0]) mirror([1,0,0]) rasthaken(); // haelt rechte Klemme
    // niedrige Haltenasen an der Leitungsseite, Einfuehrungen bleiben frei
    translate([x-(i>0?1.5:0), py, -e]) cube([rippe+(i>0?1.5:0)+(i<3?1.5:0), nase, 3]);
}

module zugentlastung() for (y=ky) translate([5, y-2.5, 0]) difference() {
    translate([0,0,-e]) cube([10,5,6]);
    translate([2.5,-1,1.5]) cube([5,7,2.5]);            // Tunnel fuer Kabelbinder
}

module wemos_halter() translate([wx, 0, 0]) {
    for (s=[0,1]) mirror([s,0,0]) {
        translate([7.5,-e,-e]) cube([5.1,2.4,w_z]);                 // Auflage USB-Seite
        translate([7.5,-e,w_z+1.5]) hull() {                        // Niederhalter
            cube([5.1,1.4,1]); cube([5.1,e,2.6]); }
        for (y=[10,27]) translate([w_b/2+0.25,y,-e]) cube([1.8,4,w_z+1.3]);  // Seitenfuehrung
        translate([8.5, wy+w_l+0.3, 0]) {                           // Rastfinger
            translate([0,0,-e]) cube([4,1.4,w_z+3.2]);
            hull() { translate([0,-1,w_z+1.5]) cube([4,1.1,0.4]);
                     translate([0,0,w_z+1.5]) cube([4,1.4,1.7]); }
        }
    }
    translate([-4, wy+w_l-3, -e]) cube([8,7,w_z]);                  // Auflage Antennenseite
    translate([-4, wy+w_l+0.2, -e]) cube([8,3.8,w_z+1.2]);          // Anschlag beim Einstecken
}

module dose() difference() {
    union() {
        difference() {
            translate([0,0,-boden]) rund(-wand,-wand,Lg+wand,B+wand,3,h+boden);
            rund(0,0,L,B,0.8,h+1);
            if (netz) rund(nx,0,Lg,B,0.8,h+1);
        }
        intersection() {
            rund(-1,-1,Lg+1,B+1,1,h);
            for (p=ecken) translate([p[0]-pfosten/2-1,p[1]-pfosten/2-1,-e]) translate([p[0]<pfosten?0:1,p[1]<B/2?0:1,0]) cube([pfosten+1,pfosten+1,h]);
        }
        klemmenfaecher(); zugentlastung(); wemos_halter();
        if (netz) netzkammer();
    }
    for (p=ecken) translate([p[0],p[1],h-14]) cylinder(d=schraube_kern,h=15);
    for (y=ky) translate([-wand-1,y,6+kabel_d/2]) rotate([0,90,0]) cylinder(d=kabel_loch,h=wand+2);
    // bei 230 V bleibt die Dose geschlossen: USB-Ausschnitt entfaellt
    if (!netz) translate([wx-usb_b/2,-wand-1,w_z+usb_dz-usb_h/2]) cube([usb_b,wand+1+e,usb_h]);
    if (netz) {
        // Buchse steht ueber die Platine hinaus: Tasche, 1,2 mm Wand bleiben aussen stehen
        translate([wx-5,-1.2,w_z-3.5]) cube([10,1.2+e,4]);
        translate([ncx,B-1,pg_z]) rotate([-90,0,0]) cylinder(d=pg_d,h=wand+2);
        translate([L-1,12,6]) rotate([0,90,0]) cylinder(d=dc_loch,h=wand+2);
        for (p=ipf) translate([p[0],p[1],k_h-12]) cylinder(d=schraube_kern,h=20);
        for (p=[["~ 230 V",B-18],["5 V =",2.8]]) translate([ncx,p[1],-0.6]) linear_extrude(2) text(p[0],size=4,halign="center",valign="center",font="Arial:style=Bold");
    }
    // Wandbefestigung, Senkkopf 4 mm
    for (x=[27,kx(2)+px-5]) translate([x,B/2+8,-boden-1]) { cylinder(d=4.5,h=5); translate([0,0,1.4]) cylinder(d1=4.5,d2=9,h=2.01); }
    // Beschriftung
    t = ["ROT 3V3","WEISS DATA","SCHW. GND"];
    for (i=[0:2]) translate([kx(i)+px/2,B/2-6,-0.6]) linear_extrude(2) text(t[i],size=3.6,halign="center",valign="center",font="Arial:style=Bold");
    for (i=[0:n_kabel-1]) translate([-wand+0.5,ky[i],15]) rotate([90,0,-90]) linear_extrude(2) text(str(i+1),size=5,halign="center",valign="center",font="Arial:style=Bold");
}

// ---- 230-V-Kammer ----
module netzkammer() {
    // umlaufende Auflage fuer den Innendeckel, unten 45 Grad, Aussparung fuer die Gegenmutter
    difference() {
        translate([nx-e,-e,k_h-5]) cube([kammer+2*e,B+2*e,5]);
        hull() { translate([nx,0,k_h-5.1]) cube([kammer,B,2]);
                 translate([nx+2,2,k_h-1]) cube([kammer-4,B-4,2]); }
        translate([ncx-14,B-3,k_h-6]) cube([28,4,7]);
    }
    for (p=ipf) translate([p[0]-pfosten/2+(p[0]<ncx?-e:e),p[1]-pfosten/2,-e]) cube([pfosten,pfosten,k_h]);
    // Modul: vier Eckwinkel und zwei Auflagen neben den Loetstellen
    pb = ps_b+ps_spiel;  pl = ps_l+ps_spiel;
    translate([ncx,ps_y+pl/2,-e]) for (sx=[0,1],sy=[0,1]) mirror([sx,0,0]) mirror([0,sy,0]) {
        translate([pb/2,pl/2-6,0]) cube([2,8,12]);
        translate([pb/2-3,pl/2,0]) cube([5,2,12]);
        translate([pb/2-2,-e,0]) cube([2+e,5,ps_z]);
    }
    // Klemmen L und N: Einfuehrung Richtung Kabelverschraubung offen
    for (i=[-1:1]) translate([ncx-1+i*(nk_b+2.6),nk_y,-e]) cube([2,nk_t,7]);
    translate([ncx-nk_b-3.6,nk_y-2,-e]) cube([2*nk_b+7.2,2.01,7]);
}

// Innendeckel (Beruehrschutz) in Einbaulage; nur mit Werkzeug loesbar
module innendeckel_ein() difference() {
    union() {
        difference() {
            rund2(nx+0.4,0.4,Lg-0.4,B-0.4,k_h+0.02,2.4);
            for (y=[0,B-pfosten]) translate([Lg-pfosten-0.4,y-0.5,k_h-1]) cube([pfosten+1,pfosten+1,5]);
        }
        // Niederhalter fuer Modul und Klemmen
        translate([ncx-5,ps_y+(ps_l+ps_spiel)/2-5,ps_z+ps_h+0.5]) cube([10,10,k_h-ps_z-ps_h]);
        for (s=[-1,1]) translate([ncx+s*(nk_b+2.6)/2-3,nk_y+nk_t/2-4,nk_h+0.5]) cube([6,8,k_h-nk_h]);
    }
    for (p=ipf) translate([p[0],p[1],k_h-1]) { cylinder(d=3.4,h=5); translate([0,0,1.72]) cylinder(d1=3.4,d2=6.6,h=1.71); }
    for (t=[["230 V ~",70,6],["NETZSTECKER",50,3.6],["ZIEHEN!",43,3.6]]) translate([ncx,t[1]-(t[1]>60?0:2),k_h+1.8]) linear_extrude(2) text(t[0],size=t[2],halign="center",valign="center",font="Arial:style=Bold");
}
module rund2(x0,y0,x1,y1,z,hh) translate([0,0,z]) rund(x0,y0,x1,y1,0.5,hh);
module innendeckel() translate([-nx,B,k_h+2.42]) rotate([180,0,0]) innendeckel_ein();

// Deckel in Druckorientierung: Aussenseite unten
module deckel() difference() {
    union() {
        rund(-wand,-wand,Lg+wand,B+wand,3,decke);
        difference() {
            rund(0.3,0.3,Lg-0.3,B-0.3,0.5,decke+2.5);
            translate([0,0,-1]) rund(1.9,1.9,Lg-1.9,B-1.9,0.5,decke+5);
            if (netz) translate([L-0.4,-1,decke]) cube([wand+0.8,B+2,5]);
            for (p=ecken) translate([p[0]-pfosten/2-0.4,p[1]-pfosten/2-0.4,decke]) cube([pfosten+0.8,pfosten+0.8,5]);
        }
    }
    for (p=ecken) translate([p[0],p[1],-e]) { cylinder(d=3.4,h=5); cylinder(d1=6.6,d2=3.4,h=1.7); }
    for (i=[-3:3]) translate([wx-1+i*4,B-36,-1]) cube([2,24,decke+2]);
    if (netz) translate([ncx,B/2,-e]) mirror([0,1,0]) linear_extrude(0.6) {
        translate([0,5]) text("230 V ~",size=7,halign="center",valign="center",font="Arial:style=Bold");
        translate([0,-6]) text("Vor dem Öffnen",size=3.6,halign="center",valign="center",font="Arial:style=Bold");
        translate([0,-12]) text("Netz trennen!",size=3.6,halign="center",valign="center",font="Arial:style=Bold");
    }
}

// ---- Dummys fuer die Pruefung ----
module klemmen() for (s=[0,1], i=[0:2]) translate([kx(i)+kl_spiel/2, s==0 ? kl_spiel/2 : B-kl_t-kl_spiel/2, 0.05]) cube([kl_b,kl_t,kl_h]);
module platine() translate([wx,wy,w_z+0.05]) {
    translate([-w_b/2,0,0]) cube([w_b,w_l,w_t]);
    translate([-3.8,-0.6,-2.75]) cube([7.6,5.6,2.75]);            // USB-Buchse
    translate([-8,w_l-24.2,w_t]) cube([16,24,3.2]);               // ESP-12F
}
module stecker_leiste() for (s=[-1,1]) translate([wx+s*11.43-1.27,wy+7.5,w_z+w_t+0.1]) cube([2.54,20.3,17]);
module usbstecker() translate([wx-5.75,-25,w_z+usb_dz-4.25]) cube([11.5,24.3,8.5]);
module kabel() for (y=ky) translate([-25,y,6.05+kabel_d/2]) rotate([0,90,0]) cylinder(d=kabel_d,h=42);
module netzteile() {   // Modul, Klemmen, Kabelverschraubung (Gegenmutter SW 22, Gewinde 10 mm)
    translate([ncx-ps_b/2,ps_y+ps_spiel/2,ps_z+0.05]) cube([ps_b,ps_l,ps_h]);
    for (s=[-1,1]) translate([ncx+s*(nk_b+2.6)/2-nk_b/2,nk_y+0.1,0.05]) cube([nk_b,nk_t,nk_h]);
    translate([ncx,B+wand+20,pg_z]) rotate([90,0,0]) cylinder(d=16,h=20+wand+10);
    translate([ncx,B-0.05,pg_z]) rotate([90,0,0]) cylinder(d=24.6,h=6);
}
module teile() { klemmen(); platine(); stecker_leiste(); kabel(); if (netz) netzteile(); else usbstecker(); }
module deckel_drauf() translate([0,B,h+decke+0.02]) rotate([180,0,0]) deckel();

if (part=="dose") translate([0,0,boden]) dose();
if (part=="deckel") deckel();
if (part=="innendeckel") innendeckel();
// netz=true: Modul-Halterung samt Klemmenplaetzen, sonst Klemmenfach + Wemos
if (part=="passprobe" && netz) translate([0,0,boden]) intersection() { dose(); translate([ncx-18,1,-5]) cube([36,nk_y+nk_t,17.1]); }
if (part=="passprobe" && !netz) translate([0,0,boden]) intersection() { dose(); translate([kx(2)-rippe,-10,-5]) cube([100,10+wy+w_l+6,5+kl_rast+5]); }
if (part=="zusammenbau") {
    color("lightgray") dose();
    color("orange") klemmen(); color("royalblue") platine(); color("dimgray") stecker_leiste();
    color("black") { if (!netz) usbstecker(); kabel(); }
    if (netz) color("firebrick") netzteile();
}
if (part=="geschlossen") { color("lightgray") dose(); color("firebrick") netzteile(); color("orange") translate([0,0,22]) innendeckel_ein(); color("lightsteelblue") translate([0,0,55]) deckel_drauf(); }
if (part=="kollision") {
    intersection() { union() { dose(); deckel_drauf(); if (netz) innendeckel_ein(); } teile(); }
    intersection() { dose(); union() { deckel_drauf(); if (netz) innendeckel_ein(); } }
    if (netz) intersection() { deckel_drauf(); innendeckel_ein(); }
    intersection() { klemmen(); union() { platine(); stecker_leiste(); } }
}
