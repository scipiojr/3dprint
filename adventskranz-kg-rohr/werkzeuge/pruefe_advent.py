"""Prüft die Advents-Formel aus esphome/adventskranz.yaml gegen eine Referenzrechnung.

Formel (wie im ESPHome-Lambda): 4. Advent = Sonntag am oder vor dem 24.12.,
Anzahl Kerzen = 4 + floor((heute - 4. Advent) / 7), begrenzt auf 0..4, bis 6. Januar 4.
Aufruf: python3 werkzeuge/pruefe_advent.py
"""
import datetime as D


def lambda_formel(d):
    if d.month == 1 and d.day <= 6:
        return 4
    y = d.year
    schalt = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    doy = d.timetuple().tm_yday
    doy24 = 358 + schalt
    dow = (d.isoweekday() % 7) + 1            # ESPHome: 1 = Sonntag
    dow24 = (((dow - 1) + (doy24 - doy)) % 7 + 7) % 7
    a4 = doy24 - dow24
    diff = doy - a4
    if diff < -21:
        return 0
    wochen = diff // 7 if diff >= 0 else -((-diff + 6) // 7)   # wie C++-Code
    return min(4, 4 + wochen)


def referenz(d):
    if d.month == 1 and d.day <= 6:
        return 4
    x = D.date(d.year, 12, 24)
    a4 = x - D.timedelta(days=(x.weekday() + 1) % 7)
    return sum(d >= a4 - D.timedelta(weeks=3 - i) for i in range(4))


fehler = []
for y in range(2024, 2051):
    d = D.date(y, 1, 1)
    while d.year == y:
        if lambda_formel(d) != referenz(d):
            fehler.append(d)
        d += D.timedelta(days=1)
print("Abweichungen 2024-2050:", len(fehler), fehler[:5])
for y in (2026, 2027):
    x = D.date(y, 12, 24)
    a4 = x - D.timedelta(days=(x.weekday() + 1) % 7)
    print(y, "1. Advent:", a4 - D.timedelta(weeks=3), " 4. Advent:", a4)
