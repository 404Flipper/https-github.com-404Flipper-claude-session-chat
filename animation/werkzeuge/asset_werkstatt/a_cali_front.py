"""Asset A: Cali von vorn (aus cali_ansicht1) ohne Schleuder, mit Kapuzenschatten (Einst. 18, 30, 46 …).

Ausgaben (2-fach, 782×1626, gleiches Seitenverhältnis wie cali_ansicht1 → Rig-Stifte und pos/hoehe gelten weiter):
  assets/korrigiert/cali_front_v9.png           ohne Schleuder, Gesicht wie im Sheet
  assets/korrigiert/cali_front_kapuze_v9.png    dazu der Kapuzenschatten über Nase und Mund

Schleuder: Alles links der Robenkontur wird transparent (kein Rechteck, keine Kerbe), die Robenkante
bekommt eine durchgehende Tuschelinie, Holzreste auf der Robe werden mit Robengrau und Faltenlinie
geschlossen. Die Hand, die den Griff hielt, wird als geschlossene Faust neu gezeichnet.

Kapuzenschatten: deckend, Hautton eine Stufe dunkler, nur unterhalb der Augen. Die Oberkante ist ein
Bogen parallel zur Kapuzenöffnung (in der Mitte am höchsten, zu den Wangen hin tiefer), die Fläche reicht
bis an die Gesichtskontur (kein heller Streifen am Wangenrand) und über den Hals. Augen frei, Iris grau wie im Sheet.

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/a_cali_front.py
"""
import os

import cv2
import numpy as np
from scipy import ndimage as nd

from gemeinsam import (KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, lade, pfad,
                       speichere, tafel)

F = 2  # Ausgabe 2-fach
HAUT = (238, 202, 172)
HAUT_SCH = (196, 154, 134)
ROBE = (131, 126, 120)
ROBE_SCH = (104, 98, 94)
LW = 2.6  # Tuschebreite bei 2-fach

# Schnittkante links (Quellpixel): links davon ist alles Schleuder → transparent
SCHNITT = [(0, 395), (64, 395), (62, 410), (58, 431), (70, 441), (86, 452), (84, 470), (86, 490), (92, 506),
           (106, 510), (107, 515), (104, 540), (100, 570), (96, 600), (93, 630), (92, 650), (93, 668), (0, 668)]
ROBENKANTE = [(106, 509), (107, 515), (104, 540), (100, 570), (96, 600), (93.5, 630), (93, 640)]
FAUST = [(86, 452), (99, 456), (113, 462), (113.5, 480), (112, 498), (106, 507), (96, 507), (90, 501), (86, 489),
         (84.5, 472)]


def s(pts):
    return [(x * F, y * F) for x, y in pts]


def schleuder_weg(img):
    H, W = img.shape[:2]
    cut = np.zeros((H, W), np.uint8)
    cv2.fillPoly(cut, [np.int32(s(SCHNITT))], 1)
    faust = np.zeros((H, W), np.uint8)
    cv2.fillPoly(faust, [np.int32(s(FAUST))], 1)
    cut[faust > 0] = 0
    img = img.copy()
    img[cut > 0, 3] = 0
    # Holzreste auf der Robe (rechts der Schnittkante, unter der Hand): braun → Robengrau
    rgb = img[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    sat = (mx - mn) / (mx + 1)
    braun = (sat > 0.18) & (rgb[..., 0] > rgb[..., 2] + 12) & (rgb.mean(2) < 175)
    kasten = np.zeros((H, W), bool)
    kasten[490 * F:560 * F, 92 * F:128 * F] = True
    holz = braun & kasten & (cut == 0) & (faust == 0) & (img[..., 3] > 0)
    holz = cv2.dilate(holz.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (cut == 0) & (faust == 0)
    L = Leinwand(W, H)
    L.maske(holz, ROBE)
    # Faltenlinie, wo das Holz die Robe gekreuzt hat (folgt dem Faltenverlauf der Robe nach unten)
    L.linie(s(bezier((111, 512), (112, 530), (110, 552))), ROBE_SCH, LW * 0.9)
    # Durchgehende Außenkontur der Robe unter der Hand
    L.linie(s(ROBENKANTE), TUSCHE, LW * 1.1)
    # Geschlossene Faust (Calis rechte Hand), hängt am Ärmel
    L.poly(s(FAUST), HAUT)
    L.poly(s([(86, 452), (99, 456), (100, 462), (90, 466), (85, 470)]), HAUT_SCH)  # Schatten unter dem Ärmelsaum
    L.poly(s([(85, 470), (90, 466), (92, 488), (96, 506), (90, 501), (86, 489)]), HAUT_SCH)  # Körperseite
    L.linie(s(bezier((92, 474), (95, 484), (101, 490))), TUSCHE, LW * 0.8)  # Daumen
    L.linie(s(bezier((95, 495), (100, 499), (106, 497))), TUSCHE, LW * 0.7)  # Fingerfalte
    L.linie(s(bezier((104, 486), (108, 489), (111, 488))), TUSCHE, LW * 0.7)
    L.linie(s(FAUST[1:] + [FAUST[0]]), TUSCHE, LW)
    L.linie(s([(58, 431), (70, 441), (86, 452), (99, 456), (113, 462)]), TUSCHE, LW)  # Ärmelsaum
    img = auftragen(img, L.ergebnis())
    return img


def augen_gruen(img):
    """Iris grün wie im Sheet, etwas klarer (nur Iris, nicht Weiß, nicht Lid)."""
    img = img.copy()
    H, W = img.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W] / F
    rgb = img[..., :3].astype(np.float32)
    lum = rgb.mean(2)
    mx, mn = rgb.max(2), rgb.min(2)
    haut = (rgb[..., 0] > 190) & (rgb[..., 0] - rgb[..., 2] > 30)
    kreis = np.zeros((H, W), bool)
    for cx, cy in ((191.5, 112.5), (250.5, 112.5)):  # Iriskreise, Lidstriche liegen außerhalb
        kreis |= (xx - cx) ** 2 + (yy - cy) ** 2 <= 6.8 ** 2
    iris = kreis & (lum > 70) & (lum < 185) & ~haut & ((mx - mn) < 60)
    hsv = cv2.cvtColor(img[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 0][iris] = 62  # OpenCV-Farbton ≈ 124° (Grün mit Blaustich wie im Sheet)
    hsv[..., 1][iris] = np.maximum(hsv[..., 1][iris], 95)
    img[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return img


def kapuzenschatten(img):
    H, W = img.shape[:2]
    rgb = img[..., :3].astype(int)
    lum = rgb.mean(2)
    haut = (rgb[..., 0] > 160) & (rgb[..., 0] - rgb[..., 2] > 32) & (rgb[..., 0] - rgb[..., 1] > 18)
    yy, xx = np.mgrid[0:H, 0:W] / F
    # Bogen parallel zur Kapuzenöffnung: Mitte (x 223) bei y 124, zu den Wangen hin tiefer
    oben = 124.0 + 13.0 * ((xx - 223.0) / 45.0) ** 2
    zone = (yy >= oben) & (yy <= 216) & (xx > 172) & (xx < 276)
    kern = haut & zone
    lab, n = nd.label(kern)
    groesse = nd.sum(kern, lab, range(1, n + 1))
    # Gesicht und Hals: große Hautflächen in der Zone (Ohren liegen außerhalb der Zone)
    flaeche = np.isin(lab, [i + 1 for i, g in enumerate(groesse) if g > 300 * F * F])
    # Linien im Gesicht (Nase, Mund, Wangenstrich) gehören zur Fläche: Löcher füllen
    flaeche = nd.binary_fill_holes(flaeche) & zone
    # Bis an die Tusche heran: Übergangspixel (nicht dunkel) am Rand mitnehmen → kein heller Streifen
    rand = cv2.dilate(flaeche.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & zone & (lum > 95)
    flaeche = flaeche | rand
    farbe = np.array(HAUT_SCH, np.float32)
    # Farbe aus dem echten Hautton des Gesichts ableiten (eine Stufe dunkler, leicht ins Rötlich-Violette)
    probe = img[110 * F:150 * F, 200 * F:250 * F, :3].reshape(-1, 3).astype(np.float32)
    ph = probe[(probe[:, 0] > 200) & (probe[:, 0] - probe[:, 2] > 35)]
    if len(ph):
        farbe = np.median(ph, axis=0) * np.array([0.80, 0.74, 0.79])
    L = Leinwand(W, H)
    L.maske(flaeche, tuple(int(v) for v in farbe))
    over = L.ergebnis()
    img = auftragen(img, over)
    # Kinnlinie und Gesichtskontur bleiben (dunkle Pixel wurden nicht übermalt)
    return img, flaeche, tuple(int(v) for v in farbe)


def main():
    q = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_ansicht1.png")))
    gross = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    gross[..., 3] = np.where(gross[..., 3] > 127, 255, 0).astype(np.uint8)
    ohne = schleuder_weg(gross)
    # Iris bleibt grau wie im Sheet cali.png (Entscheidung Phil/Zid, Commit c6884f1): keine Umfärbung
    ohne[..., 3] = cv2.GaussianBlur(np.where(ohne[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    speichere(ohne, os.path.join(KORR, "cali_front_v9.png"))
    mit, flaeche, farbe = kapuzenschatten(ohne)
    speichere(mit, os.path.join(KORR, "cali_front_kapuze_v9.png"))
    vorher = gross
    tafel("Asset A · Cali von vorn: ohne Schleuder, Kapuzenschatten (Einst. 18, 30, 46 …)", vorher, mit,
          [("Gesicht / Kapuzenschatten", [340, 180, 560, 420]),
           ("Robe links und Faust (ohne Kerbe)", [100, 850, 260, 1100])],
          os.path.join(PRUEF, "A_cali_front_kapuze_vergleich.png"), ganz_hoehe=760,
          notiz=f"Schattenfarbe {'#%02X%02X%02X' % farbe} (Hautton eine Stufe dunkler), deckend; Augen frei, Iris grau wie im Sheet; Schleuder, Holz und Messing entfernt.")
    print("ok", farbe)


if __name__ == "__main__":
    main()
