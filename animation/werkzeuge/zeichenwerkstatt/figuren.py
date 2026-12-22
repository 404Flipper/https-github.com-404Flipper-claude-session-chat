"""Figuren: freistellen, Ansichten trennen, Puppen-Verformung (MLS), Silhouette, Rückansicht."""
import json
import os

import cv2
import numpy as np
from PIL import Image


# ---------------------------------------------------------------- freistellen
def _hintergrund_farbe(rgb):
    rand = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    return np.median(rand, axis=0)


def maske_farbschluessel(rgb, toleranz=18, loecher=True):
    """Hintergrund = Pixel nahe der Randfarbe, die mit dem Bildrand verbunden sind."""
    bg = _hintergrund_farbe(rgb).astype(np.float32)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    bg_lab = cv2.cvtColor(bg.reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
    dist = np.linalg.norm(lab - bg_lab, axis=2)
    nah = (dist < toleranz).astype(np.uint8)
    n, lab_ids, stats, _ = cv2.connectedComponentsWithStats(nah, 8)
    h, w = nah.shape
    rand_ids = set(np.unique(np.concatenate([lab_ids[0], lab_ids[-1], lab_ids[:, 0], lab_ids[:, -1]])))
    hg = np.isin(lab_ids, [i for i in rand_ids if i != 0 or nah[0, 0]]) & (nah > 0)
    if loecher:  # eingeschlossene, sehr hintergrundähnliche Flächen (z. B. zwischen Arm und Körper)
        for i in range(1, n):
            if i in rand_ids:
                continue
            x, y, bw, bh, a = stats[i]
            if a > 0.0015 * h * w and dist[lab_ids == i].mean() < toleranz * 0.35:
                hg |= lab_ids == i
    fg = (~hg).astype(np.uint8) * 255
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    return fg


def maske_anime_modell(rgb):
    """Freistellen mit dem Anime-Segmentierungsmodell isnet-anime (rembg)."""
    from rembg import new_session, remove
    sitzung = new_session("isnet-anime")
    rgba = np.array(remove(Image.fromarray(rgb), session=sitzung))
    return rgba[:, :, 3]


def freistellen(pfad, ziel_ordner, verfahren="farbe", min_anteil=0.02, toleranz=18):
    """Stellt alle Ansichten eines Model Sheets frei. Gibt die Dateipfade zurück (links nach rechts)."""
    rgb = np.array(Image.open(pfad).convert("RGB"))
    if verfahren == "anime":
        alpha = maske_anime_modell(rgb)
    elif verfahren == "beide":  # Schnittmenge: Farbschlüssel schneidet sauber, Modell entfernt Schrift/Reste
        alpha = np.minimum(maske_farbschluessel(rgb, toleranz), maske_anime_modell(rgb))
    else:
        alpha = maske_farbschluessel(rgb, toleranz)
    h, w = alpha.shape
    binar = (alpha > 127).astype(np.uint8)
    # Schrift und Krümel entfernen: kleine Teile nur behalten, wenn sie an einer großen Figur hängen
    n, ids, stats, _ = cv2.connectedComponentsWithStats(binar, 8)
    gross = np.isin(ids, [i for i in range(1, n) if stats[i][4] > 0.004 * h * w])
    nahe = cv2.dilate(gross.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
    behalten = [i for i in range(1, n) if stats[i][4] > 0.004 * h * w or (nahe & (ids == i)).any()]
    binar = np.isin(ids, behalten).astype(np.uint8)
    # Ansichten = Spaltenbereiche, zwischen denen eine leere Lücke liegt
    spalten = binar.sum(0) > 0
    bereiche, start = [], None
    for x in range(w + 1):
        an = x < w and spalten[x]
        if an and start is None:
            start = x
        elif not an and start is not None:
            bereiche.append([start, x])
            start = None
    zusammen = []
    for b in bereiche:  # sehr schmale Lücken (< 6 px) gehören zur selben Ansicht
        if zusammen and b[0] - zusammen[-1][1] < 6:
            zusammen[-1][1] = b[1]
        else:
            zusammen.append(b)
    os.makedirs(ziel_ordner, exist_ok=True)
    name = os.path.splitext(os.path.basename(pfad))[0]
    ausgaben = []
    k = 0
    for x0, x1 in zusammen:
        m = np.zeros_like(binar)
        m[:, x0:x1] = binar[:, x0:x1]
        if m.sum() < min_anteil * h * w:
            continue
        # Beschriftung über dem Kopf: Teile, die ganz oberhalb des größten Teils liegen, entfernen
        nn, ii, st, _ = cv2.connectedComponentsWithStats(m, 8)
        if nn > 2:
            haupt = 1 + int(np.argmax(st[1:, 4]))
            oben = st[haupt][1]
            for j in range(1, nn):
                if j != haupt and st[j][1] + st[j][3] <= oben + 2 and st[j][4] < 0.004 * h * w:
                    m[ii == j] = 0
        k += 1
        ys = np.where(m.any(1))[0]
        x, y, bw, bh = x0, ys[0], x1 - x0, ys[-1] + 1 - ys[0]
        a = np.where(m > 0, alpha, 0).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0)  # weiche Kante, keine Treppen
        rgba = np.dstack([rgb, a])[y:y + bh, x:x + bw]
        datei = os.path.join(ziel_ordner, f"{name}_ansicht{k}.png")
        Image.fromarray(rgba).save(datei)
        ausgaben.append(datei)
    return ausgaben


# ------------------------------------------------------- Puppen-Verformung
def _mls_rigid(v, p, q, alpha=1.0):
    """Moving Least Squares (starr). v: (N,2) Punkte, p -> q Kontrollpunkte. Liefert f(v)."""
    p = p.astype(np.float64)
    q = q.astype(np.float64)
    d2 = ((v[:, None, :] - p[None, :, :]) ** 2).sum(-1)
    w = 1.0 / (d2 ** alpha + 1e-8)
    wsum = w.sum(1, keepdims=True)
    p_s = (w @ p) / wsum
    q_s = (w @ q) / wsum
    ph = p[None] - p_s[:, None]
    qh = q[None] - q_s[:, None]
    vp = v - p_s
    # rigide Lösung (Schaefer et al. 2006): fr = sum_i qh_i A_i,
    # A_i = w_i [ph_i; -ph_i_perp] [vp; -vp_perp]^T, perp(x, y) = (-y, x)
    ph_perp = np.stack([-ph[..., 1], ph[..., 0]], -1)
    vp_perp = np.stack([-vp[:, 1], vp[:, 0]], -1)
    A11 = (ph * vp[:, None, :]).sum(-1)
    A12 = (ph * (-vp_perp)[:, None, :]).sum(-1)
    A21 = ((-ph_perp) * vp[:, None, :]).sum(-1)
    A22 = ((-ph_perp) * (-vp_perp)[:, None, :]).sum(-1)
    fx = (w * (qh[..., 0] * A11 + qh[..., 1] * A21)).sum(1)
    fy = (w * (qh[..., 0] * A12 + qh[..., 1] * A22)).sum(1)
    fr = np.stack([fx, fy], -1)
    laenge = np.linalg.norm(vp, axis=1, keepdims=True)
    fr = fr / (np.linalg.norm(fr, axis=1, keepdims=True) + 1e-8) * laenge
    return fr + q_s


def verformen(rgba, stifte, verschiebungen, raster=8):
    """Puppen-Warp: stifte (N,2) in Pixeln, verschiebungen (N,2). Rückwärts-Abbildung per MLS."""
    h, w = rgba.shape[:2]
    stifte = np.asarray(stifte, np.float64)
    ziel = stifte + np.asarray(verschiebungen, np.float64)
    if np.abs(verschiebungen).max() < 0.05:
        return rgba
    gy, gx = np.mgrid[0:h + raster:raster, 0:w + raster:raster]
    v = np.stack([gx.ravel(), gy.ravel()], -1).astype(np.float64)
    quelle = _mls_rigid(v, ziel, stifte)  # Zielpunkt -> Quellpunkt
    mx = quelle[:, 0].reshape(gx.shape).astype(np.float32)
    my = quelle[:, 1].reshape(gx.shape).astype(np.float32)
    mx = cv2.resize(mx, (w + raster, h + raster), interpolation=cv2.INTER_LINEAR)[:h, :w]
    my = cv2.resize(my, (w + raster, h + raster), interpolation=cv2.INTER_LINEAR)[:h, :w]
    return cv2.remap(rgba, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def wind(rgba, t, staerke=1.0, richtung=1.0, ab=0.45, achse="unten", bereiche=None):
    """Sekundärbewegung für Umhang/Haare: Wellenversatz, unten stärker als oben.
    achse="oben": oben stärker (Baumkronen), achse="x": stärker mit Abstand vom linken Rand (Fahne am Mast)."""
    h, w = rgba.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    lage = {"unten": yy / h, "oben": 1 - yy / h, "x": xx / w}[achse]
    rel = np.clip((lage - ab) / (1 - ab), 0, 1) ** 1.6
    if bereiche:  # nur in diesen Rechtecken (Anteile x0,y0,x1,y1) wirkt der Wind, weich ausgeblendet
        mb = np.zeros((h, w), np.float32)
        for x0, y0, x1, y1, st in bereiche:
            cv2.rectangle(mb, (int(x0 * w), int(y0 * h)), (int(x1 * w), int(y1 * h)), float(st), -1)
        mb = cv2.GaussianBlur(mb, (0, 0), max(2, w * 0.03))
        rel = mb
    if achse == "x":  # Fahne: Welle läuft vom Mast nach außen (senkrechter Versatz), Ende flattert
        dx = -staerke * w * 0.03 * rel * (0.5 + 0.5 * np.sin(t * 4.0))
        dy = staerke * h * 0.16 * rel * np.sin(xx / w * 8.0 - t * 7.0)
        return cv2.remap(rgba, (xx - dx).astype(np.float32), (yy - dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    dx = richtung * staerke * w * 0.035 * rel * (np.sin(t * 2.3 + yy / h * 7.0) * 0.7 + 0.3)
    dy = staerke * h * 0.004 * rel * np.sin(t * 3.1 + xx / w * 5.0)
    return cv2.remap(rgba, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def atmen(rgba, t, staerke=1.0):
    """Leichtes Heben und Senken des Oberkörpers."""
    h, w = rgba.shape[:2]
    s = 1 + 0.008 * staerke * np.sin(t * 2 * np.pi / 3.2)
    m = np.float32([[1, 0, 0], [0, s, h * (1 - s)]])
    return cv2.warpAffine(rgba, m, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))


def lade_rig(pfad):
    if not pfad or not os.path.exists(pfad):
        return {}
    with open(pfad, encoding="utf8") as f:
        return json.load(f)


def pose_anwenden(rgba, rig, pose):
    """pose: {stiftname: [dx, dy] in Anteilen der Figurenhöhe}. Nicht genannte Stifte bleiben fest."""
    if not rig or not pose:
        return rgba
    h, w = rgba.shape[:2]
    namen = list(rig["stifte"].keys())
    stifte = np.array([[rig["stifte"][n][0] * w, rig["stifte"][n][1] * h] for n in namen])
    versch = np.array([[pose.get(n, [0, 0])[0] * h, pose.get(n, [0, 0])[1] * h] for n in namen])
    return verformen(rgba, stifte, versch)


# ------------------------------------------------------------- Varianten
def silhouette(rgba, farbe=(26, 16, 12), randlicht=(255, 190, 110), licht_von=(1, -0.3), breite=4):
    """Gegenlicht-Silhouette mit warmem Randlicht."""
    a = rgba[:, :, 3]
    aus = np.zeros_like(rgba)
    aus[:, :, :3] = farbe
    aus[:, :, 3] = a
    lx, ly = licht_von
    n = np.hypot(lx, ly)
    verschoben = cv2.warpAffine(a, np.float32([[1, 0, -lx / n * breite], [0, 1, -ly / n * breite]]), a.shape[::-1])
    rand = cv2.subtract(a, verschoben)
    rand = cv2.GaussianBlur(rand, (5, 5), 0).astype(np.float32) / 255
    for c in range(3):
        aus[:, :, c] = (aus[:, :, c] * (1 - rand) + randlicht[c] * rand).astype(np.uint8)
    return aus


def rueckansicht(rgba, stoff_bereich=None, toene=3):
    """Notlösung für eine Rückansicht aus der Frontansicht: gespiegelt, Gesicht und Vorderseite
    werden zu flachen Stofftönen, die Außenkontur bleibt. Für echte Rückansichten: gemini.py."""
    img = rgba[:, :, :3].copy()
    a = rgba[:, :, 3]
    h, w = a.shape
    if stoff_bereich:
        x0, y0, x1, y1 = [int(v * s) for v, s in zip(stoff_bereich, (w, h, w, h))]
        stoff = np.median(img[y0:y1, x0:x1].reshape(-1, 3), axis=0)
    else:
        stoff = np.median(img[a > 200].reshape(-1, 3), axis=0)
    hell = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32)
    hell = cv2.GaussianBlur(hell, (0, 0), 6)
    hell = (hell - hell[a > 200].mean()) / (hell[a > 200].std() + 1e-6)
    stufe = np.clip(np.round(hell * 0.6) / max(1, toene - 1), -0.5, 0.5)
    flach = np.clip(stoff[None, None, :] * (1 + stufe[..., None] * 0.45), 0, 255).astype(np.uint8)
    kontur = cv2.morphologyEx((a > 127).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8))
    flach[kontur > 0] = (40, 32, 28)
    aus = np.dstack([flach, a])
    return aus[:, ::-1].copy()


def silhouette_muster(rgba, fuellung=(38, 24, 34), linie=0.30, saum=(255, 214, 150), beeren=(120, 40, 22),
                      licht=(-1, -0.5), hof=0.35, saum_px=None, saum_aus_unten=0.0):
    """Gegenlicht-Silhouette nach dem Muster der Qualitätskontrolle (einst5-muster.py): dunkles Violettbraun,
    Tuschelinien des Sheets innen mit ~30 % sichtbar, Beeren durchscheinend dunkelrot, Lichtsaum nur an den
    Kanten zur Sonne, flacher Lichthof (35 %) hinter der Figur. Gibt ein gepolstertes RGBA zurück."""
    pad = 24
    rgba = cv2.copyMakeBorder(rgba, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    rgb = rgba[:, :, :3].astype(np.float32)
    al = rgba[:, :, 3].astype(np.float32) / 255
    m = al > 0.5
    h, w = m.shape
    lum = rgb.mean(-1)
    lin = np.clip((90 - lum) / 90, 0, 1)
    col = np.array(fuellung, np.float32)[None, None] * (1 - linie * lin[..., None])
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    yy = np.arange(h)[:, None] * np.ones((1, w))
    beere = (r > 150) & (g < 120) & (b < 90) & m & (yy > 0.40 * h)
    col[beere] = beeren
    k = saum_px or max(3, int(round((h - 2 * pad) / 180)))
    lx, ly = licht
    n = np.hypot(lx, ly)
    dx, dy = -lx / n * k, -ly / n * k
    sh = cv2.warpAffine(m.astype(np.uint8) * 255, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h))
    rim = (m & (sh < 128)).astype(np.float32)
    if saum_aus_unten:  # Kontaktfläche (Sohlen): dort kein Lichtsaum und kein Lichthof
        rim[int(pad + (h - 2 * pad) * (1 - saum_aus_unten)):, :] = 0
    rim = cv2.GaussianBlur(rim, (0, 0), 0.8)
    col = col * (1 - rim[..., None]) + np.array(saum, np.float32) * rim[..., None]
    hofm = cv2.dilate(m.astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
    hofm = cv2.GaussianBlur(hofm, (0, 0), 6).astype(np.float32) / 255 * hof
    if saum_aus_unten:
        y0 = int(pad + (h - 2 * pad) * (1 - saum_aus_unten))
        hofm[y0:, :] = 0
    aus = np.zeros((h, w, 4), np.float32)
    aus[..., :3] = np.where(m[..., None], col, np.array([255, 220, 160], np.float32))
    aus[..., 3] = np.maximum(al, hofm) * 255
    return np.clip(aus, 0, 255).astype(np.uint8)


def lider(rgba, y, hoehe, zu):
    """Augen verengen: Das Band [y-hoehe/2, y+hoehe/2] (Anteile der Bildhöhe) wird zur Augenlinie hin gestaucht,
    darüber und darunter bleibt alles stehen. zu=0 offen, zu=0.5 halb zu."""
    if zu <= 0:
        return rgba
    h, w = rgba.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    yc, b = y * h, hoehe * h / 2
    d = (yy - yc) / b
    innen = np.abs(d) < 1
    # Quelle: Lidbereich wird von außen nach innen "zugezogen" (oberes Lid wandert nach unten)
    quelle = yy.copy()
    quelle[innen] = yc + np.sign(d[innen]) * b * (np.abs(d[innen]) ** (1 - zu * 0.9))
    return cv2.remap(rgba, xx, quelle.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
