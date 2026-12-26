"""Palette einer Folge auf Zeichnung 0 festnageln (gegen Farbdrift) und Magenta-Säume entfernen."""
import numpy as np, cv2
def lab(rgb): return cv2.cvtColor(rgb.astype(np.uint8)[None], cv2.COLOR_RGB2LAB)[0].astype(np.float32)
def palette_aus(rgb, maske, k=18, extra=None):
    px = rgb[maske].reshape(-1, 3).astype(np.float32)
    px = px[~((px[:, 0] > px[:, 1] + 60) & (px[:, 2] > px[:, 1] + 60))]   # kein Magenta in die Palette
    if len(px) > 60000: px = px[np.random.default_rng(0).choice(len(px), 60000, replace=False)]
    _, _, c = cv2.kmeans(px, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    if extra is not None: c = np.vstack([c, np.array(extra, np.float32)])
    return c
def festnageln(rgb, maske, pal):
    """Jeder Figurpixel bekommt Farbton und Sättigung (a,b) der nächsten Palettenfarbe; die Helligkeit bleibt (Schattierung, Linien)."""
    out = rgb.astype(np.float32).copy()
    P = lab(pal)                              # (k,3)
    ys, xs = np.where(maske)
    L = lab(rgb[ys, xs])                      # (n,3)
    d = ((L[:, None, 0] - P[None, :, 0]) * 0.5) ** 2 + (L[:, None, 1] - P[None, :, 1]) ** 2 + (L[:, None, 2] - P[None, :, 2]) ** 2
    j = d.argmin(1)
    neu = np.stack([L[:, 0] * 0.35 + P[j, 0] * 0.65, P[j, 1], P[j, 2]], 1)
    rgbn = cv2.cvtColor(np.clip(neu, 0, 255).astype(np.uint8)[None], cv2.COLOR_LAB2RGB)[0]
    out[ys, xs] = rgbn
    # Farbflächen beruhigen: a/b-Kanäle innerhalb der Figur mit Median glätten (gegen Sprenkel)
    L3 = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    for c in (1, 2): L3[..., c] = np.where(maske, cv2.medianBlur(L3[..., c], 7), L3[..., c])
    return cv2.cvtColor(L3, cv2.COLOR_LAB2RGB).astype(np.float32)
def beeren_orange(rgb, maske, hue_deg=18):
    """Beeren und Büschel auf das Sheet-Orange setzen (rote/weinrote/violette Drift)."""
    hsv = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    h = hsv[..., 0] * 2; s = hsv[..., 1] / 255; v = hsv[..., 2] / 255
    sel = maske & ((h >= 285) | (h <= 8)) & (s > 0.30) & (v > 0.18)
    hsv[..., 0][sel] = hue_deg / 2
    hsv[..., 1][sel] = np.maximum(hsv[..., 1][sel], 0.72 * 255)
    hsv[..., 2][sel] = np.clip(hsv[..., 2][sel] * 1.12, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
def histo_angleich(rgb, maske, ref_rgb, ref_maske):
    """Lab-Histogrammangleich (L, a, b) der Figur an Zeichnung 0: beseitigt globalen Farbstich ohne Sprenkel."""
    L = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    R = cv2.cvtColor(np.clip(ref_rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    for c in (0, 1, 2):
        src = L[..., c][maske]; ref = R[..., c][ref_maske]
        sq = np.sort(src); rq = np.sort(ref)
        q = np.searchsorted(sq, src) / max(1, len(sq) - 1)
        neu = np.interp(q, np.linspace(0, 1, len(rq)), rq)
        w = 0.5 if c == 0 else 1.0                      # Helligkeit nur halb angleichen
        L[..., c][maske] = src * (1 - w) + neu * w
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
def farbstich_weg(rgb, maske, ref_rgb, ref_maske):
    """Nur den mittleren Farbstich (a,b) an Zeichnung 0 angleichen: kein Rauschen, keine Sprenkel."""
    L = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    R = cv2.cvtColor(np.clip(ref_rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    for c in (1, 2):
        d = np.median(R[..., c][ref_maske]) - np.median(L[..., c][maske])
        L[..., c][maske] += d
    dl = np.median(R[..., 0][ref_maske]) - np.median(L[..., 0][maske]); L[..., 0][maske] += 0.6 * dl
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
