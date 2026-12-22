"""Asset A (Teil 2): Cali im Profil (cali_ansicht2) ohne Schleuder: kein Messingrohr an der Hüfte, kein Holzgriff,
kein Riemen (Einst. 32, 38, 48 und alle Profile).

Die Schleuderteile werden über gezeichnete Polygone (Quellpixel) maskiert und mit den umliegenden Stoffen
aufgefüllt (Inpainting), danach flach in Zellflächen gesetzt (Median, Neuquantisierung der Region) und die
Konturen der Kleidung als Tuschelinien nachgezogen. Die Faust bleibt (sie war schon geschlossen).
Ausgabe 2-fach: assets/korrigiert/cali_profil_v9.png (582×1630).

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/a2_cali_profil.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
FERNROHR = [(52, 431), (82, 433), (86, 452), (85, 472), (82, 476), (84, 522), (78, 531), (56, 531), (50, 522),
            (52, 476), (44, 472), (44, 458), (51, 452)]
GABEL_OBEN = [(80, 448), (112, 452), (150, 470), (152, 492), (138, 494), (110, 478), (82, 472)]
GABEL_UNTEN = [(86, 515), (95, 505), (128, 490), (140, 494), (136, 510), (112, 526), (94, 534), (86, 528)]
RIEMEN_L = [(114, 500), (134, 500), (136, 560), (135, 600), (126, 614), (114, 600), (115, 560)]
RIEMEN_R = [(139, 498), (156, 498), (155, 560), (150, 600), (140, 618), (126, 622), (120, 612), (134, 602), (140, 560)]
GRIFF = [(188, 474), (222, 474), (226, 484), (222, 497), (188, 497)]
FAUST = [(148, 450), (191, 450), (191, 508), (148, 508)]


def main():
    q = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_ansicht2.png")))
    H, W = q.shape[:2]
    m = np.zeros((H, W), np.uint8)
    for poly in (FERNROHR, GABEL_OBEN, GABEL_UNTEN, RIEMEN_L, RIEMEN_R, GRIFF):
        cv2.fillPoly(m, [np.int32(poly)], 1)
    m = cv2.dilate(m, np.ones((3, 3), np.uint8))
    hand = np.zeros_like(m)
    cv2.fillPoly(hand, [np.int32(FAUST)], 1)
    rgb = q[..., :3].astype(int)
    haut = (rgb[..., 0] > 190) & (rgb[..., 0] - rgb[..., 2] > 25)
    hand_haut = cv2.dilate(((hand > 0) & haut).astype(np.uint8), np.ones((3, 3), np.uint8))
    m[hand_haut > 0] = 0
    # Auffüllen spaltenweise: Über dem Tunikasaum kommt der Stoff von oben, darunter (Hose) von unten.
    # So laufen die senkrechten Falten von Tunika, Hose und Robe glatt durch, ohne Wischflecken.
    lum = rgb.mean(2)
    reg = m > 0
    neu = q.copy()

    def saum(x):  # Tunikasaum (Quellpixel), von der Hüfte nach vorn leicht fallend
        return 474 + (x - 44) * 0.11

    TUNIKA, ROBE_INNEN = (67, 68, 73), (90, 81, 76)
    HOSE, HOSE_SCH = (83, 73, 64), (62, 53, 45)
    yy, xx = np.mgrid[0:H, 0:W]
    ueber = yy < saum(xx)
    zone_t = reg & ueber & (xx < 186)
    zone_h = reg & ~ueber & (xx < 186)
    neu[..., :3][zone_t] = TUNIKA
    neu[..., :3][zone_h] = HOSE
    neu[..., :3][zone_h & ((xx > 155) | (yy > 612))] = HOSE_SCH  # Rückseite des Beins im Robenschatten
    neu[..., :3][reg & (xx < 50)] = ROBE_INNEN  # Innenseite der Robe am linken Rand
    # Griffende rechts der Faust liegt auf der Robe: von oben/unten auffüllen (Falten laufen durch)
    for x in range(186, W):
        ys = np.where(reg[:, x])[0]
        if not len(ys):
            continue
        mitte = (ys.min() + ys.max()) / 2
        for y in ys:
            schritt = -1 if y < mitte else 1
            y2 = y
            while 0 <= y2 < H and (reg[y2, x] or lum[y2, x] < 45):
                y2 += schritt
            y2 = min(max(y2, 0), H - 1)
            neu[y, x, :3] = q[y2, x, :3]
    neu[..., 3][reg] = np.where(q[..., 3][reg] > 0, 255, 0)
    # flach setzen (waagerechter Median, entfernt Streifen aus Einzelpixeln)
    med = cv2.medianBlur(neu[..., :3], 5)
    neu[..., :3][reg] = med[reg]
    grenze = np.zeros((H, W), bool)
    gross = cv2.resize(neu, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    gross[..., 3] = np.where(gross[..., 3] > 127, 255, 0).astype(np.uint8)
    # Konturen nachziehen: Tunikasaum, Hosenkante, Robenfalte, Faust links
    L = Leinwand(gross.shape[1], gross.shape[0])
    L.maske(cv2.resize(grenze.astype(np.uint8), (gross.shape[1], gross.shape[0]), interpolation=cv2.INTER_NEAREST) > 0, (62, 48, 46))

    def s(pts):
        return [(x * F, y * F) for x, y in pts]
    L.linie(s(bezier((50, 475), (100, 480), (148, 486))), TUSCHE, 2.4)  # Tunikasaum über der Hose
    L.linie(s([(50, 436), (50, 530)]), TUSCHE, 2.0)  # Robeninnenkante
    L.linie(s(bezier((148, 452), (146, 480), (150, 506))), TUSCHE, 2.4)       # Faust: Kontur zur Körperseite
    L.linie(s(bezier((190, 470), (192, 486), (188, 502))), TUSCHE, 2.4)       # Faust vorn (Griff weg)
    gross = auftragen(gross, L.ergebnis())
    gross[..., 3] = cv2.GaussianBlur(gross[..., 3], (3, 3), 0.5)
    ziel = os.path.join(KORR, "cali_profil_v9.png")
    speichere(gross, ziel)
    vorher = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    tafel("Asset A2 · Cali im Profil ohne Schleuder (Einst. 32, 38, 48)", vorher, gross,
          [("Hüfte: Messing, Gabel, Riemen", [80, 850, 320, 1110]), ("Faust und Griffende", [280, 880, 460, 1030])],
          os.path.join(PRUEF, "A2_cali_profil_vergleich.png"), ganz_hoehe=760,
          notiz="Schleuder per Inpainting entfernt und flach gesetzt; Kleidungskonturen nachgezogen. Faust bleibt.")
    print(ziel)


if __name__ == "__main__":
    main()
