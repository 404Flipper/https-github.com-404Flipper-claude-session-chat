"""Gemeinsame Hilfen der Asset-Werkstatt (Beerenkrieg Folge 1).

Zeichnen mit 2-facher Überabtastung, warme Tusche (nie reines Schwarz),
Konturregeln wie in der Zeichenwerkstatt (farbe_ausbluten, Alpha hart),
Vergleichstafeln vorher/nachher mit 4-fach-Ausschnitten (Nearest Neighbor).
Die Zeichenwerkstatt selbst wird nur importiert, nicht verändert.
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
WERKZEUGE = os.path.dirname(HIER)
FOLGE = os.path.join(os.path.dirname(WERKZEUGE), "folge-01")
KORR = os.path.join(FOLGE, "assets", "korrigiert")
PRUEF = os.path.join(KORR, "pruefung")
sys.path.insert(0, WERKZEUGE)

from zeichenwerkstatt.szene import farbe_ausbluten  # noqa: E402

TUSCHE = (47, 30, 34)
SS = 2
SCHRIFT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def pfad(*teile):
    return os.path.join(FOLGE, *teile)


def lade(p):
    return np.array(Image.open(p).convert("RGBA"))


def speichere(rgba, p, ausbluten=True):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if ausbluten:
        rgba = farbe_ausbluten(rgba)
    Image.fromarray(rgba).save(p, optimize=True)
    return p


class Leinwand:
    """RGBA-Overlay mit Überabtastung; Koordinaten in Pixeln des Zielbildes."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def _p(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def poly(self, pts, fuell=None, linie=None, breite=3):
        if fuell:
            self.d.polygon(self._p(pts), fill=tuple(fuell) + (255,))
        if linie:
            self.linie(list(pts) + [pts[0]], linie, breite)

    def linie(self, pts, farbe=TUSCHE, breite=3):
        self.d.line(self._p(pts), fill=tuple(farbe) + (255,), width=int(round(breite * SS)), joint="curve")
        r = breite * SS / 2
        for x, y in (pts[0], pts[-1]):  # runde Enden
            self.d.ellipse([x * SS - r, y * SS - r, x * SS + r, y * SS + r], fill=tuple(farbe) + (255,))

    def kreis(self, cx, cy, r, fuell=None, linie=None, breite=3):
        bb = [(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS]
        self.d.ellipse(bb, fill=tuple(fuell) + (255,) if fuell else None,
                       outline=tuple(linie) + (255,) if linie else None, width=int(round(breite * SS)) if linie else 0)

    def ellipse(self, cx, cy, rx, ry, fuell=None, linie=None, breite=3):
        bb = [(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS]
        self.d.ellipse(bb, fill=tuple(fuell) + (255,) if fuell else None,
                       outline=tuple(linie) + (255,) if linie else None, width=int(round(breite * SS)) if linie else 0)

    def maske(self, m, farbe):
        """Binärmaske (Zielauflösung) in einer Farbe auftragen."""
        mm = cv2.resize(m.astype(np.uint8) * 255, (self.w * SS, self.h * SS), interpolation=cv2.INTER_LINEAR)
        lay = Image.new("RGBA", self.img.size, tuple(farbe) + (255,))
        lay.putalpha(Image.fromarray(mm))
        self.img.alpha_composite(lay)

    def ergebnis(self):
        return np.array(self.img.resize((self.w, self.h), Image.LANCZOS))


def auftragen(rgba, overlay):
    """Overlay (RGBA) über ein RGBA-Bild legen; Alpha des Ziels bleibt, wo das Overlay deckt wird es deckend."""
    a = overlay[:, :, 3:4].astype(np.float32) / 255
    aus = rgba.astype(np.float32).copy()
    aus[:, :, :3] = aus[:, :, :3] * (1 - a) + overlay[:, :, :3] * a
    aus[:, :, 3] = np.maximum(aus[:, :, 3], overlay[:, :, 3])
    return np.clip(aus, 0, 255).astype(np.uint8)


def bezier(p0, p1, p2, p3=None, n=24):
    """Quadratische oder kubische Bézierkurve als Punktliste."""
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = map(np.array, (p0, p1, p2))
    if p3 is None:
        pts = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    else:
        p3 = np.array(p3)
        pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    return [tuple(map(float, p)) for p in pts]


def alpha_hart(rgba, einziehen=0, schwelle=128):
    """Alpha hart (≤ 1 px weich) und optional einziehen."""
    a = rgba[:, :, 3]
    a = np.where(a >= schwelle, 255, 0).astype(np.uint8)
    if einziehen:
        a = cv2.erode(a, np.ones((2 * einziehen + 1, 2 * einziehen + 1), np.uint8))
    a = cv2.GaussianBlur(a, (3, 3), 0.5)
    rgba = rgba.copy()
    rgba[:, :, 3] = a
    return rgba


def tusche_kontur(rgba, breite=2, farbe=TUSCHE, deckkraft=0.95):
    """Tuschelinie innen an der Alphakontur."""
    a = rgba[:, :, 3] > 128
    innen = cv2.erode(a.astype(np.uint8), np.ones((2 * breite + 1, 2 * breite + 1), np.uint8))
    lin = (a & (innen == 0)).astype(np.float32)
    lin = cv2.GaussianBlur(lin, (3, 3), 0.5)[..., None] * deckkraft
    rgba = rgba.copy()
    rgba[:, :, :3] = (rgba[:, :, :3] * (1 - lin) + np.array(farbe, np.float32) * lin).astype(np.uint8)
    return rgba


# ---------------------------------------------------------------- Vergleichstafel
def _auf_grund(rgba, grund=(116, 150, 112)):
    """RGBA auf Prüfgrund: Schachbrett aus Mittelgrün und Hellgrau, damit Säume sichtbar werden."""
    h, w = rgba.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    brett = (((yy // 16) + (xx // 16)) % 2).astype(bool)
    g = np.zeros((h, w, 3), np.float32)
    g[...] = grund
    g[brett] = (200, 200, 196)
    a = rgba[:, :, 3:4].astype(np.float32) / 255
    return (rgba[:, :, :3] * a + g * (1 - a)).astype(np.uint8)


def tafel(titel, vorher, nachher, ausschnitte, aus, ganz_hoehe=520, notiz=None, nachher_box=None):
    """Vergleichstafel: oben vorher/nachher ganz, darunter je Ausschnitt vorher|nachher 4-fach (Nearest Neighbor).
    ausschnitte: Liste (name, [x0,y0,x1,y1]) in Pixeln des VORHER-Bildes; nachher_box(box) rechnet sie um
    (Standard: gleiche Koordinaten)."""
    nachher_box = nachher_box or (lambda b: b)
    v = _auf_grund(vorher)
    n = _auf_grund(nachher)

    def skal(img, hoehe):
        f = hoehe / img.shape[0]
        return cv2.resize(img, (max(1, int(img.shape[1] * f)), hoehe), interpolation=cv2.INTER_AREA)

    vk, nk = skal(v, ganz_hoehe), skal(n, ganz_hoehe)
    # Ausschnittrahmen einzeichnen
    for (name, b) in ausschnitte:
        for img, src, bb in ((vk, v, b), (nk, n, nachher_box(b))):
            f = img.shape[0] / src.shape[0]
            cv2.rectangle(img, (int(bb[0] * f), int(bb[1] * f)), (int(bb[2] * f), int(bb[3] * f)), (230, 40, 160), 2)
    zeilen = []
    for (name, b) in ausschnitte:
        bn = nachher_box(b)
        cv_ = v[int(b[1]):int(b[3]), int(b[0]):int(b[2])]
        cn = n[int(bn[1]):int(bn[3]), int(bn[0]):int(bn[2])]
        cv_ = cv2.resize(cv_, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
        cn = cv2.resize(cn, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
        zeilen.append((name, cv_, cn))
    breite = max(vk.shape[1] + nk.shape[1] + 60, max([z[1].shape[1] + z[2].shape[1] + 60 for z in zeilen] or [0]))
    hoehe = 70 + ganz_hoehe + 40 + sum(z[1].shape[0] + 50 for z in zeilen) + (60 if notiz else 0)
    T = Image.new("RGB", (breite, hoehe), (246, 240, 230))
    d = ImageDraw.Draw(T)
    f1 = ImageFont.truetype(SCHRIFT, 26)
    f2 = ImageFont.truetype(SCHRIFT, 18)
    d.text((20, 18), titel, fill=TUSCHE, font=f1)
    y = 70
    d.text((20, y - 22), "vorher", fill=TUSCHE, font=f2)
    d.text((40 + vk.shape[1], y - 22), "nachher", fill=TUSCHE, font=f2)
    T.paste(Image.fromarray(vk), (20, y))
    T.paste(Image.fromarray(nk), (40 + vk.shape[1], y))
    y += ganz_hoehe + 40
    for name, a, b in zeilen:
        d.text((20, y - 4), f"{name} – 4-fach, Nearest Neighbor: vorher | nachher", fill=TUSCHE, font=f2)
        y += 24
        T.paste(Image.fromarray(a), (20, y))
        T.paste(Image.fromarray(b), (40 + a.shape[1], y))
        y += a.shape[0] + 26
    if notiz:
        d.text((20, y), notiz, fill=TUSCHE, font=f2)
    os.makedirs(os.path.dirname(aus), exist_ok=True)
    T.save(aus, optimize=True)
    return aus


def flaeche_streuen(rgb, quelle_box, ziel_maske, groesse=(30, 70), anzahl=None, saat=1, dunkel_max=0.02,
                    dunkel_lum=80, grund=None):
    """Füllt ziel_maske mit runden, weichrandigen Einzelstücken aus quelle_box (x0, y0, x1, y1) eines Bildes:
    ungespiegelt, leicht gedreht (±10°) und skaliert (0,9–1,1). Stücke mit zu vielen dunklen Pixeln (Linien,
    Löcher) werden verworfen. Gibt ein RGB-Bild (float32) in Zielgröße zurück, das nur in ziel_maske gilt."""
    rng = np.random.default_rng(saat)
    H, W = ziel_maske.shape
    x0, y0, x1, y1 = quelle_box
    q = rgb[y0:y1, x0:x1].astype(np.float32)
    out = np.zeros((H, W, 3), np.float32)
    out[:] = grund if grund is not None else np.median(q.reshape(-1, 3), 0)
    ys, xs = np.where(ziel_maske)
    if not len(ys):
        return out
    by0, by1, bx0, bx1 = ys.min(), ys.max(), xs.min(), xs.max()
    if anzahl is None:
        anzahl = int(ziel_maske.sum() / (np.mean(groesse) ** 2) * 6) + 50
    lum = q.mean(2)
    for _ in range(anzahl):
        gr = int(rng.uniform(*groesse))
        if q.shape[0] <= gr or q.shape[1] <= gr:
            gr = min(q.shape[:2]) - 1
        sx, sy = int(rng.uniform(0, q.shape[1] - gr)), int(rng.uniform(0, q.shape[0] - gr))
        if (lum[sy:sy + gr, sx:sx + gr] < dunkel_lum).mean() > dunkel_max:
            continue
        st = q[sy:sy + gr, sx:sx + gr]
        M = cv2.getRotationMatrix2D((gr / 2, gr / 2), rng.uniform(-10, 10), rng.uniform(0.9, 1.1))
        st = cv2.warpAffine(st, M, (gr, gr), borderMode=cv2.BORDER_REFLECT)
        yy_, xx_ = np.mgrid[0:gr, 0:gr]
        al = np.clip((0.5 - np.hypot(xx_ - gr / 2, yy_ - gr / 2) / gr) / 0.16, 0, 1)[..., None]
        tx = int(rng.uniform(bx0 - gr / 2, bx1 - gr / 2))
        ty = int(rng.uniform(by0 - gr / 2, by1 - gr / 2))
        a0, b0 = max(tx, 0), max(ty, 0)
        a1, b1 = min(tx + gr, W), min(ty + gr, H)
        if a1 <= a0 or b1 <= b0:
            continue
        out[b0:b1, a0:a1] = out[b0:b1, a0:a1] * (1 - al[b0 - ty:b1 - ty, a0 - tx:a1 - tx]) + \
            st[b0 - ty:b1 - ty, a0 - tx:a1 - tx] * al[b0 - ty:b1 - ty, a0 - tx:a1 - tx]
    return out
