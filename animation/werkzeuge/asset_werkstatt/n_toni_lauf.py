"""Asset N: Toni rennt geduckt (Einst. 59) und surft auf einem Stück Rinde (59a).

Maßgeblich: referenzen/figuren/toni.jpg (der Bogen figuren/toni/toni_ansicht2.png ist dessen Profil-Ausschnitt,
Proportionen, Ohren, Brille, Kleidung, Farben unverändert übernommen). Nur zerlegt und neu gelegt, nicht neu gezeichnet:
- Rumpf/Kopf (alles bis zum Hosensaum) und das NAHE Unterbein (Schienbein + Stiefel) aus dem Profil.
- Das ferne Bein ist eine Kopie des nahen, im Cel-Schatten abgedunkelt (übliche 90er-Lösung).
59 rennen: Rumpf 24° nach vorn (Blick links), nahes Bein vorgestreckt, fernes Bein nach hinten angewinkelt.
59a surfen: Rumpf leicht zurückgelehnt, beide Beine gespreizt auf einem Rindenstück; die Rinde ist aus dem
  Stamm der Kulisse alter-baum-totale_01_baum_v8 ausgeschnitten (Textur), mit Tuschekontur.
Ausgaben: assets/korrigiert/toni_rennt_geduckt_v9.png, toni_surft_rinde_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/n_toni_lauf.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, auftragen, farbe_ausbluten, lade, pfad, speichere

SAUM = 722          # Hosensaum (Bogen-Koordinaten)
KNIE = (172, 712)   # Drehpunkt des Unterbeins (unter dem Saum)
HUEFTE = (175, 640)
NAH = np.array([(138, 690), (212, 690), (214, 782), (222, 800), (222, 928), (70, 928), (72, 896),
                (86, 870), (114, 838), (142, 800), (148, 760)], np.int32)
PAD = 420
SCHATTEN_FAKTOR = np.array([0.80, 0.84, 0.76])  # Cel-Schatten im Hautgrün, nicht grau


def leer(s):
    return np.zeros(s, np.uint8)


def teile():
    q = lade(pfad("figuren", "toni", "toni_ansicht2.png"))
    q = np.pad(q, ((PAD, PAD), (PAD, PAD), (0, 0)))
    o = PAD
    rumpf = q.copy()
    # Saum nicht gerade abschneiden: unter SAUM bleiben die braunen Hosenfransen (bis +10 px) stehen
    hsv_q = cv2.cvtColor(q[..., :3], cv2.COLOR_RGB2HSV)
    fransen = (hsv_q[..., 0] < 26) & (hsv_q[..., 1] > 60) & (q[..., 3] > 0)
    fransen[:o + SAUM] = False
    fransen[o + SAUM + 10:] = False
    unten = rumpf[o + SAUM:o + SAUM + 10].copy()
    rumpf[o + SAUM:] = 0
    rumpf[o + SAUM:o + SAUM + 10][fransen[o + SAUM:o + SAUM + 10]] = unten[fransen[o + SAUM:o + SAUM + 10]]
    # unter dem Saum hängende Fransen behalten, aber Beine weg: nur Hosenfarbe (braun) bis SAUM+8
    m = np.zeros(q.shape[:2], np.uint8)
    cv2.fillPoly(m, [NAH + o], 255)
    bein = q.copy()
    bein[m == 0] = 0
    bein[:o + SAUM + 4] = 0  # keine Hosenfransen im Bein-Teil; der Saum des Rumpfs deckt die Fuge
    # Haut der Unterschenkel an Arme/Gesicht angleichen (im Bogen etwas grauer)
    hsv_b = cv2.cvtColor(bein[..., :3], cv2.COLOR_RGB2HSV)
    haut = (hsv_b[..., 0] >= 25) & (hsv_b[..., 0] <= 55) & (hsv_b[..., 2] > 100) & (bein[..., 3] > 0)
    bein[..., :3][haut] = np.clip(bein[..., :3][haut] * np.array([1.05, 1.06, 1.0]), 0, 255).astype(np.uint8)
    # weiße Hintergrundsplitter zwischen Bein und Stiefel entfernen
    weiss = (hsv_b[..., 2] > 215) & (hsv_b[..., 1] < 40)
    bein[weiss] = 0
    # Schnittkanten glätten und tuschen: Kanten des Bein-Teils, die im Bogen KEINE Außenkante waren
    a = (cv2.GaussianBlur((bein[..., 3] > 0).astype(np.float32), (0, 0), 2.0) > 0.5)
    bein[~a] = 0
    rand = a & ~cv2.erode(a.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    quelle_innen = cv2.erode((q[..., 3] > 0).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    schnitt = rand & quelle_innen
    bein[..., :3][schnitt] = TUSCHE
    # Kniekappe: oberes Ende rund statt flach (Halbellipse), mit Tuschebogen
    xs = np.where(bein[o + SAUM + 6, :, 3] > 0)[0]
    if len(xs):
        cx, rx = (xs.min() + xs.max()) // 2, (xs.max() - xs.min()) // 2 + 2
        cy = o + SAUM + 4 + 26
        kappe = np.zeros(bein.shape[:2], np.uint8)
        cv2.ellipse(kappe, (int(cx), cy), (int(rx), 26), 0, 180, 360, 255, -1)
        kappe[cy:] = 255
        bein[kappe == 0] = 0
        tusche = bein.copy()
        cv2.ellipse(tusche, (int(cx), cy), (int(rx) - 1, 25), 0, 180, 360, TUSCHE + (255,), 3, cv2.LINE_AA)
        innen = bein[..., 3] > 0
        bein[innen] = tusche[innen]
    return q, rumpf, bein, o


def drehe(img, p, w):
    M = cv2.getRotationMatrix2D((float(p[0]), float(p[1])), w, 1.0)
    return cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_CUBIC,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)), M


def punkt(M, p):
    return (M[0, 0] * p[0] + M[0, 1] * p[1] + M[0, 2], M[1, 0] * p[0] + M[1, 1] * p[1] + M[1, 2])


def schatten(img):
    s = img.copy()
    s[..., :3] = np.clip(s[..., :3] * SCHATTEN_FAKTOR, 0, 255).astype(np.uint8)
    return s


KNOECHEL = (180, 796)
STIEFEL_Y = 790


def verschiebe(img, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), borderValue=(0, 0, 0, 0))


def setze_bein(bein, knie_neu, winkel, o, fuss_flach=False):
    """Unterbein um das Knie drehen und das Knie auf knie_neu legen.
    fuss_flach: Stiefel bleibt waagerecht (Sohle flach) und sitzt am gedrehten Knöchel."""
    k = (KNIE[0] + o, KNIE[1] + o)
    if not fuss_flach:
        b, _ = drehe(bein, k, winkel)
        return verschiebe(b, knie_neu[0] - k[0], knie_neu[1] - k[1])
    hsv = cv2.cvtColor(bein[..., :3], cv2.COLOR_RGB2HSV)
    yy = np.arange(bein.shape[0])[:, None]
    leder = (yy >= o + STIEFEL_Y - 12) & ((hsv[..., 0] < 28) | (hsv[..., 2] < 80)) & (bein[..., 3] > 0)
    leder = cv2.morphologyEx(leder.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    leder = cv2.morphologyEx(leder, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    nz, lab, st_, _ = cv2.connectedComponentsWithStats(leder, 8)
    leder = lab == (1 + int(np.argmax(st_[1:, cv2.CC_STAT_AREA]))) if nz > 1 else leder > 0
    leder &= bein[..., 3] > 0
    stiefel = bein.copy()
    stiefel[~leder] = 0
    schien = bein.copy()
    schien[o + STIEFEL_Y + 40:] = 0  # reicht tief in den Stiefel, der darüber liegt
    nicht_haut = ~((hsv[..., 0] >= 25) & (hsv[..., 0] <= 60))
    unten = np.zeros(bein.shape[:2], bool)
    unten[o + STIEFEL_Y - 12:] = True
    schien[unten & nicht_haut] = 0  # im Stiefelbereich nur Haut, keine Ledersplitter
    b, M = drehe(schien, k, winkel)
    kn = punkt(M, (KNOECHEL[0] + o, KNOECHEL[1] + o))
    st = verschiebe(stiefel, kn[0] - (KNOECHEL[0] + o), kn[1] - (KNOECHEL[1] + o))
    return verschiebe(auftragen(b, st), knie_neu[0] - k[0], knie_neu[1] - k[1])


def fertig(img):
    img[..., 3] = np.where(img[..., 3] > 127, 255, 0).astype(np.uint8)
    ys, xs = np.where(img[..., 3] > 0)
    return img[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def rennen():
    q, rumpf, bein, o = teile()
    h = (HUEFTE[0] + o, HUEFTE[1] + o)
    k = (KNIE[0] + o, KNIE[1] + o)
    r, M = drehe(rumpf, h, 30)          # vorgebeugt (Blick links)
    knie_r = punkt(M, k)
    # nahes Bein nach vorn (Fuß nach links), fernes nach hinten angewinkelt
    vorn = setze_bein(bein, (knie_r[0] - 8, knie_r[1] - 14), -48, o)
    hinten = schatten(setze_bein(bein, (knie_r[0] - 6, knie_r[1] - 34), 78, o))
    out = auftragen(auftragen(hinten, vorn), r)
    return fertig(out)


def rinde(breite, hoehe):
    """Rindenstück, gemalt (Cel): Grundton aus dem Stamm der Kulisse alter-baum-totale_01_baum_v8 gemessen,
    zwei Tonstufen, Längsrillen, aufgebogene Spitze links, helle Holz-Innenkante, Tuschekontur."""
    baum = lade(pfad("kulissen-ebenen", "alter-baum-totale_01_baum_v8.png"))
    stamm = baum[1300:1580, 1110:1250, :3].reshape(-1, 3).astype(np.float32)
    grund = np.median(stamm, 0)
    grund = np.clip(grund * np.array([1.0, 0.92, 0.82]), 0, 255)          # etwas wärmer/brauner
    schatt = grund * 0.68
    hell = np.array([196, 150, 102], np.float32)                           # Holz innen
    H = hoehe + 40
    r = np.zeros((H, breite, 4), np.uint8)
    # Unterkante leicht gebogen, Spitze links aufgebogen
    xs = np.arange(breite)
    t = xs / (breite - 1)
    oben = 40 + 6 * np.sin(np.pi * t) - 34 * np.clip(1 - t / 0.22, 0, 1) ** 2
    unten = oben + hoehe * (0.55 + 0.45 * np.clip(t / 0.22, 0, 1))
    oben_pts = np.stack([xs, oben], 1)
    unten_pts = np.stack([xs[::-1], unten[::-1]], 1)
    poly = np.concatenate([oben_pts, unten_pts]).astype(np.int32)
    form = leer((H, breite))
    cv2.fillPoly(form, [poly], 255)
    rgb = np.zeros((H, breite, 3), np.float32) + grund
    # untere Hälfte im Schatten (eine harte Cel-Stufe)
    mitte = (oben + unten) / 2 + 4
    yy = np.arange(H)[:, None]
    rgb[yy > mitte[None, :]] = schatt
    # helle Holzkante oben (Innenseite der Rinde)
    for x in range(breite):
        y0 = int(oben[x]) + 1
        rgb[y0:y0 + 6, x] = hell
    r[..., :3] = rgb.astype(np.uint8)
    r[..., 3] = form
    # Längsrillen (Tusche, gewellt)
    rng = np.random.default_rng(7)
    for k in range(5):
        f = 0.25 + 0.14 * k
        x0, x1 = int(breite * rng.uniform(0.08, 0.3)), int(breite * rng.uniform(0.7, 0.95))
        px = np.arange(x0, x1, 6)
        py = oben[px] + 10 + (unten[px] - oben[px] - 14) * f + 2.5 * np.sin(px / 23.0 + k)
        cv2.polylines(r, [np.stack([px, py], 1).astype(np.int32)], False, TUSCHE + (255,), 2, cv2.LINE_AA)
    cv2.polylines(r, [oben_pts[:, None].astype(np.int32).reshape(-1, 2) + [0, 7]], False, TUSCHE + (255,), 2, cv2.LINE_AA)
    cv2.polylines(r, [poly], True, TUSCHE + (255,), 3, cv2.LINE_AA)
    r[..., 3] = np.maximum(form, (r[..., 3] > 0) * 0)  # Alpha = Form
    r[..., 3] = form
    return r


def surfen():
    q, rumpf, bein, o = teile()
    h = (HUEFTE[0] + o, HUEFTE[1] + o)
    k = (KNIE[0] + o, KNIE[1] + o)
    r, M = drehe(rumpf, h, -8)          # leicht zurückgelehnt gegen die Fahrt nach links
    knie_r = punkt(M, k)
    vorn = setze_bein(bein, (knie_r[0] - 24, knie_r[1] - 20), -34, o, fuss_flach=True)
    hinten = schatten(setze_bein(bein, (knie_r[0] + 24, knie_r[1] - 20), 34, o, fuss_flach=True))
    fig = auftragen(auftragen(hinten, vorn), r)
    fig[..., 3] = np.where(fig[..., 3] > 127, 255, 0).astype(np.uint8)
    ys, xs = np.where(fig[..., 3] > 0)
    unten = ys.max()
    brett = rinde(int((xs.max() - xs.min()) * 1.35), 64)
    fuss = ys > unten - 60                     # nur die Stiefel bestimmen die Brettmitte
    bx = int((xs[fuss].min() + xs[fuss].max()) / 2 - brett.shape[1] / 2)
    by = unten - 44  # Sohlen stehen auf der Brettoberkante (Oberkante in der Brettmitte bei ~46 px)
    lage = leer(fig.shape)
    lage[by:by + brett.shape[0], bx:bx + brett.shape[1]] = brett
    # Stiefelsohlen stehen IN der Oberkante: Figur über das Brett, Brettvorderkante über die Zehen
    out = auftragen(lage, fig)
    ys, xs = np.where(out[..., 3] > 0)
    out, _ = drehe(out, ((xs.min() + xs.max()) / 2, ys.max()), 9)  # Brettspitze (links) talwärts
    return fertig(out)


def pruefbogen(bilder, aus):
    ref = cv2.cvtColor(cv2.imread(pfad("referenzen", "figuren", "toni.jpg")), cv2.COLOR_BGR2RGB)
    H = 640
    teile_ = [cv2.resize(ref, (H, H), interpolation=cv2.INTER_AREA)]
    for b in bilder:
        b = farbe_ausbluten(b)
        g = np.full(b.shape[:3], 0, np.uint8)[..., :3] + np.array([180, 196, 150], np.uint8)
        al = b[..., 3:4] / 255.0
        g = (b[..., :3] * al + g * (1 - al)).astype(np.uint8)
        f = H * 0.86 / b.shape[0]
        g = cv2.resize(g, (int(b.shape[1] * f), int(b.shape[0] * f)), interpolation=cv2.INTER_AREA)
        tafel = np.full((H, g.shape[1] + 40, 3), (180, 196, 150), np.uint8)
        tafel[H - g.shape[0] - 20:H - 20, 20:20 + g.shape[1]] = g
        teile_.append(tafel)
    sheet = np.concatenate(teile_, 1)
    cv2.imwrite(aus, cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))


def main():
    a = rennen()
    b = surfen()
    speichere(a, os.path.join(KORR, "toni_rennt_geduckt_v9.png"))
    speichere(b, os.path.join(KORR, "toni_surft_rinde_v9.png"))
    pruefbogen([a, b], os.path.join(PRUEF, "N_toni_lauf_surf.png"))
    print("ok", a.shape, b.shape)


if __name__ == "__main__":
    main()


def nah_bogen():
    """4-fach-Ausschnitte (Nearest Neighbor) der Fugen: Knie/Saum und Stiefel/Brett."""
    from PIL import Image
    teile_ = []
    for f, box in [("toni_rennt_geduckt_v9.png", (380, 560, 580, 720)), ("toni_surft_rinde_v9.png", (150, 700, 350, 860))]:
        im = Image.open(os.path.join(KORR, f))
        c = Image.new("RGBA", im.size, (180, 196, 150, 255))
        c.alpha_composite(im)
        teile_.append(c.crop(box).resize((800, 640), Image.NEAREST))
    o = Image.new("RGB", (1620, 640), (245, 238, 228))
    o.paste(teile_[0], (0, 0))
    o.paste(teile_[1], (820, 0))
    o.save(os.path.join(PRUEF, "N_toni_lauf_surf_nah.png"))


if __name__ == "__main__":
    nah_bogen()
