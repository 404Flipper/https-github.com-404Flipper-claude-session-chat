"""Asset F: HG7/HG8/HG9 (wiese-mauer-baum) ohne Ebenenreste.

Befund (Block 04 Einst. 36/37, Block 05 Einst. 44, 44a, 44b, 51, 55a): links ein dunkler, unscharfer Block mit
harter Kante (verwischte Unterlage der früheren Mauer in der Land-Ebene) und ein ausgeschnittenes Mauerstück
mit harter rechter und unterer Kante (Mauer-Ebene).

Land (…_01_land_v9.png): Der verwischte Bereich (gemessen über die Bildschärfe, x < 400, y 380–740) wird mit
Wiese aus derselben Zeile weiter rechts gefüllt (waagerecht versetzt, unverwischte Quelle), Übergang 24 px weich.
Mauer (…_02_mauer_v9.png): nur noch Steine und ein Grassaum am Fuß. Der gelbe Wiesenkeil über den Steinen wird
transparent, unten und rechts endet die Ebene in einem unregelmäßigen Grassaum aus Halmen statt in geraden
Schnittkanten.

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/f_graben.py
"""
import os

import cv2
import numpy as np
from PIL import Image

from gemeinsam import FOLGE, PRUEF, TUSCHE, Leinwand, auftragen, speichere, tafel

KE = os.path.join(FOLGE, "kulissen-ebenen")


def land():
    a = np.array(Image.open(os.path.join(KE, "wiese-mauer-baum_01_land_v8.png")).convert("RGBA"))
    H, W = a.shape[:2]
    g = cv2.cvtColor(a[..., :3], cv2.COLOR_RGB2GRAY).astype(np.float32)
    e = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F)), (0, 0), 6)
    yy, xx = np.mgrid[0:H, 0:W]
    fenster = (xx < 420) & (yy > 370) & (yy < 750)
    wisch = (e < 3.5) & fenster
    wisch = cv2.dilate(wisch.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & fenster
    m_alt = np.array(Image.open(os.path.join(KE, "wiese-mauer-baum_02_mauer.png")).convert("RGBA"))[..., 3] > 0
    fuss = cv2.dilate(m_alt.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool) & (xx < 420) & (yy < 760)
    wisch |= fuss
    scharf = (e > 4.0) & (a[..., 3] == 255) & ~wisch
    scharf[:, 450:540] = False  # Zaunpfosten nicht mitkopieren
    rgb = a[..., :3].astype(np.float32)

    def kachel(y0, y1, x0, x1):
        t = rgb[y0:y1, x0:x1]
        t = np.concatenate([t, t[:, ::-1]], 1)
        t = np.concatenate([t, t[::-1]], 0)
        return np.tile(t, (H // t.shape[0] + 2, W // t.shape[1] + 2, 1))[:H, :W]
    # saubere Wiese (ohne Stein, Pfosten, Graben): Zeilen 300–420 periodisch, je Periode waagerecht versetzt,
    # ohne Spiegelung (sonst entstehen symmetrische Bänder)
    quelle = rgb[300:420, 120:420]
    qq = np.concatenate([quelle, quelle[:, ::-1]], 1)
    wiese = np.zeros_like(rgb)
    P = quelle.shape[0]

    def zeile_von(k, r_):
        z = np.roll(qq[r_], 53 * k, axis=0)
        return np.tile(z, (W // z.shape[0] + 1, 1))[:W]
    for y in range(H):
        k, r_ = divmod(y, P)
        z = zeile_von(k, r_)
        if r_ >= P - 20:  # Überblendung in die nächste Periode (keine Nahtlinie)
            t = (r_ - (P - 20)) / 20.0
            z = z * (1 - t) + zeile_von(k + 1, r_ - (P - 20)) * t
        wiese[y] = z
    fussgras = kachel(740, 790, 20, 380)     # dunkles Gras am Mauerfuß
    # Wiese zeilenweise auf den Ton rechts daneben abstimmen (Tiefenverlauf), nur additiv
    ref = rgb[:, 420:560]
    delta = np.zeros((H, 3), np.float32)
    for y in range(370, 760):
        zeile = ref[y][scharf[y, 420:560]]
        if len(zeile) > 20:
            delta[y] = zeile.mean(0) - wiese[y].mean(0)
    delta = cv2.GaussianBlur(delta[:, None, :], (1, 0), sigmaX=0.1, sigmaY=30)[:, 0, :]  # Tiefenverlauf, ohne Einzelstreifen
    wiese += delta[:, None, :]
    # Grenze wie die Schattenkante der alten Fläche: von (0, 575) nach (380, 681), leicht gewellt
    grenze = 575 + 0.28 * xx + 5 * np.sin(xx / 11.0) + 3 * np.sin(xx / 4.3)
    fuell = np.where((yy > grenze)[..., None], fussgras, wiese)
    print("Land gefüllt:", int(wisch.sum()))
    gew = cv2.GaussianBlur(wisch.astype(np.float32), (0, 0), 5)
    gew = np.clip(gew * 2.0, 0, 1)
    # rechts (x 320–390) liegt unter dem Fuß echtes Bild: dort weich ins Original übergehen
    gew = np.where(wisch & (xx > 360) & ~(e < 3.5), gew * np.clip((400 - xx) / 40.0, 0, 1), gew)[..., None]
    neu = a.copy()
    neu[..., :3] = np.clip(fuell * gew + rgb * (1 - gew), 0, 255).astype(np.uint8)
    neu[..., 3] = np.where(wisch, 255, a[..., 3])
    speichere(neu, os.path.join(KE, "wiese-mauer-baum_01_land_v9.png"))
    return a, neu


def mauer():
    a = np.array(Image.open(os.path.join(KE, "wiese-mauer-baum_02_mauer.png")).convert("RGBA"))
    H, W = a.shape[:2]
    rgb = a[..., :3].astype(int)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    yy, xx = np.mgrid[0:H, 0:W]
    al = a[..., 3].copy()
    lum = rgb.mean(2)
    sat = rgb.max(2) - rgb.min(2)
    # 1) alte schräge Schnittkante oben: Wiesenkeil und heller Schlierenstreifen über den Steinen weg
    oben = np.full(W, H)
    for x in range(W):
        ys = np.where(a[:, x, 3] > 20)[0]
        if len(ys):
            oben[x] = ys.min()
    nah_oben = (yy >= oben[None, :]) & (yy < oben[None, :] + 40)
    stein = (lum < 118) | ((r - g > 40) & (r > 120))  # dunkler Stein oder Rost
    gelb = (r > 140) & (g > 115) & (b < 130) & (r - b > 45)
    weg = (gelb & (yy < 690)) | ((a[..., 3] > 0) & (a[..., 3] < 250) & nah_oben)
    weg = cv2.morphologyEx(weg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    al[weg] = 0
    from scipy import ndimage as nd
    lab, n = nd.label(al > 127)
    if n:
        k = np.argmax(nd.sum(al > 127, lab, range(1, n + 1))) + 1
        al = np.where(lab == k, al, 0).astype(np.uint8)
    # 2) Unterkante: keine Gerade mehr, kleine Halmzacken (2–9 px) ins Alpha schneiden; rechtes Ende schräg
    deck = al > 127
    rng = np.random.default_rng(11)
    xs = [x for x in range(W) if deck[:, x].any()]
    x_max = max(xs)
    for x in xs:
        yb = np.where(deck[:, x])[0].max()
        zahn = 2 + 7 * abs(((x + rng.uniform(0, 2)) / 4.0) % 2 - 1)
        if x > x_max - 28:
            zahn += (x - (x_max - 28)) * 1.6
        al[int(yb - zahn) + 1:yb + 1, x] = 0
    L = Leinwand(W, H)
    lay = L.ergebnis()
    neu = a.copy()
    neu[..., 3] = al
    neu = auftragen(neu, lay)
    neu[..., 3] = cv2.GaussianBlur(np.where(neu[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.6)
    speichere(neu, os.path.join(KE, "wiese-mauer-baum_02_mauer_v9.png"))
    return a, neu


def main():
    alt_l, neu_l = land()
    alt_m, neu_m = mauer()
    tafel("Asset F · HG8 Land-Ebene: verwischter Block links ersetzt (Einst. 36, 44, 44a, 44b, 51, 55a)", alt_l, neu_l,
          [("linker Rand", [0, 380, 300, 740])], os.path.join(PRUEF, "F_hg8_land_vergleich.png"), ganz_hoehe=700)
    tafel("Asset F · HG9/HG7 Mauer-Ebene: ohne Wiesenkeil und gerade Schnittkanten (Einst. 36, 37)", alt_m, neu_m,
          [("rechtes Ende und Fuß", [200, 520, 360, 760])], os.path.join(PRUEF, "F_hg9_mauer_vergleich.png"),
          ganz_hoehe=700)
    # Zusammenbau wie in den Szenen (Himmel, Land, Mauer) vorher/nachher
    def zus(l, m):
        h = np.array(Image.open(os.path.join(KE, "wiese-mauer-baum_00_himmel.png")).convert("RGBA"))
        o = h.copy()
        for lay in (l, m):
            al = lay[..., 3:4] / 255.0
            o[..., :3] = (lay[..., :3] * al + o[..., :3] * (1 - al)).astype(np.uint8)
        o[..., 3] = 255
        return o
    tafel("Asset F · Zusammenbau Himmel + Land + Mauer", zus(alt_l, alt_m), zus(neu_l, neu_m),
          [("links", [0, 360, 420, 780])], os.path.join(PRUEF, "F_zusammenbau_vergleich.png"), ganz_hoehe=700)
    print("ok")


if __name__ == "__main__":
    main()
