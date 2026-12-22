"""Nahaufnahme im Cel-Look (Vorschlag für eine Option `--cel` in zeichenwerkstatt.effekte_kampf.nah).

Unterschied zu `nah_hochrechnen`: erst entrauschen, dann flach setzen, Tusche als eigene, deckende Ebene.
1) Ausschnitt mit Lanczos hochrechnen.
2) Tuscheebene aus dem (leicht geglätteten) Original: Helligkeit < SCHWELLE, Inseln < MIN_INSEL px² weg,
   1 px geglättet, deckend in TUSCHE (#2A1E28) – keine grauen Halos, keine Krümel.
3) Füllung ohne Tusche: zweimal bilateral (d 9, sigmaColor 38, sigmaSpace 7), dann je Region flach:
   Haut (Farbton-Maske) in 2 Tönen + 1 Schattenstufe, übrige Flächen in höchstens REST_TOENE Tönen;
   kleine Inseln (< MIN_FLAECHE px²) werden mit der Nachbarfarbe zusammengelegt (Modus-Filter).
4) Unter der Tusche wird die Füllung aus der Nachbarschaft ergänzt, damit an Linienkanten kein Grau entsteht.
Aufruf: python3 asset_werkstatt/nah_cel.py QUELLE.png x0 y0 x1 y1 FAKTOR AUS.png
"""
import sys

import cv2
import numpy as np
from scipy import ndimage as nd

TUSCHE = (0x2A, 0x1E, 0x28)
SCHWELLE = 55
MIN_INSEL = 30
MIN_FLAECHE = 400
REST_TOENE = 10


def _kmeans(px, k):
    Z = px.reshape(-1, 3).astype(np.float32)
    k = max(1, min(k, len(Z)))
    _, lab, zen = cv2.kmeans(Z, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3,
                             cv2.KMEANS_PP_CENTERS)
    return lab.flatten(), zen


def einsetzen_unter_tusche(bild, teil_rgba, linie_a, clip_maske):
    """Regel a: Eingesetzte Teile (Iris, Glanz) werden mit clip_maske (Augenöffnung) beschnitten – Beschnitt ist
    reine Alpha-Multiplikation (alpha_teil *= clip_maske), nie eine Füllung der Maske – und danach UNTER die
    Tusche gelegt: die Lidlinien liegen immer darüber."""
    a = (teil_rgba[..., 3:4].astype(np.float32) / 255) * clip_maske[..., None]
    out = bild.copy()
    out[..., :3] = (out[..., :3] * (1 - a) + teil_rgba[..., :3] * a).astype(np.uint8)
    la = linie_a[..., None]
    out[..., :3] = (out[..., :3] * (1 - la) + np.array(TUSCHE, np.float32) * la).astype(np.uint8)
    return out


def nah_cel(rgba, box, faktor, haut_farbton=(118, 168), haut_toene=3):
    x0, y0, x1, y1 = map(int, box)
    a = rgba[y0:y1, x0:x1]
    gross = cv2.resize(a, None, fx=faktor, fy=faktor, interpolation=cv2.INTER_LANCZOS4)
    rgb = gross[..., :3].copy()
    H, W = rgb.shape[:2]
    # --- Tusche
    lum = cv2.GaussianBlur(rgb.astype(np.float32).mean(2), (0, 0), 0.8)
    linie = (lum < SCHWELLE).astype(np.uint8)
    # breite dunkle Flächen (z. B. schwarzer Schal) sind Füllung, keine Tusche
    k = max(9, int(faktor * 2.2)) | 1
    dick = cv2.dilate(cv2.erode(linie, np.ones((k, k), np.uint8)), np.ones((k + 4, k + 4), np.uint8))
    linie = (linie & (1 - dick)).astype(np.uint8)
    # dünne, nicht ganz dunkle Linien (z. B. untere Lidlinie) über Black-Hat erfassen
    k2 = max(5, int(faktor * 1.6)) | 1
    bh = cv2.morphologyEx(lum.astype(np.float32), cv2.MORPH_BLACKHAT, np.ones((k2, k2), np.uint8))
    duenn = ((bh > 38) & (lum < 120)).astype(np.uint8)
    lab_d, n_d = nd.label(duenn)
    if n_d:
        gr_d = nd.sum(duenn, lab_d, range(1, n_d + 1))
        duenn = np.isin(lab_d, [i + 1 for i in range(n_d) if gr_d[i] >= MIN_INSEL * faktor]).astype(np.uint8)
    linie = np.maximum(linie, duenn)
    lab, n = nd.label(linie)
    if n:
        gr = nd.sum(linie, lab, range(1, n + 1))
        linie = np.isin(lab, [i + 1 for i in range(n) if gr[i] >= MIN_INSEL * faktor / 4]).astype(np.uint8)
    linie_w = cv2.GaussianBlur(linie.astype(np.float32), (0, 0), 1.0)
    linie_a = np.clip((linie_w - 0.35) / 0.3, 0, 1)  # 1 px glatte Kante
    # --- Füllung: Tusche-Pixel vorher aus der Nachbarschaft ersetzen (kein Grau in die Flächen ziehen)
    weg = cv2.dilate(linie, np.ones((5, 5), np.uint8)) > 0
    fuell = cv2.inpaint(rgb, weg.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
    for _ in range(2):
        fuell = cv2.bilateralFilter(fuell, 9, 38, 7)
    hsv = cv2.cvtColor(fuell, cv2.COLOR_RGB2HSV)
    haut = (hsv[..., 0] >= haut_farbton[0]) & (hsv[..., 0] <= haut_farbton[1]) & (hsv[..., 1] > 18) & (hsv[..., 2] > 70)
    haut = cv2.morphologyEx(haut.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)).astype(bool)
    flach = fuell.copy()
    etikett = np.zeros((H, W), np.int32)
    farben = []
    if haut.any():
        l, z = _kmeans(fuell[haut], haut_toene)
        etikett[haut] = l
        farben += [tuple(c) for c in z]
    haar = ~haut & (hsv[..., 1] < 40) & (hsv[..., 2] > 150)
    if haar.any():
        l, z = _kmeans(fuell[haar], 2)
        etikett[haar] = l + len(farben)
        farben += [tuple(c) for c in z]
    rest = ~haut & ~haar
    if rest.any():
        l, z = _kmeans(fuell[rest], REST_TOENE)
        etikett[rest] = l + len(farben)
        farben += [tuple(c) for c in z]
    # kleine Inseln mit der Nachbarfarbe zusammenlegen: jedes Pixel einer kleinen Insel bekommt das Etikett
    # des nächsten Pixels, das zu einer großen Fläche gehört (keine Mittelung, nur Zelltöne)
    et = etikett.copy()
    min_fl = MIN_FLAECHE  # Regel b: < 400 px² in ALLEN Bereichen mit der Nachbarfarbe zusammenlegen
    klein = np.zeros((H, W), bool)
    for k in range(len(farben)):
        m = et == k
        l3, n3 = nd.label(m)
        if n3:
            gr3 = nd.sum(m, l3, range(1, n3 + 1))
            klein |= np.isin(l3, [i + 1 for i in range(n3) if gr3[i] < min_fl])
    if klein.any():
        _, (iy, ix) = nd.distance_transform_edt(klein, return_indices=True)
        et = et[iy, ix]
    zen = np.array(farben, np.float32)
    flach = zen[et.astype(np.int32)].astype(np.uint8)
    # --- Zusammensetzen
    out = gross.copy()
    la = linie_a[..., None]
    out[..., :3] = (flach * (1 - la) + np.array(TUSCHE, np.float32) * la).astype(np.uint8)
    al = np.where(gross[..., 3] > 127, 255, 0).astype(np.uint8)
    out[..., 3] = cv2.GaussianBlur(al, (3, 3), 0.5)
    return out, linie_a, haut


if __name__ == "__main__":
    from PIL import Image
    q = np.array(Image.open(sys.argv[1]).convert("RGBA"))
    out, _, _ = nah_cel(q, [int(v) for v in sys.argv[2:6]], float(sys.argv[6]))
    Image.fromarray(out).save(sys.argv[7])
