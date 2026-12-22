"""Asset D: HG10 Donnerfelsen – Fels-Ebene ohne Schleier und ohne Alpha-Stufe, dazu eine Fußlinie.

Quelle: donnerfelsen_05_fels_sauber.png vom Studio-Branch (Prolog v9, Commit af4a89c), mit der dort neu
gesetzten Gratlinie. Befund der Kontrolle: links (x 0–≈330) ein halbtransparenter Block mit harter
Alpha-Stufe bei y≈360, die ferne Ebene oben links weich ausgeblendet → vor blauem Taghimmel grau.

Lösung: Der linke Teil wird deckend gemalt und endet in einer gemalten Hügelkontur mit Tuschelinie:
- Die ferne Ebene (Plateau, y≈250) läuft bis x≈330 und fällt dann als Hügelflanke nach links unten ab
  (0, 540). Oberhalb dieser Kontur ist alles transparent (Alpha 0), darunter deckend (Alpha 255).
- Die Fläche links von x≈250, wo die Quelle keine echten Farben hat, wird mit Gras aus dem Hang gefüllt:
  entlang der Hangneigung verschoben kopiert (Streifen laufen weiter), Felsrot wird dabei gemieden.
  Übergang zum Original über 40 px weich gemischt (nur Farbe, Alpha bleibt 255).
- Halbtransparenz bleibt nur an der Kontur (≤ 2 px).
Fußlinie: Oberkante des Grasrückens auf dem Fels + 8 px, als Polylinie (Ebenen-Pixel und Bildanteile für
die Box der Szenen [0.275, 0.5667, 1.0, 1.3167]).

Ausgaben: kulissen-ebenen/donnerfelsen_05_fels_v9.png (1392×810, gleiche Box wie bisher),
          kulissen-ebenen/donnerfelsen_05_fels_v9_fusslinie.json, Prüfbilder auf Blau #6E96C8 und Gold #E8C890.
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/d_donnerfelsen.py QUELLE.png
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image

from gemeinsam import FOLGE, PRUEF, TUSCHE, Leinwand, auftragen, bezier, speichere

BOX = [0.275, 0.5667, 1.0, 1.3167]
HANG = -0.27  # Neigung der Grasstreifen (dy/dx) im Hang unter dem Fels
KONTUR = [(400, 257), (370, 255)] + bezier((370, 255), (320, 254), (280, 280), (230, 330), n=20)[1:] + \
    bezier((230, 330), (170, 392), (90, 470), (0, 530), n=24)[1:]


def main(quelle):
    q = np.array(Image.open(quelle).convert("RGBA"))
    H, W = q.shape[:2]
    rgb = q[..., :3].astype(np.float32)
    a = q[..., 3]
    yy, xx = np.mgrid[0:H, 0:W]

    # Kontur als Maske: unterhalb deckend
    poly = KONTUR + [(0, H), (400, H)]
    unten = np.zeros((H, W), np.uint8)
    cv2.fillPoly(unten, [np.int32(poly)], 1)
    links = xx < 400
    deck = np.where(links, unten > 0, a > 127)

    # Füllung links: echtes Bild ab x 250, davor Gras entlang des Hangs kopiert
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    fels = r > 1.62 * g  # Felsrot inkl. dunkler Schattenpartien (Gras liegt bei r/g ≈ 1,3)
    fels = cv2.dilate(fels.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    gut = (a == 255) & ~fels & (xx >= 420)
    fuell = rgb.copy()
    offen = links & deck
    for k in (0, 120, 240, 360):  # zusätzlich nach unten versetzen, damit die Quelle unter dem Felsfuß liegt
        for dx in (520, 640, 760, 880):
            sy_f = yy + HANG * dx + k
            sx = np.clip(xx + dx, 0, W - 1)
            sy = np.clip(sy_f.astype(int), 0, H - 1)
            ok = offen & gut[sy, sx] & (sy_f >= 0) & (sy_f < H)
            fuell[ok] = rgb[sy[ok], sx[ok]]
            offen &= ~ok
    print("ungefüllt:", int(offen.sum()))
    # Stufen zwischen Kopierstücken glätten (nur in der gefüllten Fläche)
    glatt = cv2.medianBlur(np.clip(fuell, 0, 255).astype(np.uint8), 5).astype(np.float32)
    fuell = np.where((links & (xx < 290))[..., None], glatt, fuell)
    if offen.any():  # Rest (oben, Plateau): waagerecht aus dem Plateau rechts
        for dx in (120, 200, 300):
            sx = np.clip(xx + dx, 0, W - 1)
            ok = offen & (a[yy, sx] == 255) & ~fels[yy, sx]
            fuell[ok] = rgb[yy[ok], sx[ok]]
            offen &= ~ok
    # Mischung: x < 230 Kopie, 230–290 weich, ab 290 Original (Original ist dort echt, nur Alpha fehlte)
    w = np.clip((xx - 230) / 60.0, 0, 1)[..., None]
    neu_rgb = np.where(links[..., None], fuell * (1 - w) + rgb * w, rgb)
    # Plateau ganz oben (y < 300) ist im Original ab x 250 echt; links davon kommt es aus der Kopie
    neu = np.dstack([np.clip(neu_rgb, 0, 255).astype(np.uint8), np.where(deck, 255, 0).astype(np.uint8)])
    # Kontur glätten (≤ 2 px), Tuschelinie entlang der neuen Hügelkante, Ton wie die Gratlinie (warm, nicht schwarz)
    neu[..., 3] = cv2.GaussianBlur(neu[..., 3], (3, 3), 0.6)
    L = Leinwand(W, H)
    L.linie(KONTUR, (74, 46, 38), 2.8)
    over = L.ergebnis()
    over[..., 3] = (over[..., 3] * (links | (xx < 410))).astype(np.uint8)
    neu = auftragen(neu, over)
    # Tusche nicht in den transparenten Bereich auslaufen lassen
    neu[..., 3] = np.where(links & (unten == 0) & (over[..., 3] < 128), 0, neu[..., 3])
    ziel = os.path.join(FOLGE, "kulissen-ebenen", "donnerfelsen_05_fels_v9.png")
    speichere(neu, ziel)

    # Fußlinie: Oberkante des Grasrückens + 8 px (x ab 700, dort steht man auf dem Fels)
    pts = []
    for x in range(700, W, 24):
        ys = np.where(neu[:, x, 3] > 200)[0]
        if len(ys):
            pts.append([x, int(ys[0]) + 8])
    ys = np.array([p[1] for p in pts], np.float32)
    ys = np.convolve(np.pad(ys, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    pts = [[p[0], int(round(y))] for p, y in zip(pts, ys)]
    bx0, by0, bx1, by1 = BOX
    bild = [[round(bx0 + p[0] / W * (bx1 - bx0), 4), round(by0 + p[1] / H * (by1 - by0), 4)] for p in pts]
    with open(os.path.join(FOLGE, "kulissen-ebenen", "donnerfelsen_05_fels_v9_fusslinie.json"), "w") as f:
        json.dump({"beschreibung": "Fußlinie auf dem Donnerfelsen (Grasrücken + 8 px). Figuren mit pos-y = Fußlinie, "
                                   "tiefe 0.61 (Ebene 0.6 + 0.01). 'bild' gilt für die Box [0.275,0.5667,1.0,1.3167] bei Zoom 1.",
                   "ebene_px": pts, "bild": bild}, f, indent=1)

    # Prüfbilder: auf Blau und Gold, mit eingezeichneter Fußlinie
    for name, farbe in (("blau", (0x6E, 0x96, 0xC8)), ("gold", (0xE8, 0xC8, 0x90))):
        for art, img in (("vorher", q), ("nachher", neu)):
            g_ = np.zeros((H, W, 3), np.float32)
            g_[:] = farbe
            al = img[..., 3:4] / 255.0
            o = (img[..., :3] * al + g_ * (1 - al)).astype(np.uint8)
            if art == "nachher":
                cv2.polylines(o, [np.int32(pts)], False, (230, 40, 160), 2)
            Image.fromarray(o).save(os.path.join(PRUEF, f"_D_{art}_{name}.png"))
    # Tafel: vorher/nachher auf Blau und Gold, Ausschnitte 4-fach
    tafel_bauen(q, neu, pts)
    print(ziel)


def tafel_bauen(q, neu, pts):
    from gemeinsam import _auf_grund, SCHRIFT
    from PIL import ImageDraw, ImageFont
    H, W = q.shape[:2]
    bilder = {}
    for name, farbe in (("Blau #6E96C8", (0x6E, 0x96, 0xC8)), ("Gold #E8C890", (0xE8, 0xC8, 0x90))):
        for art, img in (("vorher", q), ("nachher", neu)):
            g_ = np.zeros((H, W, 3), np.float32)
            g_[:] = farbe
            al = img[..., 3:4] / 255.0
            o = (img[..., :3] * al + g_ * (1 - al)).astype(np.uint8)
            if art == "nachher" and name.startswith("Blau"):
                cv2.polylines(o, [np.int32(pts)], False, (230, 40, 160), 2)
            bilder[(name, art)] = o
    k = 0.45
    kw, kh = int(W * k), int(H * k)
    aus = [("Kontur links", [150, 300, 330, 480]), ("alte Alpha-Stufe y≈360", [40, 320, 200, 400])]
    T = Image.new("RGB", (2 * kw + 60, 80 + 2 * (kh + 40) + 2 * (4 * 180 + 50) + 60), (246, 240, 230))
    d = ImageDraw.Draw(T)
    f1, f2 = ImageFont.truetype(SCHRIFT, 26), ImageFont.truetype(SCHRIFT, 18)
    d.text((20, 18), "Asset D · HG10 Fels-Ebene v9 (vorher | nachher), Fußlinie magenta", fill=TUSCHE, font=f1)
    y = 70
    for name in ("Blau #6E96C8", "Gold #E8C890"):
        for i, art in enumerate(("vorher", "nachher")):
            im = cv2.resize(bilder[(name, art)], (kw, kh), interpolation=cv2.INTER_AREA)
            T.paste(Image.fromarray(im), (20 + i * (kw + 20), y + 22))
            d.text((20 + i * (kw + 20), y), f"{art} auf {name}", fill=TUSCHE, font=f2)
        y += kh + 40
    for (n, b) in aus:
        d.text((20, y), f"{n} – 4-fach, Nearest Neighbor, auf Blau: vorher | nachher", fill=TUSCHE, font=f2)
        y += 24
        for i, art in enumerate(("vorher", "nachher")):
            c = bilder[("Blau #6E96C8", art)][b[1]:b[3], b[0]:b[2]]
            c = cv2.resize(c, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST)
            c = c[:720, :kw]
            T.paste(Image.fromarray(c), (20 + i * (kw + 20), y))
        y += min(4 * (b[3] - b[1]), 720) + 26
    T = T.crop((0, 0, T.width, y + 10))
    T.save(os.path.join(PRUEF, "D_donnerfelsen_fels_vergleich.png"), optimize=True)
    for p in os.listdir(PRUEF):
        if p.startswith("_D_"):
            os.remove(os.path.join(PRUEF, p))


if __name__ == "__main__":
    main(sys.argv[1])
