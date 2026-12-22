"""Asset E: Calis Hand mit Beere (Einst. 6, 39, 71).

Quelle: cali_ansicht1.png, Ausschnitt [0.62, 0.46, 1.0, 0.7] (wie bisher in den Szenen), 4-fach mit
zeichenwerkstatt.effekte_kampf.nah_hochrechnen. Die alte Hand (offene Faust mit dem Loch des
Schleudergriffs) wird vollständig neu gezeichnet: geschlossene Faust, Daumen vorn, Beere zwischen
Daumen und Zeigefinger, warme Tuschekontur. Rechts neben der Hand ist der Ausschnitt transparent,
Alpha hart, kein Saum.

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/e_cali_hand_beere.py
"""
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as nd

from gemeinsam import (KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, lade, pfad, speichere, tafel,
                       farbe_ausbluten)
from zeichenwerkstatt.effekte_kampf import nah_hochrechnen

BOX = [242, 374, 391, 569]  # = Ausschnitt [0.62,0.46,1.0,0.7] von 391x813
FAKTOR = 4
HAUT = (234, 202, 174)
HAUT_SCH = (196, 154, 134)
HAUT_LICHT = (246, 222, 198)
BEERE = (190, 62, 32)
BEERE_SCH = (128, 36, 26)
BEERE_LICHT = (232, 112, 60)
GLANZ = (255, 236, 214)
LW = 5.5  # Tuschebreite (Pixel im 4-fach-Ausschnitt), wie die Linien des Sheets


def faust_maske(basis):
    h = basis.astype(int)
    r, g, b = h[..., 0], h[..., 1], h[..., 2]
    haut = (r > 140) & (r - b > 35) & (r - g > 20) & (basis[..., 3] > 128)
    kasten = np.zeros(haut.shape, bool)
    kasten[290:540, 355:530] = True
    haut &= kasten
    lab, n = nd.label(haut)
    k = np.argmax(nd.sum(haut, lab, range(1, n + 1))) + 1
    m = cv2.morphologyEx((lab == k).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
    return nd.binary_fill_holes(m)


def main():
    import os
    tmp = os.path.join(KORR, "_basis_hand.png")
    os.makedirs(KORR, exist_ok=True)
    nah_hochrechnen(pfad("figuren", "cali", "cali_ansicht1.png"), BOX, FAKTOR, tmp)
    basis = lade(tmp)
    os.remove(tmp)
    H, W = basis.shape[:2]
    m = faust_maske(basis)

    L = Leinwand(W, H)
    # Die Zeichnung des Sheets bleibt (Außenkontur, Knöchel, Ärmelsaum). Neu gemalt wird nur das Loch der
    # offenen Faust, in dem der Schleudergriff saß: Es wird mit Haut geschlossen, die Beere sitzt darin,
    # die alte Hakenlinie wird zum Daumen, der oben auf der Beere liegt.
    innen = cv2.erode(m.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    loch = np.zeros_like(innen)
    cv2.ellipse(loch.view(np.uint8), (433, 440), (30, 66), 8, 0, 360, 1, -1)
    loch &= innen
    # Ganze Handfläche flach neu tönen (2 Stufen), Linien des Sheets bleiben
    lum = basis[..., :3].astype(int).mean(axis=2)
    rgb = basis[..., :3].astype(int)
    grau = (rgb.max(axis=2) - rgb.min(axis=2)) < 40
    flaeche = innen & ((lum > 110) | (grau & (lum > 80))) & ~loch
    flaeche[:, :400] &= lum[:, :400] > 110  # Körperseite: Robenlinie bleibt
    L.maske(flaeche & (basis[..., 0] >= 214) & ~grau, HAUT)
    L.maske(flaeche & ((basis[..., 0] < 214) | grau), HAUT_SCH)
    L.maske(loch, HAUT)
    sch = loch.copy()
    sch[:, 418:] = False
    L.maske(sch, HAUT_SCH)

    # Daumen: liegt vorn an der Faust, zeigt nach unten, die Kuppe drückt oben auf die Beere
    links_k = bezier((414, 366), (410, 390), (416, 414), (424, 428))
    kuppe = bezier((424, 428), (432, 440), (450, 438), (454, 424))
    rechts_k = bezier((454, 424), (458, 404), (452, 384), (446, 366))
    form = links_k + kuppe[1:] + rechts_k[1:] + [(430, 360)]
    L.poly(form, HAUT)
    L.poly(bezier((414, 360), (410, 390), (416, 414), (424, 428)) + [(432, 424), (424, 392), (422, 360)], HAUT_SCH)
    L.linie(links_k, TUSCHE, LW * 0.9)
    L.linie(kuppe, TUSCHE, LW)
    L.linie(rechts_k, TUSCHE, LW)
    L.linie(bezier((436, 424), (444, 428), (450, 420)), (170, 120, 104), 2.4)  # Nagel
    L.linie(bezier((438, 424), (440, 414), (448, 410)), (170, 120, 104), 2.0)

    # Beere zwischen Daumen (oben) und Zeigefinger (unten)
    bx, by, br = 436, 456, 24
    L.kreis(bx, by, br, BEERE)
    L.ellipse(bx - 6, by + 7, br * 0.78, br * 0.66, BEERE_SCH)
    L.ellipse(bx + 3, by - 4, br * 0.74, br * 0.70, BEERE)
    L.ellipse(bx + 8, by - 9, br * 0.40, br * 0.34, BEERE_LICHT)
    L.ellipse(bx + 9, by - 12, 5.0, 3.6, GLANZ)
    L.kreis(bx, by, br, None, TUSCHE, LW * 0.85)
    # Daumenkuppe liegt über dem oberen Rand der Beere
    kuppe2 = bezier((424, 426), (432, 442), (450, 440), (455, 424))
    L.poly([(424, 412)] + kuppe2 + [(455, 410)], HAUT)
    L.linie(kuppe2, TUSCHE, LW)
    L.linie(bezier((436, 428), (444, 432), (451, 424)), (170, 120, 104), 2.4)  # Nagel

    # Zeigefinger unter der Beere: eingeschlagenes Glied, Linie zur Vorderkante
    L.linie(bezier((408, 470), (420, 482), (440, 482), (458, 474)), TUSCHE, LW)
    L.linie(bezier((414, 494), (430, 500), (448, 496)), TUSCHE, LW * 0.7)

    over = L.ergebnis()
    neu = auftragen(basis, over)
    # Alpha: transparent rechts neben der Hand bleibt, die Hand ist deckend; Alpha hart
    a = neu[:, :, 3]
    neu[:, :, 3] = np.where(a > 127, 255, 0).astype(np.uint8)
    neu[:, :, 3] = cv2.GaussianBlur(neu[:, :, 3], (3, 3), 0.5)
    ziel = os.path.join(KORR, "cali_hand_beere.png")
    speichere(neu, ziel)

    # Vergleichstafel: vorher = alter Ausschnitt 4-fach, wie ihn die Szene hochrechnet (Lanczos), mit Beere als
    # eigener Figur wie in Einst. 6/39
    q = lade(pfad("figuren", "cali", "cali_ansicht1.png"))[BOX[1]:BOX[3], BOX[0]:BOX[2]]
    vorher = cv2.resize(farbe_ausbluten(q), None, fx=FAKTOR, fy=FAKTOR, interpolation=cv2.INTER_LANCZOS4)
    tafel("Asset E · Calis Hand mit Beere (Einst. 6, 39, 71)", vorher, neu,
          [("Faust", [360, 290, 520, 530]), ("Kontur rechts (kein Saum)", [470, 300, 560, 440])],
          os.path.join(PRUEF, "E_cali_hand_beere_vergleich.png"),
          notiz="Schleudergriff/Hakenlinie entfernt; geschlossene Faust, Beere zwischen Daumen und Zeigefinger; Alpha hart, Farbe ausgeblutet.")
    print(ziel)


if __name__ == "__main__":
    main()
