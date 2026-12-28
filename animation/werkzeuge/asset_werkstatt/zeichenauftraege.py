"""Zeichenaufträge Folge 1 (Qualitätsstandard v2) – erzeugt animation/folge-01/zeichenauftraege/eNNN.json.

Grundlage: EINSTELLUNGSLISTE-v2.md und PRODUKTIONSPLAN.md (Studio-Branch), QUALITAETSSTANDARD-v2.md.
Format nach Vorgabe des Koordinators (Pilot 053). Regeln, die hier geprüft werden:
- Summe "halten" je Folge = Dauer × 24 (24 fps), Action auf Zweiern, normal auf Dreiern.
- Keine Zeichnung länger als 36 Bilder (1,5 s); Atmen/Blinzeln als eigene Zeichnungen im Wechsel.
- Wiederholte Zeichnungen tragen dieselbe id (Wiederverwendung, nur einmal zeichnen).
- Kontinuität: Cali 7→6 (nach 48)→5 (nach 61) Beeren; Max 6→5 (nach 53)→4 (nach 74) Büschel;
  Tonis Brille ab 62 (Treffer) verschmiert; Brökks Schürze ab 55/58 mit Spritzern.
- Beerenbüschel ohne sichtbare Zündschnur. Sprechende Figuren: Mund nie sichtbar in Bewegung.
Aufruf:  python3 animation/werkzeuge/asset_werkstatt/zeichenauftraege.py [nr ...]
"""
import json
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
FOLGE = os.path.join(os.path.dirname(os.path.dirname(HIER)), "folge-01")
AUS = os.path.join(FOLGE, "zeichenauftraege")
FPS = 24
MAX_HALT = 36

# ---------------------------------------------------------------- Figuren (aus den Model Sheets)
SHEET = {"cali": "cali.png", "max": "max.png", "toni": "toni.jpg", "pip": "pip.jpg", "broekk": "broekk.jpg",
         "fenja": "fenja.jpg", "grimm": "grimm.png", "selin": "selin.jpg"}
BASIS = {
    "cali": "elf boy, 10, GREY eyes (never brown), smooth cheeks with no marks or hatching, separate flat cap with a "
            "brim UNDER the grey hood (never merged into one pointed hat), grey hooded robe, dark blue tunic, berry pouch with single loose berries on the belt; NO slingshot, NO scar; throws ONE single berry by hand, never a bunch",
    "max": "young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, "
           "rowan-berry bunches hanging on his belt (bunches have NO visible fuse)",
    "toni": "green-skinned goblin boy, 8, round face, small button nose, big round eyes as on the model sheet, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, "
            "patched brown tunic and shorts, tool pouches, brown boots",
    "pip": "smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather "
           "backpack with coloured bottles; his healing potions are ORANGE",
    "broekk": "stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of "
              "rowan berries (42)",
    "fenja": "fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch",
    "grimm": "human boy with a smooth young human face and a human nose; two round brown bear ears grow from the top of his head in his shaggy brown hair; NO hood, NO bear head, no bear eyes, no snout; short ragged tunic; BOTH arms fully covered in thick brown bear fur down to clawed hands (never bare skin on the arms); stocky build, round soft face with rosy cheeks; rope belt; olive-green trousers; lace-up boots; 10, tallest, claws, good-natured, big round wooden shield with iron rim",
    "selin": "dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up "
             "to the nose (mouth always hidden)",
}
STUMM = "mouth closed and identical in every drawing (dub rule: no visible lip movement)"

# Kernfarben aus den Model Sheets (gemessen: k-Means/Median über die Sheet-Flächen; Beeren nach Vorgabe #E8682A).
BEERE = "#E8682A"
FARBEN = {
    "cali": f"eyes grey #64645E, hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, "
            f"trousers #51453B, boots #72503D, berries orange {BEERE}",
    "max": f"skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, "
           f"shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange {BEERE}",
    "toni": "skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, "
            "shorts #826852, patches grey #66665E, boots #826852",
    "pip": f"hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, "
           f"healing potion orange {BEERE}",
    "broekk": f"hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, "
              f"trousers #3D322B, cauldron black #3B3A35, berries orange {BEERE}",
    "fenja": f"hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown "
             f"#65463C, trousers #825846, berries orange {BEERE}",
    "grimm": "fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers olive green, shield wood #77513C "
             "with iron rim #6A5C56",
    "selin": f"skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, "
             f"trousers #424649, berries orange {BEERE}",
}


def beeren(nr):
    n = 7 if nr < 48 else (6 if nr < 61 else 5)
    return f"exactly {n} berries in his berry pouch (a berry in his hand is extra)"


def bueschel(nr):
    n = 6 if nr < 53 else (5 if nr < 74 else 4)
    return f"exactly {n} berry bunches on his belt (a bunch in his hand is extra)"


def brille(nr):
    return "goggles smeared with orange berry juice (since shot 62)" if nr >= 62 else "goggles clean, blue-green glass"


def schuerze(nr):
    return "apron with orange berry splashes (since shot 55)" if nr >= 55 else "apron clean"


def fest(name, nr, extra="", spricht=False):
    teile = [BASIS[name], "core colours (keep exact, no drift): " + FARBEN[name]]
    rueckblende = "flashback" in extra
    if rueckblende:
        teile.append("flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply")
    if name == "cali" and not rueckblende:
        teile.append(beeren(nr))
    if name == "max" and not rueckblende:
        teile.append(bueschel(nr))
    if name == "toni" and not rueckblende:
        teile.append(brille(nr))
    if name == "broekk" and not rueckblende:
        teile.append(schuerze(nr))
    if spricht:
        teile.append(STUMM)
    if extra:
        teile.append(extra)
    return "; ".join(teile)


# ---------------------------------------------------------------- Bausteine für Folgen
def _id(i):
    return f"{i:02d}"


class Folge:
    """Sammelt Zeichnungen. Jeder Eintrag hat eine eigene id.
    - gleiche Pose noch einmal  → {"id","wie": erste id}            (Wiederholung, nicht neu zeichnen)
    - bib="name"                → {"id","pose","bib": name}          (gemeinsame Bibliothek über Einstellungen)
    - t(von, transform)         → {"id","von","transform"}           (nur gedreht/skaliert/gespiegelt/verschoben)"""

    def __init__(self):
        self.folge = []
        self.ids = {}

    def _neu(self):
        return _id(len(self.folge))

    def z(self, pose, halten, seite=None, bib=None):
        e = {"id": self._neu()}
        if pose in self.ids:
            e["wie"] = self.ids[pose]
        else:
            self.ids[pose] = e["id"]
            e["pose"] = pose
            if bib:
                e["bib"] = bib
        e["seite"] = seite
        e["halten"] = int(halten)
        self.folge.append(e)
        return self

    def t(self, von_pose, transform, halten, seite=None):
        self.folge.append({"id": self._neu(), "von": self.ids[von_pose], "transform": transform, "seite": seite,
                           "halten": int(halten)})
        return self

    def summe(self):
        return sum(e["halten"] for e in self.folge)


def ruhe(f, basis, frames, augen=True, seite=None, wind=None, bib=None):
    """Haltepose mit Nebenbewegung: Atem-Wechsel (je ≤ 12 Bilder) und Blinzeln (2+3+2) bzw. Wind."""
    a = basis
    b = basis + " — breathing in: shoulders and chest rise about 2 px, otherwise identical"
    blink = [(basis + " — blink: eyelids half closed", 2), (basis + " — blink: eyes closed", 3),
             (basis + " — blink: eyelids half closed", 2)]
    if not augen:
        blink = [((wind or basis + " — hair and cloth edges stir slightly in the wind"), 6)]
    rest = frames
    plan = []
    schritt = 0
    blink_bei = {max(0, frames // 2 - 10)} if frames < 96 else {frames // 3, 2 * frames // 3}
    t = 0
    while rest > 0:
        if any(t <= bb < t + 12 for bb in blink_bei) and sum(h for _, h in blink) <= rest:
            for p, h in blink:
                plan.append((p, h))
                rest -= h
                t += h
            blink_bei = {bb for bb in blink_bei if bb > t}
            continue
        h = min(10, rest)
        plan.append((a if schritt % 2 == 0 else b, h))
        schritt += 1
        rest -= h
        t += h
    namen = {a: bib, b: bib and bib + "_atem"}
    if augen:
        namen[blink[0][0]] = bib and bib + "_blinzeln_halb"
        namen[blink[1][0]] = bib and bib + "_blinzeln_zu"
    else:
        namen[blink[0][0]] = bib and bib + "_wind"
    for p, h in plan:
        f.z(p, h, seite, namen.get(p))
    return f


def zyklus(f, phasen, frames, halten, seite=None, bib=None):
    """Lauf-/Gehzyklus: Phasen der Reihe nach wiederholen, bis frames gefüllt sind (bib: <name>_<phase>)."""
    i = 0
    rest = frames
    while rest > 0:
        h = min(halten, rest)
        k = i % len(phasen)
        f.z(phasen[k], h, seite, bib and f"{bib}_{k}")
        rest -= h
        i += 1
    return f


def gehen(wer, richtung, extra=""):
    r = richtung
    return [f"{wer} walking {r}, contact: right heel touches ground in front, left leg straight behind, arms opposite {extra}",
            f"{wer} walking {r}, down: weight on right leg, knee bent ~20°, body lowest {extra}",
            f"{wer} walking {r}, passing: left leg swings past the standing right leg, body rising {extra}",
            f"{wer} walking {r}, up: on the ball of the right foot, left leg reaching forward, body highest {extra}",
            f"{wer} walking {r}, contact: left heel touches ground in front, right leg straight behind, arms opposite {extra}",
            f"{wer} walking {r}, down: weight on left leg, knee bent ~20°, body lowest {extra}",
            f"{wer} walking {r}, passing: right leg swings past the standing left leg, body rising {extra}",
            f"{wer} walking {r}, up: on the ball of the left foot, right leg reaching forward, body highest {extra}"]


def rennen(wer, richtung, extra=""):
    r = richtung
    return [f"{wer} running {r}, contact: right foot strikes ground ahead, body leaning forward ~15°, left arm forward {extra}",
            f"{wer} running {r}, down: right knee bent ~35°, body lowest {extra}",
            f"{wer} running {r}, push-off: right leg extends behind, left knee drives forward and up {extra}",
            f"{wer} running {r}, flight: both feet off the ground, left leg reaching forward {extra}",
            f"{wer} running {r}, contact: left foot strikes ground ahead, right arm forward {extra}",
            f"{wer} running {r}, down: left knee bent ~35°, body lowest {extra}",
            f"{wer} running {r}, push-off: left leg extends behind, right knee drives forward and up {extra}",
            f"{wer} running {r}, flight: both feet off the ground, right leg reaching forward {extra}"]


def kont(name, nr):
    """Kontinuitäts-Suffix für Bibliotheksnamen (gleiche Pose, aber andere Beeren-/Büschelzahl usw. = andere Zeichnung)."""
    if name == "max":
        return f"_{6 if nr < 53 else (5 if nr < 74 else 4)}bueschel"
    if name == "cali":
        return f"_{7 if nr < 48 else (6 if nr < 61 else 5)}beeren"
    if name == "toni":
        return "_brille_verschmiert" if nr >= 62 else "_brille_sauber"
    if name == "broekk":
        return "_schuerze_spritzer" if nr >= 55 else "_schuerze_sauber"
    return ""


MAX_RUECK = "Max from behind, standing upright, arms at his sides, facing away"
CALI_VORN = ("Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, "
             "determined")
CALI_SCHULTER = "Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder"
MAX_LUGEN = "Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim"
BROEKK_ARME = "Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look"
SELIN_34 = "Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed"
CALI_KNIEND = ("Cali kneeling on his right knee seen from behind-right, head lowered, robe pooled on the ground, left "
               "hand on his left knee")


def eff_bewegt(name, basis, schritte, vorher=(), nachher=()):
    """Effekt aus EINER Zeichnung, die nur gedreht/skaliert/verschoben wird (transform)."""
    f = Folge()
    for p, h in vorher:
        f.z(p, h)
    f.z(basis, schritte[0][1])
    for tr, h in schritte[1:]:
        f.t(basis, tr, h)
    for p, h in nachher:
        f.z(p, h)
    return {"name": name, "folge": f.folge}


def fig(name, nr, ansicht, folge, extra="", spricht=False):
    return {"name": name, "sheet": SHEET[name], "ansicht": ansicht, "fest": fest(name, nr, extra, spricht),
            "folge": folge.folge}


def eff(name, schritte):
    f = Folge()
    for p, h in schritte:
        f.z(p, h)
    return {"name": name, "folge": f.folge}


def hg(ref, text):
    return {"referenz": ref, "beschreibung": text}


# Hintergründe (Plan-Kürzel → vorhandene Kulisse)
HG = {
    "HG1": "kulissen-ebenen/hain-der-wacht_00.png",
    "HG2": "kulissen-ebenen/hain-der-wacht_00.png",
    "HG3": "kulissen-ebenen/alter-baum-totale_01_baum_v8.png",
    "HG4": "kulissen-ebenen/vogelbeerbaum-nah_01_land.png",
    "HG5": "kulissen-ebenen/alter-baum-totale_01_baum_v8.png",
    "HG6": "kulissen-ebenen/vogelbeerbaum-nah_01_land.png",
    "HG7": "kulissen-ebenen/wiese-mauer-baum_01_land_v9.png",
    "HG8": "kulissen-ebenen/wiese-mauer-baum_01_land_v9.png",
    "HG9": "kulissen-ebenen/wiese-mauer-baum_01_land_v9.png",
    "HG10": "kulissen-ebenen/donnerfelsen_05_fels_v9.png",
    "HG11": "kulissen-ebenen/siedlung-hecke_00_hinten.png",
    "HG12": "prozedural: Speedlines / Fokus-Verlauf (Werkstatt)",
    "HG15": "kulissen-ebenen/donnerfelsen_05_fels_v9.png",
    "HG16": "gemalt (Werkstatt): Staubboden in Aufsicht",
    "HG22": "kulissen-ebenen/wiese-mauer-baum_03_strom.png",
    "HG23": "referenzen/kulissen/wiese-mauer-baum.jpg",
    "HG24": "kulissen-ebenen/donnerfelsen_00_himmel.png",
}
LICHT_B = "late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right"
LICHT_E = "late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right"
LICHT_P = "golden prologue light from the upper left"


def licht(nr):
    return LICHT_P if nr <= 5 else (LICHT_E if nr >= 69 else LICHT_B)


# ---------------------------------------------------------------- Einstellungen
E = {}


def einst(nr, dauer):
    def deko(fn):
        E[nr] = (dauer, fn)
        return fn
    return deko


def F(n):
    return n * FPS


# ===== Die 11 Standbild-Einstellungen =====
@einst("011", 6)
def _011(nr=11):
    b = Folge()
    ruhe(b, "Brökk kneeling on his right knee in three-quarter view facing right, both hands resting on the rim of the "
            "black cauldron on his left, a row of rowan berries lined up on a flat stone in front of him, head tilted "
            "down looking at the row", F(2))
    b.z("Brökk as before, right index finger reaches out to the last berry of the row, elbow bent ~90°", 3, "rechts")
    b.z("Brökk as before, finger touches the last berry, pushes it 1 cm to straighten the row", 3, "rechts")
    b.z("Brökk as before, finger lifts off the berry, hand 2 cm above it", 3, "rechts")
    b.z("Brökk sits back slightly onto his heel, both hands back on the cauldron rim, chest up, satisfied", 3)
    ruhe(b, "Brökk sitting back onto his heel, hands on the cauldron rim, satisfied, eyes on the berry row", F(6) - F(2) - 12)
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing (Hain der Wacht): ferns, mossy stone, {licht(nr)}; medium shot, "
                                        "camera at kneeling height; keep the lower centre free for Brökk, the cauldron "
                                        "and the berry row on a flat stone"),
            "figuren": [fig("broekk", nr, "three-quarter view facing right", b,
                            "cauldron on his left side (image left), exactly 42 berries in it; a row of 8 berries on the "
                            "stone stays unchanged except the one he nudges", spricht=True)],
            "effekte": [eff("rollende Beere", [("one rowan berry from the row rolls 1 cm to the right, small glint", 3),
                                               ("berry rolled 2 cm, glint moves", 3), ("berry rolled 3 cm, stops", 3),
                                               ("berry at rest, no glint", F(6) - 9)])]}


@einst("013", 5)
def _013(nr=13):
    p = Folge()
    ruhe(p, "Pip in profile facing right, standing next to his big leather backpack which sits on the ground at his "
            "left (image left), holding up one small bottle of ORANGE potion in both hands at chest height, proud", F(2), seite="rechts")
    p.z("Pip as before, lifts the bottle 3 cm higher toward the light, elbows rise", 3, "rechts")
    p.z("Pip as before, bottle at chin height, tilts it 10° so the potion sloshes", 3, "rechts")
    p.z("Pip as before, bottle tilted back upright, eyes on the bottle", 3, "rechts")
    ruhe(p, "Pip in profile facing right, bottle of orange potion held at chin height in both hands, looking at it "
            "proudly", F(5) - F(2) - 9, seite="rechts")
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing with ferns and a mossy stone, {licht(nr)}; medium shot at Pip's "
                                        "eye height; keep the centre free for Pip and his backpack on the ground"),
            "figuren": [fig("pip", nr, "profile facing right", p, "backpack stays on the ground at image left; the "
                            "bottle in his hands is ORANGE; the coloured bottles in the backpack stay as on the sheet",
                            spricht=True)],
            "effekte": [eff("Glitzern", [("small four-point sparkle on the orange bottle, upper right", 3),
                                         ("sparkle bigger", 3), ("sparkle fades", 3), ("no sparkle", 27),
                                         ("second sparkle on the bottle neck", 3), ("sparkle fades", 3),
                                         ("no sparkle", F(5) - 42)])]}


@einst("014", 5)
def _014(nr=14):
    t = Folge()
    ruhe(t, "Toni kneeling in profile facing right, both hands holding down a bent springy rod (a snare trap) on the "
            "ground, grinning with closed lips", F(1) + 12)
    for i, p in enumerate(["Toni presses the rod 2 cm lower, shoulders hunch, ears perk up",
                           "Toni holds the rod low, shoulders shake with a giggle (up 2 px)",
                           "Toni holds the rod low, shoulders down again (giggle)",
                           "Toni holds the rod low, shoulders up 2 px (giggle)",
                           "Toni holds the rod low, shoulders down, ears twitch"]):
        t.z(p + ", lips closed", 3)
    ruhe(t, "Toni kneeling in profile facing right, holding the bent rod down, big closed-mouth grin, ears perked",
         F(5) - F(1) - 12 - 15)
    return {"hintergrund": hg(HG["HG15"], f"foot of the Donnerfelsen with scrub and dry grass, {licht(nr)}; medium shot "
                                         "low to the ground; keep the lower centre free for Toni and the snare"),
            "figuren": [fig("toni", nr, "profile facing right", t, "the snare: a bent hazel rod pinned with a loop of "
                            "cord, stays identical", spricht=True)],
            "effekte": []}


@einst("028", 5)
def _028(nr=28):
    f = Folge()
    ruhe(f, "Fenja crouching hidden in tall ferns, only ears, eyes and top of head visible, ears pricked, looking right",
         F(1))
    for p, h in [("Fenja antic: crouches deeper, ferns close over her ears, tail tip twitches", 3),
                 ("Fenja antic: lowest crouch, knees fully bent, arms back", 3),
                 ("Fenja take-off: legs extend, body bursts out of the ferns diagonally up-right, fern fronds flung aside", 2),
                 ("Fenja smear: elongated body in a stretched arc up-right, tail streaming, speed lines", 2),
                 ("Fenja flight: apex of the jump above the stone, knees tucked, arms out, tail curved", 2),
                 ("Fenja flight: descending onto the stone, legs reaching down", 2),
                 ("Fenja landing: both feet on the stone, knees deeply bent, one hand touches the stone", 2),
                 ("Fenja settle: rising from the landing, knees bent ~45°, tail swings down", 3),
                 ("Fenja settle: standing on the stone, slight overshoot upright, tail swings up", 3),
                 ("Fenja standing on the stone in profile facing right, one hand cupped beside her mouth area, "
                  "mouth hidden by the hand", 3)]:
        f.z(p, h, None)
    ruhe(f, "Fenja standing on the stone in profile facing right, hand cupped in front of her mouth (mouth hidden), "
            "ears pricked", F(5) - F(1) - 25)
    return {"hintergrund": hg(HG["HG1"], f"Hain clearing with tall ferns on the left and a flat grey stone right of "
                                        f"centre, {licht(nr)}; wide medium shot; keep the arc from the ferns to the stone free"),
            "figuren": [fig("fenja", nr, "profile facing right", f, "berry pouch on her hip", spricht=True)],
            "effekte": [eff("Farnwedel", [("fern fronds at rest", F(1) + 6), ("fronds flung apart where she burst out", 2),
                                          ("fronds swinging back", 3), ("fronds overshoot", 3), ("fronds settle", 3),
                                          ("fronds at rest", F(5) - F(1) - 17)])]}


@einst("029", 6)
def _029(nr=29):
    c = Folge()
    ruhe(c, CALI_SCHULTER, F(6), augen=False, wind=CALI_SCHULTER + " — hood edge and robe fold lift 2 px in the wind",
         bib="cali_schulter_hinten" + kont("cali", nr))
    f = Folge()
    ruhe(f, "Fenja in the mid-ground right, standing in three-quarter view, looking to the right off-screen, arm "
            "relaxed", F(2))
    f.z("Fenja turns her head 15° further to the right, ears follow", 3)
    f.z("Fenja head turned fully right in profile, ears pricked, eyes narrowed", 3)
    f.z("Fenja lifts her right arm and points right, elbow bent ~120°, mouth hidden behind her raised shoulder", 3, "rechts")
    f.z("Fenja pointing right, arm straight", 3, "rechts")
    ruhe(f, "Fenja in profile facing right, pointing right with a straight arm, mouth hidden behind her shoulder",
         F(6) - F(2) - 12, seite="rechts")
    return {"hintergrund": hg(HG["HG1"], f"Hain clearing toward the open meadow on the right, {licht(nr)}; over-the-"
                                        "shoulder framing: left third for Cali's hood, Fenja mid-ground right"),
            "figuren": [fig("cali", nr, "from behind-left, over the shoulder", c),
                        fig("fenja", nr, "three-quarter to profile facing right", f, spricht=True)],
            "effekte": []}


@einst("045", 5)
def _045(nr=45):
    f = Folge()
    ruhe(f, "Fenja in profile facing right, standing at the trunk among the roots, ears pricked, eyes narrowed, mouth "
            "closed", F(1))
    for p in ["Fenja's left ear twitches back 20°", "both ears snap forward", "right ear twitches back 20°",
              "ears forward again", "both ears flick up 5°"]:
        f.z("Fenja as before, " + p + ", mouth closed", 3)
    ruhe(f, "Fenja in profile facing right, ears forward, head tilted 5° down, puzzled, mouth closed", F(5) - F(1) - 15)
    return {"hintergrund": hg(HG["HG6"], f"roots and lower trunk of the Old Rowan tree, {licht(nr)}; medium close-up "
                                        "from the side; keep the right half open toward the meadow"),
            "figuren": [fig("fenja", nr, "profile facing right", f, spricht=True)], "effekte": []}


@einst("048", 6)
def _048(nr=48):
    c = Folge()
    c.z("Cali in profile facing right, standing, ONE berry in his RIGHT hand (the far arm, trailing behind the body) at hip height, left hand empty, eyes on the target, robe hanging", 9, "links")
    c.z("Cali wind-up 1: weight shifts to the back foot, throwing arm swings back to 45° below shoulder", 4, "links")
    c.z("Cali wind-up 2: arm back at shoulder height, torso twisted away 20°, front foot lifts", 4, "links")
    c.z("Cali wind-up 3: arm fully back and up, elbow at 100°, berry behind his head, front knee raised", 6, "links")
    c.z("Cali antic hold: same as wind-up 3, eyes narrow, hood edge flutters (slow motion)", 6, "links")
    c.z("Cali throw 1: front foot plants forward, hips rotate toward the target, arm starts forward", 4, "links")
    c.z("Cali throw 2: torso square to the target, elbow leads at head height", 4)
    c.z("Cali release: arm extended forward, berry leaving the fingers, robe flaring", 4, "rechts")
    c.z("Cali smear: throwing arm as a blurred arc ahead, speed lines", 2, "rechts")
    c.z("Cali follow-through 1: arm swings down across his body, back foot rises", 4)
    c.z("Cali follow-through 2: arm low across the body, back toe on the ground, torso bent forward 20°", 4)
    c.z("Cali recover: straightening, throwing arm hanging, eyes follow the berry", 6)
    ruhe(c, "Cali in profile facing right, upright after the throw, eyes following the berry to the right",
         F(6) - 57)
    return {"hintergrund": hg(HG["HG6"], f"meadow edge by the roots of the Old Rowan, {licht(nr)}; full-body side view, "
                                        "slow motion; keep the space to the right of Cali free for the throw"),
            "figuren": [fig("cali", nr, "profile facing right", c, "berry pouch on his left hip; pouch holds 6 throughout, "
                            "the 7th berry is the one in his hand, thrown here; he throws with the same RIGHT arm "
                            "from start to release, the berry never changes hands, no stem; the left hand stays empty")],
            "effekte": [eff("Beerenleuchten", [("no effect", 37), ("small orange glow at the berry on release", 4),
                                                ("glowing streak starting to the right", 2), ("streak leaving frame right", 4),
                                                ("no effect", F(6) - 47)])]}


@einst("061", 6)
def _061(nr=61):
    c = Folge()
    c.z("Cali standing three-quarter from behind, facing left, looking over his shoulder to the right toward the slope", 9)
    c.z("Cali turns: hips rotate toward the right, head already facing right", 3)
    c.z("Cali turned to profile facing right, ONE berry in his RIGHT hand (the far arm, trailing behind the body), left hand empty", 3, "links")
    c.z("Cali wind-up: arm back at shoulder height, torso twisted away", 2, "links")
    c.z("Cali wind-up: arm fully back, elbow at 100°, front knee up", 2, "links")
    c.z("Cali throw: front foot plants, hips rotate, elbow leads", 2)
    c.z("Cali release: arm extended forward, berry leaving the fingers", 2, "rechts")
    c.z("Cali smear: arm as blurred arc, speed lines", 2, "rechts")
    c.z("Cali freeze frame: follow-through pose, arm across the body, robe and hood flared, speed lines radiate "
        "behind him (held as freeze)", 24)
    c.z("Cali freeze, speed lines shift (second speed-line drawing)", 24)
    c.z("Cali freeze, speed lines shift (third speed-line drawing)", 24)
    c.z("Cali recovers from the follow-through, upright, eyes to the right", 12)
    c.z("Cali upright, breathing in, eyes to the right", F(6) - 109)
    return {"hintergrund": hg(HG["HG6"], f"by the roots of the Old Rowan, slope visible to the right, {licht(nr)}; full "
                                        "body; during the freeze the background is replaced by speed lines (HG12)"),
            "figuren": [fig("cali", nr, "three-quarter back turning to profile facing right", c,
                            "pouch holds 5 throughout, the 6th berry is the one in his hand, thrown here; he throws with the "
                            "same RIGHT arm from start to release, the berry never changes hands, no stem; the left hand "
                            "stays empty")],
            "effekte": [eff("Speedlines-Freeze", [("no effect", 33), ("radial speed lines, set A", 24),
                                                   ("radial speed lines, set B", 24), ("radial speed lines, set C", 24),
                                                   ("no effect", F(6) - 105)])]}


@einst("062", 5)
def _062(nr=62):
    t = Folge()
    t.z("Toni running crouched in profile facing left on the slope, goggles clean on his forehead", 2)
    t.z("Toni running crouched, other leg forward", 2)
    t.z("Toni hit: berry bursts on his goggles, head snaps back 20°, orange splash on the lenses", 2)
    t.z("Toni recoil: arms fly up, body tilts backward, feet leave the ground", 2)
    t.z("Toni falling backward, legs up, ears flapping, goggles smeared orange", 3)
    t.z("Toni hits the ground sitting, squash: body compressed, dust puff", 2)
    t.z("Toni stretch: bounces up 3 cm, ears up", 2)
    t.z("Toni lands sitting again, legs splayed, arms behind him", 3)
    t.z("Toni sitting, head wobbling left, mouth hidden behind his raised arm", 3)
    t.z("Toni sitting, head wobbling right, mouth hidden behind his raised arm", 3)
    ruhe(t, "Toni sitting on the slope, legs splayed, goggles smeared orange, forearm raised in front of his mouth, "
            "dazed", F(5) - 24)
    return {"hintergrund": hg(HG["HG9"], f"grassy slope of the no-man's-land, {licht(nr)}; medium-wide side view; keep "
                                        "the centre free for the fall"),
            "figuren": [fig("toni", 62, "profile facing left", t,
                            "the goggles are CLEAN in the first two drawings and SMEARED ORANGE from the hit on",
                            spricht=True)],
            "effekte": [eff("Treffer-Spritzer", [("no effect", 4), ("orange berry splash bursting from the goggles", 2),
                                                   ("splash droplets spread", 2), ("droplets fall", 3), ("no effect", 3),
                                                   ("dust puff under Toni", 2), ("dust spreading", 3),
                                                   ("dust fading", 3), ("no effect", F(5) - 22)])]}


@einst("078", 5)
def _078(nr=78):
    c = Folge()
    ruhe(c, CALI_KNIEND, F(5), augen=False, wind=CALI_KNIEND + " — robe hem and hood edge lift 2 px in the wind",
         bib="cali_kniend_hinten" + kont("cali", nr))
    f = Folge()
    ruhe(f, "Fenja standing beside Cali in profile facing left (toward him), arms hanging, mouth hidden as she looks "
            "down at him over her shoulder", F(2))
    f.z("Fenja tilts her head 10° down toward Cali, ears fold back slightly", 3)
    f.z("Fenja ears fold back further, tail droops", 3)
    ruhe(f, "Fenja looking down at Cali, ears back, tail low, mouth hidden", F(5) - F(2) - 6)
    return {"hintergrund": hg(HG["HG6"], f"by the roots of the Old Rowan after the explosion, scorched grass, {licht(nr)}; "
                                        "medium shot; Cali kneels left of centre, Fenja right of him"),
            "figuren": [fig("cali", nr, "from behind-right, kneeling", c),
                        fig("fenja", nr, "profile facing left", f, spricht=True)],
            "effekte": []}


@einst("083", 6)
def _083(nr=83):
    m = Folge()
    ruhe(m, MAX_RUECK, F(2), augen=False, wind=MAX_RUECK + " — quiff and vest edge stir in the wind", bib="max_rueck_stehend" + kont("max", nr))
    for p in ["Max turns his head 15° to the right (we still see only the back of his head and a tusk tip)",
              "Max head turned 30° right, right shoulder drops slightly",
              "Max head turned 45° right, cheek silhouette visible, mouth NOT visible"]:
        m.z(p, 3)
    ruhe(m, "Max from behind, head turned 45° to the right toward Toni, mouth not visible", F(6) - F(2) - 9,
         augen=False, wind="Max half-turned, quiff stirs in the wind")
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen camp, {licht(nr)} (evening gold); Max from behind in the left "
                                         "foreground, Toni at the drum barrel to the right (separate shot)"),
            "figuren": [fig("max", nr, "from behind, half-turning right", m, spricht=True)], "effekte": []}


# ===== Notlösungen (aus der Liste: „ja“) =====
@einst("006", 5)
def _006(nr=6):
    c = Folge()
    ruhe(c, "close-up of Cali's open left hand, palm up, holding one rowan berry between thumb and fingers, grey robe "
            "sleeve at the wrist", F(2), augen=False, wind="Cali's hand, fingers relax 1 px, sleeve edge stirs")
    c.z("Cali's fingers close 10° around the berry", 3)
    c.z("fingers close further, berry half hidden", 3)
    ruhe(c, "Cali's hand loosely closed around the berry, thumb on top", F(5) - F(2) - 6, augen=False,
         wind="Cali's closed hand, slight tremble 1 px")
    return {"hintergrund": hg(HG["HG2"], f"blurred Hain greenery, {licht(nr)}; extreme close-up of a hand, slow zoom in"),
            "figuren": [fig("cali", nr, "close-up of his hand", c)], "effekte": []}


@einst("007", 5)
def _007(nr=7):
    m = Folge()
    ruhe(m, "Max in profile facing left at the rock, head lowered 15°, looking down at his belt with the bunches, mouth "
            "hidden by his lowered head and shoulder", F(5), augen=True)
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen, {licht(nr)}, wind; medium shot from the side"),
            "figuren": [fig("max", nr, "profile facing left", m, spricht=True)], "effekte": []}


@einst("008", 5)
def _008(nr=8):
    c = Folge()
    c.z("extreme close-up of Cali's eyes under the hood, eyes open, grey irises, calm", 12)
    c.z("same, eyes open, breathing in (hood edge up 1 px)", 12)
    c.z("eyes begin to narrow: upper lids lower 15%", 3)
    c.z("eyes narrower: upper lids lowered 30%, brows draw together", 3)
    c.z("eyes narrowed: lids lowered 45%, brows down and together, hard look", 3)
    ruhe(c, "Cali's eyes narrowed hard under the hood (lids lowered 45%), no scar", F(5) - 33)
    return {"hintergrund": hg("prozedural: dunkler Verlauf", "dark warm gradient behind an extreme close-up"),
            "figuren": [fig("cali", nr, "extreme close-up of the eyes", c, "NO scar")], "effekte": []}


@einst("015", 4)
def _015(nr=15):
    m = Folge()
    ruhe(m, MAX_RUECK, F(1), augen=False, wind=MAX_RUECK + " — quiff and vest edge stir in the wind", bib="max_rueck_stehend" + kont("max", nr))
    for p in ["Max turns his head 15° to the right", "Max head 30° right, ear and tusk tip visible",
              "Max holds the half-turn (mouth not visible)"]:
        m.z(p, 3)
    m.z("Max turns his head back 15°", 3)
    ruhe(m, MAX_RUECK, F(4) - F(1) - 12, augen=False, wind=MAX_RUECK + " — quiff and vest edge stir in the wind", bib="max_rueck_stehend" + kont("max", nr))
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen, {licht(nr)}; medium shot from behind"),
            "figuren": [fig("max", nr, "from behind", m, spricht=True)], "effekte": []}


@einst("016", 4)
def _016(nr=16):
    t = Folge()
    t.z("Toni kneeling in profile facing right, big ears pricked straight up, grin fading", 12)
    for i, w in enumerate([10, 20, 35, 50, 65]):
        t.z(f"Toni's ears droop {w}° from upright, eyes lowering, lips closed", 6)
    ruhe(t, "Toni with ears drooped 65°, looking down, lips closed", F(4) - 12 - 30)
    return {"hintergrund": hg(HG["HG15"], f"foot of the Donnerfelsen, {licht(nr)}; medium close-up"),
            "figuren": [fig("toni", nr, "profile facing right", t)], "effekte": []}


@einst("022", 5)
def _022(nr=22):
    m = Folge()
    ruhe(m, MAX_RUECK, F(5), augen=False, wind=MAX_RUECK + " — quiff and vest edge stir in the wind", bib="max_rueck_stehend" + kont("max", nr))
    s = Folge()
    ruhe(s, SELIN_34, F(5), bib="selin_34_links")
    return {"hintergrund": hg(HG["HG10"], f"shadowed side of the Donnerfelsen, {licht(nr)}; Max from behind left, Selin "
                                         "in shadow right"),
            "figuren": [fig("max", nr, "from behind", m, spricht=True), fig("selin", nr, "three-quarter facing left", s)],
            "effekte": []}


@einst("025", 5)
def _025(nr=25):
    m = Folge()
    m.z("Max from behind standing next to Selin, upright", 9)
    for p in ["Max leans 10° toward Selin (to the right), shoulders drop", "Max leans 20°, head lowering toward her ear",
              "Max leans 30°, head beside Selin's ear, hand raised to shield his mouth"]:
        m.z(p, 3)
    ruhe(m, "Max leaning 30° to Selin's ear, hand shielding his mouth (whispering, mouth not visible)", F(3), augen=False,
         wind="Max leaning, quiff stirs")
    m.z("Max straightens to 15° lean", 3)
    ruhe(m, "Max upright again from behind", F(5) - 9 - 9 - F(3) - 3, augen=False, wind="Max upright, quiff stirs")
    s = Folge()
    ruhe(s, "Selin in profile facing left, listening, scarf to the nose, eyes to the side", F(5))
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen in shadow, {licht(nr)}, wind; two-shot"),
            "figuren": [fig("max", nr, "from behind", m), fig("selin", nr, "profile facing left", s)],
            "effekte": [eff("Wind", [("grass blades bend left", 6), ("grass blades straighten", 6)] * 10)]}


@einst("027", 5)
def _027(nr=27):
    m = Folge()
    ruhe(m, "Max on the rock edge in three-quarter view from the front, facing left toward the meadow, arms at his "
            "sides, mouth closed", F(1))
    for p, h in [("Max antic: pulls his right arm back and down, shoulders twist away, mouth closed", 3),
                 ("Max antic: arm fully back, knees bent, mouth closed", 3),
                 ("Max throws the arm forward: arm at 45° up-forward, body leaning in; his raised arm and shoulder hide "
                  "his mouth", 2),
                 ("Max arm straight forward pointing left at the tree on the horizon, shoulder hides his mouth", 2),
                 ("Max overshoot: arm 5° past, vest flaring, shoulder hides his mouth", 2),
                 ("Max settle: arm pointing forward, steady, shoulder hides his mouth", 3)]:
        m.z(p, h, "links")
    ruhe(m, "Max in three-quarter view pointing left with his right arm toward the tree, raised shoulder hides his "
            "mouth", F(5) - F(1) - 15, seite="links")
    return {"hintergrund": hg(HG["HG10"], f"top of the Donnerfelsen, the meadow and the tree to the left, {licht(nr)}"),
            "figuren": [fig("max", nr, "three-quarter from the front, facing left", m, spricht=True)], "effekte": []}


@einst("032", 4)
def _032(nr=32):
    c = Folge()
    ruhe(c, "Cali from behind-left, hooded, looking ahead", F(1), augen=False, wind="Cali from behind, hood edge stirs")
    for p in ["Cali turns his head 15° to the right", "Cali head 30° right, hood edge shows his cheek",
              "Cali head 45° right, cheek and nose tip visible, mouth in hood shadow"]:
        c.z(p, 3)
    ruhe(c, "Cali head turned 45° right, mouth hidden in the hood shadow, determined", F(4) - F(1) - 9)
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing, {licht(nr)}; medium close-up from behind"),
            "figuren": [fig("cali", nr, "from behind-left, half-turning right", c, spricht=True)], "effekte": []}


@einst("041", 6)
def _041(nr=41):
    c = Folge()
    ruhe(c, "Cali from behind at the trunk, facing the group, arms at his sides", F(1), augen=False,
         wind="Cali from behind, robe edge stirs")
    for p, s in [("Cali raises his left arm and points left (toward the trunk)", "links"), ("Cali pointing left, arm straight", "links"),
                 ("Cali lowers the left arm", None), ("Cali points to the centre-right (the cauldron) with his right arm", "rechts"),
                 ("Cali pointing centre-right, arm straight", "rechts"), ("Cali lowers the right arm", None),
                 ("Cali points down-right (behind the roots)", "rechts"), ("Cali pointing down-right, arm straight", "rechts")]:
        c.z(p, 6, s)
    ruhe(c, "Cali from behind, arms at his sides again", F(6) - F(1) - 48, augen=False, wind="Cali from behind, robe stirs")
    return {"hintergrund": hg(HG["HG6"], f"roots and trunk of the Old Rowan, {licht(nr)}; Cali from behind in the "
                                        "foreground, the others small in the background"),
            "figuren": [fig("cali", nr, "from behind", c, spricht=True)] + [
                fig(n, nr, "small in the background, " + a, posten(n, p, F(6)))
                for n, a, p in [("fenja", "three-quarter view", "Fenja standing small at the left side of the trunk, "
                                 "listening"),
                                ("broekk", "three-quarter view", "Brökk standing small beside his cauldron between the "
                                 "roots, listening"),
                                ("pip", "three-quarter view", "Pip standing small by the roots with his backpack, "
                                 "listening")]], "effekte": []}


def posten(n, pose, frames):
    f = Folge()
    ruhe(f, pose, frames)
    return f


@einst("068", 5)
def _068(nr=68):
    m = Folge()
    ruhe(m, "Max from behind, watching them leave, shoulders sunk", F(5), augen=False, wind="Max, quiff stirs")
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}; Max from behind in the foreground"),
            "figuren": [fig("max", nr, "from behind", m),
                        fig("grimm", nr, "small in the distance, profile facing right, walking away", grimm_traegt(F(5))),
                        fig("toni", nr, "small in the distance, carried over Grimm's shoulder", toni_getragen(F(5)))],
            "effekte": []}


def grimm_traegt(frames):
    g = Folge()
    zyklus(g, gehen("Grimm in profile with Toni over his shoulder", "to the right",
                    "(Toni on his left shoulder)"), frames, 3,
           bib="grimm_traegt_toni_gehen_rechts")
    return g


@einst("070", 4)
def _070(nr=70):
    m = Folge()
    ruhe(m, "Max in three-quarter view from the front, facing left, unprotected, arms spread wide open, chest out, "
            "chin lowered so his mouth is closed and unchanged, provoking grin in the eyes", F(4))
    return {"hintergrund": hg(HG["HG8"], f"meadow, {licht(nr)}; medium close-up"),
            "figuren": [fig("max", nr, "three-quarter from the front, facing left", m, spricht=True)], "effekte": []}


@einst("072", 5)
def _072(nr=72):
    m = Folge()
    ruhe(m, "younger Max (head 12% bigger, torso shorter) from behind, his near arm across Cali's back, hand on Cali's "
            "far shoulder", F(1) + 12, augen=False)
    for p, h in [("younger Max lifts his hand from Cali's shoulder to Cali's head", 3),
                 ("younger Max ruffles Cali's hair: hand on Cali's hood/cap, rubbing to the left", 3),
                 ("younger Max ruffling, hand rubbing to the right", 3),
                 ("younger Max ruffling, hand rubbing to the left", 3),
                 ("younger Max lets go, hand rising, shoulders shake with a laugh", 3),
                 ("younger Max hand back on Cali's far shoulder", 3)]:
        m.z(p, h)
    ruhe(m, "younger Max from behind, arm across Cali's back, hand on his far shoulder, relaxed", F(5) - F(1) - 12 - 18,
         augen=False)
    c = Folge()
    ruhe(c, "younger Cali from behind next to Max, under Max's arm, head tilted 5° toward Max", F(1) + 12, augen=False)
    for p, h in [("younger Cali notices the hand, shoulders rise", 3),
                 ("younger Cali ducks his head away to the right, laughing (shoulders shaking), hood pushed askew", 3),
                 ("younger Cali ducked further, hood askew, shoulders shaking", 3),
                 ("younger Cali ducked, shoulders down", 3),
                 ("younger Cali straightens, still laughing, hood askew", 3),
                 ("younger Cali upright, leans 5° into Max", 3)]:
        c.z(p, h)
    ruhe(c, "younger Cali from behind leaning 5° into Max, hood slightly askew", F(5) - F(1) - 12 - 18, augen=False)
    return {"hintergrund": hg(HG["HG2"], "flashback in washed-out warm colours (saturation 50%): Hain in summer light; "
                                        "slow pan"),
            "figuren": [fig("max", nr, "from behind", m, "flashback: younger"),
                        fig("cali", nr, "from behind", c, "flashback: younger")], "effekte": []}


@einst("076", 6)
def _076(nr=76):
    m = Folge()
    zyklus(m, gehen("Max from behind-right", "to the right away from camera"), F(6), 3, bib="max_gehen_rechts_hinten" + kont("max", nr))
    g = Folge()
    zyklus(g, gehen("Grimm in profile with Toni over his shoulder", "to the right",
                    "(Toni on his left shoulder)"), F(6), 3,
           bib="grimm_traegt_toni_gehen_rechts")
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}; medium-wide, camera static, the group walks "
                                        "out to the right; feet must stay planted on the ground line"),
            "figuren": [fig("toni", nr, "carried belly-down over Grimm's left shoulder", toni_getragen(F(6))),
                        fig("max", nr, "from behind-right, walking", m, spricht=True),
                        fig("grimm", nr, "profile facing right, walking", g, "round shield on his back"),
                        ], "effekte": []}


@einst("077", 5)
def _077(nr=77):
    m = Folge()
    zyklus(m, gehen("Max from behind-right", "to the right away from camera"), F(5), 3, bib="max_gehen_rechts_hinten" + kont("max", nr))
    g = Folge()
    zyklus(g, gehen("Grimm in profile with Toni over his shoulder", "to the right",
                    "(Toni on his left shoulder)"), F(5), 3,
           bib="grimm_traegt_toni_gehen_rechts")
    return {"hintergrund": hg(HG["HG7"], f"high wide shot of the no-man's-land, {licht(nr)}; the three are small and "
                                        "get smaller (scale in compositing)"),
            "figuren": [fig("max", nr, "from behind, small", m), fig("grimm", nr, "from behind, small", g),
                        fig("toni", nr, "carried over Grimm's shoulder, small", toni_getragen(F(5)))],
            "effekte": []}


def toni_getragen(frames):
    f = Folge()
    ruhe(f, "Toni belly-down over Grimm's left shoulder, head and arms hanging down his back, goggles smeared", frames,
         augen=False,
         wind="Toni over Grimm's shoulder, arms swing slightly with the step", bib="toni_getragen")
    return f


def standard_ruhe(nr, dauer, name, ansicht, pose, hgk, beschr, spricht=False, augen=True, extra="", bib=None):
    f = Folge()
    ruhe(f, pose, F(dauer), augen=augen, bib=bib and bib + kont(name, nr))
    return {"hintergrund": hg(HG[hgk] if hgk in HG else hgk, beschr + f", {licht(nr)}"),
            "figuren": [fig(name, nr, ansicht, f, extra, spricht)], "effekte": []}


# ===== Übrige Einstellungen =====
@einst("001", 6)
def _001(nr=1):
    return {"hintergrund": hg("kulissen-ebenen/alter-baum-totale_00_himmel-huegel.png + _01_baum_v8.png",
                              "wide shot of the Old Rowan tree on its hill in golden prologue light; slow parallax "
                              "camera move"),
            "figuren": [], "effekte": [eff("Wind in Laub und Gras", [("leaves and grass lean left", 6),
                                                                     ("leaves and grass upright", 6),
                                                                     ("leaves and grass lean right", 6),
                                                                     ("leaves and grass upright", 6)] * 6)]}


@einst("002", 5)
def _002(nr=2):
    return {"hintergrund": hg("kulissen-ebenen/vogelbeerbaum-nah_bueschel_v8.png",
                              "close-up of the crown with rowan berry bunches, golden light"),
            "figuren": [], "effekte": [eff("Beerenglanz", [("glint on berry A", 3), ("glint fades", 3), ("no glint", 18),
                                                           ("glint on berry B", 3), ("glint fades", 3), ("no glint", 18)] * 2
                                           + [("no glint", 24)]),
                                       ]}


@einst("003", 6)
def _003(nr=3):
    return {"hintergrund": hg("kulissen-ebenen/donnerfelsen_00_himmel.png + _05_fels_v9.png",
                              "the Donnerfelsen with moving clouds and wind; parallax"),
            "figuren": [], "effekte": [eff("Wolken und Wind", [("clouds drift, grass leans left", 12),
                                                                ("grass upright", 12)] * 6)]}


@einst("004", 5)
def _004(nr=4):
    figs = []
    reihe = [("cali", "front"), ("max", "front"), ("fenja", "front"), ("grimm", "front")]
    for i, (n, a) in enumerate(reihe):
        zu = "right" if i % 2 == 0 else "left"
        f = Folge()
        ruhe(f, f"younger {n} standing in the row, calm", F(2))
        f.z(f"younger {n} turns head 8° {zu}", 3)
        f.z(f"younger {n} head 15° {zu}, closed smile", 3)
        ruhe(f, f"younger {n} head 15° {zu}, closed smile", F(5) - F(2) - 6)
        figs.append(fig(n, nr, a, f, "flashback, washed-out colours"))
    return {"hintergrund": hg(HG["HG3"], "flashback: the Old Rowan, one army beneath it, washed-out warm colours, wind"),
            "figuren": figs,
            "effekte": [eff("Wind", [("leaves and grass lean left", 6), ("leaves and grass upright", 6)] * 10)]}


@einst("005", 5)
def _005(nr=5):
    m = Folge()
    ruhe(m, "younger Max from behind, standing beside younger Cali, shoulders touching, hair in the wind", F(2),
         augen=False)
    m.z("younger Max turns his head 10° to the right toward Cali", 3)
    m.z("younger Max head turned 20° toward Cali, tusk tip visible", 3)
    ruhe(m, "younger Max from behind, head turned 20° toward Cali", F(5) - F(2) - 6, augen=False)
    c = Folge()
    ruhe(c, "younger Cali from behind beside Max, hood edge in the wind", F(2) + 6, augen=False)
    c.z("younger Cali turns his head 10° to the left toward Max", 3)
    c.z("younger Cali head turned 20° toward Max, cheek visible", 3)
    ruhe(c, "younger Cali from behind, head turned 20° toward Max", F(5) - F(2) - 12, augen=False)
    return {"hintergrund": hg(HG["HG2"], "flashback in the Hain, washed-out warm colours, wind"),
            "figuren": [fig("max", nr, "from behind", m, "flashback"), fig("cali", nr, "from behind", c, "flashback")],
            "effekte": [eff("Wind", [("grass leans left", 6), ("grass upright", 6)] * 10)]}


@einst("009", 4)
def _009(nr=9):
    m = Folge()
    m.z("extreme close-up of Max's eyes with orange war paint, eyes calm", 12)
    m.z("same, breathing in (brow up 1 px)", 12)
    m.z("Max's eyes harden: brows lower 10%", 3)
    m.z("Max's brows lower 20%, pupils narrow", 3)
    ruhe(m, "Max's eyes hard, brows lowered 20%, orange war paint", F(4) - 30)
    return {"hintergrund": hg("prozedural: dunkler Verlauf", "dark warm gradient, extreme close-up"),
            "figuren": [fig("max", nr, "extreme close-up of the eyes", m)], "effekte": []}


@einst("010", 4)
def _010(nr=10):
    return {"hintergrund": hg(HG["HG3"], "the Old Rowan as a dark silhouette against speed lines (HG12), title card"),
            "figuren": [], "effekte": [eff("Speedlines", [("radial speed lines set A", 4), ("set B", 4), ("set C", 4)] * 8)]}


@einst("012", 5)
def _012(nr=12):
    m = Folge()
    ruhe(m, "close-up of Max's belt from the front-side: six rowan berry bunches hanging, his hand resting on the "
            "buckle", F(5), augen=False, wind="Max's belt, the six bunches sway 2 px")
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen, {licht(nr)}; slow zoom on the belt"),
            "figuren": [fig("max", nr, "close-up of the belt", m, "exactly six bunches visible")], "effekte": []}


@einst("017", 5)
def _017(nr=17):
    p = Folge()
    ruhe(p, "Pip in profile facing right, looking up to the right (to Cali off-screen), mouth hidden behind the bottle "
            "he holds at his chin", F(5), seite="rechts")
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing, {licht(nr)}; medium close-up"),
            "figuren": [fig("pip", nr, "profile facing right", p, spricht=True)], "effekte": []}


@einst("018", 5)
def _018(nr=18):
    return standard_ruhe(nr, 5, "cali", "front, hood shadow over the lower face", CALI_VORN,
                         "HG2", "Hain clearing, medium close-up", spricht=True, bib="cali_vorn_kapuze")


@einst("019", 6)
def _019(nr=19):
    p = Folge()
    ruhe(p, "Pip in profile facing right, holding an orange bottle, looking at it", F(2), seite="rechts")
    for w in [10, 20, 30]:
        p.z(f"Pip lowers his gaze and head {w}° toward the bottles in his backpack, mouth hidden", 4)
    ruhe(p, "Pip head lowered 30°, sad, looking at the bottles, mouth hidden", F(6) - F(2) - 12)
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing, {licht(nr)}; medium close-up"),
            "figuren": [fig("pip", nr, "profile facing right", p, spricht=True)], "effekte": []}


@einst("020", 5)
def _020(nr=20):
    g = Folge()
    ruhe(g, "Grimm behind his big round wooden shield, only eyes, bear ears and top of head visible above the rim", F(2))
    g.z("Grimm's left bear ear twitches", 3)
    g.z("Grimm's ear back upright", 3)
    ruhe(g, "Grimm behind the shield, eyes calm", F(5) - F(2) - 6)
    return {"hintergrund": hg(HG["HG10"], f"Donnerfelsen, {licht(nr)}; medium shot"),
            "figuren": [fig("grimm", nr, "front, behind the shield", g, "mouth hidden by the shield", spricht=True)],
            "effekte": []}


@einst("021", 5)
def _021(nr=21):
    s = Folge()
    ruhe(s, SELIN_34, F(2), bib="selin_34_links")
    s.z("Selin's eyes slide further left", 3)
    s.z("Selin's scarf end lifts in the wind", 3)
    ruhe(s, "Selin looking left, scarf end lifted", F(5) - F(2) - 6)
    return {"hintergrund": hg(HG["HG10"], f"shadowed side of the Donnerfelsen, {licht(nr)}"),
            "figuren": [fig("selin", nr, "three-quarter facing left", s, spricht=True)], "effekte": []}


@einst("023", 6)
def _023(nr=23):
    return {"hintergrund": hg(HG["HG16"], "top-down view of dusty ground: a tree drawn in the dust, two arrows from the "
                                         "right; slow pan"),
            "figuren": [], "effekte": [eff("Staub", [("fine dust drifts", 12), ("dust drifts further", 12)] * 6)]}


@einst("024", 4)
def _024(nr=24):
    st = [(f"a stick tip draws the third arrow in the dust, line grown to {p}% (from the right to behind the tree)", 3)
          for p in (10, 25, 40, 55, 70, 85, 100)]
    return {"hintergrund": hg(HG["HG16"], "top-down dusty ground with the tree drawing and two arrows"),
            "figuren": [], "effekte": [eff("Stock und Linie", [("stick tip touches the ground at the right", 6)] + st +
                                           [("stick lifts off, line complete", F(4) - 27)])]}


@einst("026", 4)
def _026(nr=26):
    s = Folge()
    s.z("Selin three-quarter facing left, scarf to the nose, eyes calm", 12)
    for p in ["Selin nods: head down 10°", "head down 20°", "head back up 10°", "head level"]:
        s.z("Selin " + p, 3)
    s.z("Selin's orange eyes flare with light", 3)
    s.z("Selin's eyes glow brightest", 3)
    s.z("Selin's eyes glow fading", 3)
    ruhe(s, "Selin three-quarter facing left, eyes normal orange", F(4) - 33)
    return {"hintergrund": hg(HG["HG10"], f"shadowed rock, {licht(nr)}"),
            "figuren": [fig("selin", nr, "three-quarter facing left", s)], "effekte": []}


@einst("027a", 2)
def _027a(nr=27):
    return {"hintergrund": hg(HG["HG24"], "the Donnerfelsen ridge in a storm sky, a banner on a pole"),
            "figuren": [], "effekte": [eff("Blitze und Banner", [("lightning bolt A flashes over the ridge, banner snaps right", 2),
                                                                  ("bolt A fades, banner swings left", 2),
                                                                  ("dark, banner right", 4), ("lightning bolt B", 2),
                                                                  ("bolt B fades, banner left", 2), ("dark, banner right", 4),
                                                                  ("lightning bolt C", 2), ("bolt C fades", 2), ("dark", 28)])]}


@einst("030", 5)
def _030(nr=30):
    return standard_ruhe(nr, 5, "cali", "front, hood shadow over the lower face", CALI_VORN,
                         "HG2", "Hain clearing", spricht=True, bib="cali_vorn_kapuze")


@einst("031", 5)
def _031(nr=31):
    f = Folge()
    ruhe(f, "Fenja in profile facing left, arms crossed, mouth hidden behind her raised shoulder", F(2))
    f.z("Fenja's right ear twitches", 3)
    f.z("ear back", 3)
    ruhe(f, "Fenja in profile, arms crossed, sceptical", F(5) - F(2) - 6)
    return {"hintergrund": hg(HG["HG2"], f"Hain clearing, {licht(nr)}"),
            "figuren": [fig("fenja", nr, "profile facing left", f, spricht=True)], "effekte": []}


@einst("033", 2)
def _033(nr=33):
    return {"hintergrund": hg(HG["HG11"], "present-day housing estate behind a long hedge, desaturated reality look"),
            "figuren": [], "effekte": [eff_bewegt("Radfahrer-Helm", "a bicycle helmet (realistic, desaturated) seen above the "
                                                  "hedge line, moving right",
                                                  [(f"verschieben:{6 * i},{1 if i % 2 else 0}", 3) for i in range(16)])]}


@einst("034", 5)
def _034(nr=34):
    b = Folge()
    zyklus(b, gehen("Brökk with the black cauldron on his right shoulder, holding it with both hands", "to the right"), F(5), 3, bib="broekk_kessel_gehen_rechts")
    p = Folge()
    zyklus(p, gehen("Pip with his big backpack", "to the right", "(backpack bounces with each step)"), F(5), 3, bib="pip_gehen_rechts")
    return {"hintergrund": hg(HG["HG1"], f"Hain clearing, {licht(nr)}; both walk out of frame to the right, feet planted"),
            "figuren": [fig("broekk", nr, "profile facing right, walking", b, spricht=True),
                        fig("pip", nr, "profile facing right, walking", p)], "effekte": []}


@einst("035", 5)
def _035(nr=35):
    figs = []
    for n in ["grimm", "max", "toni", "selin"]:
        f = Folge()
        zyklus(f, gehen(("Brökk" if n == "broekk" else n.capitalize()), "to the left, seen from behind-left" if n == "max" else "to the left"), F(5), 3, bib=f"{n}_gehen_links" + kont(n, nr))
        figs.append(fig(n, nr, "from behind-left, walking" if n == "max" else "profile facing left, walking", f))
    return {"hintergrund": hg(HG["HG10"], f"foot of the Donnerfelsen, {licht(nr)}; the four set off to the left"),
            "figuren": figs, "effekte": []}


@einst("036", 4)
def _036(nr=36):
    f = Folge()
    for _ in range(4):
        for p, h in [("Fenja antic in tall grass, crouched, facing right", 3), ("Fenja leaps out of the grass up-right", 2),
                     ("Fenja apex above the grass tips, tail streaming", 3), ("Fenja descends into the grass", 2),
                     ("Fenja lands, knees bent, grass parts", 2), ]:
            f.z(p, h)
    ruhe(f, "Fenja crouched in the grass, ready for the next leap", F(4) - 48)
    return {"hintergrund": hg(HG["HG9"], f"tall grass of the no-man's-land, {licht(nr)}; pan right following Fenja"),
            "figuren": [fig("fenja", nr, "profile facing right, leaping", f)], "effekte": []}


@einst("037", 5)
def _037(nr=37):
    p = Folge()
    zyklus(p, rennen("Pip", "to the right", "(backpack bounces up on the down beat, bottles clink)"), F(5), 2, bib="pip_rennen_rechts")
    return {"hintergrund": hg(HG["HG9"], f"tall grass, {licht(nr)}; pan following Pip"),
            "figuren": [fig("pip", nr, "profile facing right, running", p, "mouth hidden behind his raised arm when calling",
                            spricht=True)], "effekte": []}


@einst("038", 5)
def _038(nr=38):
    figs = []
    for n in ["cali", "fenja", "broekk", "pip"]:
        f = Folge()
        zyklus(f, gehen(("Brökk" if n == "broekk" else n.capitalize()), "to the right"), F(5), 3, bib=f"{n}_gehen_rechts" + kont(n, nr))
        figs.append(fig(n, nr, "profile facing right, walking", f))
    return {"hintergrund": hg(HG["HG5"], f"the Old Rowan trunk, {licht(nr)}; the Wacht arrives from the left"),
            "figuren": figs, "effekte": []}


@einst("039", 5)
def _039(nr=39):
    c = Folge()
    ruhe(c, "close-up of Cali's open hand with one rowan berry, the berry pouch at his hip behind it shows more berries",
         F(5), augen=False, wind="Cali's hand, fingers relax 1 px")
    return {"hintergrund": hg(HG["HG6"], f"roots of the Old Rowan, {licht(nr)}; slow zoom"),
            "figuren": [fig("cali", nr, "close-up of his hand", c)], "effekte": []}


@einst("040", 5)
def _040(nr=40):
    b = Folge()
    b.z("Brökk standing with the cauldron on his shoulder at the roots, three-quarter facing left", 9)
    for p, h in [("Brökk lifts the cauldron off his shoulder, elbows bent", 3), ("cauldron at chest height", 3),
                 ("Brökk bends his knees, cauldron lowering", 3), ("cauldron touches the ground between the roots", 3),
                 ("Brökk lets go, straightens 50%", 3), ("Brökk upright, hands on hips", 3)]:
        b.z(p, h)
    ruhe(b, "Brökk standing beside the cauldron between the roots, hands on hips, mouth hidden by his beard", F(5) - 27)
    return {"hintergrund": hg(HG["HG6"], f"roots of the Old Rowan, {licht(nr)}"),
            "figuren": [fig("broekk", nr, "three-quarter facing left", b, spricht=True)], "effekte": []}


@einst("042", 4)
def _042(nr=42):
    return standard_ruhe(nr, 4, "fenja", "profile facing right",
                         "Fenja in profile facing right, closed-mouth grin, ears pricked, hand on hip",
                         "HG6", "roots of the Old Rowan", spricht=True)


@einst("043", 5)
def _043(nr=43):
    figs = []
    for n in ["grimm", "max", "toni", "selin"]:
        f = Folge()
        zyklus(f, gehen(("Brökk" if n == "broekk" else n.capitalize()), "to the left, seen from behind-left" if n == "max" else "to the left"), F(2), 3, bib=f"{n}_gehen_links" + kont(n, nr))
        ruhe(f, f"{n.capitalize()} stops and stands at the meadow edge", F(5) - F(2))
        figs.append(fig(n, nr, "small in the distance", f))
    return {"hintergrund": hg(HG["HG7"], f"high wide shot of the meadow, {licht(nr)}; the four (still FOUR) stop at the "
                                        "meadow edge"), "figuren": figs, "effekte": []}


@einst("044", 6)
def _044(nr=44):
    figs = []
    for n in ["grimm", "max", "toni"]:
        f = Folge()
        zyklus(f, gehen(("Brökk" if n == "broekk" else n.capitalize()), "to the left, seen from behind-left" if n == "max" else "to the left"), F(6), 3, bib=f"{n}_gehen_links" + kont(n, nr))
        figs.append(fig(n, nr, "profile facing left, walking" if n != "max" else "from behind-left, walking", f))
    return {"hintergrund": hg(HG["HG8"], f"the ditch in the no-man's-land, {licht(nr)}; only THREE cross (no Selin)"),
            "figuren": figs, "effekte": []}


@einst("044a", 3)
def _044a(nr=44):
    g = Folge()
    zyklus(g, gehen("Grimm wading through rushing water with his round shield held in front, splitting the water",
                    "to the left"), F(3), 3)
    m = Folge()
    ruhe(m, "Max from behind standing on a stepping stone, waiting", F(3), augen=False)
    t = Folge()
    ruhe(t, "Toni on a stepping stone, crouched, waiting, ears up", F(3))
    return {"hintergrund": hg(HG["HG22"], f"the ditch as a rushing stream with stepping stones, {licht(nr)}"),
            "figuren": [fig("grimm", nr, "profile facing left", g), fig("max", nr, "from behind", m),
                        fig("toni", nr, "three-quarter facing left", t)],
            "effekte": [eff("Gischt", [("spray around Grimm's shield, set A", 2), ("set B", 2), ("set C", 2)] * 12)]}


@einst("044b", 2)
def _044b(nr=44):
    t = Folge()
    for _ in range(2):
        for p, h in [("Toni crouches on a stone, antic", 3), ("Toni leaps left", 2), ("Toni mid-air over the water", 3),
                     ("Toni lands on the next stone, knees bent", 2), ("Toni settles", 2)]:
            t.z(p, h)
    t.z("Toni crouched on a stone", F(2) - 24)
    return {"hintergrund": hg(HG["HG22"], f"rushing stream with stepping stones, {licht(nr)}"),
            "figuren": [fig("toni", nr, "profile facing left, hopping", t)],
            "effekte": [eff("Spritzer", [("splash at the landing stone", 2), ("splash spreads", 2), ("splash falls", 2),
                                         ("no splash", 6)] * 4)]}


@einst("046", 4)
def _046(nr=46):
    return standard_ruhe(nr, 4, "cali", "front, hood shadow", CALI_VORN,
                         "HG6", "roots of the Old Rowan", spricht=True, bib="cali_vorn_kapuze")


@einst("047", 4)
def _047(nr=47):
    c = Folge()
    c.z("extreme close-up of Cali's eye, pupil wide", 24)
    for p in [80, 60, 40, 30]:
        c.z(f"Cali's pupil contracts to {p}% of its size", 2)
    ruhe(c, "Cali's eye, pupil contracted to 30%, focused", F(4) - 32)
    return {"hintergrund": hg(HG["HG12"], "focus gradient with speed lines"),
            "figuren": [fig("cali", nr, "extreme close-up of one eye", c, "NO scar")],
            "effekte": [eff("Ziiing-Glanz", [("no effect", 24), ("glint streak across the eye", 2), ("glint fades", 2),
                                              ("no effect", F(4) - 28)])]}


@einst("049", 5)
def _049(nr=49):
    return {"hintergrund": hg(HG["HG12"], "speed-line background, the meadow blurred below"),
            "figuren": [], "effekte": [eff_bewegt("Leuchtspur", "glowing orange berry with a short light streak behind it, "
                                                  "flying to the right",
                                                  [(f"verschieben:{5 * i},0", 2) for i in range(20)],
                                                  nachher=[("streak tail fading at the right edge", 4),
                                                           ("no effect", F(5) - 44)])]}


@einst("050", 4)
def _050(nr=50):
    g = Folge()
    ruhe(g, "Grimm crouched behind his round shield, facing left", F(1))
    g.z("berry hits the shield: Grimm jolts back 2 cm, ears flatten", 2)
    g.z("Grimm recovers, ears up", 3)
    ruhe(g, "Grimm crouched behind the shield", F(4) - F(1) - 5)
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}"),
            "figuren": [fig("grimm", nr, "three-quarter facing left behind the shield", g)],
            "effekte": [eff("Abprall und Spritzer", [("no effect", 24), ("berry bursts on the shield rim", 2),
                                                      ("orange splash spreads", 2), ("droplets fall", 3),
                                                      ("no effect", F(4) - 31)])]}


@einst("050a", 2)
def _050a(nr=50):
    g = Folge()
    for p, h in [("Grimm braced behind the shield", 6), ("Grimm slides back, feet dragging", 2),
                 ("Grimm slides further, two furrows in the ground", 2), ("Grimm stops, knees bent", 3),
                 ("Grimm settles", 3)]:
        g.z(p, h)
    g.z("Grimm braced, furrows in front of his feet", F(2) - 16)
    return {"hintergrund": hg(HG["HG12"], "speed lines"), "figuren": [fig("grimm", nr, "profile facing left", g)],
            "effekte": [eff("Erdbrocken", [("clods fly from the furrows", 2), ("clods fall", 2), ("no effect", F(2) - 4)])]}


@einst("051", 5)
def _051(nr=51):
    m = Folge()
    m.z("only the shield visible, Max hidden behind it", 9)
    m.z("Max peeks out from behind the shield edge: top of head and one eye", 3)
    m.z("Max peeks further: both eyes, nose; mouth hidden behind the shield rim", 3)
    ruhe(m, MAX_LUGEN, F(5) - 15, bib="max_schild_lugen" + kont("max", nr))
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}"),
            "figuren": [fig("grimm", nr, "front, crouched behind his shield", grimm_schild(F(5))),
                        fig("max", nr, "front, peeking from behind the shield", m, spricht=True)], "effekte": []}


def grimm_schild(frames):
    g = Folge()
    ruhe(g, "Grimm crouched behind his big round wooden shield held in front, bear ears and eyes above the rim, Max "
            "beside him behind the shield edge", frames, bib="grimm_schild_hockend")
    return g


@einst("052", 4)
def _052(nr=52):
    d = standard_ruhe(nr, 4, "max", "front, peeking from behind the shield", MAX_LUGEN, "HG8",
                      "meadow by the ditch", bib="max_schild_lugen")
    d["figuren"].insert(0, fig("grimm", nr, "front, crouched behind his shield", grimm_schild(F(4))))
    return d


@einst("054", 5)
def _054(nr=54):
    return {"hintergrund": hg(HG["HG12"], "speed-line tunnel toward camera"),
            "figuren": [], "effekte": [eff_bewegt("Büschel rotiert", "Max's rowan berry bunch (NO fuse), tied stems, seen "
                                                  "from the side, small in the centre",
                                                  [(f"drehen:{(45 * i) % 360}|skalieren:{1 + 0.08 * i:.2f}", 2)
                                                   for i in range(56)] + [("drehen:0|skalieren:5.60", 8)])]}


@einst("055", 5)
def _055(nr=55):
    return {"hintergrund": hg(HG["HG5"], f"the Old Rowan trunk, {licht(nr)}; camera shake"),
            "figuren": [], "effekte": [eff("Explosion", [("white flash", 2), ("fireball small", 2), ("fireball big", 2),
                                                          ("fireball biggest, berry juice spray", 2), ("smoke ring", 3),
                                                          ("smoke expanding", 3), ("smoke thinning", 3), ("smoke wisps", 3),
                                                          ("no effect", F(5) - 20)]),
                                       eff("Blätterregen", [("pinnate rowan leaves falling, set A", 3),
                                                             ("set B", 3), ("set C", 3), ("set D", 3), ("set E", 3),
                                                             ("set F", 3)] * 6 + [("set A", F(5) - 108)])]}


@einst("055a", 3)
def _055a(nr=55):
    return {"hintergrund": hg(HG["HG7"], "top-down view of tall grass; zoom out"),
            "figuren": [], "effekte": [eff("Druckwelle", [(f"ring shockwave radius {r}%, grass flattened inside", 2)
                                                          for r in range(10, 90, 10)] + [("grass flattened, ring gone", F(3) - 16)])]}


@einst("056", 4)
def _056(nr=56):
    f = Folge()
    for p, h in [("Fenja crouched in the smoke", 6), ("Fenja leaps out up-right, untouched", 2),
                 ("Fenja apex, arms out", 3), ("Fenja descends", 2), ("Fenja lands, knees bent", 2),
                 ("Fenja settles, mouth hidden behind her raised arm", 3)]:
        f.z(p, h)
    ruhe(f, "Fenja standing, arm raised, mouth hidden, cheeky", F(4) - 18)
    return {"hintergrund": hg(HG["HG5"], f"trunk area with fading smoke, {licht(nr)}"),
            "figuren": [fig("fenja", nr, "profile facing right", f, spricht=True)], "effekte": []}


@einst("057", 5)
def _057(nr=57):
    return standard_ruhe(nr, 5, "pip", "side view, lying flat on his belly under the backpack",
                         "Pip lying flat on his belly, head to the right, face down (mouth hidden), backpack on top of "
                         "him; belly, knees and cheek on one ground line; orange bottle next to his head",
                         "HG6", "roots of the Old Rowan", spricht=True)


@einst("058", 5)
def _058(nr=58):
    b = Folge()
    ruhe(b, "Brökk looking down at his apron, holding the hem out with both hands, orange splashes on it", F(5))
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"),
            "figuren": [fig("broekk", nr, "three-quarter facing left", b, "mouth hidden by his beard", spricht=True)],
            "effekte": []}


@einst("059", 4)
def _059(nr=59):
    t = Folge()
    zyklus(t, rennen("Toni crouched low", "to the left on the slope"), F(4), 2, bib="toni_rennen_geduckt_links_brille_sauber")
    return {"hintergrund": hg(HG["HG9"], f"grassy slope, {licht(nr)}; pan following Toni"),
            "figuren": [fig("toni", nr, "profile facing left, running crouched", t)], "effekte": []}


@einst("059a", 3)
def _059a(nr=59):
    t = Folge()
    t.z("Toni running LEFT onto the scree, a loose piece of bark lying on the stones just ahead of him", 6)
    t.z("Toni jumps onto the bark, both feet landing on it", 4)
    zyklus(t, ["Toni surfing on a piece of bark down the scree, knees bent, arms out for balance, leaning back",
               "Toni surfing, left arm higher, body tilting right",
               "Toni surfing, arms level, crouching deeper",
               "Toni surfing, right arm higher, body tilting left"], F(3) - 10, 2)
    return {"hintergrund": hg(HG["HG23"], f"the slope as a scree field, {licht(nr)}"),
            "figuren": [fig("toni", nr, "profile facing left, surfing", t)],
            "effekte": [eff("Geröll", [("pebbles sliding, set A", 2), ("set B", 2), ("set C", 2)] * 12)]}


@einst("060", 4)
def _060(nr=60):
    f = Folge()
    f.z("Fenja three-quarter facing right, alert", 9)
    for p, h in [("Fenja antic: draws her arm back", 3), ("Fenja points right, arm straight", 2),
                 ("Fenja overshoot", 2), ("Fenja pointing right, mouth hidden behind her shoulder", 3)]:
        f.z(p, h, "rechts")
    ruhe(f, "Fenja pointing right, mouth hidden", F(4) - 19, seite="rechts")
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"),
            "figuren": [fig("fenja", nr, "three-quarter facing right", f, spricht=True)], "effekte": []}


@einst("060a", 2)
def _060a(nr=60):
    c = Folge()
    for p in ["Cali's eyes look left", "eyes moving to centre", "eyes moving right", "eyes far right, following"]:
        c.z("extreme close-up, " + p, 3)
    c.z("extreme close-up, eyes far right", F(2) - 12)
    return {"hintergrund": hg(HG["HG12"], "focus gradient"),
            "figuren": [fig("cali", nr, "extreme close-up of the eyes", c, "NO scar")], "effekte": []}


@einst("061a", 2)
def _061a(nr=61):
    return {"hintergrund": hg(HG["HG23"], "scree slope with sliding stones"),
            "figuren": [], "effekte": [eff_bewegt("Leuchtspur", "glowing orange berry with a short light streak, flying left",
                                                  [(f"verschieben:{-10 * i},0", 2) for i in range(10)],
                                                  nachher=[("streak tail fading", F(2) - 20)])]}


@einst("063", 5)
def _063(nr=63):
    return standard_ruhe(nr, 5, "toni", "front, sitting", "Toni sitting on the slope, goggles smeared orange, forearm "
                         "in front of his mouth, tears in his eyes", "HG9", "grassy slope", spricht=True)


@einst("064", 5)
def _064(nr=64):
    p = Folge()
    ruhe(p, "Pip in profile facing right peeking over the roots, mouth hidden behind a root", F(5))
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"),
            "figuren": [fig("pip", nr, "profile facing right", p, spricht=True)], "effekte": []}


@einst("065", 5)
def _065(nr=65):
    return standard_ruhe(nr, 5, "broekk", "three-quarter facing left", BROEKK_ARME, "HG6", "roots", spricht=True,
                         bib="broekk_arme_verschraenkt")


@einst("066", 4)
def _066(nr=66):
    p = Folge()
    p.z("Pip in profile facing right, looking ahead", 9)
    for w in [10, 20, 30]:
        p.z(f"Pip lowers his gaze {w}°, the bottles in his backpack shift (clink)", 3)
    ruhe(p, "Pip head lowered 30°, sad", F(4) - 18)
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"), "figuren": [fig("pip", nr, "profile facing right", p)],
            "effekte": []}


@einst("067", 5)
def _067(nr=67):
    g = Folge()
    for p, h in [("Grimm kneels beside sitting Toni, arms reaching", 9), ("Grimm grips Toni under the arms", 3),
                 ("Grimm lifts Toni, standing up halfway", 3), ("Grimm swings Toni onto his left shoulder", 3),
                 ("Toni belly-down on Grimm's shoulder, Grimm's arm around Toni's thighs", 3),
                 ("Grimm stands upright with Toni on his shoulder", 3)]:
        g.z(p, h)
    ruhe(g, "Grimm standing with Toni over his left shoulder, arm around Toni's thighs, mouth hidden behind Toni's legs",
         F(5) - 24)
    t = Folge()
    for p, h in [("Toni sitting on the ground, legs splayed, goggles smeared orange, head lowered, dazed", 9),
                 ("Toni sitting, lifted slightly by Grimm's hands under his arms", 3),
                 ("Toni lifted off the ground, legs dangling", 3),
                 ("Toni swung through the air onto Grimm's left shoulder, body horizontal", 3),
                 ("Toni lying belly-down over Grimm's shoulder, head and arms hanging down Grimm's back", 3),
                 ("Toni hanging over Grimm's shoulder, legs in front held by Grimm's arm", 3)]:
        t.z(p, h)
    ruhe(t, "Toni lying belly-down over Grimm's left shoulder, head and arms hanging limp down Grimm's back, goggles "
            "smeared, mouth hidden", F(5) - 24)
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}"),
            "figuren": [fig("grimm", nr, "three-quarter facing right", g, spricht=True),
                        fig("toni", nr, "sitting, then carried over Grimm's shoulder", t)],
            "effekte": []}


@einst("069", 5)
def _069(nr=69):
    c = Folge()
    ruhe(c, CALI_SCHULTER, F(5), augen=False, wind=CALI_SCHULTER + " — hood edge and robe fold lift 2 px in the wind",
         bib="cali_schulter_hinten" + kont("cali", nr))
    m = Folge()
    ruhe(m, "Max small in the background stepping forward with arms open, unprotected, head tilted down (mouth not "
            "readable at this size)", F(5))
    return {"hintergrund": hg(HG["HG8"], f"meadow, {licht(nr)}; over Cali's shoulder, Max small in the distance"),
            "figuren": [fig("cali", nr, "from behind, over the shoulder", c),
                        fig("max", nr, "front, small in the background", m, spricht=True)], "effekte": []}


@einst("071", 4)
def _071(nr=71):
    c = Folge()
    for i in range(16):
        c.z("close-up of Cali's hand clutching a berry, trembling " + ("left 1 px" if i % 2 else "right 1 px"), 6)
    return {"hintergrund": hg("prozedural: dunkler Verlauf", "dark warm gradient, heartbeat pulse"),
            "figuren": [fig("cali", nr, "close-up of his hand", c)], "effekte": []}


@einst("073", 4)
def _073(nr=73):
    c = Folge()
    ruhe(c, "extreme close-up of Cali's eyes, brows raised in doubt, eyes wet", F(4))
    return {"hintergrund": hg("prozedural: dunkler Verlauf", "dark warm gradient"),
            "figuren": [fig("cali", nr, "extreme close-up of the eyes", c, "NO scar")], "effekte": []}


@einst("074", 5)
def _074(nr=74):
    m = Folge()
    for p, h, sd in [("Max in three-quarter view from the front, facing left, berry bunch in his right hand at hip, "
                      "closed-mouth grin", 9, "links"),
                     ("Max wind-up 1: weight shifts to the back foot, right arm swings back to 45°, grin", 3, "rechts"),
                     ("Max wind-up 2: arm back at shoulder height, torso twisted away 25°", 3, "rechts"),
                     ("Max wind-up 3: arm fully back, elbow 100°, bunch behind his head, front knee raised", 3, "rechts"),
                     ("Max antic hold: as wind-up 3, eyes narrowed, grin", 3, "rechts"),
                     ("Max throw: front foot plants, hips rotate left, elbow leads at head height; the raised arm "
                      "covers his mouth", 2, None),
                     ("Max release: arm extended forward-left, bunch (NO fuse) leaving the fingers", 2, "links"),
                     ("Max smear: throwing arm as a blurred arc, speed lines", 2, "links"),
                     ("Max follow-through 1: arm swings down across his body, back foot rises", 3, None),
                     ("Max follow-through 2: arm low across the body, torso bent forward 20°", 3, None),
                     ("Max recovers upright, arms at his sides, closed-mouth grin", 3, None)]:
        m.z(p, h, sd)
    ruhe(m, "Max in three-quarter view facing left, upright after the throw, closed-mouth grin", F(5) - 36)
    return {"hintergrund": hg(HG["HG8"], f"meadow by the ditch, {licht(nr)}; full body, space to the left for the throw"),
            "figuren": [fig("max", nr, "three-quarter from the front, facing left", m,
                            "4 bunches stay on the belt throughout, the 5th is the one in his hand, thrown here",
                            spricht=True)],
            "effekte": []}


@einst("075", 4)
def _075(nr=75):
    c = Folge()
    for p, h in [("Cali standing, eyes wide", 6), ("Cali antic crouch", 3), ("Cali dives sideways to the right, away from the blast on the left", 2),
                 ("Cali mid-air horizontal", 3), ("Cali lands on his shoulder", 2), ("Cali rolls", 3),
                 ("Cali comes up on one knee", 3)]:
        c.z(p, h)
    ruhe(c, "Cali on one knee, shielding his head with his arm", F(4) - 22)
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"),
            "figuren": [fig("cali", nr, "profile facing right, diving right", c)],
            "effekte": [eff("Explosion", [("no effect", 9), ("flash", 2), ("fireball", 2), ("fireball big", 2),
                                          ("smoke", 3), ("smoke thinning", 3), ("no effect", F(4) - 21)])]}


@einst("075a", 3)
def _075a(nr=75):
    c = Folge()
    for p, h in [("Cali lifted off his feet by the blast, body horizontal", 4), ("Cali in the air, robe flaring", 4),
                 ("Cali hits the ground, shoulder first", 3), ("Cali rolls over his back", 4), ("Cali rolls to a crouch", 4),
                 ("Cali comes up on one knee", 4)]:
        c.z(p, h)
    ruhe(c, "Cali on one knee, head up, breathing hard", F(3) - 23)
    return {"hintergrund": hg(HG["HG12"], "slow motion, speed lines"),
            "figuren": [fig("cali", nr, "profile facing right", c)], "effekte": []}


@einst("079", 5)
def _079(nr=79):
    c = Folge()
    c.z(CALI_KNIEND, 9, bib="cali_kniend_hinten" + kont("cali", nr))
    for p in ["Cali lifts his head", "Cali pushes up from the knee", "Cali rising halfway", "Cali standing, slight overshoot",
              "Cali settles, standing", "Cali turns his head right toward the Donnersippe"]:
        c.z(p, 3)
    ruhe(c, "Cali standing from behind-right, looking right after the Donnersippe, mouth not visible", F(5) - 27,
         augen=False)
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"),
            "figuren": [fig("cali", nr, "from behind-right", c, spricht=True)], "effekte": []}


@einst("080", 4)
def _080(nr=80):
    return standard_ruhe(nr, 4, "broekk", "three-quarter facing left", BROEKK_ARME, "HG6", "roots",
                         bib="broekk_arme_verschraenkt")


@einst("081", 5)
def _081(nr=81):
    p = Folge()
    ruhe(p, "Pip sitting at the roots, hugging his knees, looking to the right", F(2))
    p.z("Pip turns his head 10° further right", 3)
    p.z("Pip's head 20° right, gazing into the distance", 3)
    ruhe(p, "Pip sitting, gazing right into the distance", F(5) - F(2) - 6)
    return {"hintergrund": hg(HG["HG6"], f"roots, {licht(nr)}"), "figuren": [fig("pip", nr, "three-quarter facing right", p)],
            "effekte": []}


@einst("082", 5)
def _082(nr=82):
    return standard_ruhe(nr, 5, "toni", "three-quarter facing left, sitting",
                         "Toni sitting against a drum barrel, goggles smeared orange, chin on his knees (mouth hidden)",
                         "HG10", "Donnerfelsen camp", spricht=True)


@einst("084", 5)
def _084(nr=84):
    figs = []
    for n in ["cali", "fenja", "broekk", "pip"]:
        f = Folge()
        ruhe(f, f"{("Brökk" if n == "broekk" else n.capitalize())} standing calmly at the trunk", F(5))
        figs.append(fig(n, nr, "three-quarter", f))
    return {"hintergrund": hg(HG["HG5"], f"the Old Rowan trunk, {licht(nr)}"), "figuren": figs, "effekte": []}


@einst("085", 6)
def _085(nr=85):
    s = Folge()
    ruhe(s, "Selin hidden in the crown, eyes closed, only a dark shape among leaves", F(4), augen=False,
         wind="Selin hidden in the crown, leaves around her stir in the wind")
    s.z("Selin's eyes half open", 3)
    s.z("Selin's orange eyes fully open", 3)
    ruhe(s, "Selin's orange eyes open in the leaves", F(6) - F(4) - 6)
    return {"hintergrund": hg(HG["HG4"], "camera tilts up into the crown of the Old Rowan, evening gold"),
            "figuren": [fig("selin", nr, "front, hidden in leaves", s)], "effekte": []}


@einst("086", 4)
def _086(nr=86):
    return standard_ruhe(nr, 4, "selin", "extreme close-up of the eyes",
                         "extreme close-up of Selin's glowing orange eyes, scarf below", "HG12", "dark focus gradient")


# ---------------------------------------------------------------- Prüfen und schreiben
REIHENFOLGE = (["011", "013", "014", "028", "029", "045", "048", "061", "062", "078", "083"] +
               ["006", "007", "008", "015", "016", "022", "025", "027", "032", "041", "068", "070", "072", "076", "077"])


def pruefe(nr, dauer, d):
    soll = dauer * FPS
    fehler = []
    for f in d["figuren"] + d["effekte"]:
        s = sum(e["halten"] for e in f["folge"])
        if s != soll:
            fehler.append(f"{f['name']}: Summe {s} ≠ {soll}")
        if f in d["effekte"]:
            continue  # Effektebenen: leere/ruhende Effektphasen dürfen lang stehen (Figuren tragen die Nebenbewegung)
        for e in f["folge"]:
            if e["halten"] > MAX_HALT:
                fehler.append(f"{f['name']} {e['id']}: halten {e['halten']} > {MAX_HALT}")
            if e["halten"] < 1:
                fehler.append(f"{f['name']} {e['id']}: halten {e['halten']}")
    return fehler


def main(auswahl):
    os.makedirs(AUS, exist_ok=True)
    alle_fehler = {}
    for nr, (dauer, fn) in E.items():
        if auswahl and nr not in auswahl:
            continue
        d = fn()
        aus = {"nr": nr, "dauer_s": dauer}
        aus.update(d)
        fe = pruefe(nr, dauer, aus)
        if fe:
            alle_fehler[nr] = fe
            continue
        with open(os.path.join(AUS, f"e{nr}.json"), "w", encoding="utf-8") as fh:
            json.dump(aus, fh, ensure_ascii=False, indent=1)
    for k, v in alle_fehler.items():
        print("FEHLER", k, v)
    print("geschrieben:", len([n for n in E if (not auswahl or n in auswahl) and n not in alle_fehler]))


if __name__ == "__main__":
    main(set(sys.argv[1:]))
