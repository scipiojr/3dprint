"""Übersetzt die Kerzen-Firmware (Variante 3) für den PC (ESPHome-Plattform host) und lässt sie laufen.

So lassen sich alle Lambdas ohne ESP32-Toolchain prüfen. ESP-NOW, WLAN, Web-Server und OTA gibt es
auf dem PC nicht; sie werden entfernt bzw. durch Log-Ausgaben ersetzt. Die Kerze startet als
Leitkerze mit drei Kerzen im Lauflicht und schreibt FLAMME 0/1 ins Log.

Braucht: pip install esphome, g++.  Aufruf: python3 werkzeuge/pruefe_firmware_host.py [Sekunden]
"""
import os, re, shutil, subprocess, sys, tempfile, glob

wurzel = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
quelle = os.path.join(wurzel, "esphome")
arbeit = tempfile.mkdtemp(prefix="kerze_host_")
shutil.copy(os.path.join(quelle, "kerze_b.h"), arbeit)
with open(os.path.join(arbeit, "secrets.yaml"), "w") as f:
    f.write("api_key: x\nota_password: x\nwifi_ssid: x\nwifi_password: x\nap_password: x\n")

s = open(os.path.join(quelle, "kerze_b.yaml"), encoding="utf-8").read()
s = re.sub(r"esp32:\n(  .*\n)+", "host:\n", s)
for block in ("espnow", "wifi", "web_server", "ota"):
    s = re.sub(rf"\n{block}:\n((  .*)?\n)*?(?=\S)", "\n", s)
s = s.replace("captive_portal:\n", "").replace("        - wifi.enable:\n", "")
s = s.replace("  encryption:\n    key: !secret api_key\n", "")
s = s.replace("platform: sntp", "platform: host")
s = re.sub(r"  - platform: wifi_signal\n(    .*\n)+", "", s)
s = re.sub(r"wifi\.connected:", "lambda: return true;", s)
s = re.sub(r"- espnow\.broadcast:\n\s+data: !lambda return (.*);\n(\s+(wait_for_sent|continue_on_error): .*\n)+",
           lambda m: f"- lambda: 'auto v = {m.group(1)}; (void) v;'\n", s)
s = s.replace("  - platform: gpio\n    id: flamme_gpio\n    pin: ${flamme_pin}",
              "  - platform: template\n    id: flamme_gpio\n    type: binary\n    write_action:\n"
              "      - logger.log:\n          format: 'FLAMME %d'\n          args: ['(int) state']")
s = s.replace("restore_mode: RESTORE_DEFAULT_OFF\n    entity_category: config", "restore_mode: ALWAYS_ON\n    entity_category: config", 1)
s = s.replace("        - script.execute: reihenfolge_lesen\n        - logger.log:",
              "        - text.set:\n            id: strang1\n"
              "            value: !lambda 'return kerze::id_text(kerze::z().eigene) + \", 000001, 000002\";'\n"
              "        - script.execute: reihenfolge_lesen\n        - logger.log:", 1)
s = s.replace('initial_option: "Advent"', 'initial_option: "Lauflicht"')
open(os.path.join(arbeit, "k.yaml"), "w", encoding="utf-8").write(s)

subprocess.run(["esphome", "compile", "--only-generate", "k.yaml"], cwd=arbeit, check=True,
               stdout=subprocess.DEVNULL)
src = os.path.join(arbeit, ".esphome", "build", "kerze", "src")
dateien = glob.glob(os.path.join(src, "**", "*.cpp"), recursive=True)
flags = ["-std=gnu++20", "-O0", "-DUSE_HOST", "-DESPHOME_LOG_LEVEL=ESPHOME_LOG_LEVEL_DEBUG", "-I", src]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(lambda d: subprocess.run(["g++", *flags, "-c", d, "-o", d + ".o"], capture_output=True, text=True), dateien):
        if r.returncode:
            print(r.stderr)
            sys.exit(1)
subprocess.run(["g++", *[d + ".o" for d in dateien], "-o", os.path.join(arbeit, "kerze"), "-lpthread"], check=True)
print("übersetzt ohne Fehler:", os.path.join(arbeit, "kerze"))
sek = sys.argv[1] if len(sys.argv) > 1 else "8"
subprocess.run(["timeout", sek, "script", "-qc", "./kerze", "lauf.log"], cwd=arbeit, stdout=subprocess.DEVNULL)
log = re.sub(r"\x1b\[[0-9;]*m", "", open(os.path.join(arbeit, "lauf.log"), errors="replace").read())
for z in log.splitlines():
    if "FLAMME" in z or "WLAN-Start" in z or "[E]" in z or "[W]" in z:
        print(z)
