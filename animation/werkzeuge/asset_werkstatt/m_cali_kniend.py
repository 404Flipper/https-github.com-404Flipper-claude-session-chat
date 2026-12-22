"""Asset M: Cali kniet, von hinten (Einst. 75a Landung, 78, 79), aus cali_rueck34_v8 abgeleitet.

- Oberkörper, Kapuze und Ohren bleiben unverändert (bis y 430).
- Die Robe darunter wird gestaucht (y 430–660 → 430–560) und läuft unten breiter auf den Boden aus
  (zeilenweise leicht verbreitert), der Saum bleibt aus dem Sheet.
- Kniend auf einem Knie von hinten sieht man das hintere Bein als Stiefelsohle: der rechte Stiefel des Sheets
  wird um 90° gedreht unter den Saum gelegt (Sohle und Absatz zur Kamera), der andere Fuß ist unter der Robe.
- Kontaktschatten unter dem Saum (flache Stufe, nur unterm Saum, kein Lichtsaum).
Ausgabe (2-fach): assets/korrigiert/cali_kniend_rueck_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/m_cali_kniend.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
OBEN, SAUM_ALT, SAUM_NEU = 430, 690, 570
STIEFEL = (150, 588, 272, 812)  # rechter Stiefel (Quellpixel)


def main():
    q = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_rueck34_v8.png")))
    H0, W0 = q.shape[:2]
    pad = 40
    q = np.pad(q, ((0, 0), (pad, pad), (0, 0)))
    W0 = q.shape[1]
    out = np.zeros((SAUM_NEU + 40, W0, 4), np.uint8)
    out[:OBEN] = q[:OBEN]
    # Robe stauchen und unten verbreitern
    for y in range(OBEN, SAUM_NEU):
        t = (y - OBEN) / (SAUM_NEU - OBEN)
        ys = int(OBEN + t * (SAUM_ALT - OBEN))
        zeile = q[ys]
        breit = 1.0 + 0.14 * t ** 1.5
        cx = W0 / 2 + 4
        xs = ((np.arange(W0) - cx) / breit + cx).astype(int)
        xs = np.clip(xs, 0, W0 - 1)
        out[y] = zeile[xs]
        # unterhalb des Robensaums liegen im Sheet Hose/Stiefel: nur Robengrau übernehmen
        if ys > 655:
            rgb = out[y, :, :3].astype(int)
            grau = (np.abs(rgb[:, 0] - rgb[:, 2]) < 22) & (rgb.mean(1) > 80)
            out[y, ~grau, 3] = 0
    g = cv2.resize(out, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
    H, W = g.shape[:2]
    # Stiefel von hinten (Sohle/Absatz zur Kamera): Sheet-Stiefel um 90° gedreht unter den Saum links
    x0, y0, x1, y1 = STIEFEL
    st = cv2.resize(q[y0:y1, x0 + pad:x1 + pad], None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    st = cv2.rotate(st, cv2.ROTATE_90_CLOCKWISE)
    st = cv2.resize(st, None, fx=0.62, fy=0.62, interpolation=cv2.INTER_AREA)
    lage = np.zeros((H + 60, W, 4), np.uint8)
    lage[:H] = g
    by = (SAUM_NEU - 22) * F
    bx = int((W0 / 2 - 60) * F)
    sub = np.zeros_like(lage)
    sub[by:by + st.shape[0], bx:bx + st.shape[1]] = st[:lage.shape[0] - by, :lage.shape[1] - bx]
    # Kontaktschatten (flache Stufe) unter dem Saum
    L = Leinwand(W, H + 60)
    L.ellipse(W / 2 + 4 * F, (SAUM_NEU + 4) * F, 132 * F, 12 * F, (58, 50, 52))
    schatten = L.ergebnis()
    schatten[..., 3] = (schatten[..., 3] * 0.45).astype(np.uint8)
    # Stiefel weglassen: von hinten verdeckt die Robe beim Knien beide Füße (sauberer als ein gedrehter Stiefel)
    lage8 = (lage[..., 3] > 127).astype(np.uint8)
    from scipy import ndimage as nd
    lab, n = nd.label(lage8)
    if n > 1:
        k = np.argmax(nd.sum(lage8, lab, range(1, n + 1))) + 1
        lage[lab != k, 3] = 0
    # Unterkante der Robe glätten (Stufe im Saum) und als Tuschelinie schließen
    a_ = lage[..., 3].copy()
    a_ = cv2.morphologyEx(a_, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    lage[..., 3] = a_
    bild = auftragen(schatten, lage)
    bild[..., 3] = cv2.GaussianBlur(np.where(bild[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    ys, xs = np.where(bild[..., 3] > 0)
    bild = bild[:ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]
    speichere(bild, os.path.join(KORR, "cali_kniend_rueck_v9.png"))
    vorher = cv2.resize(farbe_ausbluten(lade(pfad("figuren", "cali", "cali_rueck34_v8.png"))), None, fx=F, fy=F)
    tafel("Asset M · Cali kniend von hinten (75a, 78, 79)", vorher, bild, [("Saum und Stiefel", [0, 1000, 582, 1300])],
          os.path.join(PRUEF, "M_cali_kniend_rueck.png"), ganz_hoehe=700, nachher_box=lambda b: [0, 900, bild.shape[1], bild.shape[0]])
    print("ok", bild.shape)


if __name__ == "__main__":
    main()
