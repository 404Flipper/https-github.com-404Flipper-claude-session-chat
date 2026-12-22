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

    def bueschel(lay, x, y, spiegeln=False):
        bb = b[:, ::-1] if spiegeln else b
        h, w = bb.shape[:2]
        x0, y0 = int(x * F - w / 2), int(y * F)
        sub = np.zeros_like(lay)
        sub[y0:y0 + h, x0:x0 + w] = bb
        return auftragen(lay, sub)

    def zusammen(mit_arm_r=True):
        bild = unten.copy()
        bild = auftragen(bild, guertel_lay)
        bild = bueschel(bild, 126, 418)
        bild = bueschel(bild, 344, 418, True)
        bild = auftragen(bild, arm_l_lay)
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
    # Schulter ohne Arm: Weste deckt die Armöffnung (Weste liegt über dem Arm, also schon geschlossen)
    nur_arm = fertig(arm_r_lay)
    speichere(ganz, os.path.join(KORR, "max_rueck_v9.png"))
    speichere(ohne, os.path.join(KORR, "max_rueck_v9_ohne_rarm.png"))
    speichere(nur_arm, os.path.join(KORR, "max_rueck_v9_rarm.png"))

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
