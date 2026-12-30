#!/usr/bin/env python3
"""Teil 4: Takelisten je Sprecher aus F01_dialogbuch_v12.csv (Zid, Koordination)."""
import csv, collections, pathlib
hier = pathlib.Path(__file__).resolve().parent
zeilen = list(csv.DictReader(open(hier.parent / "F01_dialogbuch_v12.csv", encoding="utf-8")))
je = collections.defaultdict(list)
for z in zeilen:
    je[z["figur"]].append(z)
reihe = sorted(je, key=lambda f: -len(je[f]))
uebersicht = ["# Takelisten Folge 1 (Teil 4)", "",
  "Erzeugt mit `takelisten.py` aus `F01_dialogbuch_v12.csv`. Reihenfolge der Aufnahme: nach Figur, innerhalb der Figur chronologisch.",
  "Je Zeile mindestens **3 Takes**: T01 nach Regie, T02 Variante (etwas mehr/weniger), T03 Sicherheit. Bei Zeilen mit enger Zeitreserve (< 0,5 s) zusätzlich T04 knapper gesprochen.",
  "Dateiname: `F01_<FIGUR>_<ZeilenID>_T<Take>.wav` (siehe `07-technische-vorgaben.md`). Kein Lippensync: Timing nach Bildvorlage, Spiel frei.",
  "", "| Figur | Zeilen | Sprechzeit gesamt (s) | davon Off/Gedanke/Erzähler | Liste |", "|---|---|---|---|---|"]
for f in reihe:
    zs = je[f]; off = sum(z["modus"] != "Bild" for z in zs)
    sek = sum(float(z["sprechlaenge_s"]) for z in zs)
    datei = f"F01_takeliste_{f.upper().replace("Ö","OE").replace("Ä","AE").replace("Ü","UE")}.md"
    uebersicht.append(f"| {f} | {len(zs)} | {sek:.1f} | {off} | [{datei}]({datei}) |")
    t = [f"# Takeliste {f} – Folge 1", "", f"{len(zs)} Zeilen, Sprechzeit etwa {sek:.1f} s. Rollenprofil: `../ROLLENPROFILE.md`, Aussprache: `../AUSSPRACHE-GLOSSAR.md`.", "",
         "| # | Zeilen-ID | TC Ein | TC Aus | Fenster (s) | Länge ca. (s) | Reserve (s) | Modus | Text | Regie | Takes | Gewählt | Notiz |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, z in enumerate(zs, 1):
        res = float(z["fenster_s"]) - float(z["sprechlaenge_s"])
        takes = "T01 T02 T03" + (" T04" if res < 0.5 else "")
        txt = z["text"].replace("|", "/"); rg = z["regie"].replace("|", "/")
        t.append(f"| {i} | {z['zeilen_id']} | {z['ein_tc']} | {z['aus_tc']} | {float(z['fenster_s']):.2f} | {float(z['sprechlaenge_s']):.1f} | {res:+.1f} | {z['modus']} | {txt} | {rg} | {takes} |  |  |")
    t += ["", "**Wildtracks danach:** Atmer, Anstrengung (Wurf, Laufen), Lacher, Treffer-Reaktion, je 3 Takes, `F01_" + f.upper().replace("Ö","OE").replace("Ä","AE").replace("Ü","UE") + "_WILD-<Art>_T<Take>.wav`."]
    (hier / datei).write_text("\n".join(t) + "\n", encoding="utf-8")
(hier / "TAKELISTEN-F01.md").write_text("\n".join(uebersicht) + "\n", encoding="utf-8")
print("\n".join(uebersicht))
