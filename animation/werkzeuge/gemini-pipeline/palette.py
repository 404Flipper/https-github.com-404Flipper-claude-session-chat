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
def flaechen_angleich(rgb, maske, ref_rgb, ref_maske, k=8):
    """Je Farbfläche (Haar, Beeren, Haut, Kleidung ...) den Median an Zeichnung 0 schieben. Textur bleibt, keine Sprenkel."""
    L = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    R = cv2.cvtColor(np.clip(ref_rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    rp = R[ref_maske]
    sub = rp[np.random.default_rng(0).choice(len(rp), min(40000, len(rp)), replace=False)]
    w = np.array([0.5, 1, 1], np.float32)
    _, _, C = cv2.kmeans(sub * w, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    def zuordnen(P): return (((P * w)[:, None, :] - C[None]) ** 2).sum(2).argmin(1)
    jr = zuordnen(rp); ys, xs = np.where(maske); P = L[ys, xs]; jp = zuordnen(P)
    for c in range(k):
        a = jr == c; b = jp == c
        if a.sum() < 200 or b.sum() < 200: continue
        d = np.median(rp[a], 0) - np.median(P[b], 0)
        d[0] *= 0.8
        P[b] += d
    # weicher Übergang zwischen Flächen: Verschiebung glätten
    D = np.zeros_like(L); D[ys, xs] = P - L[ys, xs]
    for c in range(3): D[..., c] = cv2.GaussianBlur(D[..., c], (0, 0), 1.5)
    L[maske] += D[maske]
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
def kopf_maske(rgb, maske, anteil=0.2):
    ys = np.where(maske)[0]; top = ys.min() + anteil * (ys.max() - ys.min())
    hsv = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(int)
    h = hsv[..., 0] * 2; s = hsv[..., 1]
    haut = (h > 55) & (h < 110) & (s > 60)            # grüne Haut, Ohren, Hände
    beere = ((h <= 30) | (h >= 330)) & (s > 140)
    zeilen = np.arange(maske.shape[0])[:, None] < top
    return maske & zeilen & ~haut & ~beere
def haar_angleich(rgb, maske, ref_rgb, ref_maske):
    """Haarfarbe (Kopfbereich ohne Haut/Beeren) auf den Median von Zeichnung 0 schieben."""
    km = kopf_maske(rgb, maske); kr = kopf_maske(ref_rgb, ref_maske)
    if km.sum() < 300 or kr.sum() < 300: return rgb
    L = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    R = cv2.cvtColor(np.clip(ref_rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    d = np.median(R[kr], 0) - np.median(L[km], 0)
    d = np.clip(d, -0.10 * 255, 0.10 * 255)
    D = np.zeros_like(L); D[km] = d
    for c in range(3): D[..., c] = cv2.GaussianBlur(D[..., c], (0, 0), 4.0)
    L[maske] += D[maske]
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
def beeren_hell(rgb, maske, ref_rgb, ref_maske):
    """Beeren als eigene Fläche: Helligkeit und Farbe auf den Median von Zeichnung 0, begrenzt, weich."""
    def sel(x, m):
        hsv = cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(int)
        h = hsv[..., 0] * 2; return m & ((h <= 30) | (h >= 330)) & (hsv[..., 1] > 140)
    b = sel(rgb, maske); br = sel(ref_rgb, ref_maske)
    if b.sum() < 300 or br.sum() < 300: return rgb
    hell = lambda x, m: m & (x.max(2) > 0.45 * 255)
    bh = hell(rgb, b); brh = hell(ref_rgb, br)
    if bh.sum() < 100: bh = b & (rgb.max(2) >= np.percentile(rgb.max(2)[b], 60))
    out = rgb.copy()
    for q in (50, 75, 92):                                   # Tonwerte (Fläche, Licht, Glanz) einzeln angleichen
        pass
    # Tonkurve je Kanal: Quantile der Beeren auf Z. 0 abbilden (Schatten bleibt, Licht und Glanz kommen zurück)
    qs = np.linspace(0, 100, 21)
    for c in range(3):
        src = np.percentile(rgb[..., c][b], qs); ref = np.percentile(ref_rgb[..., c][br], qs)
        src = np.maximum.accumulate(src + np.arange(len(src)) * 1e-3)
        out[..., c][b] = np.interp(rgb[..., c][b], src, ref)
    W = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 1.5)[..., None]
    return rgb * (1 - W) + out * W
def beeren_lab(rgb, maske, ref_rgb, ref_maske):
    """Beeren: Lab-Verschiebung so, dass der Median der hellen Beerenflächen (V > 0,45) Zeichnung 0 trifft; Schatten zieht mit."""
    def sel(x, m):
        hsv = cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(int)
        h = hsv[..., 0] * 2; b = m & ((h <= 30) | (h >= 330)) & (hsv[..., 1] > 140)
        return b, b & (hsv[..., 2] > 115)
    b, bh = sel(rgb, maske); _, brh = sel(ref_rgb, ref_maske)
    if bh.sum() < 100 or brh.sum() < 100: return rgb
    L = cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    R = cv2.cvtColor(np.clip(ref_rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    d = np.median(R[brh], 0) - np.median(L[bh], 0)
    # Glanz: oberstes Dezil der Helligkeit an Z. 0 angleichen
    g_ref = np.percentile(R[..., 0][brh], 92); g = np.percentile(L[..., 0][bh], 92)
    W = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 0.8) * b
    L += W[..., None] * d
    glanz = bh & (L[..., 0] > np.percentile(L[..., 0][bh], 85))
    L[..., 0][glanz] += max(0, (g_ref - g) - d[0]) * 0.8
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB).astype(np.float32)
