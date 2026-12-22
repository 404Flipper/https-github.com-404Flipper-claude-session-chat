"""Asset H: Tonis Brille verschmiert (ab Einst. 62: 62, 63, 76, 77, 82), aus den Sheets abgeleitet.

- Beide Gläser der Schutzbrille bekommen dasselbe Muster aus Beerensaft (in Glas-Koordinaten u, v):
  ein großer Schmierfleck quer über das Glas, zwei Tropfen, eine Laufspur. Der Saft ist halb in das Glas
  multipliziert (Spiegelung/Glanz des Sheets bleibt durchscheinend), halb Saftorange; Rand eine Stufe dunkler.
- Profil zusätzlich „traurig, Mund zu“ (Synchro-Regel 62/63/82): Das Grinsen wird mit Hautton geschlossen,
  ein kurzer, nach unten gebogener Mundstrich in Tusche; Kinnkontur und Wange bleiben aus dem Sheet.
Ausgaben (2-fach) unter assets/korrigiert/: toni_ansicht1_brille_v9.png, toni_ansicht2_brille_v9.png,
toni_ansicht2_brille_traurig_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/h_toni_brille.py
"""
import math
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
SAFT = np.array([255, 150, 90], np.float32)
SAFT_DECK = np.array([226, 92, 44], np.float32)
SAFT_RAND = np.array([176, 60, 38], np.float32)
# Gläser: (cx, cy, rx, ry) in Quellpixeln
GLAESER = {1: [(146, 77, 32, 30), (277, 75, 31, 30)], 2: [(52, 58, 22, 30)]}


def klecks(cx, cy, r, saat, streck=1.0):
    rng = np.random.default_rng(saat)
    ph = rng.random(4) * 6.28
    return [(cx + math.cos(a) * r * (1 + 0.2 * math.sin(2 * a + ph[0]) + 0.12 * math.sin(3 * a + ph[1])) * streck,
             cy + math.sin(a) * r * (1 + 0.16 * math.sin(4 * a + ph[2])) * 0.85)
            for a in np.linspace(0, 2 * math.pi, 64, endpoint=False)]


def schmier_maske(shape, glaeser):
    H, W = shape
    L = Leinwand(W, H)
    for (cx, cy, rx, ry) in glaeser:
        def P(u, v):
            return ((cx + u * rx) * F, (cy + v * ry) * F)
        x, y = P(0.0, -0.12)
        L.poly(klecks(x, y, rx * 0.5 * F, 1, 1.1), (255, 255, 255))
        # Wischspuren: drei schräge Streifen, als hätte Toni mit dem Finger darübergewischt
        for k, (du, dv) in enumerate(((-0.45, 0.15), (-0.2, 0.3), (0.1, 0.42))):
            L.linie([P(du - 0.15, dv - 0.12), P(du + 0.35, dv + 0.05)], (255, 255, 255), rx * (0.2 - 0.03 * k) * F)
        for (u, v, r) in ((-0.55, 0.45, 0.14), (0.5, 0.55, 0.11)):
            x, y = P(u, v)
            L.ellipse(x, y, rx * r * F, rx * r * F * 0.9, (255, 255, 255))
        L.linie([P(0.25, 0.3), P(0.27, 0.55), P(0.25, 0.8)], (255, 255, 255), rx * 0.11 * F)
        x, y = P(0.25, 0.8)
        L.ellipse(x, y, rx * 0.09 * F, rx * 0.1 * F, (255, 255, 255))
    m = L.ergebnis()[..., 3].astype(np.float32) / 255
    # nur innerhalb der Gläser
    glas = np.zeros((H, W), np.uint8)
    for (cx, cy, rx, ry) in glaeser:
        cv2.ellipse(glas, (int(cx * F), int(cy * F)), (int(rx * 0.92 * F), int(ry * 0.92 * F)), 0, 0, 360, 1, -1)
    return m * glas


def verschmieren(g, glaeser):
    m = schmier_maske(g.shape[:2], glaeser)
    rand = np.clip(m - cv2.erode(m, np.ones((5, 5), np.uint8)), 0, 1)
    rgb = g[..., :3].astype(np.float32)
    fleck = 0.5 * rgb * (SAFT / 255.0) * 1.2 + 0.5 * SAFT_DECK
    fleck = np.where(rand[..., None] > 0.3, 0.5 * rgb * (SAFT / 255.0) + 0.5 * SAFT_RAND, fleck)
    a = m[..., None] * 0.88  # Glasglanz schimmert leicht durch
    out = g.copy()
    out[..., :3] = np.clip(rgb * (1 - a) + fleck * a, 0, 255).astype(np.uint8)
    return out


def main():
    ergebnisse = {}
    for n in (1, 2):
        q = farbe_ausbluten(lade(pfad("figuren", "toni", f"toni_ansicht{n}.png")))
        g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
        g[..., 3] = cv2.GaussianBlur(np.where(g[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
        neu = verschmieren(g, GLAESER[n])
        speichere(neu, os.path.join(KORR, f"toni_ansicht{n}_brille_v9.png"))
        ergebnisse[n] = (g, neu)
    # Profil traurig: Mund schließen
    g, neu = ergebnisse[2]
    H, W = neu.shape[:2]
    haut = np.median(lade(pfad("figuren", "toni", "toni_ansicht2.png"))[205:230, 78:110, :3].reshape(-1, 3), 0)
    haut_sch = haut * np.array([0.84, 0.84, 0.86])
    L = Leinwand(W, H)
    mund = [(40, 210), (52, 211), (72, 213), (74, 224), (62, 235), (46, 236), (40, 228)]
    # Mund per Inpainting mit der umgebenden Haut schließen (Ton passt genau), dann Mundstrich
    mm = np.zeros((H, W), np.uint8)
    cv2.fillPoly(mm, [np.int32([(x * F, y * F) for x, y in mund])], 255)
    bgr = cv2.cvtColor(neu[..., :3], cv2.COLOR_RGB2BGR)
    neu = neu.copy()
    neu[..., :3] = cv2.cvtColor(cv2.inpaint(bgr, mm, 7, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
    L.linie([(x * F, y * F) for x, y in bezier((44, 223), (54, 219), (63, 224))], TUSCHE, 3.0)  # Mund, nach unten gebogen
    # Kinn-/Lippenkontur vorn neu schließen (Profilkante)
    L.linie([(x * F, y * F) for x, y in bezier((37, 208), (34, 218), (41, 231), (52, 240))], TUSCHE, 2.6)
    lay = L.ergebnis()
    lay[..., 3] = cv2.GaussianBlur(lay[..., 3], (0, 0), 0.8)
    trau = auftragen(neu, lay)
    trau[..., 3] = neu[..., 3]  # Außenkontur unverändert lassen
    speichere(trau, os.path.join(KORR, "toni_ansicht2_brille_traurig_v9.png"))
    tafel("Asset H · Toni vorn: Brille verschmiert (ab Einst. 62)", ergebnisse[1][0], ergebnisse[1][1],
          [("Gläser", [140, 0, 700, 240])], os.path.join(PRUEF, "H_toni_ansicht1_brille_vergleich.png"), ganz_hoehe=700)
    tafel("Asset H · Toni Profil: Brille verschmiert, traurig mit geschlossenem Mund (62, 63, 82)", g, trau,
          [("Glas", [0, 0, 200, 220]), ("Mund", [40, 360, 200, 500])], os.path.join(PRUEF, "H_toni_ansicht2_brille_vergleich.png"),
          ganz_hoehe=700)
    print("ok")


if __name__ == "__main__":
    main()
