// Test der Kerzen-Logik von Variante B auf dem PC.
// Aufruf: g++ -std=c++17 -Wall -I esphome werkzeuge/teste_kerze_b.cpp -o /tmp/teste && /tmp/teste
#include "kerze_b.h"
#include <cassert>
#include <iostream>

using namespace kerze;

static int fehler = 0;
#define PRUEFE(x) do { if (!(x)) { std::cerr << "FEHLER Zeile " << __LINE__ << ": " #x "\n"; fehler++; } } while (0)

// simuliert eine zweite Kerze: Zustand sichern/tauschen
static Zustand sichern() { return z(); }
static void laden(const Zustand &s) { z() = s; }

int main() {
  // ---- IDs lesen
  std::vector<Id> v;
  int f = ids_lesen("a1b2c3, kerze-d4e5f6;AA:BB:CC:11:22:33\n12ab, zz,, 000001 ", v);
  PRUEFE(f == 2);
  PRUEFE(v.size() == 4);
  PRUEFE(v[0] == 0xa1b2c3 && v[1] == 0xd4e5f6 && v[2] == 0x112233 && v[3] == 1);
  PRUEFE(id_text(0x0a0b0c) == "0a0b0c");
  uint8_t mac[6] = {0x58, 0xcf, 0x79, 0xa1, 0xb2, 0xc3};
  PRUEFE(id_aus_mac(mac) == 0xa1b2c3);

  // ---- Advent (Wochentag 1 = Sonntag)
  // 2026: 1. Advent So 29.11. (Tag 333), 24.12. ist Donnerstag
  PRUEFE(advent(2026, 11, 28, 332, 7) == 0);
  PRUEFE(advent(2026, 11, 29, 333, 1) == 1);
  PRUEFE(advent(2026, 12, 6, 340, 1) == 2);
  PRUEFE(advent(2026, 12, 5, 339, 7) == 1);
  PRUEFE(advent(2026, 12, 20, 354, 1) == 4);
  PRUEFE(advent(2026, 12, 31, 365, 5) == 4);
  PRUEFE(advent(2027, 1, 6, 6, 4) == 4);
  PRUEFE(advent(2027, 1, 7, 7, 5) == 0);

  // ---- Muster
  for (int k = 0; k <= 4; k++) {
    int an = 0;
    for (int i = 0; i < 4; i++) an += muster_an(ADVENT, i, 4, 0, k);
    PRUEFE(an == k);
    PRUEFE(!muster_an(ADVENT, k, 4, 0, k) || k == 4);
  }
  int an20 = 0;
  for (int i = 0; i < 20; i++) an20 += muster_an(ADVENT, i, 20, 0, 2);
  PRUEFE(an20 == 10);
  for (uint32_t s = 0; s < 50; s++) {
    int a = 0;
    for (int i = 0; i < 7; i++) a += muster_an(LAUFLICHT, i, 7, s, 0);
    PRUEFE(a == 1);
  }
  // Füllen: 1,2,..,n, dann n-1,..,0
  int folge[10];
  for (uint32_t s = 0; s < 10; s++) { folge[s] = 0; for (int i = 0; i < 5; i++) folge[s] += muster_an(FUELLEN, i, 5, s, 0); }
  int erwartet[10] = {1, 2, 3, 4, 5, 4, 3, 2, 1, 0};
  for (int s = 0; s < 10; s++) PRUEFE(folge[s] == erwartet[s]);
  for (uint32_t s = 0; s < 20; s++) {
    int a = 0;
    for (int i = 0; i < 20; i++) a += muster_an(WELLE, i, 20, s, 0);
    PRUEFE(a == 3);
  }
  int funk = 0;
  for (uint32_t s = 0; s < 100; s++) for (int i = 0; i < 20; i++) funk += muster_an(FUNKELN, i, 20, s, 0);
  PRUEFE(funk > 1200 && funk < 1600);

  // ---- Leitkerze mit 130 Kerzen (3 Pakete), dann Empfang bei einer Kerze
  z() = Zustand();
  z().eigene = 0x000100;  // Leitkerze ist Kerze Nr. 0
  std::string straenge[4];
  for (int s = 0; s < 3; s++)
    for (int k = 0; k < (s == 2 ? 30 : 50); k++) {
      if (k) straenge[s] += ",";
      straenge[s] += id_text(0x000100 + s * 50 + k);
    }
  straenge[3] = "kaputt, 000100";  // ein Fehler, ein Duplikat
  reihenfolge_setzen(straenge, 4);
  PRUEFE(z().leit.reihenfolge.size() == 130);
  PRUEFE(z().leit.fehler_eintraege == 1);
  PRUEFE(z().leit.doppelt == 1);
  bool eigen = status_bauen(true, LAUFLICHT, 0, 0, 0x000100 + 75);
  PRUEFE(eigen);
  PRUEFE(z().pakete.size() == 3);
  for (auto &p : z().pakete) PRUEFE(p.size() <= 250);
  leit_selbst(1000);
  PRUEFE(z().platz == 0 && z().lead_an && zugeordnet(1000));
  PRUEFE(flamme_soll(true, false, true, 1000));
  auto pakete = z().pakete;
  Zustand leit = sichern();

  // Kerze Nr. 75 (Platz 75) empfängt
  z() = Zustand();
  z().eigene = 0x000100 + 75;
  for (auto &p : pakete) PRUEFE(empfangen(p.data(), p.size(), 2000, -60) == TYP_STATUS);
  PRUEFE(z().platz == 75);
  PRUEFE(z().gesamt == 130);
  PRUEFE(!z().lead_an);
  PRUEFE(z().lead_rssi == -60);
  PRUEFE(z().suchen_bis == 3500);  // Suchen-Blinken angefordert
  PRUEFE(flamme_soll(true, false, true, 2000) == true);   // 2000/250 = 8 -> gerade -> an
  PRUEFE(flamme_soll(true, false, true, 2250) == false);
  PRUEFE(flamme_soll(true, false, true, 4000) == false);  // Blinken vorbei, Lauflicht: Platz 0 an
  Zustand k75 = sichern();

  // Schritt 75: jetzt ist Kerze 75 dran
  laden(leit);
  status_bauen(true, LAUFLICHT, 75, 0, 0);
  pakete = z().pakete;
  laden(k75);
  for (auto &p : pakete) empfangen(p.data(), p.size(), 4100, -61);
  PRUEFE(z().lead_an);
  PRUEFE(flamme_soll(true, false, true, 4100));
  PRUEFE(flamme_soll(false, false, true, 4100));  // eigenständig: Freigabe an -> an
  z().freigabe = false;
  PRUEFE(!flamme_soll(true, true, true, 4100));
  z().freigabe = true;
  // Leitkerze weg: nach 10 s ohne Paket gilt "Ohne Leitkerze"
  PRUEFE(flamme_soll(true, false, false, 20000) == false);
  PRUEFE(flamme_soll(true, true, false, 20000) == true);
  // aus der Liste entfernt -> nach 3 s nicht mehr zugeordnet
  PRUEFE(!zugeordnet(7200));

  // zweite Leitkerze wird erkannt, aber ignoriert
  Zustand vor = sichern();
  Zustand zweite;
  zweite.eigene = 0xeeeeee;
  laden(zweite);
  z().leit.reihenfolge = {0x000100 + 75};
  status_bauen(false, ALLE_AN, 0, 0, 0);
  auto fremd = z().pakete;
  laden(vor);
  empfangen(fremd[0].data(), fremd[0].size(), 4200, -70);
  PRUEFE(z().lead_id == 0x000100);
  PRUEFE(z().lead_id_anders == 0xeeeeee);
  PRUEFE(z().lead_an);

  // ---- Hallo, neue und fehlende Kerzen
  laden(leit);
  std::vector<uint8_t> h;
  {
    Zustand l = sichern();
    z().eigene = 0xabcdef;
    h = hallo_bauen(true, false);
    laden(l);
  }
  PRUEFE(empfangen(h.data(), h.size(), 5000, -50) == TYP_HALLO);
  PRUEFE(neue_kerzen(5000) == "abcdef");
  PRUEFE(neue_kerzen(40000) == "keine");
  std::string fehlt = fehlende_kerzen(5000);
  PRUEFE(fehlt.rfind("000101, 000102", 0) == 0);
  PRUEFE(empfangen((const uint8_t *) "XYZ", 3, 0, 0) == 0);

  // ---- Startverzögerung verteilt sich
  int buckets[4] = {0, 0, 0, 0};
  for (Id i = 0; i < 4000; i++) {
    uint32_t d = startverzoegerung(0x58cf00 + i, 30000);
    PRUEFE(d <= 30000 && d % 250 == 0);
    buckets[d / 7501]++;
  }
  for (int b : buckets) PRUEFE(b > 800 && b < 1200);

  if (fehler) { std::cerr << fehler << " Fehler\n"; return 1; }
  std::cout << "alle Tests bestanden\n";
  return 0;
}
