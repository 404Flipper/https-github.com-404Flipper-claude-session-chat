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
  "Dateiname: `F01_<FIGUR>_<ZeilenID>_T<Take>.wav` (siehe `07-technische-vorgaben.md`). Kein Lippensync: Timing nach Bildvorlage, Spiel frei.", "Zur Lieferung (Teil 7) geht je Figur die angekreuzte CSV `F01_takeliste_<FIGUR>.csv` zurück; die Markdown-Listen sind zum Lesen.",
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
    kurz = f.upper().replace("Ö","OE").replace("Ä","AE").replace("Ü","UE")
    arten = ["ANSTRENGUNG", "TREFFER", "LACHEN", "SCHRECKEN", "ATMEN", "SCHREI"] + (["WEINEN"] if f == "Toni" else [])
    t += ["", "## Wildtracks (nach den Zeilen)", "", "Arten laut Teil 7, je Art mindestens 3 unterschiedliche Takes, auch kurz und leise.", "",
          "| Art | Dateiname | Takes | Gewählt | Notiz |", "|---|---|---|---|---|"]
    t += [f"| {a} | `F01_{kurz}_WILD_{a}_T<Take>.wav` | T01 T02 T03 |  |  |" for a in arten]
    t += ["", "## Raumton", "", f"Je Sitzung 30 s Stille bei offenem Mikrofon in Sprechposition: `F01_RAUMTON_S<Nr>_T01.wav`."]
    with open(hier / f"F01_takeliste_{kurz}.csv", "w", newline="", encoding="utf-8") as c:
        w = csv.writer(c); w.writerow(["zeilen_id","ein_tc","aus_tc","modus","text","takes","gewaehlt","notiz"])
        for z in zs:
            res = float(z["fenster_s"]) - float(z["sprechlaenge_s"])
            w.writerow([z["zeilen_id"], z["ein_tc"], z["aus_tc"], z["modus"], z["text"], "T01 T02 T03" + (" T04" if res < 0.5 else ""), "", ""])
        for a in arten: w.writerow([f"WILD_{a}", "", "", "Wildtrack", "", "T01 T02 T03", "", ""])
        w.writerow(["RAUMTON", "", "", "Raumton", "30 s Stille je Sitzung", "T01", "", ""])
    (hier / datei).write_text("\n".join(t) + "\n", encoding="utf-8")
(hier / "TAKELISTEN-F01.md").write_text("\n".join(uebersicht) + "\n", encoding="utf-8")
print("\n".join(uebersicht))
