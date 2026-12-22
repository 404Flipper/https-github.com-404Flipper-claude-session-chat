"""Asset O: Brökks Kessel als eigenes Requisit (ab Einst. 40 zwischen den Wurzeln; 84 mit 42 Beeren).

Aus broekk_ansicht1 freigestellt (2-fach): Kesselkörper und Beerenhaufen. Wo Brökks Hände den Kessel verdeckten,
wird die Kesselwand mit runden Einzelstücken aus der Kesselwand des Sheets fortgesetzt (keine Spiegelung),
die Außenkontur als warme Tuschelinie geschlossen (Ellipse des Kesselbauchs). Zwei Henkelösen bleiben.
kessel_42_v9.png: Haufen über den Rand erhöht (zweite Lage Beeren aus dem Sheet-Haufen, versetzt), glaubhaft voll.
Ausgaben: assets/korrigiert/kessel_v9.png, kessel_42_v9.png (Hintergrund transparent, Fußpunkt unten Mitte).
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/o_kessel.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, farbe_ausbluten, flaeche_streuen, lade, pfad, speichere, tafel

F = 2
BAUCH = (245, 400, 152, 118)  # cx, cy, rx, ry (Quellpixel) – Kesselbauch
RAND = [(98, 300), (106, 276), (130, 262), (360, 262), (384, 276), (392, 300)]
BEEREN = [(112, 305), (122, 268), (150, 250), (200, 236), (232, 232), (232, 262), (262, 262), (262, 232), (300, 236), (345, 250), (372, 268), (382, 305)]


def main():
    q = farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht1.png")))
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    H, W = g.shape[:2]
    rgb = g[..., :3].astype(np.float32)
    # Form: Bauch-Ellipse ∪ Randband ∪ Beerenhaufen
    form = np.zeros((H, W), np.uint8)
    cx, cy, rx, ry = BAUCH
    cv2.ellipse(form, (cx * F, cy * F), (rx * F, ry * F), 0, 0, 360, 1, -1)
    cv2.fillPoly(form, [np.int32([(x * F, y * F) for x, y in RAND + [(392, 320), (98, 320)]])], 1)
    form = form.astype(bool) & (g[..., 3] > 0)
    hsv_ = cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)
    kesselfarbe = (hsv_[..., 1] < 70) & (g[..., :3].mean(2) < 150)
    kesselfarbe = cv2.morphologyEx(kesselfarbe.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)).astype(bool)
    yy_ = np.mgrid[0:H, 0:W][0] / F
    form &= kesselfarbe | (yy_ > 330)  # oberes Randband nur Kesselfarbe (kein Hemd in den Ecken)
    # Beerenhaufen: nur Beeren (orange, gesättigt) und die dunklen Lücken dazwischen, innerhalb der Kuppel
    hsv0 = cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)
    kuppel = np.zeros((H, W), np.uint8)
    cv2.fillPoly(kuppel, [np.int32([(x * F, y * F) for x, y in BEEREN])], 1)
    orange = (hsv0[..., 0] < 16) & (hsv0[..., 1] > 150) & (hsv0[..., 2] > 170)
    haufen = cv2.morphologyEx((orange & kuppel.astype(bool)).astype(np.uint8), cv2.MORPH_CLOSE,
                              cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    from scipy import ndimage as nd
    lab, n = nd.label(haufen)
    if n:
        haufen = lab == (np.argmax(nd.sum(haufen, lab, range(1, n + 1))) + 1)
    haufen = nd.binary_fill_holes(haufen)
    # Kesselöffnung (dunkles Inneres) hinter den Beeren, schließt Lücken zum Rand
    oeff = np.zeros((H, W), np.uint8)
    cv2.ellipse(oeff, (245 * F, 290 * F), (138 * F, 22 * F), 0, 0, 360, 1, -1)
    g = g.copy()
    innen = oeff.astype(bool) & ~haufen & ~(cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)[..., 1] < 70)
    g[innen, :3] = (34, 30, 32)
    g[innen, 3] = 255
    form |= haufen | oeff.astype(bool)
    # Hände/Arme (Haut, Ärmel) innerhalb der Form ersetzen
    hsv = cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)
    haut = (hsv[..., 0] < 22) & (hsv[..., 1] > 40) & (rgb.mean(2) > 120)
    beere = (hsv[..., 0] < 14) & (hsv[..., 1] > 150) & (rgb[..., 0] > 150)
    yy = np.mgrid[0:H, 0:W][0] / F
    haende = np.zeros((H, W), np.uint8)
    for poly in ([(60, 388), (152, 388), (152, 508), (60, 508)], [(330, 395), (420, 395), (420, 515), (330, 515)]):
        cv2.fillPoly(haende, [np.int32([(x * F, y * F) for x, y in poly])], 1)
    hautbreit = cv2.dilate((haut & ~beere & (yy > 330)).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    fremd = form & (haende.astype(bool) | hautbreit) & (yy > 330)  # Handbereiche und alle Hautreste neu
    # Wandstück je Seite aus der Nachbarwand derselben Höhe (Ton passt), weich eingeblendet
    wand = np.zeros_like(rgb)
    for (qx0, qx1), seite in (((152, 200), haende[:, :W // 2].any()), ((282, 330), True)):
        pass
    wl = flaeche_streuen(rgb, (152 * F, 388 * F, 200 * F, 508 * F), fremd & (np.mgrid[0:H, 0:W][1] < W // 2),
                         groesse=(24, 50), saat=2, dunkel_lum=10, dunkel_max=0.5, anzahl=3000)
    wr = flaeche_streuen(rgb, (282 * F, 395 * F, 330 * F, 515 * F), fremd & (np.mgrid[0:H, 0:W][1] >= W // 2),
                         groesse=(24, 50), saat=3, dunkel_lum=10, dunkel_max=0.5, anzahl=3000)
    wand = np.where((np.mgrid[0:H, 0:W][1] < W // 2)[..., None], wl, wr)
    neu = np.zeros_like(g)
    neu[form] = g[form]
    # Übergang zur Originalwand über ≥ 40 px (Abstand zum Rand der ersetzten Fläche, nach außen auslaufend)
    dist_aussen = nd.distance_transform_edt(~fremd)
    fw = np.where(fremd, 1.0, np.clip(1 - dist_aussen / (24.0 * F), 0, 1)) * form
    fw = cv2.GaussianBlur(fw.astype(np.float32), (0, 0), 6)[..., None]
    # Handbereiche: Wand per Inpainting (glatt, dunkel) plus Körnung aus der Nachbarwand
    bgr = cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2BGR)
    glatt = cv2.cvtColor(cv2.inpaint(bgr, (fremd | ~form).astype(np.uint8) * 255, 21, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB).astype(np.float32)
    korn = wand.mean(2, keepdims=True) / max(1.0, wand[fremd].mean()) if fremd.any() else 1.0
    # Struktur: Hochpass der Originalwand (Flecken, Kratzer) aus der Kesselmitte, eingeblendet
    mitte = rgb[380 * F:500 * F, 190 * F:300 * F]
    hp = mitte - cv2.GaussianBlur(mitte, (0, 0), 6)
    reps = (H // hp.shape[0] + 2, W // hp.shape[1] + 2, 1)
    struktur = np.tile(np.concatenate([hp, np.roll(hp, hp.shape[1] // 3, axis=1)], 0), reps)[:H, :W]
    wand = np.clip(glatt + 0.9 * struktur, 0, 255)
    neu[..., :3] = (neu[..., :3] * (1 - fw) + wand * fw).astype(np.uint8)
    neu[..., 3] = np.where(form, 255, 0).astype(np.uint8)
    # Kontur: Bauch-Ellipse unten und seitlich als Tusche, Henkelösen
    L = Leinwand(W, H)
    pts = [(cx * F + rx * F * np.cos(t), cy * F + ry * F * np.sin(t)) for t in np.linspace(-0.25, np.pi + 0.25, 80)]
    L.linie(pts, TUSCHE, 3.0 * F)
    neu = auftragen(neu, L.ergebnis())
    a_ = (neu[..., 3] > 127).astype(np.uint8)
    lab_, n_ = nd.label(a_)
    if n_ > 1:
        gr_ = nd.sum(a_, lab_, range(1, n_ + 1))
        behalten = [i + 1 for i in range(n_) if gr_[i] > 2000]
        neu[~np.isin(lab_, behalten), 3] = 0
    Lr = Leinwand(W, H)
    for sx in (-1, 1):  # beide Henkelringe, an der Öse am Rand
        Lr.ellipse((cx + sx * 141) * F, 312 * F, 8 * F, 11 * F, None, (40, 38, 40), 3.2 * F)
        Lr.ellipse((cx + sx * 141) * F, 312 * F, 8 * F, 11 * F, None, (96, 92, 90), 1.2 * F)
    neu = auftragen(neu, Lr.ergebnis())
    neu[..., 3] = cv2.GaussianBlur(np.where(neu[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    # zuschneiden
    ys, xs = np.where(neu[..., 3] > 0)
    y0, y1, x0, x1 = ys.min() - 6, ys.max() + 6, xs.min() - 6, xs.max() + 6
    kessel = neu[y0:y1, x0:x1].copy()
    speichere(kessel, os.path.join(KORR, "kessel_v9.png"))
    # 42: zweite Lage Beeren aus dem Haufen, nach oben versetzt (Haufen wölbt sich über den Rand)
    hk = kessel.copy()
    oben = np.zeros((hk.shape[0] + 40 * F, hk.shape[1], 4), np.uint8)
    oben[40 * F:] = hk
    hb = (cv2.cvtColor(hk[..., :3], cv2.COLOR_RGB2HSV)[..., 1] > 120) & (hk[..., 3] > 0) & \
        (np.mgrid[0:hk.shape[0], 0:hk.shape[1]][0] < 110 * F)
    lage = np.zeros_like(oben)
    for dy, dx, sk in ((22, 0, 0.82), (36, 18, 0.62)):
        st = np.zeros_like(hk)
        st[hb] = hk[hb]
        st = cv2.resize(st, None, fx=sk, fy=sk, interpolation=cv2.INTER_AREA)
        y_ = 40 * F - dy * F + int(hk.shape[0] * 0.0)
        x_ = (hk.shape[1] - st.shape[1]) // 2 + dx
        sub = np.zeros_like(oben)
        sub[max(y_, 0):max(y_, 0) + st.shape[0], x_:x_ + st.shape[1]] = st[:oben.shape[0] - max(y_, 0)]
        lage = auftragen(lage, sub)
    voll = auftragen(oben, lage)
    speichere(voll, os.path.join(KORR, "kessel_42_v9.png"))
    tafel("Asset O · Kessel als Requisit (vorher: Sheet mit Händen | nachher: freigestellt)", g[y0:y1, x0:x1], kessel,
          [("Wand, wo die Hände waren", [0, int(140 * F), min(160 * F, x1 - x0), min(int(260 * F), y1 - y0)])],
          os.path.join(PRUEF, "O_kessel_vergleich.png"), ganz_hoehe=500)
    print("ok", kessel.shape, voll.shape)


if __name__ == "__main__":
    main()
