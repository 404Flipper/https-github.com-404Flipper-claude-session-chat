"""Asset A2 v2: Cali im Profil (cali_ansicht2) ohne Schleuder – Hüfte neu GEMALT (Einst. 32, 38, 48, Profile).

v1 hatte die Fläche aufgefüllt (Blöcke, Treppen, lose Linien). v2 malt die Hüftpartie als Zeichnung neu:
- Robenkante links (Robengrau mit Schattenstufe, Tusche-Innenkante),
- Tunika (blau) bis zum ausgefransten Saum, Schattenstufe, zwei Falten, Gürtelende mit runder Spitze,
- Hose darunter mit Vorderkante, drei Falten und einer Schattenstufe zur Rückseite,
- v3: flache Zelltöne mit Schattenstufe und kurzen, ungerichteten Tupfen im Sheet-Ton (keine Streifen),
- Faust leer und geschlossen, Kontur links neu; Griffende rechts durch Robe ersetzt,
- Papierweiß (zwischen den Stiefeln) transparent.
Ausgabe 2-fach: assets/korrigiert/cali_profil_v9.png (582×1630).

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/a2_cali_profil.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
ROBE, ROBE_SCH = (92, 84, 78), (76, 69, 64)
TUNIKA, TUNIKA_SCH = (66, 68, 78), (50, 52, 62)
HOSE, HOSE_SCH = (78, 70, 60), (61, 53, 45)
RIEMEN, RIEMEN_SCH = None, None
HAUT_SCH = (204, 160, 142)
FALTE_T, FALTE_H = (44, 44, 54), (54, 46, 40)
LW = 2.6

BEREICH = [(44, 412), (83, 412), (83, 430), (150, 430), (150, 446), (158, 450), (158, 508), (160, 510), (160, 626),
           (44, 626)]
SAUM = [(54, 494), (64, 500), (72, 494), (82, 502), (92, 495), (104, 503), (116, 496), (128, 504), (140, 497),
        (152, 503), (160, 499)]


def s(pts):
    return [(x * F, y * F) for x, y in pts]


def tupfen(L, bereich_pts, farbe, anzahl, saat, groesse=(1.6, 3.4)):
    """Kurze, unregelmäßige Tupfen im Sheet-Ton (eine Nuance heller/dunkler), frei gesetzt, ungerichtet."""
    rng = np.random.default_rng(saat)
    poly = np.int32(bereich_pts)
    x0, y0 = poly.min(0)
    x1, y1 = poly.max(0)
    n = 0
    while n < anzahl:
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if cv2.pointPolygonTest(poly.reshape(-1, 1, 2).astype(np.float32), (float(x), float(y)), False) <= 0:
            continue
        rx, ry = rng.uniform(*groesse), rng.uniform(*groesse) * rng.uniform(0.5, 1.0)
        L.ellipse(x * F, y * F, rx * F, ry * F, farbe)
        n += 1


def main():
    q = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_ansicht2.png")))
    rgb = q[..., :3].astype(int)
    papier = (rgb.min(2) > 225) & ((rgb.max(2) - rgb.min(2)) < 30)
    lucke = np.zeros(papier.shape, bool)
    lucke[660:790, 105:150] = True  # zwischen den Stiefeln: auch die hellen Kantenpixel weg
    papier |= lucke & (rgb.min(2) > 160) & ((rgb.max(2) - rgb.min(2)) < 45)
    q[papier, 3] = 0
    a_ = q[..., 3].copy()
    a_e = cv2.erode(a_, np.ones((3, 3), np.uint8))
    q[..., 3] = np.where(lucke, a_e, a_)
    q = farbe_ausbluten(q)
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
    H, W = g.shape[:2]
    pr = q[418:430, 100:145, :3].reshape(-1, 3).astype(int)
    pr = pr[(pr.mean(1) > 70)]
    BEUTEL = tuple(int(v) for v in np.median(pr, 0)) if len(pr) else (142, 106, 74)
    rp = q[400:416, 70:79, :3].reshape(-1, 3).astype(int)
    RIEMEN = tuple(int(v) for v in np.median(rp, 0))
    RIEMEN_SCH = tuple(int(v * 0.8) for v in RIEMEN)
    L = Leinwand(W, H)
    # Robenkante links
    L.poly(s([(44, 414), (53, 414), (53, 626), (44, 626)]), ROBE)
    L.poly(s([(49, 414), (53, 414), (53, 626), (50, 626)]), ROBE_SCH)
    # Tunika bis zum Saum
    L.poly(s([(53, 414), (70, 414), (70, 430), (94, 430), (94, 442), (150, 446), (158, 450), (158, 500)] + SAUM[::-1]), TUNIKA)
    L.poly(s([(54, 448), (64, 452), (68, 470), (64, 500), (54, 494)]), TUNIKA_SCH)
    L.poly(s([(118, 446), (150, 446), (158, 450), (158, 500), (152, 503), (140, 497), (128, 504), (126, 470)]), TUNIKA_SCH)
    L.linie(s(bezier((92, 448), (96, 470), (94, 494))), FALTE_T, LW * 0.8)
    L.linie(s(bezier((110, 452), (113, 474), (110, 496))), FALTE_T, LW * 0.7)
    # Beutelboden (war vom Schleudergriff verdeckt): runder Abschluss in Leder mit Schattenstufe
    beutel = [(94, 430), (149, 430)] + bezier((149, 430), (148, 456), (97, 458), (94, 430), n=20)
    L.poly(s(beutel), BEUTEL)
    L.linie(s(beutel[2:]), TUSCHE, LW)
    # Gürtelende
    riemen = [(68, 416), (81, 416), (81, 476)] + bezier((81, 476), (81, 488), (68, 488), (68, 476), n=10)[1:]
    L.poly(s(riemen), RIEMEN)
    L.poly(s([(77, 416), (81, 416), (81, 476), (77, 484)]), RIEMEN_SCH)
    L.linie(s(riemen[1:] + [(68, 416)]), TUSCHE, LW)
    L.kreis(74 * F, 462 * F, 1.6 * F, (60, 40, 34))
    # Hose
    L.poly(s(SAUM + [(160, 626), (54, 626)]), HOSE)
    L.poly(s([(130, 503), (140, 497), (152, 503), (160, 499), (160, 626), (136, 626), (134, 560)]), HOSE_SCH)
    L.poly(s([(54, 494), (60, 497), (60, 626), (54, 626)]), HOSE_SCH)
    tupfen(L, [(62, 506), (132, 506), (132, 620), (62, 620)], (75, 67, 58), 26, 3)
    tupfen(L, [(62, 506), (132, 506), (132, 620), (62, 620)], (83, 75, 64), 14, 4)
    tupfen(L, [(138, 506), (158, 506), (158, 620), (138, 620)], (58, 50, 42), 8, 5)
    tupfen(L, [(86, 462), (124, 462), (124, 492), (86, 492)], (70, 72, 82), 12, 6)
    tupfen(L, [(86, 462), (124, 462), (124, 492), (86, 492)], (62, 64, 74), 8, 7)
    L.linie(s(bezier((60, 498), (58, 560), (60, 626))), TUSCHE, LW)
    L.linie(s(bezier((72, 520), (88, 530), (104, 548))), FALTE_H, LW * 0.8)
    L.linie(s(bezier((66, 566), (84, 574), (102, 590))), FALTE_H, LW * 0.8)
    L.linie(s(bezier((112, 512), (120, 540), (118, 572))), FALTE_H, LW * 0.7)
    L.linie(s(bezier((134, 506), (136, 560), (136, 626))), TUSCHE, LW * 0.9)
    L.linie(s(SAUM), TUSCHE, LW)
    L.linie(s([(52.5, 414), (52.5, 626)]), TUSCHE, LW)
    lay = L.ergebnis()
    bereich = np.zeros((H, W), np.uint8)
    cv2.fillPoly(bereich, [np.int32(s(BEREICH))], 1)
    bereich = bereich.astype(bool)
    yy, xx = np.mgrid[0:H, 0:W] / F
    saum_y = np.interp(xx, [p[0] for p in SAUM], [p[1] for p in SAUM])
    # Ränder unten und rechts weich in das Original übergehen lassen (Farbe, nicht Alpha der Figur)
    riemen_sp = xx <= 83
    rampe = np.clip((626 - yy) / 14.0, 0, 1) * np.where(riemen_sp, np.clip((yy - 413) / 10.0, 0, 1), np.clip((yy - 430) / 14.0, 0, 1)) * np.where(yy > 508, np.clip((160 - xx) / 8.0, 0, 1), 1)
    lay[..., 3] = (lay[..., 3] * bereich * rampe).astype(np.uint8)
    neu = auftragen(g, lay)
    # Griffende rechts der Faust → Robe
    griff = np.zeros((H, W), np.uint8)
    cv2.fillPoly(griff, [np.int32(s([(189, 475), (222, 475), (227, 485), (222, 498), (189, 498)]))], 1)
    griff = cv2.dilate(griff, np.ones((9, 9), np.uint8)).astype(bool)
    def ton(y0, y1, x0, x1, pz):
        r = g[y0 * F:y1 * F, x0 * F:x1 * F, :3].reshape(-1, 3).astype(np.float32)
        r = r[r.mean(1) > 50]
        return tuple(int(v) for v in np.percentile(r, pz, axis=0))
    schatten = ton(468, 475, 192, 232, 50)
    robe_d, robe_h = ton(478, 520, 236, 252, 45), ton(500, 522, 188, 232, 85)
    # Robe unter dem Ärmel, Freiform entlang der unteren Ärmelkontur (keine Rechteckkanten)
    AERMEL = [(189, 461), (196, 461.5), (201, 461), (206, 460), (210, 467), (220, 469.5), (231, 471), (238, 472)]
    UNTEN = [(240, 473), (240, 506), (228, 508), (216, 505), (204, 508), (194, 505), (189, 507)]
    form = AERMEL + UNTEN
    L2 = Leinwand(W, H)
    L2.poly(s(form), robe_d)
    # Schattenstufe unter dem Ärmel, Unterkante parallel zur Ärmelkante, unregelmäßig
    sch_unten = [(238, 482), (230, 481), (222, 484), (214, 479), (207, 482), (200, 476), (193, 479), (189, 476)]
    L2.poly(s(AERMEL + sch_unten), schatten)
    # schräge Falten: helle Bahnen von unten links nach oben rechts, spitz auslaufend
    L2.poly(s([(192, 507), (199, 507), (212, 486), (209, 485)]), robe_h)
    L2.poly(s([(210, 507), (217, 507), (229, 487), (226, 486)]), robe_h)
    L2.linie(s(bezier((200, 505), (208, 494), (214, 488))), tuple(int(v * 0.85) for v in robe_d), LW * 0.8)
    L2.linie(s(AERMEL), TUSCHE, LW)  # untere Ärmelkontur bis an die Faust
    L2.linie(s(bezier((189, 461), (191.5, 482), (188.5, 504))), TUSCHE, LW)  # Faust rechts, schließt an die Ärmelkontur an
    lay2 = L2.ergebnis()
    weich = np.clip(np.minimum((508 - yy) / 5.0, (240 - xx) / 6.0), 0, 1)
    lay2[..., 3] = (lay2[..., 3] * weich).astype(np.uint8)
    neu = auftragen(neu, lay2)
    # Haut der Faust aus dem Original zurück (der Malbereich reicht bis an die Hand), Kontur an der echten Kante
    o = g[..., :3].astype(int)
    haut = (o[..., 0] > 190) & (o[..., 0] - o[..., 2] > 28) & (o[..., 1] > 140)
    hb = np.zeros((H, W), bool)
    hb[448 * F:510 * F, 144 * F:192 * F] = True
    haut &= hb
    from scipy import ndimage as nd
    lab, n = nd.label(haut)
    if n:
        haut = lab == (np.argmax(nd.sum(haut, lab, range(1, n + 1))) + 1)
        haut = nd.binary_fill_holes(haut)
        neu[haut] = g[haut]
        zu = nd.binary_fill_holes(cv2.morphologyEx(haut.astype(np.uint8), cv2.MORPH_CLOSE,
                                                   cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))).astype(bool))
        luecke = zu & ~haut & (xx < 157)
        if luecke.any():  # Kerbe, wo der Griff zwischen den Fingern lag: mit Hautschattenton schließen
            neu[luecke, :3] = np.median(g[haut][:, :3], 0).astype(np.uint8) * np.array([0.9, 0.86, 0.86])
            neu[luecke, 3] = 255
        haut = haut | luecke
        kante = []
        for y in range(452 * F, 507 * F, 4):
            xs = np.where(haut[y, 140 * F:175 * F])[0]
            if len(xs):
                kante.append((140 * F + xs[0] - 0.5, y))
        L4 = Leinwand(W, H)
        L4.linie([(x / 1, y / 1) for x, y in kante], TUSCHE, LW)
        neu = auftragen(neu, L4.ergebnis())
    neu[..., 3] = cv2.GaussianBlur(neu[..., 3], (3, 3), 0.5)
    ziel = os.path.join(KORR, "cali_profil_v9.png")
    speichere(neu, ziel)
    vorher = cv2.resize(lade(pfad("figuren", "cali", "cali_ansicht2.png")), None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    tafel("Asset A2 v4 · Cali im Profil ohne Schleuder, Hüfte neu gemalt (Einst. 32, 38, 48)", vorher, neu,
          [("Hüfte", [80, 850, 340, 1110]), ("Faust und Robe rechts", [280, 880, 470, 1030]),
           ("zwischen den Stiefeln", [230, 1360, 330, 1530])],
          os.path.join(PRUEF, "A2_cali_profil_vergleich.png"), ganz_hoehe=760,
          notiz="Hüfte gemalt: Robenkante, Tunika mit Saum und Gürtelende, Hose mit Falten; Zelltöne mit Tupfen (v3). Papierweiß transparent.")
    print(ziel)


if __name__ == "__main__":
    main()
