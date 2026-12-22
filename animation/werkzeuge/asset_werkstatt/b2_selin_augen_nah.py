"""Asset B2: Selins Augenpartie für die Großaufnahme (Einst. 86, auch 85-Ende, 26 nah), neu gezeichnet.

Nicht hochskaliert: Vektorzeichnung mit 2-facher Überabtastung (kantengeglättet, keine 1-px-Treppen) in
2400×1350 (überdeckt 1920×1080 auch bei leichtem Zoom). Proportionen und Ausdruck nach selin.jpg:
mandelförmige, schmale Augen mit dicker Oberlidlinie, scharf gewinkelte Brauen, weißes Haar fällt in
spitzen Strähnen über Stirn und Schläfen, lila Haut (Ton aus selin_ansicht1_v9), Iris #E8892A mit
Schattenstufe #A85A18 unter dem Lid, dunkle Pupille, Glanzpunkt.

Ausgaben unter assets/korrigiert/:
  selin_augen_nah_v9.png              Bild (deckend)
  selin_augen_nah_v9_iris_leuchten.png Leuchtebene (Iris in #FFC46E, Alpha = Iris, 1,5 px weich)
  selin_augen_nah_v9_iris_maske.png    Maske (weiß, Alpha = Iris)
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/b2_selin_augen_nah.py
"""
import math
import os

import cv2
import numpy as np
from PIL import Image

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, bezier, speichere

W, H = 2400, 1350
IRIS = (0xE8, 0x89, 0x2A)
IRIS_SCH = (0xA8, 0x5A, 0x18)
IRIS_HELL = (0xF6, 0xB0, 0x5C)
PUPILLE = (66, 30, 14)
GLANZ = (255, 252, 246)
WEISS = (246, 242, 240)
WEISS_SCH = (206, 196, 214)
HAAR, HAAR_SCH, HAAR_TIEF = (242, 240, 238), (204, 198, 212), (168, 160, 180)
LIDLINIE = (40, 26, 34)


def haut_ton():
    from gemeinsam import lade
    s = lade(os.path.join(KORR, "selin_ansicht1_v9.png"))
    hsv = cv2.cvtColor(s[..., :3], cv2.COLOR_RGB2HSV)
    m = (hsv[..., 0] > 118) & (hsv[..., 0] < 168) & (hsv[..., 1] > 20) & (hsv[..., 2] > 90) & (s[..., 3] > 0)
    m[:200] = False
    m[400:] = False
    hell = np.median(s[..., :3][m], 0)
    return tuple(int(v) for v in hell), tuple(int(v) for v in hell * np.array([0.78, 0.74, 0.82]))


def _form(cx, cy, s):
    def P(x, y):
        return (cx + s * x, cy + y)
    oben = bezier(P(-260, 40), P(-160, -150), P(120, -175), P(280, -70), n=48)
    unten = bezier(P(280, -70), P(220, 90), P(-60, 135), P(-260, 40), n=48)
    return P, oben, unten


def auge(cx, cy, s, iris_ges):
    """Ein Auge als drei Ebenen (Weiß, Iris – an der Augenform beschnitten –, Linien).
    s=+1: äußerer Winkel rechts im Bild, s=-1: links."""
    P, oben, unten = _form(cx, cy, s)
    form = oben + unten[1:]
    Lw = Leinwand(W, H)
    Lw.poly(form, WEISS)
    Lw.poly(oben + bezier(P(280, -70), P(120, -60), P(-140, -50), P(-260, 40), n=30)[1:], WEISS_SCH)
    Li = Leinwand(W, H)
    ic = P(14, 6)
    r = 138
    Li.ellipse(ic[0], ic[1], r, r * 1.04, IRIS)
    Li.ellipse(ic[0], ic[1] + 52, r * 0.86, r * 0.62, IRIS_HELL)
    Li.ellipse(ic[0], ic[1] + 52, r * 0.70, r * 0.48, IRIS)
    # Schattenstufe unter dem Oberlid: nur innerhalb der Iris (Kreissegment oben)
    grenze_y = ic[1] - 34
    seg = [(ic[0] + r * math.cos(t), ic[1] + r * 1.04 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 60)]
    seg = [(x, min(y, grenze_y)) for x, y in seg]
    Li.poly(seg, IRIS_SCH)
    for k in range(12):
        a_ = math.radians(25 + k * 11.5)
        Li.linie([(ic[0] + math.cos(a_) * 66, ic[1] + math.sin(a_) * 68),
                  (ic[0] + math.cos(a_) * 118, ic[1] + math.sin(a_) * 122)], IRIS_SCH, 2.4)
    Li.ellipse(ic[0], ic[1] + 4, 50, 68, PUPILLE)
    Li.ellipse(ic[0], ic[1], r, r * 1.04, None, IRIS_SCH, 6)
    Li.ellipse(ic[0] - s * 56, ic[1] - 44, 32, 27, GLANZ)
    Li.ellipse(ic[0] + s * 50, ic[1] + 52, 12, 10, GLANZ)
    w_ = Lw.ergebnis()
    i_ = Li.ergebnis()
    fm = np.zeros((H * 2, W * 2), np.uint8)
    cv2.fillPoly(fm, [np.int32([(x * 2, y * 2) for x, y in form])], 255)
    fm = cv2.resize(fm, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    i_[..., 3] = (i_[..., 3] * fm).astype(np.uint8)
    iris_ges |= i_[..., 3] > 127
    Ll = Leinwand(W, H)
    Ll.linie(oben, LIDLINIE, 17)
    Ll.poly([P(205, -100), P(318, -122), P(275, -58)], LIDLINIE)  # Wimpernflügel
    Ll.linie(bezier(P(250, -44), P(170, 78), P(-40, 122), P(-190, 70), n=30), LIDLINIE, 5)
    Ll.linie(bezier(P(-260, 40), P(-272, 30), P(-280, 18), n=6), LIDLINIE, 6)
    Ll.linie(bezier(P(-180, -150), P(-20, -205), P(160, -205), P(262, -132), n=30), (118, 90, 124), 5)
    braue = bezier(P(-235, -210), P(-120, -232), P(70, -292), P(262, -318), n=30)
    braue_u = bezier(P(262, -292), P(70, -264), P(-120, -206), P(-235, -190), n=30)
    Ll.poly(braue + braue_u, LIDLINIE)
    return [w_, i_, Ll.ergebnis()]


def lege(unten_, oben_):
    a = oben_[..., 3:4].astype(np.float32) / 255
    out = unten_.copy()
    out[..., :3] = (unten_[..., :3] * (1 - a) + oben_[..., :3] * a).astype(np.uint8)
    out[..., 3] = np.maximum(unten_[..., 3], oben_[..., 3])
    return out


def haar(L, rng):
    """Weiße Strähnen: wenige große, überlappende Pony-Strähnen unterschiedlicher Länge, Schläfensträhnen."""
    def straehne(x0, y0, breite, laenge, neig):
        spitze = (x0 + neig, y0 + laenge)
        links = bezier((x0 - breite / 2, y0), (x0 - breite * 0.35 + neig * 0.3, y0 + laenge * 0.55), spitze, n=18)
        rechts = bezier(spitze, (x0 + breite * 0.35 + neig * 0.3, y0 + laenge * 0.55), (x0 + breite / 2, y0), n=18)
        L.poly(links + rechts[1:] + [(x0 + breite / 2, y0 - 300), (x0 - breite / 2, y0 - 300)], HAAR)
        mitte = bezier((x0 + breite * 0.12, y0), (x0 + breite * 0.1 + neig * 0.4, y0 + laenge * 0.55), spitze, n=12)
        L.poly(mitte + rechts[1:] + [(x0 + breite / 2, y0 - 300), (x0 + breite * 0.12, y0 - 300)], HAAR_SCH)
        L.linie(links + rechts[1:], TUSCHE, 5)
    # hinten liegende Strähnen zuerst, vordere darüber (Überlappung statt Kamm)
    for x0, br, la, ne in ((150, 380, 420, 60), (2250, 380, 430, -60), (620, 360, 330, 40), (1780, 360, 320, -40),
                           (1200, 300, 470, -20), (380, 320, 260, 30), (2020, 320, 250, -30), (900, 300, 280, 25),
                           (1500, 300, 300, -15), (1060, 220, 200, -10), (1360, 220, 190, 10)):
        straehne(x0, 40 + rng.uniform(-20, 20), br, la, ne)
    for x0, ne in ((-40, 70), (2440, -70)):
        straehne(x0, 300, 340, 1100, ne)


def main():
    rng = np.random.default_rng(5)
    haut, haut_sch = haut_ton()
    L = Leinwand(W, H)
    L.poly([(0, 0), (W, 0), (W, H), (0, H)], haut)
    # Schatten unter dem Haar (Stirn) und an den Seiten, flache Stufe mit gezackter Unterkante
    zack = [(x, 300 + 50 * abs(((x / 150.0) % 2) - 1) + 30 * math.sin(x / 260.0)) for x in range(0, W + 1, 75)]
    L.poly([(0, 0), (W, 0)] + zack[::-1], haut_sch)
    L.poly([(0, 0), (260, 0), (300, 700), (200, H), (0, H)], haut_sch)
    L.poly([(W, 0), (W - 260, 0), (W - 300, 700), (W - 200, H), (W, H)], haut_sch)
    # Nasenwurzel: feiner Schatten zwischen den Augen
    basis = L.ergebnis()
    iris = np.zeros((H, W), bool)
    ebenen = auge(760, 740, -1, iris) + auge(1640, 740, +1, iris)
    bild = basis
    for e in ebenen:
        bild = lege(bild, e)
    Lh = Leinwand(W, H)
    haar(Lh, rng)
    bild = lege(bild, Lh.ergebnis())
    bild[..., 3] = 255
    speichere(bild, os.path.join(KORR, "selin_augen_nah_v9.png"), ausbluten=False)
    # Maske nur wo die Iris im Endbild sichtbar ist (Haar darüber ausgenommen)
    hsv = cv2.cvtColor(bild[..., :3], cv2.COLOR_RGB2HSV)
    sichtbar = iris & (hsv[..., 0] < 30) & (hsv[..., 1] > 80)
    pup = iris & (bild[..., :3].mean(2) < 80)
    sichtbar |= pup
    m = np.zeros((H, W, 4), np.uint8)
    m[..., :3] = 255
    m[..., 3] = (sichtbar * 255).astype(np.uint8)
    speichere(m, os.path.join(KORR, "selin_augen_nah_v9_iris_maske.png"), ausbluten=False)
    le = np.zeros((H, W, 4), np.uint8)
    le[..., :3] = (255, 196, 110)
    le[..., 3] = cv2.GaussianBlur((sichtbar * 255).astype(np.uint8), (0, 0), 1.5)
    speichere(le, os.path.join(KORR, "selin_augen_nah_v9_iris_leuchten.png"), ausbluten=False)
    # Prüftafel: ganz (verkleinert) und Irisrand 4-fach
    from PIL import ImageDraw, ImageFont
    from gemeinsam import SCHRIFT
    klein = cv2.resize(bild[..., :3], (1200, 675), interpolation=cv2.INTER_AREA)
    aus = cv2.resize(bild[600:720, 860:1020, :3], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
    T = Image.new("RGB", (1240 + 680, 760), (246, 240, 230))
    d = ImageDraw.Draw(T)
    d.text((20, 14), "Asset B2 · Selins Augen nah (Einst. 86) – neu gezeichnet, 2400×1350; rechts Irisrand 4-fach",
           fill=TUSCHE, font=ImageFont.truetype(SCHRIFT, 20))
    T.paste(Image.fromarray(klein), (20, 60))
    T.paste(Image.fromarray(aus), (1240, 60))
    T.save(os.path.join(PRUEF, "B2_selin_augen_nah.png"), optimize=True)
    print("ok", haut)


if __name__ == "__main__":
    main()
