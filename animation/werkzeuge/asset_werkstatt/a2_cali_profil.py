"""Asset A2 v2: Cali im Profil (cali_ansicht2) ohne Schleuder – Hüfte neu GEMALT (Einst. 32, 38, 48, Profile).

v1 hatte die Fläche aufgefüllt (Blöcke, Treppen, lose Linien). v2 malt die Hüftpartie als Zeichnung neu:
- Robenkante links (Robengrau mit Schattenstufe, Tusche-Innenkante),
- Tunika (blau) bis zum ausgefransten Saum, Schattenstufe, zwei Falten, Gürtelende mit runder Spitze,
- Hose darunter mit Vorderkante, drei Falten und einer Schattenstufe zur Rückseite,
- Malstruktur aus dem Sheet (Helligkeitsstruktur unberührter Stellen derselben Kleidung) → keine leere Fläche,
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
RIEMEN, RIEMEN_SCH = (104, 74, 62), (80, 58, 50)
HAUT_SCH = (204, 160, 142)
FALTE_T, FALTE_H = (44, 44, 54), (54, 46, 40)
LW = 2.6

BEREICH = [(44, 430), (150, 430), (150, 446), (158, 450), (158, 508), (160, 510), (160, 626),
           (44, 626)]
SAUM = [(54, 494), (64, 500), (72, 494), (82, 502), (92, 495), (104, 503), (116, 496), (128, 504), (140, 497),
        (152, 503), (160, 499)]


def s(pts):
    return [(x * F, y * F) for x, y in pts]


def struktur(hw, saat, staerke=0.05, laenge=9.0):
    """Malstruktur wie im Sheet: feine senkrechte Pinselstreifen (Stoff), Mittel 1.0, ohne Kachelmuster."""
    rng = np.random.default_rng(saat)
    n = rng.standard_normal(hw).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), sigmaX=1.6, sigmaY=laenge)
    n2 = cv2.GaussianBlur(rng.standard_normal(hw).astype(np.float32), (0, 0), 7)
    n = n / (n.std() + 1e-6) * 0.7 + n2 / (n2.std() + 1e-6) * 0.3
    return 1.0 + np.clip(n, -2.5, 2.5) * staerke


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
    L = Leinwand(W, H)
    # Robenkante links
    L.poly(s([(44, 430), (54, 430), (54, 626), (44, 626)]), ROBE)
    L.poly(s([(49, 430), (54, 430), (54, 626), (50, 626)]), ROBE_SCH)
    # Tunika bis zum Saum
    L.poly(s([(54, 430), (94, 430), (94, 442), (150, 446), (158, 450), (158, 500)] + SAUM[::-1]), TUNIKA)
    L.poly(s([(54, 430), (66, 430), (68, 470), (64, 500), (54, 494)]), TUNIKA_SCH)
    L.poly(s([(118, 446), (150, 446), (158, 450), (158, 500), (152, 503), (140, 497), (128, 504), (126, 470)]), TUNIKA_SCH)
    L.linie(s(bezier((92, 448), (96, 470), (94, 494))), FALTE_T, LW * 0.8)
    L.linie(s(bezier((110, 452), (113, 474), (110, 496))), FALTE_T, LW * 0.7)
    # Beutelboden (war vom Schleudergriff verdeckt): runder Abschluss in Leder mit Schattenstufe
    beutel = [(95, 430), (149, 430)] + bezier((149, 430), (148, 456), (98, 458), (95, 432), n=20)[::-1][::-1]
    L.poly(s(beutel), BEUTEL)
    L.linie(s(beutel[2:]), TUSCHE, LW)
    # Gürtelende
    riemen = [(68, 430), (80, 430), (80, 456)] + bezier((80, 456), (80, 466), (68, 466), (68, 456), n=10)[1:]
    L.poly(s(riemen), RIEMEN)
    L.poly(s([(76, 430), (80, 430), (80, 456), (76, 462)]), RIEMEN_SCH)
    L.linie(s(riemen[1:] + [(68, 430)]), TUSCHE, LW)
    L.kreis(74 * F, 448 * F, 1.6 * F, (60, 40, 34))
    # Hose
    L.poly(s(SAUM + [(160, 626), (54, 626)]), HOSE)
    L.poly(s([(130, 503), (140, 497), (152, 503), (160, 499), (160, 626), (136, 626), (134, 560)]), HOSE_SCH)
    L.poly(s([(54, 494), (60, 497), (60, 626), (54, 626)]), HOSE_SCH)
    L.linie(s(bezier((60, 498), (58, 560), (60, 626))), TUSCHE, LW)
    L.linie(s(bezier((72, 520), (88, 530), (104, 548))), FALTE_H, LW * 0.8)
    L.linie(s(bezier((66, 566), (84, 574), (102, 590))), FALTE_H, LW * 0.8)
    L.linie(s(bezier((112, 512), (120, 540), (118, 572))), FALTE_H, LW * 0.7)
    L.linie(s(bezier((134, 506), (136, 560), (136, 626))), TUSCHE, LW * 0.9)
    L.linie(s(SAUM), TUSCHE, LW)
    L.linie(s([(54, 430), (54, 626)]), TUSCHE, LW)
    lay = L.ergebnis()
    bereich = np.zeros((H, W), np.uint8)
    cv2.fillPoly(bereich, [np.int32(s(BEREICH))], 1)
    bereich = bereich.astype(bool)
    yy, xx = np.mgrid[0:H, 0:W] / F
    saum_y = np.interp(xx, [p[0] for p in SAUM], [p[1] for p in SAUM])
    tex = np.where(xx < 54, struktur((H, W), 1), np.where(yy < saum_y, struktur((H, W), 2), struktur((H, W), 3, 0.06)))
    lay_rgb = lay[..., :3].astype(np.float32)
    dunkel = lay_rgb.mean(2) < 60
    lay_rgb = np.where((bereich & ~dunkel)[..., None], lay_rgb * tex[..., None], lay_rgb)
    lay[..., :3] = np.clip(lay_rgb, 0, 255).astype(np.uint8)
    # Ränder unten und rechts weich in das Original übergehen lassen (Farbe, nicht Alpha der Figur)
    rampe = np.clip((626 - yy) / 14.0, 0, 1) * np.clip((yy - 430) / 8.0, 0, 1) * np.where(yy > 508, np.clip((160 - xx) / 8.0, 0, 1), 1)
    lay[..., 3] = (lay[..., 3] * bereich * rampe).astype(np.uint8)
    neu = auftragen(g, lay)
    # Griffende rechts der Faust → Robe
    griff = np.zeros((H, W), np.uint8)
    cv2.fillPoly(griff, [np.int32(s([(189, 475), (222, 475), (227, 485), (222, 498), (189, 498)]))], 1)
    griff = cv2.dilate(griff, np.ones((5, 5), np.uint8)).astype(bool)
    quelle = neu.copy()
    for x in range(186 * F, 232 * F):  # Robenfalten laufen von unten durch (nur im Griffumriss)
        ys = np.where(griff[:, x])[0]
        if len(ys):
            neu[ys, x, :3] = quelle[ys.max() + 3, x, :3]
    w_ = cv2.GaussianBlur(griff.astype(np.float32), (0, 0), 2.0)
    w_ = np.where(griff, 1.0, w_)[..., None]
    neu[..., :3] = (neu[..., :3] * w_ + quelle[..., :3] * (1 - w_)).astype(np.uint8)
    L2 = Leinwand(W, H)
    L2.linie(s(bezier((190, 475), (204, 478), (218, 474), (232, 477))), (64, 58, 54), LW * 0.9)  # Ärmelsaum
    # Faust: Kontur links neu, rechts geschlossen
    L2.linie(s(bezier((190, 470), (193, 486), (189, 502))), TUSCHE, LW)
    neu = auftragen(neu, L2.ergebnis())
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
    tafel("Asset A2 v2 · Cali im Profil ohne Schleuder, Hüfte neu gemalt (Einst. 32, 38, 48)", vorher, neu,
          [("Hüfte", [80, 850, 340, 1110]), ("Faust und Robe rechts", [280, 880, 470, 1030]),
           ("zwischen den Stiefeln", [230, 1360, 330, 1530])],
          os.path.join(PRUEF, "A2_cali_profil_vergleich.png"), ganz_hoehe=760,
          notiz="Hüfte gemalt: Robenkante, Tunika mit Saum und Gürtelende, Hose mit Falten; Malstruktur aus dem Sheet. Papierweiß transparent.")
    print(ziel)


if __name__ == "__main__":
    main()
