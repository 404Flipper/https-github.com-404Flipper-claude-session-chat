"""Video-Aufträge Folge 1 (Bild-zu-Video, Sirs Entscheidung „Verfahren ausweiten“, 27.12.).

Verdichtet die Zeichenaufträge (zeichenauftraege.py → eNNN.json) je Einstellung zu
  1. einem Schlüsselbild-Auftrag (Bild 0, wird VOR der Animation abgenommen),
  2. einem Bewegungs-Prompt mit Zeitmarken (für das Videomodell),
  3. Prüfpunkten für die Kontrolle (Prüfliste „Bild-zu-Video“, a7e67c3).
Regeln aus Pilot 053 und Kontrollbericht: Orange schon im Schlüsselbild auf #E8682A; Abgabe auf Zweiern;
bei Push-in Luft unter den Füßen; Überlappungen (Büschelpaare, Hände vor dem Körper) 4-fach auf Geisterbilder.
Ausgabe: animation/folge-01/video-auftraege/eNNN.json und UEBERSICHT.md (Reihenfolge: Würfe, Sprünge, Läufe zuerst).
Aufruf:  python3 animation/werkzeuge/asset_werkstatt/video_auftraege.py
"""
import json
import os
import re

import zeichenauftraege as Z

AUS = os.path.join(Z.FOLGE, "video-auftraege")
STIL = ("1990s Japanese TV anime, hand-drawn 2D cel look, clean dark plum ink outlines (#2A1E28), flat cel colours "
        "with one hard shadow tone, warm hand-painted watercolour background, light from the upper left, cast "
        "shadows on the ground. Strictly 2D, no 3D/CGI, no text, no watermark.")
NEBEN = re.compile(r" — (breathing in|blink|hair and cloth|.*stir|.*lift 2 px|.*flutters)")
AKTION = re.compile(r"throw|wind-up|release|leap|jump|lands|landing|running|dives|smear:|hit:|falling|rolls|"
                    r"surfing|hops|slides|swings Toni|walking", re.I)


def _fest_kurz(fest):
    return fest


def _takte(folge):
    """Zeitachse: (start_s, ende_s, pose) – Nebenbewegungen (Atem/Blinzeln/Wind) zusammengefasst."""
    poses = {}
    t = 0
    takte = []
    for e in folge:
        if "pose" in e:
            poses[e["id"]] = e["pose"]
        p = poses.get(e.get("wie") or e.get("von") or e["id"], "")
        if "von" in e:
            p = p + f" ({e['transform']})"
        h = e["halten"]
        basis = NEBEN.split(p)[0] if NEBEN.search(p) else p
        neben = bool(NEBEN.search(p))
        if takte and takte[-1][2] == basis:
            takte[-1][1] = t + h
            takte[-1][3] |= neben
        else:
            takte.append([t, t + h, basis, neben])
        t += h
    return takte


def _beats(takte, fps=24):
    teile = []
    for a, b, p, neben in takte:
        s = f"{a / fps:.1f}–{b / fps:.1f} s: {p}"
        if neben:
            s += " (alive: subtle breathing, blinks / hair and cloth in the wind)"
        teile.append(s)
    return teile


def _pruefung(nr, figuren):
    p = ["Bild 0 = abgenommenes Schlüsselbild; Figur gegen das Sheet (Gesicht, Kostüm, Proportionen), Kernfarben "
         "laut 'fest' (ΔE ≤ 6), Beeren/Büschel/Trank #E8682A",
         "kein Morphing, keine Geisterbilder, keine schwimmenden Linien (4-fach); kein Standbild > 1,5 s; Abgabe auf "
         "Zweiern", "Füße haften am Boden, kein Gleiten"]
    txt = " ".join(f["fest"] + " " + " ".join(e.get("pose", "") for e in f["folge"]) for f in figuren)
    if "max" in [f["name"] for f in figuren]:
        p.append(f"Max: {Z.bueschel(int(re.sub(r'[^0-9]', '', nr)))}; KEINE Zündschnur; Büschelpaare 4-fach auf "
                 "Geisterbilder")
    if "cali" in [f["name"] for f in figuren]:
        p.append(f"Cali: {Z.beeren(int(re.sub(r'[^0-9]', '', nr)))}; keine Schleuder, keine Narbe")
    if re.search(r"throw|wind-up|release", txt, re.I):
        p.append("Wurf: derselbe Wurfarm durchgehend (Seite laut 'seite'), lesbar als Ausholen – Pause – Wurf – "
                 "Nachschwung")
    if re.search(r"hand|holding|hands", txt, re.I):
        p.append("Hände vor dem Körper/an Requisiten 4-fach auf Geisterbilder und Fingerzahl prüfen")
    if "spricht" in txt or "dub rule" in txt:
        p.append("Synchro-Regel: Mund nie sichtbar in Bewegung (geschlossen und unverändert oder verdeckt)")
    if "toni" in [f["name"] for f in figuren]:
        p.append("Toni: " + Z.brille(int(re.sub(r'[^0-9]', '', nr))))
    return p


def verdichte(nr, dauer, d):
    figuren = d["figuren"]
    push = bool(re.search(r"push|zoom|pan|tilt|parallax|camera", d["hintergrund"]["beschreibung"], re.I))
    erste = []
    for f in figuren:
        p0 = f["folge"][0].get("pose", "")
        erste.append(f"{f['name'].capitalize()} ({f['ansicht']}): {NEBEN.split(p0)[0]}. Fixed design: {f['fest']}.")
    schluessel = {
        "prompt": (f"{STIL} Single still frame, 1920×1080, 16:9. Setting: {d['hintergrund']['beschreibung']}; match "
                   "the attached background painting. " + " ".join(erste) +
                   (" Leave extra ground below the feet for a slow camera push-in." if push else "") +
                   " Every berry, bunch and potion is orange #E8682A."),
        "anhaenge": [f"referenzen/figuren/{f['sheet']}" for f in figuren] + [d["hintergrund"]["referenz"]],
        "abnahme_vor_animation": True,
    }
    beats = []
    for f in figuren:
        beats.append({"figur": f["name"], "takte": _beats(_takte(f["folge"]))})
    eff = [{"name": e["name"], "takte": _beats(_takte(e["folge"]))} for e in d.get("effekte", [])]
    bewegung = (f"{STIL} Animate the attached first frame for {dauer} seconds. Keep every character exactly as in the "
                "first frame and on the model sheet; no new characters; no cuts; camera " +
                ("as described in the setting" if push else "locked") + ". Timeline: " +
                " | ".join(f"{b['figur'].capitalize()}: " + "; ".join(b["takte"]) for b in beats) +
                ("" if not eff else " | Effects: " + "; ".join(f"{e['name']}: " + "; ".join(e["takte"]) for e in eff)) +
                ". Berry bunches never have a fuse or sparks.")
    aktion = any(AKTION.search(e.get("pose", "")) for f in figuren for e in f["folge"])
    return {"nr": nr, "dauer_s": dauer, "prioritaet": 1 if aktion else 2,
            "schluesselbild": schluessel, "bewegung": {"prompt": bewegung, "zeitachse": beats, "effekte": eff},
            "abgabe": "24 fps, auf Zweiern (jedes zweite Bild gehalten), 1920×1080, Lichtangleich an Bild 0",
            "pruefung": _pruefung(nr, figuren) if figuren else
            ["reine Kulisse/Effekt: Stil wie die Kulisse, kein Flackern, Nebenbewegung ≤ 1,5 s Standbild"],
            "quelle": f"zeichenauftraege/e{nr}.json"}


def main():
    os.makedirs(AUS, exist_ok=True)
    zeilen = []
    for nr, (dauer, fn) in Z.E.items():
        d = fn()
        v = verdichte(nr, dauer, d)
        with open(os.path.join(AUS, f"e{nr}.json"), "w", encoding="utf-8") as fh:
            json.dump(v, fh, ensure_ascii=False, indent=1)
        zeilen.append((v["prioritaet"], nr, dauer, ", ".join(f["name"] for f in d["figuren"]) or "–"))
    zeilen.sort(key=lambda z: (z[0], z[1]))
    with open(os.path.join(AUS, "UEBERSICHT.md"), "w", encoding="utf-8") as fh:
        fh.write("# Video-Aufträge Folge 1 – Übersicht\n\n"
                 "Je Einstellung `eNNN.json`: Schlüsselbild (vor der Animation abnehmen), Bewegungs-Prompt mit "
                 "Zeitachse, Abgabe, Prüfpunkte. Erzeugt mit `werkzeuge/asset_werkstatt/video_auftraege.py` aus "
                 "`zeichenauftraege/`. 053 ist der freigegebene Pilot (cce9f12) und fehlt hier.\n\n"
                 "Reihenfolge: Priorität 1 = Würfe, Sprünge, Läufe, Gehen (Aktion); Priorität 2 = ruhige "
                 "Einstellungen.\n\n| Prio | Nr | Dauer | Figuren |\n|---|---|---|---|\n")
        for p, nr, dauer, fig in zeilen:
            fh.write(f"| {p} | {nr} | {dauer} s | {fig} |\n")
    print("geschrieben", len(zeilen), "– Prio 1:", sum(1 for z in zeilen if z[0] == 1))


if __name__ == "__main__":
    main()
