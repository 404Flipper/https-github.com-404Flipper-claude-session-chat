#!/usr/bin/env python3
"""Baut das Aufnahmeprogramm: setzt Dialogbuch und Aussprache in die Vorlage ein und packt das Installationspaket."""
import csv, json, pathlib, re, subprocess, zipfile, datetime
hier = pathlib.Path(__file__).resolve().parent
sprecher = hier.parent
zeilen = list(csv.DictReader(open(sprecher / "F01_dialogbuch_v12.csv", encoding="utf-8")))
felder = ["zeilen_id","einstellung","ein_tc","aus_tc","figur","modus","text","regie","fenster_s"]
daten = [{k: z[k] for k in felder} for z in zeilen]
aussprache = []
for l in open(sprecher / "AUSSPRACHE-GLOSSAR.md", encoding="utf-8"):
    m = re.match(r"\|\s*([^|]+?)\s*\|\s*(\[[^|]+\])\s*\|\s*([^|]+?)\s*\|", l)
    if m: aussprache.append([m.group(1), m.group(2), m.group(3)])
try: stand = subprocess.check_output(["git","log","-1","--format=%h %cs","--",str(sprecher/"F01_dialogbuch_v12.csv")], cwd=hier, text=True).strip()
except Exception: stand = ""
html = (hier / "aufnahme_vorlage.html").read_text(encoding="utf-8")
html = html.replace("/*DIALOGBUCH*/[]", json.dumps(daten, ensure_ascii=False))
html = html.replace('/*STAND*/""', json.dumps(f"F01_dialogbuch_v12.csv ({len(daten)} Zeilen, {stand})", ensure_ascii=False))
html = html.replace("/*AUSSPRACHE*/[]", json.dumps(aussprache, ensure_ascii=False))
ziel = hier / "Beerenkrieg-F01-Aufnahme"
(ziel / "medien").mkdir(parents=True, exist_ok=True)
(ziel / "Aufnahme.html").write_text(html, encoding="utf-8")
for f in ["LIESMICH.txt"]:
    (ziel / f).write_text((hier / f).read_text(encoding="utf-8"), encoding="utf-8")
(ziel / "medien" / "HIER-BILDVORLAGE-UND-ME-ABLEGEN.txt").write_text(
    "In diesen Ordner gehören die Bildvorlage (F01_bildvorlage_*.mp4 bzw. die Block-Ausschnitte) und der M&E-Ton (F01_ME_gesamt.flac).\n"
    "Beides kommt vom Studio. Im Programm unter „Bildvorlage, M&E-Ton und Einstellungen“ auswählen.\n", encoding="utf-8")
zipname = hier / "Beerenkrieg-F01-Aufnahme.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(ziel.rglob("*")):
        if p.is_file(): z.write(p, p.relative_to(hier))
print(f"{len(daten)} Zeilen, {len(aussprache)} Aussprache-Einträge -> {zipname.name} ({zipname.stat().st_size//1024} KB)")
