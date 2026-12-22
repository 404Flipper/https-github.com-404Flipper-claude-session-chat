"""Asset C: Max von hinten (aus max_ansicht1, Proportionen und Farben des Sheets).

Die Vorderansicht wird nicht nur zugedeckt, sondern Teil für Teil als Rücken neu gemalt (flache Zelltöne,
warme Tusche), danach gespiegelt:
- Kopf: runder Haarschopf in Haarfarbe des Sheets, die Tolle läuft nach hinten, 7 Strähnenlinien, Nackenspitzen.
  Keine Wange, keine Bemalung. Ohren von hinten (flach, ohne Innenlinien).
- Weste: Rückenteil aus einem Stück mit Rückennaht, zwei Flickstichen und ausgefranstem Saum.
- Gürtel: ohne Schnalle und ohne Riemen vorn, nur zwei Büschel seitlich an der Hüfte.
- Arme ohne Daumen: Fäuste von hinten. Seil, Schleuderbeutel und Seilrolle entfallen.
- Stiefel von hinten mit Fersen (Absatzblock, Rückennaht, Schlaufe), keine Schnürung, keine Kappen.
- Kein Papierweiß: helle Papierreste werden transparent.

Ausgaben (2-fach, 806×1666; Anteile wie max_ansicht1):
  assets/korrigiert/max_rueck_v9.png               ganze Figur
  assets/korrigiert/max_rueck_v9_ohne_rarm.png     Körper ohne rechten Arm (Schulter geschlossen)
  assets/korrigiert/max_rueck_v9_rarm.png          rechter Arm allein, gleiche Leinwand (Drehpunkt siehe README)
  assets/korrigiert/max_rueck_silhouette_v9.png    Silhouetten-Fassung (Werkstatt-Variante silhouette_muster)

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/c_max_rueck.py
"""
import os

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as nd

from gemeinsam import (KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, lade, pfad,
                       speichere, tafel)

F = 2
HAAR, HAAR_SCH, HAAR_LICHT = (106, 78, 58), (70, 48, 37), (138, 102, 76)
HAUT, HAUT_SCH = (168, 166, 112), (128, 128, 84)
WESTE, WESTE_SCH, WESTE_LICHT = (117, 79, 59), (86, 56, 43), (138, 96, 72)
HEMD, HEMD_SCH = (136, 119, 92), (108, 93, 72)
GUERTEL, GUERTEL_SCH = (96, 66, 50), (70, 47, 37)
STIEFEL, STIEFEL_SCH, ABSATZ = (108, 74, 57), (80, 53, 41), (62, 42, 34)
BAND, BAND_SCH = (128, 98, 76), (96, 70, 55)
NAHT = (74, 48, 38)
LW = 2.8


def s(pts):
    return [(x * F, y * F) for x, y in pts]


def poly_maske(shape, pts):
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.int32(s(pts))], 1)
    return m.astype(bool)


# ---------------------------------------------------------------- Formen (Quellpixel der Vorderansicht)
OHR_L = [(141, 116), (183, 126), (184, 160), (172, 168), (160, 152)]
OHR_R = [(327, 116), (288, 126), (287, 160), (299, 168), (311, 152)]
WESTE_RUECK = ([(200, 203), (232, 210), (270, 203), (306, 210), (344, 222), (348, 262), (340, 300), (338, 345),
                (336, 386), (318, 392), (305, 384), (290, 393), (262, 388), (240, 395), (218, 388), (196, 394),
                (176, 386), (158, 392), (142, 386), (132, 388), (130, 345), (126, 300), (118, 262), (122, 222),
                (162, 210)])
GUERTEL_BAND = [(124, 408), (344, 408), (346, 440), (122, 440)]
ROCK = [(128, 380), (338, 380), (346, 440), (350, 500), (342, 540), (240, 548), (128, 540), (120, 500)]
# Arm, der im Rücken rechts liegt (in der Vorderansicht links), mit Ärmel, Band und Faust
ARM_R = [(128, 222), (104, 236), (84, 286), (74, 330), (62, 378), (52, 404), (48, 444), (112, 444), (118, 404),
         (124, 360), (128, 320), (132, 262)]
ARM_L = [(340, 222), (362, 236), (378, 286), (386, 330), (394, 378), (396, 404), (396, 470), (344, 470),
         (350, 404), (344, 360), (340, 320), (336, 262)]
FAUST_R = [(56, 440), (108, 440), (112, 458), (110, 478), (100, 494), (82, 499), (64, 494), (54, 478), (52, 458)]
FAUST_L = [(348, 466), (394, 466), (398, 484), (396, 502), (386, 516), (370, 521), (355, 516), (346, 502), (344, 484)]
STIEFEL_L = [(134, 712), (200, 712), (198, 770), (202, 800), (198, 822), (138, 822), (132, 800), (136, 770)]
STIEFEL_R = [(276, 712), (340, 712), (338, 770), (342, 800), (338, 822), (278, 822), (274, 800), (278, 770)]
ABSATZ_L = [(148, 814), (186, 814), (184, 832), (150, 832)]
ABSATZ_R = [(290, 814), (328, 814), (326, 832), (292, 832)]


def kopf(L, alpha, H, W):
    """Runder Haarschopf mit Tolle nach hinten, Ohren von hinten, Nacken."""
    yy, xx = np.mgrid[0:H, 0:W] / F
    ohren = poly_maske((H, W), OHR_L) | poly_maske((H, W), OHR_R)
    # runder Schopf: Ellipse um den Hinterkopf plus die Haarspitzen der Tolle oben aus dem Sheet
    ell = ((xx - 235) / 70) ** 2 + ((yy - 104) / 86) ** 2 <= 1.0
    spitzen = alpha & (yy < 80) & (np.abs(xx - 235) < 90)
    kopf_m = (ell | spitzen) & (yy < 186)
    ohren = ohren & alpha & ~kopf_m
    nacken = (yy >= 176) & (yy < 212) & (xx > 212) & (xx < 258)
    L.maske(ohren, HAUT)
    L.maske(ohren & (np.abs(xx - 235) < 92), HAUT_SCH)  # Ohrwurzel im Schatten
    L.maske(nacken, HAUT_SCH)
    L.maske(kopf_m, HAAR)
    # Schattenstufe unten mit gezackter Oberkante (Anime-Haarschatten), Seiten dunkler
    zacken = 142 + 7 * np.abs(((xx - 160) / 13) % 2 - 1)
    rand = ((xx - 235) / 70) ** 2 + ((yy - 104) / 86) ** 2 > 0.72 + 0.06 * np.abs(((yy - 40) / 9) % 2 - 1)
    sch = kopf_m & ((yy > zacken) | (rand & (yy > 60)))
    L.maske(sch, HAAR_SCH)
    # Glanzband quer über den Hinterkopf, gezackt (keine Ellipse)
    bogen = 18 * ((xx - 235) / 80) ** 2
    band_o = 60 + bogen + 4 * np.abs(((xx - 150) / 11) % 2 - 1)
    band_u = 70 + bogen - 4 * np.abs(((xx - 155) / 11) % 2 - 1)
    licht = kopf_m & (yy > band_o) & (yy < band_u) & (np.abs(xx - 235) < 58)
    L.maske(licht, HAAR_LICHT)
    # Nackenspitzen (Haarbüschel über dem Nacken)
    for x0 in (210, 223, 236, 249, 262):
        L.poly(s([(x0 - 7, 176), (x0 + 7, 176), (x0 + 1, 192)]), HAAR_SCH)
        L.linie(s([(x0 - 7, 178), (x0 + 1, 192), (x0 + 7, 178)]), TUSCHE, LW * 0.8)
    # Strähnen: Die Tolle ist nach hinten gekämmt, die Linien beginnen an der Oberkante und laufen
    # gebogen zum Nacken (keine gemeinsame Spitze)
    for i, (ox, zx) in enumerate(((204, 172), (216, 190), (228, 208), (240, 228), (252, 248), (262, 268),
                                  (272, 288), (282, 302))):
        oy = 18 + abs(ox - 240) * 0.35
        pts = bezier((ox, oy), (ox + (zx - ox) * 0.2, 70), (zx + (zx - 236) * 0.25, 120), (zx, 168))
        L.linie(s(pts), (54, 36, 28), LW * (0.7 if i % 2 else 0.9))
    # Kontur Kopf und Ohren
    for m in (kopf_m, ohren):
        cnts, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for c in cnts:
            if len(c) < 40:
                continue
            c = cv2.GaussianBlur(c.astype(np.float32).reshape(-1, 1, 2), (1, 7), 0).reshape(-1, 2)
            pts = [tuple(p) for p in c[::2]]
            L.linie(pts + [pts[0]], TUSCHE, LW)
    return kopf_m | ohren | nacken


def weste(L):
    L.poly(s(WESTE_RUECK), WESTE)
    # Schattenstufe: Körperseite links und unter den Schulterblättern
    L.poly(s([(122, 222), (162, 210), (176, 240), (160, 300), (150, 386), (132, 388), (130, 345), (126, 300),
              (118, 262)]), WESTE_SCH)
    L.poly(s([(306, 210), (344, 222), (348, 262), (340, 300), (330, 300), (322, 260)]), WESTE_SCH)
    L.poly(s([(200, 210), (232, 216), (270, 210), (262, 228), (232, 234), (206, 228)]), WESTE_SCH)  # Kragenschatten
    L.linie(s(bezier((190, 250), (200, 238), (214, 236))), WESTE_LICHT, LW)  # Licht auf dem Schulterblatt
    L.linie(s(bezier((254, 236), (268, 238), (278, 250))), WESTE_LICHT, LW)
    # Rückennaht und Flickstiche
    L.linie(s(bezier((234, 232), (236, 300), (234, 388))), NAHT, LW * 0.9)
    for (cx, cy) in ((188, 300), (196, 318), (290, 270), (282, 352)):
        L.linie(s([(cx - 5, cy - 5), (cx + 5, cy + 5)]), NAHT, LW * 0.7)
        L.linie(s([(cx - 5, cy + 5), (cx + 5, cy - 5)]), NAHT, LW * 0.7)
    L.linie(s(WESTE_RUECK + [WESTE_RUECK[0]]), TUSCHE, LW)


def guertel(L):
    L.poly(s(ROCK), HEMD)
    L.poly(s([(124, 440), (180, 440), (176, 540), (128, 540), (120, 500)]), HEMD_SCH)
    for x0 in (170, 212, 258, 300):  # Falten im Hemdrock
        L.linie(s(bezier((x0, 446), (x0 + 3, 490), (x0 - 2, 536))), HEMD_SCH, LW * 0.9)
    # ausgefranster Saum
    saum = [(128, 540), (146, 548), (160, 540), (182, 550), (204, 542), (226, 552), (248, 544), (272, 552),
            (296, 542), (318, 550), (342, 540)]
    L.poly(s(saum + [(342, 532), (128, 532)]), HEMD)
    L.linie(s(saum), TUSCHE, LW)
    L.linie(s([(120, 500), (128, 540)]), TUSCHE, LW)
    L.linie(s([(350, 500), (342, 540)]), TUSCHE, LW)
    L.poly(s(GUERTEL_BAND), GUERTEL)
    L.poly(s([(124, 430), (344, 430), (346, 440), (122, 440)]), GUERTEL_SCH)
    L.linie(s(GUERTEL_BAND + [GUERTEL_BAND[0]]), TUSCHE, LW)
    for x0 in (150, 200, 270, 320):  # Gürtellöcher von hinten (Nähte)
        L.linie(s([(x0, 413), (x0 + 14, 413)]), NAHT, LW * 0.6)
    L.linie(s([(124, 400), (124, 408)]), TUSCHE, LW)


def arm(L, poly, faust, links):
    L.poly(s(poly), HAUT)
    # Ärmel (kurz, ausgefranst) über der Schulter
    if not links:
        aermel = [(128, 222), (104, 236), (84, 286), (80, 318), (92, 312), (104, 326), (116, 314), (130, 322),
                  (132, 262)]
        band = [(52, 404), (116, 404), (114, 442), (50, 442)]
        seite = [(84, 330), (74, 330), (62, 378), (52, 404), (68, 404), (76, 370)]
    else:
        aermel = [(340, 222), (362, 236), (378, 286), (386, 318), (376, 312), (364, 326), (352, 314), (340, 322),
                  (336, 262)]
        band = [(346, 430), (397, 430), (398, 470), (344, 470)]
        seite = [(380, 330), (386, 330), (394, 378), (396, 404), (384, 404), (384, 370)]
    L.poly(s(seite), HAUT_SCH)
    L.poly(s(aermel), HEMD)
    L.linie(s(aermel + [aermel[0]]), TUSCHE, LW)
    # Faust von hinten: Handrücken, Knöchelreihe, keine Daumen
    L.poly(s(faust), HAUT)
    xs = [p[0] for p in faust]
    x0, x1 = min(xs), max(xs)
    ys = [p[1] for p in faust]
    y1 = max(ys)
    L.linie(s(bezier((x0 + 8, y1 - 12), ((x0 + x1) / 2, y1 - 6), (x1 - 8, y1 - 12))), TUSCHE, LW * 0.8)
    L.poly(s([(x0 + 4, y1 - 10), ((x0 + x1) / 2, y1 - 4), (x1 - 4, y1 - 10), (x1 - 8, y1 - 2),
              ((x0 + x1) / 2, y1 + 1), (x0 + 8, y1 - 2)]), HAUT_SCH)
    L.linie(s(faust + [faust[0]]), TUSCHE, LW)
    L.poly(s(band), BAND)
    L.poly(s([band[0], band[1], (band[1][0], band[1][1] + 10), (band[0][0], band[0][1] + 10)]), BAND_SCH)
    L.linie(s(band + [band[0]]), TUSCHE, LW)
    L.linie(s([(band[0][0], (band[0][1] + band[2][1]) / 2), (band[1][0], (band[0][1] + band[2][1]) / 2)]), NAHT, LW * 0.7)
    # Armkontur (außen und innen)
    L.linie(s(poly[1:7] if not links else poly[1:7]), TUSCHE, LW)
    L.linie(s(poly[8:] if not links else poly[8:]), TUSCHE, LW)


def stiefel(L, schaft, absatz):
    L.poly(s(schaft), STIEFEL)
    xs = [p[0] for p in schaft]
    mx = (min(xs) + max(xs)) / 2
    L.poly(s([(min(xs) + 2, 712), (mx - 6, 712), (mx - 10, 816), (min(xs) + 6, 816)]), STIEFEL_SCH)
    L.poly(s(absatz), ABSATZ)
    L.linie(s(absatz + [absatz[0]]), TUSCHE, LW)
    L.linie(s([(mx, 716), (mx + 1, 770), (mx, 810)]), NAHT, LW * 0.9)  # Rückennaht
    L.linie(s(bezier((mx - 6, 722), (mx, 714), (mx + 6, 722))), TUSCHE, LW * 0.9)  # Anziehschlaufe
    L.linie(s([(min(xs) + 2, 806), (max(xs) - 2, 806)]), TUSCHE, LW * 0.8)  # Fersenkappe
    L.linie(s(schaft + [schaft[0]]), TUSCHE, LW)
    # umgeschlagene Stulpe deckt den Übergang zum Sheet
    stulpe = [(min(xs) - 6, 694), (max(xs) + 6, 694), (max(xs) + 4, 718), (min(xs) - 4, 718)]
    L.poly(s(stulpe), BAND)
    L.poly(s([(min(xs) - 5, 710), (max(xs) + 5, 710), (max(xs) + 4, 718), (min(xs) - 4, 718)]), BAND_SCH)
    L.linie(s(stulpe + [stulpe[0]]), TUSCHE, LW)


# ---------------------------------------------------------------- Arm als eigenes Teil (Ausholen, Wurf)
SCHULTER = (118, 230)  # Drehpunkt in der Vorderansicht (Quellpixel); gespiegelt im Rücken: (285, 230)
KAPPE_R = 23
ARM_LEINWAND = 1480  # quadratisch, 2-fach; Drehpunkt in der Mitte → Arm mit Büschel passt bei jedem Winkel


def schulterkappe(L, mitte):
    cx, cy = mitte
    L.kreis(cx * F, cy * F, KAPPE_R * F, HEMD, TUSCHE, LW)
    L.linie(s(bezier((cx - 14, cy + 6), (cx - 6, cy + 14), (cx + 4, cy + 16))), HEMD_SCH, LW * 0.9)


def arm_zeichnen(mit_bueschel=None):
    """Rechter Arm von hinten, hängend, Drehpunkt (Schulter) in der Leinwandmitte. Koordinaten in Quellpixeln
    relativ zur Schulter, x nach außen positiv. Leichter Ellbogenknick, Ärmelfalten, Faust ohne Daumen."""
    C = ARM_LEINWAND
    L = Leinwand(C, C)
    m = C / 2

    def p(pts):
        return [(m + x * F, m + y * F) for x, y in pts]
    # Haut: Oberarm bis Ellbogen, Unterarm leicht nach außen (Breiten wie der Arm am Körper)
    ober = [(-24, 60), (24, 60), (25, 138), (-20, 138)]
    unter = [(-20, 134), (25, 134), (30, 208), (-11, 208)]
    L.poly(p(ober), HAUT)
    L.poly(p(unter), HAUT)
    L.poly(p([(-24, 60), (-11, 60), (-8, 138), (-20, 138)]), HAUT_SCH)
    L.poly(p([(-20, 134), (-8, 134), (-1, 208), (-11, 208)]), HAUT_SCH)
    L.linie(p([(-24, 60), (-20, 138), (-11, 208)]), TUSCHE, LW)
    L.linie(p([(24, 60), (25, 138), (30, 208)]), TUSCHE, LW)
    L.linie(p(bezier((-16, 138), (-4, 145), (8, 139))), TUSCHE, LW * 0.75)  # Ellbogenfalte
    # Faust von hinten, ohne Daumen
    faust = bezier((-12, 222), (-20, 248), (-10, 272), (10, 274), n=14) + bezier((10, 274), (32, 276), (42, 250), (34, 222), n=14)[1:]
    L.poly(p(faust + [(-12, 222)]), HAUT)
    L.poly(p(bezier((-15, 250), (2, 270), (36, 264), n=10) + [(38, 256), (12, 276), (-10, 266)]), HAUT_SCH)
    L.linie(p(bezier((-10, 256), (10, 266), (34, 256))), TUSCHE, LW * 0.8)  # Knöchelreihe
    L.linie(p(faust + [(-12, 222)]), TUSCHE, LW)
    # Armband
    band = [(-14, 202), (35, 202), (37, 230), (-16, 230)]
    L.poly(p(band), BAND)
    L.poly(p([(-16, 222), (37, 222), (37, 230), (-16, 230)]), BAND_SCH)
    L.linie(p(band + [band[0]]), TUSCHE, LW)
    L.linie(p([(-15, 216), (36, 216)]), NAHT, LW * 0.7)
    # Ärmel (kurz, weit, ausgefranster Saum) mit Falten; oben runde Schulterkappe ohne Innenlinie
    aermel = [(-KAPPE_R, 0), (KAPPE_R, 0), (28, 50), (31, 82), (20, 76), (10, 88), (0, 78), (-10, 90), (-20, 78),
              (-29, 84), (-27, 50)]
    L.kreis(m, m, KAPPE_R * F, HEMD)
    L.poly(p(aermel), HEMD)
    L.poly(p(bezier((-KAPPE_R, 0), (-18, 30), (-14, 50), (-16, 86), n=10) + [(-20, 78), (-29, 84), (-27, 50)]), HEMD_SCH)
    L.linie(p(aermel[1:] + [aermel[0]]), TUSCHE, LW)
    L.linie(p(bezier((6, 30), (10, 50), (8, 70))), HEMD_SCH, LW * 0.9)  # Ärmelfalten
    L.linie(p(bezier((-4, 40), (-2, 56), (-6, 74))), HEMD_SCH, LW * 0.8)
    oben = [(KAPPE_R * np.cos(t), KAPPE_R * np.sin(t)) for t in np.linspace(0, -np.pi, 40)]
    L.linie(p(oben), TUSCHE, LW)  # nur die obere Hälfte der Kappe als Kontur
    lay = L.ergebnis()
    if mit_bueschel is not None:  # Büschel in der Faust (Einst. 53): Stiel oben in der Faust, Beeren hängen darunter
        bb = mit_bueschel
        h, w = bb.shape[:2]
        x0, y0 = int(m + 11 * F - w / 2), int(m + 242 * F)
        sub = np.zeros_like(lay)
        sub[y0:y0 + h, x0:x0 + w] = bb
        unter_faust = sub
        lay = auftragen(unter_faust, lay)
    lay[..., 3] = cv2.GaussianBlur(np.where(lay[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    return lay


def arm_teil(bueschel_bild, ohne, ohne5):
    arm = arm_zeichnen()
    arm_b = arm_zeichnen(bueschel_bild)
    speichere(arm, os.path.join(KORR, "max_rueck_v9_rarm.png"))
    speichere(arm_b, os.path.join(KORR, "max_rueck_v9_rarm_bueschel.png"))
    # Prüfung: Arm auf dem Körper bei 0, 45, 90, 135, 150°, wie die Werkstatt dreht (cv2, positiv = unten nach rechts)
    H, W = ohne.shape[:2]
    C = ARM_LEINWAND
    px, py = (403 - SCHULTER[0]) * F, SCHULTER[1] * F
    pad = C // 2 + 20
    from PIL import ImageDraw, ImageFont
    from gemeinsam import SCHRIFT
    kacheln = []
    for winkel in (0, 45, 90, 135, 150):
        grund = np.zeros((H + 2 * pad, W + 2 * pad, 4), np.uint8)
        grund[..., :3] = (0x6E, 0x96, 0xC8)
        grund[..., 3] = 255
        grund = auftragen(grund, np.pad(ohne5 if winkel else ohne, ((pad, pad), (pad, pad), (0, 0))))
        rot = cv2.warpAffine(arm_b if winkel else arm, cv2.getRotationMatrix2D((C / 2, C / 2), winkel, 1.0), (C, C),
                             flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        lage = np.zeros_like(grund)
        x0, y0 = int(pad + px - C / 2), int(pad + py - C / 2)
        lage[y0:y0 + C, x0:x0 + C] = rot
        bild = auftragen(grund, lage)[..., :3]
        ganz = cv2.resize(bild, None, fx=0.33, fy=0.33, interpolation=cv2.INTER_AREA)
        sx, sy = pad + px, pad + py
        nah = cv2.resize(bild[sy - 70:sy + 70, sx - 70:sx + 70], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
        kacheln.append((winkel, ganz, nah))
    kw = max(k[1].shape[1] for k in kacheln)
    T = Image.new("RGB", (len(kacheln) * (kw + 20) + 20, 60 + kacheln[0][1].shape[0] + 30 + 560 + 20), (246, 240, 230))
    d = ImageDraw.Draw(T)
    d.text((20, 16), "Asset C · Max Rücken: rechter Arm als Pendel (Drehpunkt Schulter), 0°: ohne Büschel, ab 45°: Faust mit Büschel + 5 am Gürtel",
           fill=TUSCHE, font=ImageFont.truetype(SCHRIFT, 20))
    for i, (w_, g, n) in enumerate(kacheln):
        x = 20 + i * (kw + 20)
        d.text((x, 44), f"{w_}°", fill=TUSCHE, font=ImageFont.truetype(SCHRIFT, 18))
        T.paste(Image.fromarray(g), (x, 66))
        T.paste(Image.fromarray(n[:, :kw]), (x, 66 + g.shape[0] + 20))
    T.save(os.path.join(PRUEF, "C_max_arm_pendel_pruefung.png"), optimize=True)


def arme_offen(koerper5, koerper4, bueschel_bild, schulter_l, winkel=52):
    """Asset K: Max von hinten, ungeschützt, beide Arme seitlich gehoben (Einst. 69, 70), 5 bzw. 4 Büschel.
    Arme sind die Arm-Teile aus C (rechts) und gespiegelt (links), um die Schulterkappen gedreht."""
    arm = arm_zeichnen()
    C = ARM_LEINWAND
    H, W = koerper5.shape[:2]
    pr = ((403 - SCHULTER[0]) * F, SCHULTER[1] * F)
    pl = ((403 - schulter_l[0]) * F, schulter_l[1] * F)
    pad = C // 2 + 20

    def setzen(gross, teil, p, w):
        rot = cv2.warpAffine(teil, cv2.getRotationMatrix2D((C / 2, C / 2), w, 1.0), (C, C), flags=cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        lage = np.zeros_like(gross)
        x0, y0 = int(pad + p[0] - C / 2), int(pad + p[1] - C / 2)
        lage[y0:y0 + C, x0:x0 + C] = rot
        return auftragen(gross, lage)

    for n, koerper in ((5, koerper5), (4, koerper4)):
        b_ = np.pad(koerper, ((pad, pad), (pad, pad), (0, 0)))
        b_ = setzen(b_, arm, pr, winkel)
        b_ = setzen(b_, arm[:, ::-1].copy(), pl, -winkel)
        # Leinwand so groß, dass die Arme passen; danach auf Inhalt zuschneiden
        ys, xs = np.where(b_[..., 3] > 0)
        b_ = b_[ys.min() - 4:ys.max() + 4, xs.min() - 4:xs.max() + 4]
        speichere(b_, os.path.join(KORR, f"max_rueck_v9_arme_offen_{n}bueschel.png"))
        if n == 5:
            vorschau = b_
    bg = np.zeros_like(vorschau)
    bg[..., :3] = (0x6E, 0x96, 0xC8)
    bg[..., 3] = 255
    v = auftragen(bg, vorschau)[..., :3]
    cv2.imwrite(os.path.join(PRUEF, "K_max_arme_offen.png"), cv2.cvtColor(cv2.resize(v, None, fx=0.5, fy=0.5), cv2.COLOR_RGB2BGR))


def main():
    q = lade(pfad("figuren", "max", "max_ansicht1.png"))
    # Papierweiß weg, bevor gerechnet wird
    rgb = q[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    papier = (rgb.mean(2) > 222) & ((mx - mn) < 40)
    q = q.copy()
    q[papier, 3] = 0
    q = farbe_ausbluten(q)
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
    H, W = g.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W] / F

    # Basis: nur Hose und Stiefelstulpen der Vorderansicht bleiben (Form passt von hinten), Rest wird neu gemalt.
    hose = (yy > 520) & (yy < 712) & (xx > 120) & (xx < 344) & (g[..., 3] > 0)
    basis = np.zeros_like(g)
    basis[hose] = g[hose]
    # Hose flach: Mittelwert-Glättung + Neuquantisierung auf 3 Töne, Falten bleiben als dunkle Stufe
    hz = cv2.bilateralFilter(basis[..., :3], 9, 30, 5)
    Z = hz[hose].reshape(-1, 3).astype(np.float32)
    _, lab, zen = cv2.kmeans(Z, 4, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3,
                             cv2.KMEANS_PP_CENTERS)
    basis[..., :3][hose] = zen[lab.flatten()].astype(np.uint8)  # Hose in 4 Zelltönen
    basis[..., :3] = cv2.medianBlur(basis[..., :3], 5)
    # Schritt: Hosenbeine trennen (zwischen den Beinen ist von hinten Luft wie vorn)
    L = Leinwand(W, H)
    stiefel(L, STIEFEL_L, ABSATZ_L)
    stiefel(L, STIEFEL_R, ABSATZ_R)
    unten = auftragen(basis, L.ergebnis())

    # Teile einzeln malen (für die Variante mit separatem Arm)
    def male(fn):
        L2 = Leinwand(W, H)
        fn(L2)
        return L2.ergebnis()

    alpha = g[..., 3] > 0
    L3 = Leinwand(W, H)
    kopf(L3, alpha, H, W)
    kopf_lay = L3.ergebnis()
    weste_lay = male(weste)
    guertel_lay = male(guertel)
    arm_r_lay = male(lambda L_: arm(L_, ARM_R, FAUST_R, False))
    arm_l_lay = male(lambda L_: arm(L_, ARM_L, FAUST_L, True))

    # Büschel seitlich an der Hüfte (aus Max' Sheet), je eines
    b = np.array(Image.open(pfad("assets", "figurteile", "max_bueschel.png")).convert("RGBA"))
    b = cv2.resize(b, None, fx=F * 0.95, fy=F * 0.95, interpolation=cv2.INTER_LANCZOS4)

    b85 = cv2.resize(b, None, fx=0.85, fy=0.85, interpolation=cv2.INTER_AREA)

    def bueschel(lay, x, y, spiegeln=False, klein=False):
        bb = b85 if klein else b
        bb = bb[:, ::-1] if spiegeln else bb
        h, w = bb.shape[:2]
        x0, y0 = int(x * F - w / 2), int(y * F)
        sub = np.zeros_like(lay)
        sub[y0:y0 + h, x0:x0 + w] = bb
        return auftragen(lay, sub)

    kappe_lay = male(lambda L_: schulterkappe(L_, SCHULTER))

    KORDEL = (156, 137, 118)  # beige Kordel aus Max' Sheet

    def schnur(lay, x, y0, y1, spiegeln=False):
        """Kordel vom Gürtelknoten bis an den Stiel des Büschels (Stiel sitzt im Sprite links der Mitte)."""
        xs = x + (8.1 if spiegeln else -8.1)
        L_ = Leinwand(W, H)
        pts = s([(xs, y0), (xs + 1.2, (y0 + y1) / 2), (xs, y1)])
        L_.linie(pts, TUSCHE, 5.6)  # dunkle Kontur
        L_.linie(pts, KORDEL, 3.4)
        L_.ellipse(xs * F, y0 * F, 4.5 * F / 2, 3.2 * F / 2, KORDEL, TUSCHE, 1.6)  # Knoten am Gürtel
        return auftragen(lay, L_.ergebnis())

    SCHULTER_L = (350, 230)
    kappe_l_lay = male(lambda L_: schulterkappe(L_, SCHULTER_L))

    def zusammen(mit_arm_r=True, fuenf=False, mit_arm_l=True, mit_bueschel=True):
        bueschel_an = mit_bueschel
        bild = unten.copy()
        bild = auftragen(bild, guertel_lay)
        if fuenf:  # gut zählbar: Reihe am Gürtel (3) und versetzt tiefer an Schnüren, je 15 % kleiner, keines verdeckt
            oben = [(150, False), (235, False), (320, True)]
            tief = [(192, False), (278, True)] if fuenf == 5 else [(192, False)]
            for x, sp in tief:
                bild = schnur(bild, x, 437, 493, sp)
                bild = bueschel(bild, x, 484, sp, True)
            for x, sp in oben:
                bild = bueschel(bild, x, 416, sp, True)
        elif bueschel_an:
            bild = bueschel(bild, 126, 418)
            bild = bueschel(bild, 344, 418, True)
        if mit_arm_l:
            bild = auftragen(bild, arm_l_lay)
        if not mit_arm_r:
            bild = auftragen(bild, kappe_lay)
        if not mit_arm_l:
            bild = auftragen(bild, kappe_l_lay)
        bild = auftragen(bild, weste_lay)
        if mit_arm_r:
            bild = auftragen(bild, arm_r_lay)
        bild = auftragen(bild, kopf_lay)
        return bild

    def fertig(bild):
        bild = bild.copy()
        bild[..., 3] = cv2.GaussianBlur(np.where(bild[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
        return bild[:, ::-1].copy()  # spiegeln: Rücken

    ganz = fertig(zusammen(True))
    ohne = fertig(zusammen(False))
    ohne5 = fertig(zusammen(False, 5))
    speichere(ganz, os.path.join(KORR, "max_rueck_v9.png"))
    speichere(ohne, os.path.join(KORR, "max_rueck_v9_ohne_rarm.png"))
    speichere(fertig(zusammen(True, 5)), os.path.join(KORR, "max_rueck_v9_5bueschel.png"))
    speichere(fertig(zusammen(True, 4)), os.path.join(KORR, "max_rueck_v9_4bueschel.png"))
    speichere(fertig(zusammen(False, 4)), os.path.join(KORR, "max_rueck_v9_4bueschel_ohne_rarm.png"))
    speichere(ohne5, os.path.join(KORR, "max_rueck_v9_5bueschel_ohne_rarm.png"))
    arm_teil(b, ohne, ohne5)
    speichere(fertig(zusammen(False, False, True, False)), os.path.join(KORR, "max_rueck_v9_ohne_rarm_ohne_bueschel.png"))
    arme_offen(fertig(zusammen(False, 5, False)), fertig(zusammen(False, 4, False)), b, SCHULTER_L)

    # Silhouetten-Fassung über die Werkstatt
    from zeichenwerkstatt import figuren
    sil = figuren.silhouette_muster(ganz, licht=(-1, -0.5), saum_aus_unten=0.06)
    speichere(sil, os.path.join(KORR, "max_rueck_silhouette_v9.png"))

    alt = cv2.resize(farbe_ausbluten(lade(pfad("figuren", "max", "max_rueck.png"))), (W, H), interpolation=cv2.INTER_LANCZOS4)
    tafel("Asset C · Max von hinten (Einst. 15, 22, 25, 27, 53, 68, 83)", alt, ganz,
          [("Kopf / Haarschopf", [280, 0, 600, 420]), ("Gürtel, Büschel, Arm", [40, 760, 400, 1060]),
           ("Stiefel mit Fersen", [240, 1380, 560, 1666])],
          os.path.join(PRUEF, "C_max_rueck_vergleich.png"), ganz_hoehe=760,
          notiz="vorher: max_rueck.png (Brettfläche). nachher: Rücken neu gemalt, gespiegelt; dazu _ohne_rarm, _rarm, _silhouette.")
    print("ok")


if __name__ == "__main__":
    main()
