# agent.md – 1-Wire-Dose

Sprache: Deutsch. Anwenderdoku: `README.md`. Quelle ist `1wire_dose.scad`; nach jeder Änderung `werkzeuge/export_alle.sh` (beide Kollisionsprüfungen müssen „keine“ melden, dauert ca. 10 min), dann `werkzeuge/erzeuge_3mf.py`, alles mitcommitten.

- Koordinaten: Ursprung innere linke vordere Ecke, z = 0 Oberseite Boden. `netz=true` hängt rechts die 230-V-Kammer an, die linke Hälfte bleibt gleich.
- Anforderungen: Klemmen 30 × 20 × 19 mm inkl. Hebelköpfe, je Farbe zwei gegenüber, gehalten durch Rasthaken; Micro-USB direkt am Wemos; 230-V-Version mit zweitem, innerem Deckel als Berührschutz.
- Annahmen: Wemos-Maße aus der Literatur, Modulmaß 30 × 20 × 18 mm aus Händlerangaben, Gehäusehöhe der Klemmen = 19 mm (`kl_rast`).
- Sicherheit: Trennwand durchgehend lassen, keine Öffnungen außer der 5-V-Durchführung, Wandbefestigung und Lüftung nie in der Netzkammer.
- 3MF: `<plate>`-Abschnitte in `model_settings.config` bringen die Kommandozeile von Anycubic Slicer Next 2.0.0.7 zum Absturz, deshalb eine Datei je Platte. Test: `AnycubicSlicerNext.exe --slice 1 --outputdir <ordner> <datei.3mf>`.
