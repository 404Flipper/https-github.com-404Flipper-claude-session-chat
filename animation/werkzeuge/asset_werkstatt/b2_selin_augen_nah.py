"""Asset B2 v5 (von v3 aus: Iris-Beschnitt nur als Alpha-Multiplikation mit der Augenöffnung, Tusche darüber, eine Lidschatten-Stufe). v3 (Cel über asset_werkstatt/nah_cel.py: entrauschen, Haut 2 Töne + Schattenstufe, Tusche deckend #2A1E28, Iris mit Tuschekante). Vorher v2: Selins Augenpartie für die Großaufnahme (Einst. 86) – aus dem Sheet abgeleitet.

v1 war frei als Vektor gezeichnet (Clip-Art-Look, abgelehnt). v2:
1) Ausschnitt aus selin_ansicht1_v9.png (2-fach, lila Haut) mit dem Werkstatt-Werkzeug
   zeichenwerkstatt.effekte_kampf.nah_hochrechnen hochgerechnet (Lanczos, bilateral, 16 Zelltöne, Tusche).
   Ausschnitt x 178–462, y 190–350 (2-fach-Pixel), Faktor 7 → 1988×1120; unten der schwarze Schal (~17 %).
2) NUR die Iris wird ersetzt: treppenfreie, überabgetastet gezeichnete Iris (#E8892A, Schattenstufe #A85A18,
   heller Ring, feine Strahlen, Pupille, Glanzpunkte), beschnitten mit der geglätteten Iris-Maske des Sheets.
   Brauen, Lider, Wimpern, Schraffur und Strähnen bleiben aus dem Sheet.
3) Tuschelinien eine Stufe nachgeschärft.
Ausgaben: assets/korrigiert/selin_augen_nah_v9.png, …_iris_leuchten.png, …_iris_maske.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/b2_selin_augen_nah.py
"""
import math
import os

import cv2
import numpy as np
from PIL import Image

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, lade, speichere
from zeichenwerkstatt.effekte_kampf import nah_hochrechnen

BOX = (178, 190, 462, 350)
FAK = 7
IRIS = (0xE8, 0x89, 0x2A)
IRIS_SCH = (0xA8, 0x5A, 0x18)
IRIS_HELL = (0xF6, 0xB0, 0x5C)
PUPILLE = (66, 30, 14)
GLANZ = (255, 252, 246)
AUGEN_2X = [((128.5 * 2, 123.5 * 2), 7.2 * 2, -1), ((191.5 * 2, 123.0 * 2), 7.2 * 2, +1)]


def main():
    quelle = os.path.join(KORR, "selin_ansicht1_v9.png")
    from nah_cel import nah_cel, TUSCHE as TUSCHE_CEL
    bild, linie_a, haut = nah_cel(lade(quelle), BOX, FAK)
    H, W = bild.shape[:2]
    bild[..., 3] = 255
    # Sommersprossen wie im Sheet: kleine dunkle Punkte auf der Haut als saubere Punkte (3–5 px)
    q = lade(quelle)[BOX[1]:BOX[3], BOX[0]:BOX[2], :3].astype(np.float32)
    ql = q.mean(2)
    umg = cv2.GaussianBlur(ql, (0, 0), 3.0)
    punkt = ((umg - ql) > 34) & (ql > 60)
    from scipy import ndimage as nd
    lab, n = nd.label(punkt)
    Lp = Leinwand(W, H)
    zahl = 0
    kandidaten = []
    for i, (sl_y, sl_x) in enumerate(nd.find_objects(lab)):
        kandidaten.append(((umg - ql)[sl_y, sl_x].max(), i, sl_y, sl_x))
    kandidaten.sort(reverse=True)
    erlaubt = {k[1] for k in kandidaten[:14]}
    for i, (sl_y, sl_x) in enumerate(nd.find_objects(lab)):
        if i not in erlaubt:
            continue
        gr = (lab[sl_y, sl_x] == i + 1).sum()
        cy, cx = (sl_y.start + sl_y.stop) / 2 * FAK, (sl_x.start + sl_x.stop) / 2 * FAK
        if gr <= 4 and 0 <= int(cy) < H and 0 <= int(cx) < W and haut[int(cy), int(cx)] and linie_a[int(cy), int(cx)] < 0.2:
            Lp.ellipse(cx, cy, 2.2, 2.0, (120, 84, 116))
            zahl += 1
    pl = Lp.ergebnis()
    pa = pl[..., 3:4] / 255.0
    bild[..., :3] = (bild[..., :3] * (1 - pa) + pl[..., :3] * pa).astype(np.uint8)
    print("Sommersprossen:", zahl)
    # Augenöffnung je Auge: Nicht-Tusche-Fläche innerhalb einer Augen-Ellipse, hell/unbunt oder Iris, zusammenhängend
    x0, y0, x1, y1 = BOX
    hsv_b = cv2.cvtColor(bild[..., :3], cv2.COLOR_RGB2HSV)
    hell_unbunt = (bild[..., :3].mean(2) > 140) & (hsv_b[..., 1] < 70)
    iris_sheet = (hsv_b[..., 0] < 30) & (hsv_b[..., 1] > 80) & (bild[..., :3].mean(2) > 60)  # orange Iris des Sheets
    yy_, xx_ = np.mgrid[0:H, 0:W]
    oeffnung = np.zeros((H, W), bool)
    for (cx2, cy2), r2, s_ in AUGEN_2X:
        cx, cy = (cx2 - x0) * FAK, (cy2 - y0) * FAK
        ell = ((xx_ - cx) / (46 * FAK)) ** 2 + ((yy_ - cy) / (15 * FAK)) ** 2 <= 1
        kreis = (xx_ - cx) ** 2 + (yy_ - cy) ** 2 <= (r2 * FAK * 1.05) ** 2
        lab_o, _ = nd.label(ell & (linie_a < 0.5) & (hell_unbunt | (kreis & iris_sheet)))
        ids = [i for i in np.unique(lab_o[kreis]) if i]
        if ids:
            komp = np.isin(lab_o, ids)
            komp = cv2.morphologyEx(komp.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)).astype(bool)
            oeffnung |= nd.binary_fill_holes(komp) & ell
    oeffnung = cv2.GaussianBlur(oeffnung.astype(np.float32), (0, 0), 7) > 0.5  # glatte Lidkurve statt Zellstufen
    maske = cv2.GaussianBlur(oeffnung.astype(np.float32), (0, 0), 0.7)
    # Reste der Sheet-Iris außerhalb der Öffnung (über dem Oberlid) gehören zum Lid: mit Lidtusche übermalen
    iris_rest = iris_sheet & ~oeffnung
    for (cx2, cy2), r2, s_ in AUGEN_2X:
        cx, cy = (cx2 - x0) * FAK, (cy2 - y0) * FAK
        nahe = (xx_ - cx) ** 2 + (yy_ - cy) ** 2 <= (r2 * FAK * 1.4) ** 2
        rest_i = iris_rest & nahe
        bild[rest_i, :3] = TUSCHE_CEL
    # Iris zeichnen (überabgetastet) und mit der Maske beschneiden
    L = Leinwand(W, H)
    for (cx, cy), r2, s in AUGEN_2X:
        cx, cy, r = (cx - x0) * FAK, (cy - y0) * FAK, r2 * FAK * 1.05
        L.ellipse(cx, cy, r, r, IRIS)
        L.ellipse(cx, cy + r * 0.38, r * 0.86, r * 0.6, IRIS_HELL)
        L.ellipse(cx, cy + r * 0.38, r * 0.68, r * 0.45, IRIS)
        seg = [(cx + r * math.cos(t), min(cy + r * math.sin(t), cy - r * 0.25)) for t in np.linspace(math.pi, 2 * math.pi, 60)]
        L.poly(seg, IRIS_SCH)
        for k in range(12):
            a = math.radians(25 + k * 11.5)
            L.linie([(cx + math.cos(a) * r * 0.48, cy + math.sin(a) * r * 0.5),
                     (cx + math.cos(a) * r * 0.86, cy + math.sin(a) * r * 0.88)], IRIS_SCH, 2.0)
        L.ellipse(cx, cy + r * 0.04, r * 0.36, r * 0.5, PUPILLE)
        L.ellipse(cx, cy, r * 0.99, r * 0.99, None, IRIS_SCH, 4)
        L.ellipse(cx - s * r * 0.4, cy - r * 0.32, r * 0.22, r * 0.19, GLANZ)
        L.ellipse(cx + s * r * 0.36, cy + r * 0.38, r * 0.08, r * 0.07, GLANZ)
    iris = L.ergebnis().astype(np.float32)
    # Beschnitt = reine Alpha-Multiplikation (keine Füllfarbe): alpha_iris *= Augenmaske
    a = (iris[..., 3:4] / 255) * maske[..., None]
    bild[..., :3] = (bild[..., :3] * (1 - a) + iris[..., :3] * a).astype(np.uint8)
    # Lidschatten: EINE gebogene Stufe entlang der Oberlidkurve (auf Weiß und Iris), mit der Maske multipliziert
    sch = np.zeros((H, W), np.float32)
    lab_e, n_e = nd.label(oeffnung)
    for i in range(1, n_e + 1):
        m_ = lab_e == i
        spalten = np.where(m_.any(0))[0]
        hoehe = np.ptp(yy_[m_])
        for x_ in spalten:
            ys_ = np.where(m_[:, x_])[0]
            sch[ys_.min():ys_.min() + int(0.24 * hoehe), x_] = 1.0
    sch = cv2.GaussianBlur(sch, (0, 0), 1.0) * maske
    glanz = (bild[..., :3].min(2) > 235)
    sch[glanz] = 0  # Glanzpunkte bleiben weiß
    stufe = np.array([0.80, 0.74, 0.86], np.float32)
    bild[..., :3] = (bild[..., :3] * (1 - sch[..., None] * (1 - stufe))).astype(np.uint8)
    # Tusche (Ober- und Unterlid) liegt immer darüber; Oberlid zusätzlich als glatte Linie entlang der Maske
    Lo = Leinwand(W, H)
    for i in range(1, n_e + 1):
        m_ = lab_e == i
        spalten = np.where(m_.any(0))[0]
        pts = [(float(x_), float(np.where(m_[:, x_])[0].min())) for x_ in spalten[::4]]
        if len(pts) > 3:
            Lo.linie(pts, TUSCHE_CEL, 7)
    ol = Lo.ergebnis()[..., 3].astype(np.float32) / 255
    linie_a = np.maximum(linie_a, ol)
    la = linie_a[..., None]
    bild[..., :3] = (bild[..., :3] * (1 - la) + np.array(TUSCHE_CEL, np.float32) * la).astype(np.uint8)
    maske = (maske * (iris[..., 3] / 255)).astype(np.float32)
    speichere(bild, os.path.join(KORR, "selin_augen_nah_v9.png"), ausbluten=False)
    mk = np.zeros((H, W, 4), np.uint8)
    mk[..., :3] = 255
    mk[..., 3] = (np.clip(maske, 0, 1) * 255).astype(np.uint8)
    speichere(mk, os.path.join(KORR, "selin_augen_nah_v9_iris_maske.png"), ausbluten=False)
    le = mk.copy()
    le[..., :3] = (255, 196, 110)
    le[..., 3] = cv2.GaussianBlur(mk[..., 3], (0, 0), 1.5)
    speichere(le, os.path.join(KORR, "selin_augen_nah_v9_iris_leuchten.png"), ausbluten=False)
    # Tafel: Sheet-Ausschnitt (Nearest, gleiche Größe) | v2 ; Irisrand 4-fach
    from PIL import ImageDraw, ImageFont
    from gemeinsam import SCHRIFT
    q = lade(quelle)[y0:y1, x0:x1, :3]
    qn = cv2.resize(q, (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    bn = cv2.resize(bild[..., :3], (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    (cx, cy), r2, _ = AUGEN_2X[0]
    cx, cy = int((cx - x0) * FAK), int((cy - y0) * FAK)
    aus = cv2.resize(bild[cy - 110:cy - 20, cx - 40:cx + 110, :3], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
    T = Image.new("RGB", (W + 60, 60 + H // 2 + 40 + aus.shape[0] + 20), (246, 240, 230))
    d = ImageDraw.Draw(T)
    f = ImageFont.truetype(SCHRIFT, 20)
    d.text((20, 16), "Asset B2 v2 · Selins Augen nah (Einst. 86): links Sheet-Ausschnitt (Nearest), rechts abgeleitet + neue Iris", fill=TUSCHE, font=f)
    T.paste(Image.fromarray(qn), (20, 50))
    T.paste(Image.fromarray(bn), (40 + W // 2, 50))
    d.text((20, 60 + H // 2 + 8), "Irisrand oben links, 4-fach, Nearest Neighbor", fill=TUSCHE, font=f)
    T.paste(Image.fromarray(aus), (20, 60 + H // 2 + 36))
    T.save(os.path.join(PRUEF, "B2_selin_augen_nah.png"), optimize=True)
    pr = bild[..., :3].copy()
    kont, _ = cv2.findContours(oeffnung.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(pr, kont, -1, (0, 230, 255), 1)
    (cx2, cy2), r2, _ = AUGEN_2X[0]
    cx, cy = int((cx2 - x0) * FAK), int((cy2 - y0) * FAK)
    aus4 = cv2.resize(pr[cy - 130:cy + 110, cx - 200:cx + 200], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
    Image.fromarray(aus4).save(os.path.join(PRUEF, "B2_selin_augen_nah_maske_4fach.png"), optimize=True)
    print("ok", W, H)


if __name__ == "__main__":
    main()
