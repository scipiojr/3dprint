// Adventskranz Variante B – Logik der Kerzen-Firmware (wird von kerze_b.yaml eingebunden)
//
// Jede Kerze hat einen eigenen ESP32-C3. Ihre ID sind die letzten 3 Bytes der MAC-Adresse,
// als 6 Hex-Zeichen geschrieben (genau das Kürzel, das ESPHome an den Gerätenamen hängt:
// kerze-a1b2c3 -> ID a1b2c3).
//
// Eine Kerze ist die Leitkerze. Sie kennt die Reihenfolge aller Kerzen (Strang 1..4 im
// Web-Interface), berechnet das Muster und sendet alle 100 ms per ESP-NOW-Broadcast, welche
// Kerze an ist. Alle anderen Kerzen schalten nur noch danach. Jede Kerze meldet sich alle
// 5 s mit einem Hallo, damit die Leitkerze neue und fehlende Kerzen anzeigen kann.
//
// Paketformat (Version 1), alle Zahlen Big Endian:
//   STATUS (Leitkerze -> alle), höchstens PAKET_MAX Kerzen je Paket:
//     0 'K'  1 'B'  2 Version  3 Typ=1
//     4..6 ID der Leitkerze   7..8 Folgenummer   9 Flags (Bit0: Kerzen an)
//     10..12 ID der Kerze, die zum Suchen blinken soll (000000 = keine)
//     13 Platz der ersten Kerze in diesem Paket   14 Kerzen gesamt   15 Kerzen in diesem Paket (m)
//     16.. m × 3 Bytes ID, danach ceil(m/8) Bytes Zustand (Bit i = Kerze i an)
//   HALLO (jede Kerze -> alle):
//     0 'K'  1 'B'  2 Version  3 Typ=2   4..6 eigene ID   7 Flags (Bit0 Flamme an, Bit1 Leitkerze)
//     8 Empfangsstärke der Leitkerze in dBm (int8, 0 = unbekannt)
//
// Dieser Header hängt nicht von ESPHome ab und lässt sich auf dem PC testen
// (werkzeuge/teste_kerze_b.cpp).
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>
#include <map>

namespace kerze {

static const uint8_t VERSION = 1;
static const uint8_t TYP_STATUS = 1, TYP_HALLO = 2;
static const int PAKET_MAX = 60;      // 16 + 60*3 + 8 = 204 Bytes < 250
static const int KERZEN_MAX = 240;    // Platz ist ein Byte
static const int STRAENGE = 4;

using Id = uint32_t;  // nur die unteren 24 Bit

// Muster – Reihenfolge muss zu den Optionen von "Muster" in kerze_b.yaml passen
enum Muster { ALLE_AN = 0, AUS, ADVENT, LAUFLICHT, FUELLEN, ABWECHSELND, FUNKELN, WELLE, MUSTER_ANZAHL };

inline Id id_aus_mac(const uint8_t *mac) { return ((Id) mac[3] << 16) | ((Id) mac[4] << 8) | mac[5]; }

inline std::string id_text(Id id) {
  char b[8];
  snprintf(b, sizeof b, "%06x", (unsigned) (id & 0xFFFFFF));
  return b;
}

inline int hexwert(char c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  return -1;
}

// Liest IDs aus einem Text. Trennzeichen: Komma, Semikolon, Leerzeichen, Zeilenumbruch.
// Je Eintrag zählen die letzten 6 Hex-Ziffern, so gehen auch "kerze-a1b2c3" oder eine ganze
// MAC "aa:bb:cc:a1:b2:c3". Gibt die Zahl unbrauchbarer Einträge zurück.
inline int ids_lesen(const std::string &text, std::vector<Id> &aus) {
  int fehler = 0;
  std::string hex;
  bool roh = false;  // Eintrag enthält überhaupt Zeichen
  auto abschliessen = [&]() {
    if (!roh) return;
    roh = false;
    if (hex.size() < 6) {
      fehler++;
    } else {
      Id id = 0;
      for (size_t k = hex.size() - 6; k < hex.size(); k++) id = (id << 4) | hexwert(hex[k]);
      aus.push_back(id);
    }
    hex.clear();
  };
  for (char c : text) {
    if (c == ',' || c == ';' || c == ' ' || c == '\n' || c == '\r' || c == '\t') abschliessen();
    else {
      roh = true;
      if (hexwert(c) >= 0) hex += c;
    }
  }
  abschliessen();
  return fehler;
}

// Advent aus dem Datum: 0 vor dem 1. Advent, 1..4, bis 6. Januar 4.
// tag_im_jahr 1..366, wochentag 1 = Sonntag (wie ESPHome)
inline int advent(int jahr, int monat, int tag, int tag_im_jahr, int wochentag) {
  if (monat == 1 && tag <= 6) return 4;
  bool schalt = (jahr % 4 == 0 && jahr % 100 != 0) || (jahr % 400 == 0);
  int doy24 = 358 + (schalt ? 1 : 0);
  int dow24 = (((wochentag - 1) + (doy24 - tag_im_jahr)) % 7 + 7) % 7;
  int a4 = doy24 - dow24;
  int diff = tag_im_jahr - a4;
  if (diff < -21) return 0;
  int wochen = diff >= 0 ? diff / 7 : -((-diff + 6) / 7);
  int n = 4 + wochen;
  return n > 4 ? 4 : n;
}

inline uint32_t mischen(uint32_t x) {
  x ^= x >> 16; x *= 0x7feb352dU; x ^= x >> 15; x *= 0x846ca68bU; x ^= x >> 16;
  return x;
}

// Ist Kerze i (0..n-1, Platz in der Gesamtreihenfolge) bei Schritt s an?
inline bool muster_an(int muster, int i, int n, uint32_t s, int advent_nr) {
  if (n <= 0) return false;
  switch (muster) {
    case ALLE_AN: return true;
    case AUS: return false;
    case ADVENT: {
      // 4 Kerzen: 1. Advent Kerze 1, 2. Advent Kerze 1+2 ... Bei mehr Kerzen anteilig.
      int an = (n * advent_nr + 3) / 4;
      return i < an;
    }
    case LAUFLICHT: return (int) (s % (uint32_t) n) == i;
    case FUELLEN: {
      int p = (int) (s % (uint32_t) (2 * n));
      return p < n ? i <= p : i > p - n;
    }
    case ABWECHSELND: return ((uint32_t) i + s) % 2 == 0;
    case FUNKELN: return mischen((uint32_t) i * 2654435761U ^ (s * 40503U + 17)) % 100 < 70;
    case WELLE: {
      int breite = n < 6 ? 1 : 3;
      int d = (int) ((s + (uint32_t) (n - (i % n))) % (uint32_t) n);
      return d < breite;
    }
  }
  return true;
}

// ---------------------------------------------------------------- Zustand der Kerze
struct Leitstand {
  std::vector<Id> reihenfolge;      // alle Stränge hintereinander
  int fehler_eintraege = 0;
  int doppelt = 0;
  std::map<Id, uint32_t> gehoert;   // ID -> millis() des letzten Hallo
};

struct Zustand {
  Id eigene = 0;
  bool freigabe = true;              // Licht "Flamme" in Home Assistant / Web
  // vom Netz
  uint32_t lead_zuletzt = 0;         // millis() des letzten Status-Pakets
  bool lead_je = false;
  Id lead_id = 0;
  Id lead_id_anders = 0;             // zweite Leitkerze gehört?
  uint32_t lead_anders_zuletzt = 0;
  bool lead_an = false;              // Bit dieser Kerze
  uint32_t gefunden_zuletzt = 0;     // millis(), als die eigene ID zuletzt in einem Paket stand
  bool gefunden_je = false;
  int platz = -1, gesamt = 0;
  int8_t lead_rssi = 0;
  uint32_t suchen_bis = 0;           // blinken bis millis()
  uint16_t lead_seq = 0;
  // als Leitkerze
  Leitstand leit;
  uint16_t seq = 0;
  std::vector<std::vector<uint8_t>> pakete;
};

inline Zustand &z() {
  static Zustand zustand;
  return zustand;
}

inline void reihenfolge_setzen(const std::string *straenge, int anzahl) {
  Leitstand &l = z().leit;
  l.reihenfolge.clear();
  l.fehler_eintraege = 0;
  l.doppelt = 0;
  for (int s = 0; s < anzahl; s++) l.fehler_eintraege += ids_lesen(straenge[s], l.reihenfolge);
  // doppelte IDs entfernen (die erste zählt)
  std::vector<Id> rein;
  for (Id id : l.reihenfolge) {
    bool schon = false;
    for (Id r : rein) if (r == id) { schon = true; break; }
    if (schon) l.doppelt++; else rein.push_back(id);
  }
  if ((int) rein.size() > KERZEN_MAX) rein.resize(KERZEN_MAX);
  l.reihenfolge = rein;
}

inline void schreib24(std::vector<uint8_t> &b, Id v) {
  b.push_back((v >> 16) & 0xFF); b.push_back((v >> 8) & 0xFF); b.push_back(v & 0xFF);
}
inline Id lies24(const uint8_t *p) { return ((Id) p[0] << 16) | ((Id) p[1] << 8) | p[2]; }

// Leitkerze: Status-Pakete für den aktuellen Schritt bauen. Gibt zurück, ob die eigene Kerze an ist.
inline bool status_bauen(bool kerzen_an, int muster, uint32_t schritt, int advent_nr, Id suchen) {
  Zustand &st = z();
  const std::vector<Id> &r = st.leit.reihenfolge;
  int n = (int) r.size();
  st.pakete.clear();
  st.seq++;
  bool eigen = false;
  int start = 0;
  do {
    int m = n - start;
    if (m > PAKET_MAX) m = PAKET_MAX;
    std::vector<uint8_t> b;
    b.reserve(16 + m * 3 + (m + 7) / 8);
    b.push_back('K'); b.push_back('B'); b.push_back(VERSION); b.push_back(TYP_STATUS);
    schreib24(b, st.eigene);
    b.push_back(st.seq >> 8); b.push_back(st.seq & 0xFF);
    b.push_back(kerzen_an ? 1 : 0);
    schreib24(b, suchen);
    b.push_back((uint8_t) start); b.push_back((uint8_t) n); b.push_back((uint8_t) m);
    for (int k = 0; k < m; k++) schreib24(b, r[start + k]);
    size_t bits = b.size();
    b.resize(bits + (m + 7) / 8, 0);
    for (int k = 0; k < m; k++) {
      bool an = kerzen_an && muster_an(muster, start + k, n, schritt, advent_nr);
      if (an) b[bits + k / 8] |= 1 << (k % 8);
      if (r[start + k] == st.eigene) eigen = an;
    }
    st.pakete.push_back(b);
    start += m;
  } while (start < n);
  return eigen;
}

// Leitkerze: eigenen Zustand direkt übernehmen (eigene Broadcasts kommen nicht zurück)
inline void leit_selbst(uint32_t jetzt) {
  Zustand &st = z();
  st.lead_je = true;
  st.lead_id = st.eigene;
  st.lead_zuletzt = jetzt;
  st.gesamt = (int) st.leit.reihenfolge.size();
  st.platz = -1;
  for (int k = 0; k < st.gesamt; k++) if (st.leit.reihenfolge[k] == st.eigene) st.platz = k;
  if (st.platz >= 0 && !st.pakete.empty()) {
    const std::vector<uint8_t> &b = st.pakete[st.platz / PAKET_MAX];
    int m = b[15], k = st.platz % PAKET_MAX;
    st.lead_an = (b[16 + m * 3 + k / 8] >> (k % 8)) & 1;
    st.gefunden_zuletzt = jetzt;
    st.gefunden_je = true;
  }
}

inline bool zugeordnet(uint32_t jetzt) {
  return z().gefunden_je && jetzt - z().gefunden_zuletzt < 3000;
}

// Empfang eines ESP-NOW-Pakets. Gibt den Typ zurück (0 = fremd/ungültig).
inline int empfangen(const uint8_t *d, size_t n, uint32_t jetzt, int8_t rssi) {
  if (n < 4 || d[0] != 'K' || d[1] != 'B' || d[2] != VERSION) return 0;
  Zustand &st = z();
  if (d[3] == TYP_STATUS) {
    if (n < 16) return 0;
    Id lead = lies24(d + 4);
    int m = d[15];
    if (n < (size_t) (16 + m * 3 + (m + 7) / 8)) return 0;
    if (st.lead_je && lead != st.lead_id && jetzt - st.lead_zuletzt < 3000) {
      // zweite Leitkerze: merken, der ersten weiter folgen
      st.lead_id_anders = lead;
      st.lead_anders_zuletzt = jetzt;
      return TYP_STATUS;
    }
    st.lead_seq = (d[7] << 8) | d[8];
    st.lead_id = lead;
    st.lead_je = true;
    st.lead_zuletzt = jetzt;
    if (rssi != 0) st.lead_rssi = rssi;
    st.gesamt = d[14];
    Id such = lies24(d + 10);
    if (such != 0 && such == st.eigene) st.suchen_bis = jetzt + 1500;
    int start = d[13];
    const uint8_t *ids = d + 16, *bits = d + 16 + m * 3;
    for (int k = 0; k < m; k++) {
      if (lies24(ids + k * 3) == st.eigene) {
        st.gefunden_zuletzt = jetzt;
        st.gefunden_je = true;
        st.platz = start + k;
        st.lead_an = (bits[k / 8] >> (k % 8)) & 1;
      }
    }
    if (!zugeordnet(jetzt)) st.platz = -1;
    return TYP_STATUS;
  }
  if (d[3] == TYP_HALLO) {
    if (n < 9) return 0;
    st.leit.gehoert[lies24(d + 4)] = jetzt;
    return TYP_HALLO;
  }
  return 0;
}

inline std::vector<uint8_t> hallo_bauen(bool flamme, bool leit) {
  Zustand &st = z();
  std::vector<uint8_t> b = {'K', 'B', VERSION, TYP_HALLO};
  schreib24(b, st.eigene);
  b.push_back((flamme ? 1 : 0) | (leit ? 2 : 0));
  b.push_back((uint8_t) st.lead_rssi);
  return b;
}

// Soll die Flamme leuchten?
//   folgen: Betrieb "Leitkerze folgen"; ohne_an: Einstellung "Ohne Leitkerze: An"
inline bool flamme_soll(bool folgen, bool ohne_an, bool lead_da, uint32_t jetzt) {
  Zustand &st = z();
  if ((int32_t) (st.suchen_bis - jetzt) > 0) return (jetzt / 250) % 2 == 0;  // Suchen/Identifizieren: blinken
  if (!st.freigabe) return false;
  if (!folgen) return true;
  if (!lead_da || !zugeordnet(jetzt)) return ohne_an;
  return st.lead_an;
}

// Text-Sensor der Leitkerze: gehörte Kerzen, die in keinem Strang stehen
inline std::string neue_kerzen(uint32_t jetzt, uint32_t fenster = 30000) {
  std::string t;
  for (auto &e : z().leit.gehoert) {
    if (jetzt - e.second > fenster) continue;
    bool drin = e.first == z().eigene;
    for (Id r : z().leit.reihenfolge) if (r == e.first) { drin = true; break; }
    if (drin) continue;
    if (!t.empty()) t += ", ";
    t += id_text(e.first);
  }
  return t.empty() ? "keine" : t;
}

// Text-Sensor der Leitkerze: eingetragene Kerzen, von denen seit 'fenster' ms nichts kam
inline std::string fehlende_kerzen(uint32_t jetzt, uint32_t fenster = 30000) {
  std::string t;
  for (Id r : z().leit.reihenfolge) {
    if (r == z().eigene) continue;
    auto it = z().leit.gehoert.find(r);
    if (it != z().leit.gehoert.end() && jetzt - it->second <= fenster) continue;
    if (!t.empty()) t += ", ";
    t += id_text(r);
  }
  return t.empty() ? "keine" : t;
}

// Startverzögerung fürs WLAN: aus der ID, gleichmäßig über 0..spanne_ms in 250-ms-Schritten
inline uint32_t startverzoegerung(Id id, uint32_t spanne_ms) {
  uint32_t schritte = spanne_ms / 250 + 1;
  return (mischen(id) % schritte) * 250;
}

}  // namespace kerze
