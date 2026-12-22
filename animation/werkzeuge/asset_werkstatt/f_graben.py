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


def gras_streuen(rgb, H, W, saat=4, quelle=(735, 1000, 0, 1000), ziel=(540, 1024, 420), ohne=None,
                 groesse=(44, 96), anzahl=3000):
    """Dunkles Gras aus vielen Einzelstücken: zufällige Quellstellen im unteren Bild, leicht gedreht und
    skaliert, weich gerundet, ohne Spiegelung; Stücke mit Beeren werden verworfen."""
    rng = np.random.default_rng(saat)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    beere = (r > 140) & (g < 100)
    hell = rgb.mean(2) > 120
    out = np.zeros_like(rgb)
    qy0, qy1, qx0, qx1 = quelle
    out[:] = np.median(rgb[qy0:qy1, qx0:qx1].reshape(-1, 3), 0)
    ziel_y0, ziel_y1, ziel_x1 = ziel
    dunkel = qy0 > 600
    for _ in range(anzahl):
        gr = int(rng.uniform(*groesse))
        sx, sy = int(rng.uniform(qx0, qx1 - gr)), int(rng.uniform(qy0, qy1 - gr))
        if ohne and sx + gr > ohne[0] and sx < ohne[1]:
            continue
        if beere[sy:sy + gr, sx:sx + gr].any() or (dunkel and hell[sy:sy + gr, sx:sx + gr].mean() > 0.08) or \
                (not dunkel and (rgb[sy:sy + gr, sx:sx + gr].mean(2) < 105).mean() > 0.012):
            continue
        st = rgb[sy:sy + gr, sx:sx + gr]
        winkel, skal = (rng.uniform(-12, 12), rng.uniform(0.85, 1.2)) if dunkel else (rng.uniform(-3, 3), rng.uniform(0.95, 1.08))
        M = cv2.getRotationMatrix2D((gr / 2, gr / 2), winkel, skal)
        st = cv2.warpAffine(st, M, (gr, gr), borderMode=cv2.BORDER_REFLECT)
        yy_, xx_ = np.mgrid[0:gr, 0:gr]
        alpha = np.clip((0.5 - np.hypot(xx_ - gr / 2, yy_ - gr / 2) / gr) / 0.16, 0, 1)[..., None]  # rund: Kern deckend, Rand weich auf 0
        tx, ty = int(rng.uniform(-gr / 2, ziel_x1)), int(rng.uniform(ziel_y0, ziel_y1 - gr / 2))
        x0, y0 = max(tx, 0), max(ty, 0)
        x1, y1 = min(tx + gr, W), min(ty + gr, H)
        if x1 <= x0 or y1 <= y0:
            continue
        ps = st[y0 - ty:y1 - ty, x0 - tx:x1 - tx]
        pa = alpha[y0 - ty:y1 - ty, x0 - tx:x1 - tx]
        out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - pa) + ps * pa
    return out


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
    fuss = cv2.dilate(m_alt.astype(np.uint8), np.ones((61, 61), np.uint8)).astype(bool) & (xx < 420) & (yy < 760) & (yy > 300)
    wisch |= fuss
    scharf = (e > 4.0) & (a[..., 3] == 255) & ~wisch
    scharf[:, 450:540] = False  # Zaunpfosten nicht mitkopieren
    rgb = a[..., :3].astype(np.float32)

    def kachel(y0, y1, x0, x1):
        t = rgb[y0:y1, x0:x1]
        t = np.concatenate([t, t[:, ::-1]], 1)
        t = np.concatenate([t, t[::-1]], 0)
        return np.tile(t, (H // t.shape[0] + 2, W // t.shape[1] + 2, 1))[:H, :W]
    # Wiese aus Einzelstücken der sauberen Wiese (Zeilen 290–440, ohne Pfosten), ungespiegelt
    wiese = gras_streuen(rgb, H, W, saat=9, quelle=(290, 440, 120, 1000), ziel=(360, 760, 440), ohne=(440, 560),
                         groesse=(56, 120), anzahl=12000)
    fussgras = gras_streuen(rgb, H, W)       # dunkles Gras am Mauerfuß: Einzelstücke, ungespiegelt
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
    rng_g = np.random.default_rng(21)
    rausch = cv2.GaussianBlur(rng_g.standard_normal((1, W)).astype(np.float32), (0, 0), sigmaX=9)[0]
    rausch = rausch / (np.abs(rausch).max() + 1e-6) * 10
    grenze = 575 + 0.28 * xx + rausch[None, :]
    fuell = np.where((yy > grenze)[..., None], fussgras, wiese)
    print("Land gefüllt:", int(wisch.sum()))
    gew = cv2.GaussianBlur(wisch.astype(np.float32), (0, 0), 5)
    gew = np.clip(gew * 2.0, 0, 1)
    # rechts (x 320–390) liegt unter dem Fuß echtes Bild: dort weich ins Original übergehen
    # Naht rechts: unregelmäßig über ~80 px überblenden (Startspalte schwankt mit der Zeile)
    rz = cv2.GaussianBlur(rng_g.standard_normal((H, 1)).astype(np.float32), (0, 0), sigmaX=0.1, sigmaY=14)[:, 0]
    rz = rz / (np.abs(rz).max() + 1e-6) * 25
    start = 315 + rz[:, None]
    gew = np.where(wisch & (xx > 290), gew * np.clip((start + 80 - xx) / 80.0, 0, 1), gew)[..., None]
    neu = a.copy()
    neu[..., :3] = np.clip(fuell * gew + rgb * (1 - gew), 0, 255).astype(np.uint8)
    neu[..., 3] = np.where(wisch, 255, a[..., 3])
    # Halmkante: einzelne dunkle Halme ragen über die Grenze in die Wiese (nur im gefüllten Bereich)
    L = Leinwand(W, H)
    rng_h = np.random.default_rng(8)
    x = 3.0
    while x < 330:
        x += rng_h.uniform(3, 15)
        if rng_h.random() < 0.35:
            continue
        xi = int(x)
        yb = 575 + 0.28 * x + rausch[min(xi, W - 1)] + rng_h.uniform(2, 8)
        if not wisch[int(min(yb, H - 1)), min(xi, W - 1)]:
            continue
        if rng_h.random() < 0.4:
            continue
        hoch = rng_h.uniform(4, 15)
        br = rng_h.uniform(1.2, 2.6)
        nx = rng_h.uniform(-7, 7)
        q = neu[min(int(yb) + 6, H - 1), xi, :3].astype(np.float32) * rng_h.uniform(0.9, 1.08)  # Ton des Grases direkt darunter
        f = tuple(int(np.clip(v, 0, 255)) for v in q)
        L.poly([(x - br, yb), (x + br, yb), (x + nx, yb - hoch)], f)
    halme = L.ergebnis()
    neu = auftragen(neu, halme)
    # einzelne Beeren unregelmäßig ins Fußgras (nicht paarweise)
    beere = np.array(Image.open(os.path.join(FOLGE, "assets", "figurteile", "beere_einzeln.png")).convert("RGBA"))
    for (bx, by, gr) in ((48, 742, 13), (171, 718, 11), (262, 777, 12), (118, 805, 10)):
        bb = cv2.resize(beere, (gr, gr), interpolation=cv2.INTER_AREA)
        sub = np.zeros_like(neu)
        sub[by:by + gr, bx:bx + gr] = bb
        neu = auftragen(neu, sub)
    # KANN: Himmelstreifen links oben (über dem Horizont, x < 430) transparent, nach rechts weich
    horizont = 283 - (283 - 260) * xx / 420.0
    himmel = (yy < horizont - 2) & (xx < 470)
    neu[..., 3] = np.where(himmel, (neu[..., 3] * np.clip((xx - 430) / 40.0, 0, 1)).astype(np.uint8), neu[..., 3])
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
    # Leinwand links um 64 px erweitern und die Steine weiterführen (Box dann [-0.0625, 0, 1, 1])
    RAND = 64
    ext = np.zeros((H, W + RAND, 4), np.uint8)
    ext[:, RAND:] = neu
    D = 220  # Quelle x 156–220: ohne Roststreifen

    def quellspalte(X):
        sx = X - RAND + D
        col = np.zeros((H, 4), np.uint8)
        for Y in range(H):
            sy = int(Y + 0.6 * D + 24) if Y < 555 else Y  # oben entlang der Mauerkrone schräg (+24: Krone trifft die Ecke), unten waagerecht
            if 0 <= sy < H:
                col[Y] = neu[sy, sx]
                if neu[sy, sx, 3] < 128 and Y >= 555:  # über der Krone der Quelle: Steine aus dem hohen Teil links
                    col[Y] = neu[Y, 44 + X % 48]
        return col
    for X in range(RAND):
        ext[:, X] = quellspalte(X)
    # alter linker Rand (heller Saum) wird überdeckt: über 16 px von der Fortsetzung ins Original mischen
    for i, X in enumerate(range(RAND, RAND + 16)):
        t = i / 16.0
        q_ = quellspalte(X).astype(np.float32)
        o_ = neu[:, X - RAND].astype(np.float32)
        tt = np.full((H, 1), t, np.float32)
        tt[o_[:, 3] < 128] = 0.0   # Original dort leer: nur Fortsetzung
        tt[q_[:, 3] < 128] = 1.0   # Fortsetzung leer: nur Original
        mix = q_ * (1 - tt) + o_ * tt
        mix[:, 3] = np.maximum(q_[:, 3], o_[:, 3])
        ext[:, X] = mix.astype(np.uint8)
    ext[..., 3] = cv2.GaussianBlur(np.where(ext[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.6)
    speichere(ext, os.path.join(KE, "wiese-mauer-baum_02_mauer_v9.png"))
    neu = ext[:, RAND:]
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
    # Mauer bei Versatz +50 / 0 / −50 (Box der Mauer jetzt [-0.0625, 0, 1, 1]) und Land allein auf Blau (2-fach)
    himmel = Image.open(os.path.join(KE, "wiese-mauer-baum_00_himmel.png")).convert("RGBA")
    land9 = Image.open(os.path.join(KE, "wiese-mauer-baum_01_land_v9.png")).convert("RGBA")
    m9 = Image.open(os.path.join(KE, "wiese-mauer-baum_02_mauer_v9.png")).convert("RGBA")
    kacheln = []
    for dx in (50, 0, -50):
        o = himmel.copy()
        o.alpha_composite(land9)
        big = Image.new("RGBA", (1224, 1024), (0, 0, 0, 0))
        big.alpha_composite(m9, (100 - 64 + dx, 0))
        o.alpha_composite(big.crop((100, 0, 1124, 1024)))
        kacheln.append(o.crop((0, 330, 460, 800)).convert("RGB"))
    blau = Image.new("RGBA", land9.size, (0x6E, 0x96, 0xC8, 255))
    blau.alpha_composite(land9)
    blau = blau.crop((0, 300, 480, 860)).resize((960, 1120), Image.NEAREST).convert("RGB")
    from PIL import ImageDraw, ImageFont
    from gemeinsam import SCHRIFT
    T = Image.new("RGB", (3 * 480 + 20, 60 + 470 + 40 + 1120 + 20), (246, 240, 230))
    d = ImageDraw.Draw(T)
    f2 = ImageFont.truetype(SCHRIFT, 18)
    for i, (k, n) in enumerate(zip(kacheln, ("Mauer +50 px", "Mauer 0", "Mauer −50 px"))):
        d.text((20 + i * 480, 30), n, fill=TUSCHE, font=f2)
        T.paste(k, (20 + i * 480, 56))
    d.text((20, 56 + 470 + 10), "Land allein auf Blau, 2-fach (x 0–480, y 300–860)", fill=TUSCHE, font=f2)
    T.paste(blau, (20, 56 + 470 + 36))
    T.save(os.path.join(PRUEF, "F_v2_mauer-versatz_land-blau.png"), optimize=True)
    print("ok")


if __name__ == "__main__":
    main()
