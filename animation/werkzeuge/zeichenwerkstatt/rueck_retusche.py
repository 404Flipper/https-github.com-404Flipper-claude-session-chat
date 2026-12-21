"""Rückansicht durch Retusche einer freigestellten Frontansicht (Model Sheet), ohne Neuzeichnen der Figur:
Gesichtsöffnung der Kapuze, Brustseite (Tunika, Gürtel, Tasche) und Requisiten werden mit den Stofffarben
der Figur übermalt, die Außenkontur und alle Linien der Zeichnung bleiben, dann wird gespiegelt.
Die Bereiche kommen als Polygone/Ellipsen in Anteilen der Bildgröße aus einer JSON-Beschreibung:
  {"stoff": [x0,y0,x1,y1],                       Probe-Rechteck für die Stofffarbe
   "kapuze": [cx,cy,rx,ry],                      Gesichtsöffnung -> Kapuzenrückseite (Ohren außerhalb bleiben)
   "stoff_flaechen": [[[x,y],...], ...],         Vorderseite -> Rückseite des Umhangs
   "entfernen": [[[x,y],...], ...],              Requisiten ganz entfernen (z. B. Schleuder)
   "naht": [[x,y],[x,y],...]}                    Mittelnaht der Kapuze/des Umhangs als Tuschelinie
"""
import json
import cv2
import numpy as np


def _poly(maske, pts, w, h):
    cv2.fillPoly(maske, [np.int32([[x * w, y * h] for x, y in pts])], 1)


def retusche(rgba, spez):
    img = rgba[:, :, :3].astype(np.float32)
    a = rgba[:, :, 3].copy()
    h, w = a.shape
    x0, y0, x1, y1 = [int(v * s) for v, s in zip(spez["stoff"], (w, h, w, h))]
    probe = img[y0:y1, x0:x1].reshape(-1, 3)
    stoff = np.median(probe, axis=0)
    schatten = stoff * 0.78
    m = np.zeros((h, w), np.uint8)
    if "kapuze" in spez:
        cx, cy, rx, ry = spez["kapuze"]
        cv2.ellipse(m, (int(cx * w), int(cy * h)), (int(rx * w), int(ry * h)), 0, 0, 360, 1, -1)
    for p in spez.get("stoff_flaechen", []):
        _poly(m, p, w, h)
    m = (m > 0) & (a > 0)
    if spez.get("nur_farben"):
        # nur Vorderseiten-Farben übermalen (Haut, Haar, Tunika, Leder, Messing), Stoffgrau und Hose bleiben
        hsv = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2HSV).astype(np.int32)
        H_, S_, V_ = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        grau = S_ < 28
        hose = (S_ < 90) & (V_ < 95) & (H_ > 15) & (H_ < 60)
        tusche = V_ < 45
        m = m & ~grau & ~hose & ~tusche
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
    # flache Stofffläche mit einer weichen Schattenstufe zur Mitte (Rückenfalte), Tusche bleibt nur an der Kontur
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # zwei weiche Falten (Schattenstufe) nach Spez, sonst eine Mittelfalte
    falten = np.zeros((h, w), np.float32)
    for fx, fb in spez.get("falten", []):
        falten = np.maximum(falten, np.exp(-((xx / w - fx) / fb) ** 2) * np.clip((yy / h - 0.25) / 0.2, 0, 1))
    stufe = (falten > 0.45).astype(np.float32)[..., None]
    neu = stoff * (1 - stufe) + schatten * stufe
    img[m] = neu[m]
    for p in spez.get("entfernen", []):
        r = np.zeros((h, w), np.uint8)
        _poly(r, p, w, h)
        a[r > 0] = 0
    if spez.get("naht"):
        pts = np.int32([[x * w, y * h] for x, y in spez["naht"]])
        cv2.polylines(img, [pts], False, tuple(float(v) for v in stoff * 0.45), max(1, w // 160), cv2.LINE_AA)
    kontur = cv2.morphologyEx((a > 127).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    img[(kontur > 0) & m] = (40, 34, 30)
    aus = np.dstack([np.clip(img, 0, 255).astype(np.uint8), a])
    return aus[:, ::-1].copy() if spez.get("spiegeln", True) else aus


if __name__ == "__main__":
    import sys
    quelle, beschreibung, ziel = sys.argv[1:4]
    rgba = cv2.cvtColor(cv2.imread(quelle, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    with open(beschreibung, encoding="utf8") as f:
        spez = json.load(f)
    cv2.imwrite(ziel, cv2.cvtColor(retusche(rgba, spez), cv2.COLOR_RGBA2BGRA))
