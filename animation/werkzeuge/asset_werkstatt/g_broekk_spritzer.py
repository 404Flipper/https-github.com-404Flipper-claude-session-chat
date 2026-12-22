"""Asset G: Brökks Schürze mit Beerenspritzern (Kontinuität ab Einst. 58: 58, 65, 80, 84 und jede Brökk-Einstellung).

Aus den Sheets abgeleitet: broekk_ansicht1/2 (2-fach Lanczos). Die Spritzer sind kein aufgesetztes Vektorbild,
sondern ein in den Stoff gezogener Saftfleck: Die Schürzenfarbe wird mit Beerensaft-Rot MULTIPLIZIERT
(Malstruktur und Falten des Sheets bleiben sichtbar), der Rand des Flecks ist eine Spur dunkler (getrockneter
Saftrand), dazu Tropfen und zwei kurze Laufspuren. Ein festes Muster in Schürzen-Koordinaten (u, v), in beiden
Ansichten an derselben Stelle (rechts unterhalb des Kessels, im sichtbaren Teil der Schürze).

Ausgaben: assets/korrigiert/broekk_ansicht1_spritzer_v9.png (976×1894), broekk_ansicht2_spritzer_v9.png (770×1920)
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/g_broekk_spritzer.py
"""
import math
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, Leinwand, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
SAFT = np.array([255, 150, 90], np.float32)      # Multiplikationsanteil (Beerensaft, orange wie die Vogelbeeren)
SAFT_DECK = np.array([226, 92, 44], np.float32)  # deckender Anteil (Saftfarbe der Beeren im Sheet)
SAFT_RAND = np.array([176, 60, 38], np.float32)  # getrockneter Rand, eine Stufe dunkler
# sichtbare Schürze unterhalb des Kessels (Quellpixel): x0, y0, x1, y1
SCHUERZE = {1: (110, 575, 380, 690), 2: (124, 545, 278, 690)}
# festes Muster: (u, v, Radius in Quellpixeln, Saat)
FLECKEN = [(0.60, 0.32, 17.0, 1), (0.38, 0.62, 9.0, 2), (0.76, 0.70, 6.0, 3)]
TROPFEN = [(0.47, 0.18, 3.2), (0.72, 0.14, 2.6), (0.82, 0.36, 3.6), (0.45, 0.46, 2.2), (0.70, 0.52, 2.8),
           (0.27, 0.52, 2.0), (0.55, 0.82, 2.4), (0.88, 0.56, 2.0)]
LAUF = [(0.61, 0.45, 0.62, 0.60, 2.6)]


def klecks(cx, cy, r, saat):
    rng = np.random.default_rng(saat)
    ph = rng.random(5) * 6.28
    pts = []
    for i in range(64):
        a = i / 64 * 2 * math.pi
        k = 1 + 0.22 * math.sin(2 * a + ph[0]) + 0.14 * math.sin(3 * a + ph[1]) + 0.10 * math.sin(5 * a + ph[2]) \
            + 0.07 * math.sin(7 * a + ph[3])
        pts.append((cx + math.cos(a) * r * k, cy + math.sin(a) * r * k * 0.85))
    return pts


def fleck_maske(shape, n):
    x0, y0, x1, y1 = SCHUERZE[n]
    w, h = x1 - x0, y1 - y0
    skal = w / (SCHUERZE[1][2] - SCHUERZE[1][0]) * 0.35 + 0.65  # Profil: Schürze schmaler (Verkürzung), Größe fast gleich
    H, W = shape

    def P(u, v):
        return ((x0 + u * w) * F, (y0 + v * h) * F)
    L = Leinwand(W, H)
    for u, v, r, saat in FLECKEN:
        cx, cy = P(u, v)
        L.poly(klecks(cx, cy, r * F * skal, saat), (255, 255, 255))
    for u, v, r in TROPFEN:
        cx, cy = P(u, v)
        L.ellipse(cx, cy, r * F * skal, r * F * skal * 0.85, (255, 255, 255))
    for u0, v0, u1, v1, b in LAUF:
        L.linie([P(u0, v0), P((u0 + u1) / 2 + 0.005, (v0 + v1) / 2), P(u1, v1)], (255, 255, 255), b * F * skal)
        cx, cy = P(u1, v1)
        L.ellipse(cx, cy, b * F * skal * 0.9, b * F * skal, (255, 255, 255))  # Tropfen am Ende der Laufspur
    return L.ergebnis()[..., 3].astype(np.float32) / 255


def main():
    for n in (1, 2):
        q = farbe_ausbluten(lade(pfad("figuren", "broekk", f"broekk_ansicht{n}.png")))
        g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
        g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
        g[..., 3] = cv2.GaussianBlur(g[..., 3], (3, 3), 0.5)
        m = fleck_maske(g.shape[:2], n)
        rand = np.clip(m - cv2.erode(m, np.ones((5, 5), np.uint8)), 0, 1)  # schmaler Ring am Fleckrand
        rgb = g[..., :3].astype(np.float32)
        fleck = 0.45 * rgb * (SAFT / 255.0) * 1.15 + 0.55 * SAFT_DECK  # halb in den Stoff gezogen, halb Saftfarbe
        fleck = np.where(rand[..., None] > 0.3, 0.5 * rgb * (SAFT / 255.0) + 0.5 * SAFT_RAND, fleck)
        a = m[..., None] * (g[..., 3:4] > 0)
        neu = g.copy()
        neu[..., :3] = np.clip(rgb * (1 - a) + fleck * a, 0, 255).astype(np.uint8)
        # nasser Glanz auf dem großen Fleck (kleines Licht oben links)
        x0, y0, x1, y1 = SCHUERZE[n]
        u, v, r, _ = FLECKEN[0]
        gx, gy = (x0 + u * (x1 - x0) - r * 0.35) * F, (y0 + v * (y1 - y0) - r * 0.3) * F
        Lg = Leinwand(neu.shape[1], neu.shape[0])
        Lg.ellipse(gx, gy, r * 0.18 * F, r * 0.11 * F, (255, 206, 160))
        gl = Lg.ergebnis()
        ga = gl[..., 3:4] / 255.0 * 0.85
        neu[..., :3] = (neu[..., :3] * (1 - ga) + gl[..., :3] * ga).astype(np.uint8)
        ziel = os.path.join(KORR, f"broekk_ansicht{n}_spritzer_v9.png")
        speichere(neu, ziel)
        x0, y0, x1, y1 = SCHUERZE[n]
        tafel(f"Asset G · Brökk Ansicht {n}: Schürze mit Beerenspritzern (ab Einst. 58)", g, neu,
              [("Schürze", [x0 * F - 20, y0 * F - 20, x1 * F + 20, y1 * F + 20])],
              os.path.join(PRUEF, f"G_broekk_ansicht{n}_spritzer_vergleich.png"), ganz_hoehe=700,
              notiz="Saft in den Stoff multipliziert (Struktur bleibt), dunkler Saftrand, Tropfen, Laufspuren; gleiches Muster (u, v) in beiden Ansichten.")
    print("ok")


if __name__ == "__main__":
    main()
