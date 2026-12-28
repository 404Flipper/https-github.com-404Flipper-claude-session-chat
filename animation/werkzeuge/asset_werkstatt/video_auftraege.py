"""Video-Aufträge Folge 1 (Bild-zu-Video, Sirs Entscheidung „Verfahren ausweiten“, 27.12.).

Verdichtet die Zeichenaufträge (zeichenauftraege.py → eNNN.json) je Einstellung zu
  1. einem Schlüsselbild-Auftrag (Bild 0, wird VOR der Animation abgenommen),
  2. einem Bewegungs-Prompt mit Zeitmarken (für das Videomodell),
  3. Prüfpunkten für die Kontrolle (Prüfliste „Bild-zu-Video“, a7e67c3).
Regeln aus Pilot 053 und Kontrollbericht: Orange schon im Schlüsselbild auf #E8682A; Abgabe auf Dreiern mit Halten;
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
STIL_KURZ = ("1990s TV anime cel animation: clean dark ink lines, flat cel colours, one hard shadow tone; strictly "
             "2D, no CGI, no text.")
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


def ist_totale(d):
    """Je Figur: True, wenn sie in einer Totale steht oder klein in der Ferne ist (Sirs Zählregel: dort nur
    „Zahl bleibt im Clip gleich“; nah/halbnah gilt die genaue Zahl)."""
    weit = bool(re.search(r"wide shot|high wide", d["hintergrund"]["beschreibung"], re.I))
    return {f["name"]: weit or bool(re.search(r"\bsmall\b|distance", f["ansicht"], re.I)) for f in d["figuren"]}


def _pruefung(nr, figuren, totale=None):
    totale = totale or {}
    p = ["Bild 0 = abgenommenes Schlüsselbild; Figur gegen das Sheet (Gesicht, Kostüm, Proportionen), Kernfarben "
         "laut 'fest' (ΔE ≤ 6), Beeren/Büschel/Trank #E8682A",
         "kein Morphing, keine Geisterbilder, keine schwimmenden Linien (4-fach); kein Standbild > 1,5 s; Abgabe auf Dreiern mit Halten", "Füße haften am Boden, kein Gleiten"]
    txt = " ".join(f["fest"] + " " + " ".join(e.get("pose", "") for e in f["folge"]) for f in figuren)
    if "max" in [f["name"] for f in figuren]:
        zahl = ("Büschelzahl bleibt im Clip gleich (Totale)" if totale.get("max") else Z.bueschel(int(re.sub(r'[^0-9]', '', nr))))
        p.append(f"Max: {zahl}; KEINE Zündschnur; Büschelpaare 4-fach auf "
                 "Geisterbilder")
    if "cali" in [f["name"] for f in figuren]:
        zahl = ("Beerenzahl bleibt im Clip gleich (Totale)" if totale.get("cali") else Z.beeren(int(re.sub(r'[^0-9]', '', nr))))
        p.append(f"Cali: {zahl}; keine Schleuder, keine Narbe")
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


def ANZEIGE(n):
    return "Brökk" if n == "broekk" else n.capitalize()


KURZ = {
    "cali": "Cali: elf boy, grey eyes, smooth unmarked cheeks, separate flat cap with a brim under the grey hood (not one pointed hat), grey hooded robe with long sleeves to the wrists, dark blue tunic, dark brown trousers (#51453B), brown boots, berry pouch of single loose berries; throws one single berry, never a bunch; no slingshot, no scar",
    "max": "Max: young orc, tusks, orange war paint, hair quiff, brown vest over a short-sleeved shirt, bare green forearms with wrist bands, grey-brown trousers (#7A6A53), boots, berry bunches on the belt (never a fuse)",
    "toni": "Toni: green goblin boy, round face, small button nose, big round eyes, big ears, brass goggles on the forehead, rope coil, patched short-sleeved brown tunic, bare green forearms, brown shorts (#826852), brown boots",
    "pip": "Pip: smallest boy, brown curls, pointed ears, barefoot, green shirt with sleeves rolled to the forearms, brown shorts (#5D4439), big leather backpack, orange potion",
    "broekk": "Brökk: stocky dwarf boy, red hair and beard, mustard shirt with sleeves rolled to the elbows, bare forearms, leather apron, dark brown trousers (#3D322B), boots, black cauldron of berries",
    "fenja": "Fenja: fox girl with a human freckled face (no snout), fox ears and tail, small pointed ear at the temple, red braids, long-sleeved light green shirt, brown vest, brown trousers (#825846), brown boots",
    "grimm": "Grimm: human boy with a smooth young human face and a human nose; two round brown bear ears grow from the top of his head in his shaggy brown hair; NO hood, NO bear head, no bear eyes, no snout; short ragged tunic; BOTH arms fully covered in thick brown bear fur down to clawed hands (never bare skin on the arms); stocky build, round soft face with rosy cheeks; rope belt; olive-green trousers; lace-up boots, round wooden shield with iron rim",
    "selin": "Selin: dark elf girl, lilac skin, white hair, orange eyes, long-sleeved black hoodie with scarf over the mouth, dark grey trousers (#424649), black boots",
}
VERBOTE = ("Never change costume, colours, proportions or berry/bunch counts. No morphing, ghosting, sliding feet, "
           "cuts or text. Exactly ONE of each character, never duplicated. ANATOMY LOCK: always exactly two arms and two "
           "legs, never a third or duplicated limb; sleeves as in the first frame. OBJECT PERMANENCE: nothing appears or "
           "vanishes from nowhere; things cross the frame edge or are picked up/put down on screen. Only small ORANGE rowan berries (#E8682A, cherry-sized, no stem; never an apple, never red) or "
           "Max's bunches of them fly or hit (Cali throws ONE single berry at a time, never a bunch), bursting into orange juice; bunches never have a fuse or sparks. NO "
           "weapons: no blades, no swords, no spears, no arrows, no metal.")
ZYKLUS = re.compile(r"^(.*?) (walking|running) (.*?), (contact|down|passing|up|push-off|flight)", re.I)
MIN = [(re.compile(r"wind-up|antic|crouch|pulls .* back|draws her arm back|reaching|grips|notices", re.I), 0.3),
       (re.compile(r"throw|release|leaps|jolts|hit:|recoil|dives|snaps", re.I), 0.2),
       (re.compile(r"lifts|lift |swings Toni|stands upright|rising|pushes up|lowering|cauldron", re.I), 0.4),
       (re.compile(r"follow-through|settle|overshoot|recover|lets go|straighten|bounces|lands|landing", re.I), 0.3),
       (re.compile(r"turn|head|nod|ears?|eyes|pupil|lids|brows|lowers|tilts", re.I), 0.25)]
WEG = re.compile(r"\bsmear\b(?!ed)|freeze|speed-line|speed lines shift", re.I)  # nicht „goggles smeared“


def _min(pose):
    for rx, m in MIN:
        if rx.search(pose):
            return m
    return 0.2


def _phasen(folge, dauer):
    """Phasen ≥ 0,5 s: Ruhe-Halte (mit Nebenbewegung) und Aktionsblöcke (Posenfolge). Smear/Freeze → Nachbearbeitung."""
    takte = _takte(folge)
    nach = []
    bloecke = []  # [art, poses, dauer_s]
    for a, b, p, neben in takte:
        d = (b - a) / 24
        if WEG.search(p):
            if re.search("freeze", p, re.I):
                if bloecke and bloecke[-1][0] == "halt" and bloecke[-1][1][0].startswith("FREEZE"):
                    bloecke[-1][2] += d
                else:
                    bloecke.append(["halt", ["FREEZE"], d])
            elif bloecke:
                bloecke[-1][2] += d
            continue
        ruhig = (neben or d >= 0.5) and not p.startswith("CYCLE")
        if ruhig and bloecke and bloecke[-1][0] == "halt" and bloecke[-1][1][0] != "FREEZE":
            bloecke[-1][2] += d  # aufeinanderfolgende Halte (Atem/Wind-Wechsel) = eine Haltephase
        elif ruhig:
            bloecke.append(["halt", [p], d])
        elif bloecke and bloecke[-1][0] == "akt":
            bloecke[-1][1].append(p)
            bloecke[-1][2] += d
        else:
            bloecke.append(["akt", [p], d])
    # Mindestdauern für Aktionsblöcke, Zeit von Halten nehmen
    for bl in bloecke:
        if bl[0] == "akt":
            bl.append(max(0.5, sum(_min(p) for p in bl[1])))
        else:
            bl.append(0.0)
    bedarf = sum(max(0, bl[3] - bl[2]) for bl in bloecke)
    for bl in bloecke:
        if bl[0] == "akt" and bl[3] > bl[2]:
            bl[2] = bl[3]
    halte = [bl for bl in bloecke if bl[0] == "halt"]
    frei = sum(max(0, bl[2] - 0.5) for bl in halte)
    if bedarf and frei:
        f = min(1, bedarf / frei)
        for bl in halte:
            bl[2] -= max(0, bl[2] - 0.5) * f
    gesamt = sum(bl[2] for bl in bloecke)
    k = dauer / gesamt if gesamt else 1
    t = 0.0
    zeilen = []
    for bl in bloecke:
        d = bl[2] * k
        if bl[0] == "halt":
            if bl[1][0] == "FREEZE":
                zeilen.append(f"{t:.1f}–{t + d:.1f} s: hold the follow-through pose steadily")
                nach.append(f"freeze {t:.1f}–{t + d:.1f} s with radial speed lines (post-production)")
            else:
                zeilen.append(f"{t:.1f}–{t + d:.1f} s: hold — {bl[1][0]} (alive)")
        else:
            seq = []
            for p in bl[1]:
                if not seq or seq[-1] != p:
                    seq.append(p)
            einmal = list(dict.fromkeys(seq))
            if len(einmal) > 1:  # Figurname nur einmal nennen (kürzer, gleiche Bedeutung)
                kopfwort = einmal[0].split(" ")[0]
                einmal = [einmal[0]] + [x[len(kopfwort) + 1:] if x.startswith(kopfwort + " ") else x
                                        for x in einmal[1:]]
            text = " → ".join(einmal) + (" (repeating cycle)" if len(einmal) < len(seq) else "")
            zeilen.append(f"{t:.1f}–{t + d:.1f} s: " + text)
        t += d
    return zeilen, nach


def _zyklus_satz(p):
    m = ZYKLUS.match(p)
    wer, art, wohin = m.group(1), m.group(2), m.group(3)
    return (f"CYCLE {wer} {'runs' if art == 'running' else 'walks'} {wohin}, steady "
            f"{'run' if art == 'running' else 'walk'} cycle, {'~3' if art == 'running' else '~2'} steps/s" +
            _richtung(wer, art, wohin))


CTX = {"nr": "", "beschr": ""}
AUS_DEM_BILD = {"034", "068", "076", "077"}


def _richtung(wer, art, wohin):
    """Logikzeile gegen Rückwärts- und Auf-der-Stelle-Laufen (Kontrolle, Logikprüfung)."""
    ziel = "right" if "right" in wohin else ("left" if "left" in wohin else None)
    if not ziel:
        return ""
    von = "left" if ziel == "right" else "right"
    verb = "runs" if art == "running" else "walks"
    mitfahrt = bool(re.search(r"\bpan|follow|track", CTX["beschr"], re.I)) and CTX["nr"] not in AUS_DEM_BILD
    name = wer.split()[0]
    schluessel = (ziel, mitfahrt)
    if CTX.get("gesagt") == schluessel:
        return "; same direction, moving forward over the ground"
    CTX["gesagt"] = schluessel
    if mitfahrt:
        return (f"; camera tracks with {name}: background scrolls to the {von.upper()} while {name} faces and "
                f"{verb} to the {ziel.upper()}, feet pushing the ground backwards")
    aus = f", exits the frame on the {ziel}" if CTX["nr"] in AUS_DEM_BILD else ""
    return f"; locked camera: {name} moves across the frame {von} to {ziel}, never in place, never backwards{aus}"


LOGIK = {  # Ortswechsel bei Sprüngen/Stürzen: Start- und Landepunkt (Logikprüfung der Kontrolle)
    ("036", "fenja"): "camera tracks with Fenja: background scrolls to the LEFT while she runs and leaps to the RIGHT, "
                      "feet pushing the ground backwards, never in place",
    ("044b", "toni"): "locked camera: Toni hops from stone to stone moving LEFT across the frame, never in place, never "
                      "backwards",
    ("028", "fenja"): "locked camera: Fenja starts hidden in the ferns on the LEFT and lands on the flat stone right of "
                      "centre (moves left to right through the air), never in place",
    ("056", "fenja"): "Fenja starts in the smoke at the trunk and leaps up and to the RIGHT, landing clearly further "
                      "right, never in place",
    ("062", "toni"): "Toni runs LEFT, the hit knocks him BACKWARDS (to the right) and he lands sitting a little to the "
                     "right of where he was hit",
    ("050a", "grimm"): "Grimm faces LEFT; the impact pushes him BACKWARDS to the RIGHT by one step, his feet dragging "
                       "two furrows in the ground (the only intended backward movement)",
    ("048", "cali"): "ONE berry, thrown with the same RIGHT (far) arm throughout; it never changes hands, no stem; "
                     "left hand empty",
    ("061", "cali"): "ONE berry, thrown with the same RIGHT (far) arm throughout; it never changes hands, no stem; "
                     "left hand empty",
    ("075", "cali"): "fireball on the LEFT; Cali dives to the RIGHT away from it, lands, rolls, comes up on one knee "
                     "right of centre",
    ("075a", "cali"): "blast from the LEFT throws him to the RIGHT; he lands, rolls and comes up on one knee right of "
                      "centre",
}


def _figur_zeilen(f, dauer):
    poses = [e.get("pose", "") for e in f["folge"] if "pose" in e]
    if any(ZYKLUS.match(p) for p in poses) and not all(ZYKLUS.match(p) for p in poses):
        neu = []
        for e in f["folge"]:
            e = dict(e)
            if "pose" in e and ZYKLUS.match(e["pose"]):
                e["pose"] = _zyklus_satz(e["pose"])
            neu.append(e)
        z, nb = _phasen(neu, dauer)
        return [x.replace("hold — CYCLE ", "").replace("CYCLE ", "").replace(" (alive)", "") if "CYCLE" in x else x
                for x in z], nb
    m = ZYKLUS.match(poses[0]) if poses else None
    if m and all(ZYKLUS.match(p) for p in poses):
        wer, art, wohin = m.group(1), m.group(2), m.group(3)
        tempo = "~3 steps/s" if art == "running" else "~2 steps/s"
        return [f"0.0–{dauer:.1f} s: {wer} {'runs' if art == 'running' else 'walks'} {wohin}, steady "
                f"{'run' if art == 'running' else 'walk'} cycle, {tempo}" + _richtung(wer, art, wohin)], []
    return _phasen(f["folge"], dauer)


def _effekt_zeile(e, dauer):
    zust = []
    t = 0
    for x in e["folge"]:
        p = x.get("pose")
        if p and not p.startswith("no ") and "at rest" not in p and p not in [z[1] for z in zust] and not WEG.search(p):
            zust.append((t / 24, p))
        t += x["halten"]
    trans = [x["transform"] for x in e["folge"] if "transform" in x]
    if trans and zust:
        bew = []
        if any("drehen" in x for x in trans):
            bew.append("spins steadily (about one turn every 0.7 s)")
        sk = [float(m) for x in trans for m in re.findall(r"skalieren:([0-9.]+)", x)]
        if sk:
            bew.append(f"grows from 1x to about {max(sk):.1f}x as it flies toward the camera")
        vs = [x for x in trans if "verschieben" in x]
        if vs:
            dx = vs[-1].split("verschieben:")[1].split(",")[0]
            bew.append(f"moves across the frame ({'right' if not dx.startswith('-') else 'left'}ward), steady speed")
        return f"{zust[0][1]}; it " + ", ".join(bew)
    if not zust:
        return ""
    if len(zust) > 4:
        return f"from {zust[0][0]:.1f} s " + "; ".join(z[1] for z in zust[:2]) + " … (continuous)"
    return "; ".join(f"{z[0]:.1f} s {z[1]}" for z in zust)


def _kurz(f, nr):
    n = int(re.sub(r"[^0-9]", "", nr))
    t = KURZ[f["name"]]
    if "flashback" not in f["fest"]:
        if f["name"] == "cali":
            t += "; " + Z.beeren(n)
        if f["name"] == "max":
            t += "; " + Z.bueschel(n)
        if f["name"] == "toni":
            t += "; " + Z.brille(n)
        if f["name"] == "broekk":
            t += "; " + Z.schuerze(n)
    else:
        t += "; flashback, younger, washed-out colours"
    if "dub rule" in f["fest"]:
        t += "; mouth closed or hidden, never moving"
    return t


def _kurz_n(f, nr, n):
    """Bei 3+ Figuren Hexwerte weglassen (stehen im Schlüsselbild), damit der Prompt ≤ 3000 Zeichen bleibt."""
    t = _kurz(f, nr)
    if n >= 2:
        t = re.sub(r" \(#[0-9A-Fa-f]{6}\)", "", t)
    if n >= 3:  # nur Kernmerkmale: Gesicht, Ohren, Kapuze, Ärmel, Verbote, Kontinuität
        teile = re.split(r", |; ", t)
        wichtig = re.compile(r"sleeve|forearm|face|nose|ears|hood|cap|eyes|NO |no |exactly|goggles|apron|flashback|"
                             r"mouth|vest|tunic|robe|shirt|backpack|shield|tail|braids|arms|fur|stocky|rope belt", re.I)
        t = teile[0] + ", " + ", ".join(x for x in teile[1:] if wichtig.search(x))
    return t


def bewegung_v2(nr, dauer, d, push):
    figuren = d["figuren"]
    kopf = (f"{STIL_KURZ} Animate the attached first frame for {dauer} seconds, on threes (8 drawings/s), holding key poses. " +
            ("Keep: " + " | ".join(_kurz_n(f, nr, len(figuren)) for f in figuren) + ". " if figuren else "") +
            VERBOTE + " Camera " +
            ("moves as in the first-frame setting (slow push-in/pan)" if push else "locked") +
            ". HAND-ANIMATED FEEL: weight, follow-through, overlapping hair/cloth, slightly uneven human timing; feet "
            "press the ground (grass bends, dust), contact shadows; never a cut-out gliding over a backdrop. "
            "'(alive)' = breathing, blinks, hair/cloth stir.")
    teile = []
    nachbearbeitung = []
    zeitachse = []
    for f in figuren:
        if CTX["nr"] != nr:
            CTX["gesagt"] = None
        CTX["nr"], CTX["beschr"] = nr, d["hintergrund"]["beschreibung"]
        z, nb = _figur_zeilen(f, dauer)
        if (nr, f["name"]) in LOGIK:
            z = z + ["logic: " + LOGIK[(nr, f["name"])]]
        zeitachse.append({"figur": f["name"], "phasen": z})
        teile.append(f"{ANZEIGE(f['name'])}: " + " ; ".join(z))
        nachbearbeitung += [x for x in nb if x not in nachbearbeitung]
    eff = [x for x in (_effekt_zeile(e, dauer) for e in d.get("effekte", [])) if x]
    if any(re.search("speed", e["name"], re.I) for e in d.get("effekte", [])):
        nachbearbeitung.append("speed lines added in post-production")
        eff = [x for x in eff if not re.search("speed", x, re.I)]
    stuecke = []
    if teile:
        stuecke.append("Action: " + " || ".join(teile))
    if eff:
        stuecke.append("Effects: " + " ; ".join(eff))
    if not stuecke:
        stuecke.append("Ambient motion only: wind in leaves and grass, drifting clouds, light flicker; no frozen frame")
    if nr in ANSCHLUSS:
        stuecke.append(f"Continuity with shot {ANSCHLUSS[nr][0]}: {ANSCHLUSS[nr][1]}")
    prompt = kopf + " " + " || ".join(stuecke) + "."
    return {"prompt": prompt, "zeichen": len(prompt), "phasen": zeitachse, "effekte": eff,
            "nachbearbeitung": nachbearbeitung}


GESICHT = {
    "fenja": "human face with freckles (no animal snout, no muzzle), fox ears on top of the head plus the small pointed "
             "human ear at the temple as on the sheet, shirt sleeves always covering the shoulders",
    "grimm": "human boy with a smooth young human face and a human nose; two round brown bear ears grow from the top of his head in his shaggy brown hair; NO hood, NO bear head, no bear eyes, no snout; brown fur on shoulders, arms and body",
    "toni": "ROUND face, SMALL button nose, big round eyes",
    "cali": "grey HOOD UP with a small cap under it, GREY eyes, smooth cheeks",
    "broekk": "human face (no animal snout)",
    "pip": "human face (no animal snout)",
}


# Anschlüsse: Einstellungen, die eine Handlung direkt fortsetzen. Bildrichtung nach Drehbuch:
# Wacht (Cali) wirft nach RECHTS; Donnersippe/Toni bewegt sich nach LINKS (zum Baum); 76/77 ziehen nach RECHTS ab.
ANSCHLUSS = {
    "044a": ("044", "Grimm, Max and Toni keep moving LEFT through the ditch"),
    "044b": ("044a", "Toni keeps hopping LEFT"),
    "049": ("048", "the berry flies to the RIGHT, as Cali threw it"),
    "050": ("049", "the berry arrives from the LEFT and hits Grimm's shield; Grimm faces LEFT"),
    "050a": ("050", "Grimm faces LEFT and is pushed back to the RIGHT"),
    "054": ("053", "the one bunch Max just threw flies toward the tree; it was in his hand before"),
    "055": ("054", "the bunch explodes at the trunk"),
    "055a": ("055", "the same explosion seen from above"),
    "059a": ("059", "Toni keeps running LEFT where the slope turns into scree; a loose piece of bark already lies "
                     "on the scree ahead of him, he jumps onto it and surfs downhill to the LEFT"),
    "061a": ("061", "the berry flies to the RIGHT, as Cali threw it, toward Toni on the scree"),
    "062": ("061a", "Toni runs LEFT (toward the tree), the berry comes in from the LEFT head-on and hits his goggles"),
    "063": ("062", "Toni sits exactly where he fell, goggles smeared as by the hit"),
    "068": ("067", "Grimm carries Toni away to the RIGHT, exactly as he picked him up"),
    "075": ("074", "Max's bunch arrives from the RIGHT and explodes on the LEFT of Cali"),
    "075a": ("075", "the blast from the LEFT throws Cali to the RIGHT"),
    "076": ("068", "all three move RIGHT and exit right"),
    "077": ("076", "the three keep walking RIGHT into the distance, smaller"),
    "079": ("078", "Cali rises from the same kneeling spot, Fenja still beside him"),
}


# Nur bei durchgehender Handlung derselben Figur (Schnitt in der Bewegung) KANN das Startbild aus dem letzten Bild
# der Vor-Einstellung entstehen (Sirs Vorgabe, 28.12.: „können, nicht müssen“). Alle übrigen Anschlüsse sind nur
# Kontinuität (Richtung, Zustand, Requisiten) bei unabhängig animiertem Clip.
STARTBILD_AUS_VORGAENGER = {"059a", "044b", "050a", "063", "079"}


def gemini_pruefung(nr, dauer, d):
    """Prüfauftrag für Geminis Bild-/Videoerkennung, VOR der Abgabe an die Kontrolle (Sirs Vorgabe, 28.12.)."""
    figs = ", ".join(ANZEIGE(f["name"]) for f in d["figuren"]) or "no characters"
    an = (f" It must continue shot {ANSCHLUSS[nr][0]}: {ANSCHLUSS[nr][1]}." if nr in ANSCHLUSS else "")
    return {
        "anhaenge": ["Clip (Zweier/Dreier-Fassung)", "Schlüsselbild", "Model Sheets der Figuren"] +
                    ([f"letztes Bild von e{ANSCHLUSS[nr][0]}"] if nr in ANSCHLUSS else []),
        "prompt": (f"You are a strict 1990s TV-anime animation director. Watch this {dauer}-second clip (shot {nr}, "
                   f"characters: {figs}).{an} Score each 1–5 and name the exact second of every problem: "
                   "(1) LOGIC: does the action make sense, does anything appear/vanish from nowhere, is the screen "
                   "direction consistent, does the story beat read? "
                   "(2) GROUNDING: do the characters stand/walk ON the ground with weight (feet contact, shadows, "
                   "grass/dust reacting), or do they look like a flat cut-out sliding over a background? "
                   "(3) HUMAN FEEL: does it look hand-animated (anticipation, follow-through, overlapping hair/cloth, "
                   "slightly uneven timing) or artificial (floaty, too smooth, morphing, rubbery limbs)? "
                   "(4) MODEL: faces, costumes, colours and counts match the attached model sheets, two arms/two "
                   "legs, no duplicates, no weapons, only orange berries? "
                   "(5) BEAUTY: is it pleasant to watch – clear silhouettes, readable poses, good composition? "
                   "Answer as JSON: {logic, grounding, human_feel, model, beauty, problems:[{second, issue}], "
                   "verdict: PASS|REDO}. PASS only if every score is ≥4."),
        "regel": "Sirs Entscheidung (28.12.): Median aus drei Prüfläufen; nur PASS (alle fünf Werte ≥ 4) geht an die "
                 "Kontrolle; REDO höchstens einmal neu erzeugen, dann zurückstellen und melden.",
    }


def verdichte(nr, dauer, d):
    figuren = d["figuren"]
    push = bool(re.search(r"push|zoom|pan|tilt|parallax|camera", d["hintergrund"]["beschreibung"], re.I))
    aktion = any(AKTION.search(e.get("pose", "")) for f in figuren for e in f["folge"])
    erste = []
    for f in figuren:
        p0 = f["folge"][0].get("pose", "")
        g = f" Face: {GESICHT[f['name']]}." if f["name"] in GESICHT else ""
        erste.append(f"{ANZEIGE(f['name'])} ({f['ansicht']}): {NEBEN.split(p0)[0]}. Fixed design: {f['fest']}.{g}")
    schluessel = {
        "prompt": (f"{STIL} Single still frame, 1920×1080, 16:9. Setting: {d['hintergrund']['beschreibung']}; match "
                   "the attached background painting. " + " ".join(erste) +
                   (" Leave extra ground below the feet for a slow camera push-in." if push else "") +
                   (" Show the moment BEFORE the action: calm starting pose, no motion yet, no speed lines." if aktion
                    else "") +
                   " No weapons of any kind (no blades, swords, spears, arrows); only berries are thrown."
                   " Exactly ONE of each character, never duplicated." +
                   ((f" CONTINUITY: this shot continues the action of shot {ANSCHLUSS[nr][0]} (its last frame may be "
                     f"used as reference): same screen direction, character scale, side of the frame and light; "
                     f"{ANSCHLUSS[nr][1]}." if nr in STARTBILD_AUS_VORGAENGER else
                     f" CONTINUITY with shot {ANSCHLUSS[nr][0]} (independent shot, own framing): "
                     f"{ANSCHLUSS[nr][1]}.") if nr in ANSCHLUSS else "") +
                   " Every object the action needs later (berry in hand, bark, shield, cauldron) is already visible "
                   "here." +
                   " Every berry, bunch and potion is orange #E8682A. Draw NO props not named in this prompt (no bottles, "
                   "no loose berries, no extra bunches)."),
        "anschluss": ({"vorher": f"e{ANSCHLUSS[nr][0]}", "regel": ANSCHLUSS[nr][1],
                       "art": "handlung" if nr in STARTBILD_AUS_VORGAENGER else "kontinuitaet",
                       "verfahren": ("durchgehende Handlung: Startbild KANN aus dem letzten Bild des abgenommenen "
                                     "Vor-Clips entstehen (optional, wenn es den Übergang verbessert); gleiche "
                                     "Richtung, Größe, Licht, Bildseite"
                                     if nr in STARTBILD_AUS_VORGAENGER else
                                     "eigener, unabhängig animierter Clip mit anderem Bildausschnitt; nur Kontinuität "
                                     "wahren: Bewegungsrichtung, Zustand (Spritzer, Brille, Zahlen) und Requisiten")}
                      if nr in ANSCHLUSS else None),
        "anhaenge": [f"referenzen/figuren/{f['sheet']}" for f in figuren] +
                    (["referenzen/figuren/grimm-seite.jpg"] if any(f["name"] == "grimm" for f in figuren) else []) +
                    [d["hintergrund"]["referenz"]],
        "abnahme_vor_animation": True,
    }
    bew = bewegung_v2(nr, dauer, d, push)
    aktion = any(AKTION.search(e.get("pose", "")) for f in figuren for e in f["folge"])
    return {"nr": nr, "dauer_s": dauer, "prioritaet": 1 if aktion else 2,
            "schluesselbild": schluessel, "bewegung": bew,
            "abgabe": "24 fps, on threes (8 drawings/s); hold key poses 3–6 frames (anticipation, take-off, apex, "
                      "impact/landing, end pose); no still longer than 1.5 s; 1920×1080, Lichtangleich an Bild 0",
            "pruefung": _pruefung(nr, figuren, ist_totale(d)) if figuren else
            ["reine Kulisse/Effekt: Stil wie die Kulisse, kein Flackern, Nebenbewegung ≤ 1,5 s Standbild"],
            "gemini_pruefung": gemini_pruefung(nr, dauer, d),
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
    lang = []
    kurz = []
    for n in os.listdir(AUS):
        if n.endswith(".json"):
            v = json.load(open(os.path.join(AUS, n)))
            lang.append((v["bewegung"]["zeichen"], n))
            for ph in v["bewegung"]["phasen"]:
                for z in ph["phasen"]:
                    if z.startswith("logic: "):
                        continue
                    a, b = [float(x) for x in z.split(" s:")[0].split("–")]
                    if b - a < 0.45 and "hold" not in z:
                        kurz.append((n, round(b - a, 2), z[:60]))
    print("max Zeichen", max(lang), "über 2500:", sorted(x for x in lang if x[0] > 2500))
    print("Aktionsphasen < 0,5 s:", len(kurz), kurz[:8])
    leer = [n for n in os.listdir(AUS) if n.endswith(".json") and
            re.search(r"Action: \.|Action: \|\||Keep: \.", json.load(open(os.path.join(AUS, n)))["bewegung"]["prompt"])]
    print("leere Aktionen:", leer)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- Wiederverwendung (Sirs Vorgabe, 28.12.)
def wiederverwendung():
    """Aus den bib-Namen der Zeichenaufträge: welche Einstellungen dieselben Posen/Kulissen teilen.
    clip      – alle Figuren und Kulisse gleich: fertigen Clip übernehmen (kürzen/schleifen/gespiegelt), nicht neu erzeugen
    bild      – mindestens eine Figur in gleicher Pose: deren abgenommenes Schlüsselbild als Start/Referenz nehmen
    kulisse   – gleiche Kulissenvorlage: die schon erzeugte Gemini-Kulisse dieser Einstellung als Hintergrund anhängen"""
    za = os.path.join(Z.FOLGE, "zeichenauftraege")
    info = {}
    for n in sorted(os.listdir(za)):
        if not n.endswith(".json"):
            continue
        d = json.load(open(os.path.join(za, n)))
        bibs = []
        for f in d["figuren"]:
            b = [e["bib"] for e in f["folge"] if e.get("bib")]
            bibs.append((f["name"], b[0] if b else None))
        info[d["nr"]] = {"bibs": bibs, "hg": d["hintergrund"]["referenz"]}
    reihen = sorted(info)
    ergebnis = {}
    for nr in reihen:
        me = info[nr]
        clip = bild = kulisse = None
        for fr in reihen:
            if fr >= nr:
                break
            o = info[fr]
            if not clip and me["bibs"] and all(b for _, b in me["bibs"]) and sorted(me["bibs"]) == sorted(o["bibs"]) \
                    and me["hg"] == o["hg"]:
                clip = fr
            gemeinsam = {b for _, b in me["bibs"] if b} & {b for _, b in o["bibs"] if b}
            if not bild and gemeinsam:
                bild = (fr, sorted(gemeinsam))
            # Prolog (goldenes Licht) und Rückblenden (verwaschen) sind keine Kulissenquelle für die Handlung
            andere_lichtwelt = ((fr <= "005" or fr == "072") != (nr <= "005" or nr == "072")) or fr == "010"
            if not kulisse and me["hg"] == o["hg"] and not me["hg"].startswith("prozedural") and not andere_lichtwelt:
                kulisse = fr
        w = {}
        if clip:
            w["clip"] = {"von": f"e{clip}", "hinweis": "gleiche Posen und Kulisse: EIN Clip für beide Einstellungen – "
                                                       "nur einmal erzeugen (welche zuerst dran ist, ist die Quelle), "
                                                       "dann kürzen, schleifen oder anderen Ausschnitt nehmen"}
        elif bild:
            w["schluesselbild"] = {"von": f"e{bild[0]}", "posen": bild[1],
                                   "hinweis": "abgenommenes Schlüsselbild dieser Einstellung als Start/Referenz für "
                                              "die gemeinsame Figur nehmen, nur Abweichendes neu"}
        if kulisse:
            w["kulisse"] = {"von": f"e{kulisse}", "hinweis": "schon erzeugte Kulisse dieser Einstellung als "
                                                             "Hintergrund-Referenz anhängen (gleicher Ort, gleiches Licht)"}
        ergebnis[nr] = w
    # Nachprüfung der Kontrolle (28.12.)
    ergebnis["077"].pop("clip", None)  # 77 ist hohe Totale, 76 Halbtotale: neu erzeugen, nur Kulisse übernehmen
    if "clip" in ergebnis.get("052", {}):
        ergebnis["052"]["clip"]["hinweis"] = ("Off-Satz über derselben Einstellung: einen ANDEREN Abschnitt von 051 "
                                              "nehmen oder rückwärts laufen lassen, nie dieselben Bilder direkt hinter "
                                              "dem Schnitt")
    if "clip" in ergebnis.get("080", {}):
        ergebnis["080"]["clip"]["hinweis"] += ("; Schürze mit Spritzern wie in 065; Brökk „mustert ihn“: im Schnitt "
                                               "mit dem Gegenüber (Gegenschuss) einsetzen")
    if "clip" in ergebnis.get("030", {}):
        ergebnis["030"]["clip"]["hinweis"] += ("; geprüft: 018 und 030 haben dieselbe Kulisse HG2 (Hain der Wacht, "
                                               "hain-der-wacht_00), kein Ortssprung")
    return ergebnis


def wiederverwendung_eintragen():
    w = wiederverwendung()
    zeilen = []
    for nr, eintrag in w.items():
        p = os.path.join(AUS, f"e{nr}.json")
        if not os.path.exists(p):
            continue
        v = json.load(open(p))
        v["wiederverwendung"] = eintrag
        if "clip" in eintrag:
            v["prioritaet"] = 3
        elif v.get("prioritaet") == 3:
            v["prioritaet"] = 1
        json.dump(v, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if eintrag:
            zeilen.append(f"| {nr} | " + " · ".join(f"{k}: {x['von']}" for k, x in eintrag.items()) + " |")
    with open(os.path.join(AUS, "WIEDERVERWENDUNG.md"), "w", encoding="utf-8") as fh:
        fh.write("# Wiederverwendung (Vorgabe von Sir, 28.12.)\n\nWas schon gezeichnet ist, wird wiederverwendet. "
                 "clip = fertigen Clip übernehmen (kein neuer Clip, Priorität 3); schluesselbild = abgenommenes "
                 "Schlüsselbild als Start/Referenz; kulisse = erzeugte Kulisse als Hintergrund-Referenz.\n\n"
                 "| Nr | Wiederverwendung |\n|---|---|\n" + "\n".join(zeilen) + "\n")
    n_clip = sum(1 for e in w.values() if "clip" in e)
    n_bild = sum(1 for e in w.values() if "schluesselbild" in e)
    n_kul = sum(1 for e in w.values() if "kulisse" in e)
    print(f"Wiederverwendung: {n_clip} ganze Clips, {n_bild} Schlüsselbilder, {n_kul} Kulissen")


if __name__ == "__main__":
    wiederverwendung_eintragen()
