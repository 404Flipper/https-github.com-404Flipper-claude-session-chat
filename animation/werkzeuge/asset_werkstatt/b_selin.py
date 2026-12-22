"""Asset B: Selin (selin_ansicht1/2) – lila Haut wie im Sheet, orange Iris, Iris-Maske, Fassung „im Schatten“.

- Haut: Farbton wie im Sheet (OpenCV-Farbton ≈ 150, Lila), die Sättigung wird nie gesenkt, sondern leicht
  angehoben (×1,5), damit das Lila nach Warm-Grading und Cel-Durchgang erkennbar bleibt.
- Iris: #E8892A, obere Schattenstufe #A85A18 (unter dem Lid), Pupille dunkel warm, weißer Glanzpunkt.
- Iris-Maske (gleiche Leinwand): Alpha = Iris, für das Aufleuchten in Einst. 26 nur auf der Iris.
  Dazu eine fertige Leuchtebene (Iris in hellem Orange, 1 px weich), die additiv über die Figur gelegt wird.
- „Im Schatten“: flache Schattenstufe über die ganze Figur (nur Helligkeit ×0,62, Farbton und Sättigung
  bleiben; Lila sogar minimal kräftiger), Iris bleibt hell (leuchtet im Schatten).
Ausgaben 2-fach unter assets/korrigiert/: selin_ansicht{1,2}_v9.png, …_iris_maske.png, …_iris_leuchten.png,
selin_ansicht{1,2}_schatten_v9.png.

Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/b_selin.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, Leinwand, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
IRIS = (0xE8, 0x89, 0x2A)
IRIS_SCH = (0xA8, 0x5A, 0x18)
PUPILLE = (70, 32, 14)
GLANZ = (255, 252, 246)
# Iris-Ellipsen in Quellpixeln: (cx, cy, rx, ry)
AUGEN = {1: [(128.5, 123.5, 7.2, 6.2), (191.5, 123.0, 7.2, 6.2)], 2: [(58.0, 112.5, 4.2, 5.6)]}


def haut_lila(rgba):
    hsv = cv2.cvtColor(rgba[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    h, sa, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    haut = (h > 118) & (h < 168) & (sa > 14) & (v > 60) & (rgba[..., 3] > 0)
    neu_s = np.where(haut, np.minimum(sa * 1.5, 110), sa)
    hsv[..., 1] = neu_s
    out = rgba.copy()
    out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return out, haut


def iris_malen(rgba, augen):
    H, W = rgba.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W] / F
    rgb = rgba[..., :3].astype(int)
    lum = rgb.mean(2)
    maske = np.zeros((H, W), bool)
    L = Leinwand(W, H)
    for cx, cy, rx, ry in augen:
        ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0
        # nur Iris: nicht das Augenweiß (hell, unbunt), nicht die Lidlinie (sehr dunkel am oberen Rand)
        weiss = (lum > 205) & ((rgb.max(2) - rgb.min(2)) < 30)
        lid = (lum < 45) & (yy < cy - ry * 0.55)
        m = ell & ~weiss & ~lid
        # nur die zusammenhängende Iris behalten (kleine Inseln, z. B. Lidpixel, weg)
        from scipy import ndimage as nd
        lab, n = nd.label(m)
        if n > 1:
            gr = nd.sum(m, lab, range(1, n + 1))
            m = lab == (np.argmax(gr) + 1)
        maske |= m
        oben = m & (yy < cy - ry * 0.25)
        pup = m & (((xx - cx) / (rx * 0.42)) ** 2 + ((yy - cy - 0.4) / (ry * 0.5)) ** 2 <= 1.0)
        L.maske(m, IRIS)
        L.maske(oben, IRIS_SCH)
        L.maske(pup, PUPILLE)
        L.ellipse((cx - rx * 0.35) * F, (cy - ry * 0.35) * F, max(1.4, rx * 0.2) * F, max(1.2, ry * 0.18) * F, GLANZ)
    out = rgba.copy()
    lay = L.ergebnis()
    a = lay[..., 3:4] / 255.0
    out[..., :3] = (out[..., :3] * (1 - a) + lay[..., :3] * a).astype(np.uint8)
    return out, maske


def schatten(rgba, iris):
    hsv = cv2.cvtColor(rgba[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 2] *= 0.62
    hsv[..., 1] = np.minimum(hsv[..., 1] * 1.08, 255)  # nie entsättigen
    out = rgba.copy()
    out[..., :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    out[iris] = rgba[iris]  # Augen leuchten im Schatten
    return out


def main():
    for n in (1, 2):
        q = farbe_ausbluten(lade(pfad("figuren", "selin", f"selin_ansicht{n}.png")))
        g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
        g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
        g[..., 3] = cv2.GaussianBlur(g[..., 3], (3, 3), 0.5)
        lila, _ = haut_lila(g)
        fertig, iris = iris_malen(lila, AUGEN[n])
        speichere(fertig, os.path.join(KORR, f"selin_ansicht{n}_v9.png"))
        H, W = g.shape[:2]
        m = np.zeros((H, W, 4), np.uint8)
        m[..., :3] = 255
        m[..., 3] = (iris * 255).astype(np.uint8)
        speichere(m, os.path.join(KORR, f"selin_ansicht{n}_v9_iris_maske.png"), ausbluten=False)
        le = np.zeros((H, W, 4), np.uint8)
        le[..., :3] = (255, 196, 110)
        le[..., 3] = cv2.GaussianBlur((iris * 255).astype(np.uint8), (0, 0), 1.0)
        speichere(le, os.path.join(KORR, f"selin_ansicht{n}_v9_iris_leuchten.png"), ausbluten=False)
        sch = schatten(fertig, iris)
        speichere(sch, os.path.join(KORR, f"selin_ansicht{n}_schatten_v9.png"))
        cx, cy = AUGEN[n][0][:2]
        box = [int((cx - 30) * F), int((cy - 22) * F), int((cx + (95 if n == 1 else 30)) * F), int((cy + 22) * F)]
        vor = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
        tafel(f"Asset B · Selin Ansicht {n}: lila Haut, Iris #E8892A (Einst. 21, 22, 25, 26, 85, 86)", vor, fertig,
              [("Augen", box), ("Gesicht/Haut", [box[0], box[1] + 40, box[2], box[3] + 120])],
              os.path.join(PRUEF, f"B_selin_ansicht{n}_vergleich.png"), ganz_hoehe=700,
              notiz="Haut-Sättigung ×1,5 (Farbton unverändert), Iris #E8892A / #A85A18, Glanzpunkt weiß. Maske und Leuchtebene auf gleicher Leinwand.")
        tafel(f"Asset B · Selin Ansicht {n}: „im Schatten“ (flache Stufe, keine Entsättigung)", fertig, sch,
              [("Augen", box)], os.path.join(PRUEF, f"B_selin_ansicht{n}_schatten_vergleich.png"), ganz_hoehe=700)
    print("ok")


if __name__ == "__main__":
    main()
