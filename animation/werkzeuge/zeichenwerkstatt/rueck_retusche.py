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
    # weitere Flächen in eigener Probe-Farbe (z. B. Schnürung der Stiefel mit Leder übermalen)
    for wf in spez.get("weitere_flaechen", []):
        px0, py0, px1, py1 = [int(v * s) for v, s in zip(wf["probe"], (w, h, w, h))]
        farbe = np.median(img[py0:py1, px0:px1].reshape(-1, 3), axis=0)
        mm = np.zeros((h, w), np.uint8)
        for p in wf["polys"]:
            _poly(mm, p, w, h)
        sel = (mm > 0) & (a > 0)
        if "nur_hell" in wf:  # nur helle Linien (Schnürsenkel) und Leder, Tuschekontur bleibt
            v = rgba[:, :, :3].astype(np.float32).mean(-1)
            sel &= v > wf["nur_hell"]
        img[sel] = farbe
    # Papierreste (weiß, unbunt) ab einer Höhe transparent machen, z. B. der Spalt zwischen den Stiefeln
    if "papier_weg_ab" in spez:
        hsv0 = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2HSV)
        papier = (hsv0[..., 2] > 165) & (hsv0[..., 1] < 45)
        papier[: int(spez["papier_weg_ab"] * h)] = False
        a[papier] = 0
        q0, r0, q1, r1 = [int(v * s_) for v, s_ in zip(spez.get("papier_probe", spez["stoff"]), (w, h, w, h))]
        img[papier] = np.median(img[r0:r1, q0:q1].reshape(-1, 3), axis=0)
    # Inpainting: Details (z. B. Schnürung) aus der umgebenden Malerei auffüllen, Kontur bleibt außerhalb der Polygone
    if spez.get("auffuellen"):
        mm = np.zeros((h, w), np.uint8)
        for p in spez["auffuellen"]:
            _poly(mm, p, w, h)
        mm = mm > 0
        # großer Medianfilter entfernt dünne Linien (Schnürung), Lederton und Helligkeitsverlauf bleiben
        glatt = cv2.medianBlur(np.clip(img, 0, 255).astype(np.uint8), 15).astype(np.float32)
        if spez.get("auffuellen_flach"):  # flach im Lederton mit genau einer Schattenstufe (Cel-Look)
            for p in spez["auffuellen"]:
                pm = np.zeros((h, w), np.uint8); _poly(pm, p, w, h); pm = (pm > 0) & mm & (a > 128)
                # nur innen füllen: die Außenkontur (ca. 3 px) bleibt als durchgehende Tuschelinie stehen
                pm &= cv2.erode((a > 128).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
                if not pm.any():
                    continue
                lum = glatt[pm].mean(-1); schwelle = np.median(lum)
                hell = np.median(glatt[pm][lum >= schwelle], axis=0); dunkel = np.median(glatt[pm][lum < schwelle], axis=0)
                xs = np.where(pm.any(axis=0))[0]; xm = xs.min() + 0.62 * (xs.max() - xs.min())
                spalte = np.arange(w)[None, :] * np.ones((h, 1))
                img[pm] = hell
                img[pm & (spalte >= xm)] = dunkel   # eine Schattenstufe auf der lichtabgewandten Seite
        else:
            img[mm] = glatt[mm]
    for p in spez.get("entfernen", []):
        r = np.zeros((h, w), np.uint8)
        _poly(r, p, w, h)
        a[r > 0] = 0
    if spez.get("naht"):
        pts = np.int32([[x * w, y * h] for x, y in spez["naht"]])
        cv2.polylines(img, [pts], False, tuple(float(v) for v in stoff * 0.45), max(1, w // 160), cv2.LINE_AA)
    for linie in spez.get("naehte", []):  # Tuschelinien, z. B. Schaftnaht und Absatz
        pts = np.int32([[x * w, y * h] for x, y in linie])
        cv2.polylines(img, [pts], False, (45, 30, 22), max(1, w // 140), cv2.LINE_AA)
    kontur = cv2.morphologyEx((a > 127).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    img[(kontur > 0) & m] = (40, 34, 30)
    aus = np.dstack([np.clip(img, 0, 255).astype(np.uint8), a])
    aus = aus[:, ::-1].copy() if spez.get("spiegeln", True) else aus
    if spez.get("kopf_bogen"):  # Kapuze hinten als runder Bogen schließen (Anteile im fertigen Bild): [cx, cy, rx, ry, y0, y1, x_ab]
        cx, cy, rx, ry, y0, y1, xab = spez["kopf_bogen"]
        H2, W2 = aus.shape[:2]
        yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
        q = np.clip(1 - ((yy / H2 - cy) / ry) ** 2, 0, 1)
        xmax = (cx + rx * np.sqrt(q)) * W2
        weg = (yy >= y0 * H2) & (yy <= y1 * H2) & (xx > xmax) & (xx > xab * W2)
        aus[..., 3][weg] = 0
        rand = cv2.morphologyEx((aus[..., 3] > 127).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
        band = (yy >= y0 * H2 - 4) & (yy <= y1 * H2 + 4) & (xx > xab * W2)
        aus[(rand > 0) & band & (aus[..., 3] > 0), :3] = (40, 34, 30)
    return aus


if __name__ == "__main__":
    import sys
    quelle, beschreibung, ziel = sys.argv[1:4]
    rgba = cv2.cvtColor(cv2.imread(quelle, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    with open(beschreibung, encoding="utf8") as f:
        spez = json.load(f)
    cv2.imwrite(ziel, cv2.cvtColor(retusche(rgba, spez), cv2.COLOR_RGBA2BGRA))
