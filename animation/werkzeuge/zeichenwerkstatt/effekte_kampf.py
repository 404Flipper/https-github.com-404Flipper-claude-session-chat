"""Kampf- und Stileffekte für Beerenkrieg Folge 1 (Blöcke 04–08).

Alle Effekte zeichnen in einer Hilfsebene mit doppelter Auflösung und rechnen sie dann
herunter. So bleiben die Konturen sauber und es entsteht kein Treppeneffekt. Die Tusche
ist dunkel und warm, nie reines Schwarz. Gezeichnet wird auf der Stufe, also auf Zweien
oder Dreien, wie die Figuren.

Einbindung in szene._effekte, für jedes "art", das dort unbekannt ist:
    else:
        effekte_kampf.anwenden(bild, e, nr, stufe, dauer, fps)

Koordinaten sind Anteile des Bildes (0..1), Zeiten sind Sekunden in der Einstellung.
"""
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TUSCHE = (47, 30, 34)
SS = 2  # Faktor der Überabtastung

try:
    from .szene import SCHRIFT as _SCHRIFT
except Exception:  # pragma: no cover
    _SCHRIFT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


# ---------------------------------------------------------------- Hilfen
def _ebene(W, H):
    img = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def _auftragen(bild, ebene, additiv=False, staerke=1.0):
    H, W = bild.shape[:2]
    e = np.asarray(ebene.resize((W, H), Image.LANCZOS), np.float32)
    a = e[:, :, 3:4] / 255 * staerke
    if additiv:
        bild += e[:, :, :3] * a
    else:
        bild *= 1 - a
        bild += e[:, :, :3] * a


def _t(nr, stufe, fps):
    return (nr // stufe) * stufe / fps


def _rng(e, schluessel=0):
    return np.random.default_rng(int(e.get("saat", 7)) * 1000 + schluessel)


def _klecks(cx, cy, r, rng, ecken=14, rau=0.22):
    """Unregelmäßiger, weich geschwungener Umriss (Wolke, Klecks, Feuerball).
    Aus der Summe mehrerer Sinuswellen entsteht ein runder Rand ohne gerade Kanten."""
    n = max(48, ecken * 4)
    ph = rng.random(4) * 6.28
    fr = [2, 3, 5, 7]
    gw = [0.5, 0.35, 0.2, 0.12]
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = 1 + rau * sum(g * math.sin(f * a + p) for f, g, p in zip(fr, gw, ph))
        pts.append((cx + math.cos(a) * r * k, cy + math.sin(a) * r * k))
    return pts


def _poly(d, pts, fuell, linie=TUSCHE, breite=3):
    d.polygon(pts, fill=fuell)
    if linie:
        d.line(pts + [pts[0]], fill=linie + (255,) if len(linie) == 3 else linie, width=breite * SS, joint="curve")


# ---------------------------------------------------------------- Explosion (Saft, kindgerecht)
SAFT = [(255, 236, 160), (255, 176, 70), (232, 96, 48), (176, 52, 52)]
RAUCH = [(232, 214, 222), (184, 160, 186), (128, 106, 140)]


def explosion(bild, e, nr, stufe, fps):
    """{"art":"explosion","zeit":0.4,"x":0.5,"y":0.6,"groesse":0.25,"dauer":1.6,"saat":3}
    Phasen: Blitzbild → Feuerball in 4 Zelltönen mit Tusche → Rauchballen steigen und verblassen."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps) - e.get("zeit", 0)
    dauer = e.get("dauer", 1.6)
    if t < 0 or t > dauer:
        return
    if t < 1.5 / fps:  # ein Blitzbild
        bild[:] = bild * 0.25 + np.array(SAFT[0], np.float32) * 0.75
        return
    p = t / dauer
    cx, cy = e.get("x", 0.5) * W * SS, e.get("y", 0.5) * H * SS
    R = e.get("groesse", 0.25) * H * SS
    img, d = _ebene(W, H)
    rng = _rng(e)  # feste Saat: die Ballen bleiben dieselben, nur Größe und Lage ändern sich
    # Rauchballen: deckend; sie steigen, wachsen erst und zerfallen dann (sie schrumpfen statt durchsichtig zu werden)
    for i in range(9):
        a = i / 9 * 2 * math.pi + 0.3
        wachs = min(1.0, p / 0.35)
        zerfall = max(0.0, (p - 0.45) / 0.55)
        rr = R * (0.3 + 0.32 * wachs) * (0.8 + 0.35 * math.sin(i * 1.7)) * (1 - zerfall) ** 1.3
        if rr < 2 * SS:
            continue
        ox = cx + math.cos(a) * R * (0.35 + 0.55 * wachs)
        oy = cy + math.sin(a) * R * (0.25 + 0.4 * wachs) - R * 1.1 * p * p - i % 3 * R * 0.05
        ton = RAUCH[i % 3]
        _poly(d, _klecks(ox, oy, rr, _rng(e, i)), ton + (255,), (96, 76, 104), 2)
        _poly(d, _klecks(ox - rr * 0.2, oy - rr * 0.25, rr * 0.55, _rng(e, i + 50)), (246, 236, 240, 255), None)
    # Feuerball: Zelltöne von außen nach innen; die inneren Töne verschwinden zuerst
    if p < 0.5:
        q = p / 0.5
        r0 = R * (0.45 + 0.75 * math.sqrt(q))
        for k, farbe in enumerate(reversed(SAFT)):
            ende = 1.0 - 0.18 * (3 - k)  # innerster Ton endet zuerst
            if q > ende:
                continue
            rk = r0 * (1 - 0.22 * k) * (1 - max(0.0, (q - ende + 0.25) / 0.25) * 0.6)
            _poly(d, _klecks(cx, cy - R * 0.2 * q, rk, _rng(e, 200 + k), 16, 0.16), farbe + (255,),
                  TUSCHE if k == 0 else None, 3)
    # Funken: Striche nach außen
    if p < 0.6:
        r3 = _rng(e, 300 + nr // stufe)
        for i in range(14):
            a = r3.random() * 2 * math.pi
            r1 = R * (0.7 + 1.6 * p) * (0.8 + 0.4 * r3.random())
            r2 = r1 + R * 0.25 * (1 - p)
            d.line([cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2],
                   fill=SAFT[1] + (255,), width=3 * SS)
    _auftragen(bild, img)


# ---------------------------------------------------------------- Druckwelle
def druckwelle(bild, e, nr, stufe, fps):
    """{"art":"druckwelle","zeit":0.2,"x":0.5,"y":0.55,"radius":0.6,"dauer":1.2,"abplattung":0.45,"staerke":18}
    Ring, der sich ausbreitet: Bildverdrängung im Ring und eine helle Kante."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps) - e.get("zeit", 0)
    dauer = e.get("dauer", 1.2)
    if t < 0 or t > dauer:
        return
    p = t / dauer
    cx, cy = e.get("x", 0.5) * W, e.get("y", 0.55) * H
    ab = e.get("abplattung", 0.45)
    R = e.get("radius", 0.6) * W * (0.08 + 0.92 * (1 - (1 - p) ** 2))
    breite = 0.06 * W
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - cx, (yy - cy) / ab
    r = np.sqrt(dx * dx + dy * dy) + 1e-3
    band = np.exp(-((r - R) / breite) ** 2)
    st = e.get("staerke", 18) * (1 - p)
    mx = xx - dx / r * band * st
    my = yy - dy * ab / r * band * st
    bild[:] = cv2.remap(bild, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    kante = np.exp(-((r - R) / (breite * 0.18)) ** 2)[..., None] * (0.55 * (1 - p))
    bild[:] = bild * (1 - kante) + np.array([255, 246, 226], np.float32) * kante
    if e.get("gras"):  # Studio: hinter dem Ring liegt das Gras nach außen umgelegt (helleres Band + radiale Striche)
        hinter = np.clip((R - r) / (0.16 * W), 0, 1) * (r < R)
        band_gras = (hinter * np.exp(-((R - r) / (0.22 * W)) ** 2))[..., None] * 0.5
        halm = np.array(e.get("gras_farbe", [236, 222, 150]), np.float32)
        bild[:] = bild * (1 - band_gras) + halm * band_gras
        img, d = _ebene(W, H)
        rng = _rng(e, 77)
        for k in range(e.get("striche", 140)):
            w = rng.uniform(0, 2 * math.pi)
            r0, r1 = R - rng.uniform(0.04, 0.16) * W, R - rng.uniform(0.0, 0.03) * W
            if r0 <= 0:
                continue
            x0, y0 = cx + math.cos(w) * r0, cy + math.sin(w) * r0 * ab
            x1, y1 = cx + math.cos(w) * r1, cy + math.sin(w) * r1 * ab
            d.line([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=(250, 240, 190, 210), width=int(3 * SS))
        _auftragen(bild, img)


# ---------------------------------------------------------------- Leuchtspur der Beere
def leuchtspur(bild, e, nr, stufe, fps):
    """{"art":"leuchtspur","von":0.2,"bis":1.4,"punkte":[[0.1,0.6],[0.5,0.35],[0.9,0.5]],
        "farbe":[255,150,60],"laenge":0.35,"groesse":0.012}
    Die Beere fliegt an der Kurve durch die Punkte. Dahinter zieht sie eine Spur, die
    schmaler und blasser wird, mit Glühen."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps)
    von, bis = e.get("von", 0), e.get("bis", 1)
    if t < von:
        return
    pkt = np.array(e["punkte"], np.float32) * [W, H]
    n = 200
    s = np.linspace(0, 1, n)
    # Catmull-Rom über die Stützpunkte
    seg = len(pkt) - 1
    kurve = []
    for u in s:
        g = min(seg - 1e-6, u * seg)
        i = int(g)
        f = g - i
        p0, p1, p2, p3 = pkt[max(i - 1, 0)], pkt[i], pkt[i + 1], pkt[min(i + 2, seg)]
        kurve.append(0.5 * ((2 * p1) + (-p0 + p2) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (-p0 + 3 * p1 - 3 * p2 + p3) * f ** 3))
    kurve = np.array(kurve)
    kopf = min(1.0, (t - von) / max(1e-3, bis - von))
    if t > bis + e.get("nachglimmen", 0.25):
        return
    k = int(kopf * (n - 1))
    l0 = max(0, k - int(e.get("laenge", 0.35) * n))
    farbe = tuple(e.get("farbe", [255, 150, 60]))
    gr = e.get("groesse", 0.012) * H
    glow = np.zeros((H, W, 3), np.float32)
    img, d = _ebene(W, H)
    for j in range(l0, k):
        a = (j - l0) / max(1, k - l0)
        p1, p2 = kurve[j] * SS, kurve[j + 1] * SS
        d.line([tuple(p1), tuple(p2)], fill=(255, 240, 200, int(255 * a)), width=max(1, int(gr * SS * (0.3 + 0.9 * a))))
        cv2.line(glow, tuple(map(int, kurve[j])), tuple(map(int, kurve[j + 1])), farbe, max(1, int(gr * 2.2 * a)))
    kp = kurve[k] * SS
    d.ellipse([kp[0] - gr * SS, kp[1] - gr * SS, kp[0] + gr * SS, kp[1] + gr * SS], fill=farbe + (255,),
              outline=TUSCHE + (255,), width=2 * SS)
    cv2.circle(glow, tuple(map(int, kurve[k])), int(gr * 3), farbe, -1)
    glow = cv2.GaussianBlur(glow, (0, 0), gr * 1.6)
    bild += glow * 0.8
    _auftragen(bild, img)


# ---------------------------------------------------------------- Fiederblätter (Eberesche)
BLATT = [(92, 132, 64), (128, 168, 82), (70, 104, 56)]


def _fiederblatt(d, cx, cy, laenge, winkel, ton, flip):
    """Fiederblatt: Mittelrippe mit 3–4 Blattpaaren und einem Endblatt, zweitönig mit Tusche."""
    ca, sa = math.cos(winkel), math.sin(winkel)
    def P(u, v):
        return (cx + (u * ca - v * sa) * laenge, cy + (u * sa + v * ca) * laenge)
    hell, dunkel = BLATT[ton % 3], BLATT[(ton + 2) % 3]
    paare = 4
    for i in range(paare + 1):
        u = -0.5 + i / paare
        for seite in ((1,) if i == paare else (-1, 1)):
            v0 = 0.0
            lu, lv = (0.22, 0.0) if i == paare else (0.06, 0.24 * seite)
            m = P(u + lu * 0.5, v0 + lv * 0.5)
            ax, ay = P(u + lu, v0 + lv)
            bx, by = P(u, v0)
            r_l = laenge * 0.12
            r_b = laenge * 0.05
            ang = math.atan2(ay - by, ax - bx)
            pts = []
            for k in range(12):
                a = k / 12 * 2 * math.pi
                x, y = math.cos(a) * r_l, math.sin(a) * r_b
                pts.append((m[0] + x * math.cos(ang) - y * math.sin(ang), m[1] + x * math.sin(ang) + y * math.cos(ang)))
            d.polygon(pts, fill=(hell if (seite > 0) != flip else dunkel) + (255,))
            d.line(pts + [pts[0]], fill=TUSCHE + (255,), width=max(1, int(laenge * 0.03)))
    d.line([P(-0.6, 0), P(0.6, 0)], fill=TUSCHE + (255,), width=max(1, int(laenge * 0.035)))


def blaetter(bild, e, nr, stufe, fps):
    """{"art":"blaetter","anzahl":24,"bereich":[0,0,1,0.6],"groesse":0.05,"fallen":0.25,"wind":[-0.05,0],"saat":2}
    Fiederblätter (mindestens 14 px) fallen, drehen und pendeln. Für Blätterregen und Wind."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps) - e.get("von", 0)
    if t < 0:
        return
    x0, y0, x1, y1 = e.get("bereich", [0, 0, 1, 0.6])
    rng = _rng(e)
    img, d = _ebene(W, H)
    L = max(14 / SS, e.get("groesse", 0.05) * H) * SS
    for i in range(e.get("anzahl", 24)):
        sx, sy, ph, sp, ton = rng.random(), rng.random(), rng.random() * 6.28, 0.7 + 0.6 * rng.random(), int(rng.random() * 3)
        start = e.get("versatz_zeit", 0) * rng.random()
        tt = max(0.0, t - start)
        x = (x0 + (x1 - x0) * sx) * W + (e.get("wind", [-0.05, 0])[0] * W * tt) + math.sin(tt * 2.4 * sp + ph) * 0.03 * W
        y = (y0 + (y1 - y0) * sy) * H + e.get("fallen", 0.25) * H * tt * sp
        if y > H + L:
            continue
        _fiederblatt(d, x * SS, y * SS, L * (0.8 + 0.4 * sx), ph + tt * 1.8 * sp, ton, math.sin(tt * 3 * sp + ph) < 0)
    _auftragen(bild, img)


# ---------------------------------------------------------------- Beerenspritzer (bleiben stehen)
def spritzer(bild, e, nr, stufe, fps):
    """{"art":"spritzer","zeit":1.0,"x":0.5,"y":0.5,"groesse":0.05,"farbe":[214,84,52],"saat":5}
    Saftklecks mit Tropfen. Ab der Zeit bleibt er stehen; er braucht 3 Bilder bis zur vollen Größe."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps) - e.get("zeit", 0)
    if t < 0:
        return
    wachs = min(1.0, (t * fps + 1) / 3)
    cx, cy = e.get("x", 0.5) * W * SS, e.get("y", 0.5) * H * SS
    R = e.get("groesse", 0.05) * H * SS * wachs
    rng = _rng(e)
    farbe = tuple(e.get("farbe", [214, 84, 52]))
    dunkel = tuple(int(c * 0.72) for c in farbe)
    img, d = _ebene(W, H)
    _poly(d, _klecks(cx, cy, R, rng, 18, 0.35), farbe + (255,), dunkel + (255,), 2)
    for i in range(7):
        a = rng.random() * 6.28
        r = R * (1.3 + rng.random() * 0.9)
        rt = R * (0.08 + 0.12 * rng.random())
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        d.ellipse([x - rt, y - rt, x + rt, y + rt], fill=farbe + (255,), outline=dunkel + (255,), width=SS)
    hl = R * 0.25
    d.ellipse([cx - R * 0.35 - hl, cy - R * 0.35 - hl * 0.6, cx - R * 0.35 + hl, cy - R * 0.35 + hl * 0.6], fill=(255, 214, 180, 200))
    _auftragen(bild, img)


# ---------------------------------------------------------------- Wasser und Gischt
def wasser(bild, e, nr, stufe, fps):
    """{"art":"wasser","bereich":[0,0.55,1,1],"richtung":-1,"tempo":0.6,"gischt":[[0.4,0.6,0.08]],"saat":4}
    Ziehende Strömungsstriche im Bereich und Gischtballen in Weiß mit Blauschatten, die auf
    der Stufe wechseln. gischt: Liste [x, y, Größe], z. B. am Schild oder an Trittsteinen."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps)
    x0, y0, x1, y1 = e.get("bereich", [0, 0.55, 1, 1])
    rng = _rng(e)
    img, d = _ebene(W, H)
    rich, tempo = e.get("richtung", -1), e.get("tempo", 0.6)
    for i in range(e.get("striche", 60)):
        sy = y0 + (y1 - y0) * rng.random()
        ln = (0.04 + 0.08 * rng.random()) * W
        sx = ((rng.random() + rich * t * tempo * (0.6 + 0.4 * rng.random())) % 1.0) * (x1 - x0) + x0
        X, Y = sx * W * SS, sy * H * SS
        d.line([X, Y, X + ln * SS * rich * -1, Y], fill=(236, 246, 250, 170), width=int((1 + 2 * rng.random()) * SS))
    for j, (gx, gy, gr) in enumerate(e.get("gischt", [])):
        r2 = _rng(e, 100 + j * 31 + nr // stufe)
        for k in range(9):
            a = math.pi + (k + 0.5) / 9 * math.pi
            R = gr * H * SS * (0.28 + 0.2 * r2.random())
            ox = gx * W * SS + math.cos(a) * gr * H * SS * (0.7 + 0.3 * r2.random())
            oy = gy * H * SS + math.sin(a) * gr * H * SS * 0.7
            _poly(d, _klecks(ox, oy, R, r2, 12, 0.3), (168, 196, 220, 255), (110, 140, 170), 2)
            _poly(d, _klecks(ox - R * 0.12, oy - R * 0.18, R * 0.78, r2, 12, 0.25), (250, 252, 255, 255), None)
        for k in range(10):  # Tropfen
            a = math.pi + r2.random() * math.pi
            r = gr * H * SS * (1.1 + r2.random())
            x, y = gx * W * SS + math.cos(a) * r, gy * H * SS + math.sin(a) * r * 0.9
            rt = SS * (2 + 3 * r2.random())
            d.ellipse([x - rt, y - rt, x + rt, y + rt], fill=(246, 250, 255, 255), outline=(120, 150, 176, 255), width=SS)
    _auftragen(bild, img)


# ---------------------------------------------------------------- Kamerawackeln
def wackeln(bild, e, nr, stufe, fps):
    """{"art":"wackeln","zeit":0.3,"dauer":0.8,"staerke":0.02} — abklingendes Rütteln (auf Einsen)."""
    H, W = bild.shape[:2]
    t = nr / fps - e.get("zeit", 0)
    if t < 0 or t > e.get("dauer", 0.8):
        return
    a = e.get("staerke", 0.02) * (1 - t / e.get("dauer", 0.8)) ** 2
    rng = np.random.default_rng(nr)
    dx, dy = (rng.random(2) - 0.5) * 2 * a * np.array([W, H])
    s = 1 + 2 * a
    m = np.float32([[s, 0, dx - (s - 1) * W / 2], [0, s, dy - (s - 1) * H / 2]])
    bild[:] = cv2.warpAffine(bild, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


# ---------------------------------------------------------------- Titelkarte
def titel(bild, e, nr, stufe, fps):
    """{"art":"titel","zeit":0.0,"text":"BEERENKRIEG","unter":"Folge 1 · Der Alte Baum","farbe":[255,176,70]}
    Titel springt mit Überschwinger ins Bild: große Schrift mit Tusche-Rand und Schlagschatten."""
    H, W = bild.shape[:2]
    t = _t(nr, stufe, fps) - e.get("zeit", 0)
    if t < 0 or t > e.get("dauer", 99):
        return
    k = min(1.0, t / 0.25)
    sk = 1.35 - 0.35 * k + 0.06 * math.sin(k * math.pi)  # Überschwinger
    img, d = _ebene(W, H)
    gr = int(H * 0.16 * sk * SS)
    font = ImageFont.truetype(e.get("schrift", _SCHRIFT), gr)
    text = e.get("text", "BEERENKRIEG")
    tw = d.textlength(text, font=font)
    x, y = (W * SS - tw) / 2, H * SS * e.get("y", 0.38) - gr / 2
    d.text((x + gr * 0.06, y + gr * 0.08), text, font=font, fill=(60, 20, 30, 200))
    d.text((x, y), text, font=font, fill=tuple(e.get("farbe", [255, 176, 70])) + (255,),
           stroke_width=int(gr * 0.07), stroke_fill=TUSCHE + (255,))
    if e.get("unter") and t > 0.35:
        f2 = ImageFont.truetype(e.get("schrift", _SCHRIFT), int(H * 0.045 * SS))
        u = e["unter"]
        d.text(((W * SS - d.textlength(u, font=f2)) / 2, y + gr * 1.15), u, font=f2, fill=(255, 246, 226, 255),
               stroke_width=int(H * 0.004 * SS), stroke_fill=TUSCHE + (255,))
    _auftragen(bild, img)


# ---------------------------------------------------------------- Looks
def look(bild, e, nr, stufe, fps):
    """{"art":"look","stil":"realitaet"|"rueckblende"|"sturm","staerke":1.0}
    realitaet: entsättigt, kühl und flach, für den einzigen Realitätsschnitt.
    rueckblende: verwaschen und hell, warmer Schleier, weiche Ränder.
    sturm: dunkel, blaugrau, mit hartem Kontrast."""
    s = e.get("staerke", 1.0)
    stil = e.get("stil", "rueckblende")
    g = bild.mean(axis=2, keepdims=True)
    if stil == "realitaet":
        neu = (bild * 0.45 + g * 0.55) * np.array([0.96, 1.0, 1.05], np.float32)
        neu = (neu - 128) * 0.85 + 128
    elif stil == "rueckblende":
        neu = bild * 0.55 + g * 0.45
        neu = neu * 0.75 + np.array([250, 236, 214], np.float32) * 0.25
        neu = cv2.GaussianBlur(neu, (0, 0), 1.2)
        H, W = bild.shape[:2]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        rand = np.clip((r - 0.75) / 0.5, 0, 1)[..., None]
        neu = neu * (1 - rand) + np.array([252, 244, 230], np.float32) * rand
    elif stil == "sturm":
        neu = (bild * 0.6 + g * 0.4) * np.array([0.78, 0.84, 0.98], np.float32)
        neu = (neu - 110) * 1.15 + 100
    else:
        return
    bild[:] = bild * (1 - s) + np.clip(neu, 0, 255) * s


ARTEN = {"explosion": explosion, "druckwelle": druckwelle, "leuchtspur": leuchtspur, "blaetter": blaetter,
         "spritzer": spritzer, "wasser": wasser, "wackeln": wackeln, "titel": titel, "look": look}


def anwenden(bild, e, nr, stufe, dauer, fps):
    f = ARTEN.get(e["art"])
    if f is None:
        raise ValueError(f"Unbekannter Effekt: {e['art']}")
    f(bild, e, nr, stufe, fps)


# ---------------------------------------------------------------- Nahaufnahmen hochrechnen
def nah_hochrechnen(pfad, box, faktor, aus, linie=0.5):
    """Ausschnitt eines Sheets für Groß- und Detailaufnahmen (Augen, Hand, Gürtel) hochrechnen.
    Lanczos plus kantenerhaltendes Glätten, Neuquantisierung der Zellflächen und neu gezogene
    Tusche aus den Kanten. Der Alphakanal wird hart (≤ 2 px) und um 1 px eingezogen, die Farbe
    transparenter Pixel wird aus dem nächsten deckenden Pixel aufgefüllt.
    box: [x0, y0, x1, y1] in Pixeln des Quellbildes."""
    q = cv2.imread(pfad, cv2.IMREAD_UNCHANGED)
    if q.shape[2] == 3:
        q = np.dstack([q, np.full(q.shape[:2], 255, np.uint8)])
    x0, y0, x1, y1 = map(int, box)
    a = q[y0:y1, x0:x1]
    groß = cv2.resize(a, None, fx=faktor, fy=faktor, interpolation=cv2.INTER_LANCZOS4)
    rgb, al = groß[:, :, :3], groß[:, :, 3]
    for _ in range(2):
        rgb = cv2.bilateralFilter(rgb, 9, 40, 7)
    # Zellflächen: k-Means auf 16 Töne
    Z = rgb.reshape(-1, 3).astype(np.float32)
    _, lab, zen = cv2.kmeans(Z, 16, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 12, 1.0), 2, cv2.KMEANS_PP_CENTERS)
    flach = zen[lab.flatten()].reshape(rgb.shape)
    rgb = (flach * 0.7 + rgb.astype(np.float32) * 0.3).astype(np.uint8)
    # Tusche: dunkle Linien des Originals verstärken
    grau = cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY)
    kanten = cv2.adaptiveThreshold(cv2.GaussianBlur(grau, (0, 0), 1.0), 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 15, 6)
    tusche = (255 - kanten).astype(np.float32) / 255 * linie
    rgb = (rgb.astype(np.float32) * (1 - tusche[..., None]) + np.array(TUSCHE[::-1], np.float32) * tusche[..., None]).astype(np.uint8)
    # Alpha härten und einziehen, transparente Farbe auffüllen
    al = np.where(al > 127, 255, 0).astype(np.uint8)
    al = cv2.erode(al, np.ones((3, 3), np.uint8), 1)
    al = cv2.GaussianBlur(al, (3, 3), 0.6)
    if (al < 255).any():
        maske = (al < 8).astype(np.uint8)
        rgb = cv2.inpaint(rgb, maske, 3, cv2.INPAINT_TELEA)
    cv2.imwrite(aus, np.dstack([rgb, al]))
    return aus


if __name__ == "__main__":  # python -m zeichenwerkstatt.effekte_kampf nah QUELLE x0 y0 x1 y1 FAKTOR AUS
    import sys
    if len(sys.argv) >= 9 and sys.argv[1] == "nah" and "--cel" in sys.argv:
        # Cel-Look nach dem freigegebenen Verfahren asset_werkstatt/nah_cel.py (Box in Pixeln)
        import importlib.util, os
        from PIL import Image
        spec = importlib.util.spec_from_file_location("nah_cel", os.path.join(os.path.dirname(__file__), "..", "asset_werkstatt", "nah_cel.py"))
        nc = importlib.util.module_from_spec(spec); spec.loader.exec_module(nc)
        args = [a for a in sys.argv[2:] if a != "--cel"]
        q = np.array(Image.open(args[0]).convert("RGBA"))
        out, _, _ = nc.nah_cel(q, [int(float(v)) for v in args[1:5]], float(args[5]))
        Image.fromarray(out).save(args[6]); print(args[6])
    elif len(sys.argv) >= 9 and sys.argv[1] == "nah":
        print(nah_hochrechnen(sys.argv[2], [float(v) for v in sys.argv[3:7]], float(sys.argv[7]), sys.argv[8]))
    else:
        print(__doc__)
