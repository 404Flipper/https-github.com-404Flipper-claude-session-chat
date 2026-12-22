"""Asset L v2: Pip liegt flach auf dem Bauch unter seinem Rucksack, seitlich (Einst. 57), Mund verdeckt, Trank orange.

Aus dem Bogen pip_ansicht2 (Profil) abgeleitet: um 90° gekippt (Kopf rechts, Rucksack oben).
v2 nach Abnahme L (Anweisungen 38–41):
- Eine gemeinsame Bodenlinie BODEN für Schienbein, Knie, Bauch und Wange: jede Bildspalte wird so weit
  abgesenkt, dass ihre Unterkante die Linie berührt (weich verlaufende Verschiebung, kein Riss); was darunter
  liegt (Unterarm unter der Brust), ist vom Körper verdeckt und wird abgeschnitten.
  Haarspitzen und Hemdsaum hängen dadurch bis auf den Boden.
- Füße: Rückfall (Drehung am Knöchel riss auf) – Zehen enden an der Bodenlinie, Studio legt Grasbüschel darüber.
- Die Hand mit dem Fläschchen liegt neben dem Kopf auf der Bodenlinie (Arm nach vorn, hinter dem Kopf);
  Trank orange.
- Cel-Kontaktschatten (eine harte, halbtransparente Fläche) unter der ganzen Figur.
Das Gesicht zeigt zum Boden; der Profilbogen hat keinen gezeichneten Mund → kein Lippensync.
Ausgabe: assets/korrigiert/pip_liegend_rucksack_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/l_pip_liegend.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, auftragen, farbe_ausbluten, lade, pfad, speichere, tafel

PAD = 60
BODEN = 365               # Bodenlinie im gekippten Bild (+PAD)
FLASCHE = (380, 325, 580, 421)
KNOECHEL = (62, 222)
SCHATTEN = (58, 44, 40, 110)
# Fußdrehung am Knöchel ergab eine Naht und einen Klumpen (v2-Versuch) → Rückfall: Füße bleiben,
# die Zehen werden von der Bodenlinie geschnitten, das Studio legt ein Grasbüschel darüber.
FUESSE_DREHEN = False


def orange(teil):
    hsv = cv2.cvtColor(teil[..., :3], cv2.COLOR_RGB2HSV)
    h, s, v = [hsv[..., i].astype(np.int32) for i in range(3)]
    trank = (h >= 80) & (h <= 170) & (s > 60) & (teil[..., 3] > 0)
    trank = cv2.morphologyEx(trank.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
    neu = hsv.copy()
    neu[..., 0] = np.where(trank, np.clip(10 + v // 40, 10, 18), h).astype(np.uint8)
    neu[..., 1] = np.where(trank, np.clip(s * 1.05, 0, 235), s).astype(np.uint8)
    neu[..., 2] = np.where(trank, np.clip(v * 1.08, 0, 255), v).astype(np.uint8)
    teil[..., :3] = cv2.cvtColor(neu, cv2.COLOR_HSV2RGB)
    return int(trank.sum())


def leer(shape):
    return np.zeros(shape, np.uint8)


def main():
    quelle = lade(pfad("figuren", "pip", "pip_ansicht2.png"))
    g = np.ascontiguousarray(np.rot90(quelle, -1))
    g = np.pad(g, ((PAD, PAD), (PAD + 40, 320), (0, 0)))
    ox, oy = PAD + 40, PAD
    H, W = g.shape[:2]
    # 1) Hand + Fläschchen heraustrennen (ohne Hemd/Unterarm oben links)
    x0, y0, x1, y1 = FLASCHE
    hand = leer(g.shape)
    sel = np.zeros((H, W), bool)
    sel[oy + y0 + 20:oy + y1, ox + x0:ox + x1] = True
    sel[oy + y0 + 22:oy + y1, ox + 500:ox + x1] = True
    sel &= g[..., 3] > 0
    hsv = cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)
    gruen = (hsv[..., 0] >= 35) & (hsv[..., 0] <= 85) & (hsv[..., 1] > 50) & (hsv[..., 2] < 150)
    sel &= ~cv2.dilate(gruen.astype(np.uint8) * sel.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    # nur die größte zusammenhängende Fläche (Hand + Flasche), keine Hemdreste
    nz, lab, st, _ = cv2.connectedComponentsWithStats(sel.astype(np.uint8), 8)
    if nz > 1:
        sel = lab == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))
    hand[sel] = g[sel]
    koerper = g.copy()
    koerper[sel] = 0
    n = orange(hand)
    # 2) Füße: alles links vom Knöchel um den Knöchel 90° im Uhrzeigersinn drehen (Sohle nach oben)
    kx, ky = KNOECHEL[0] + ox, KNOECHEL[1] + oy
    if not FUESSE_DREHEN:
        fuss = leer(g.shape)
    else:
        fuss = koerper.copy()
    if FUESSE_DREHEN:
        fuss[:, kx + 6:] = 0
        koerper[:, :kx - 6] = 0
        M = cv2.getRotationMatrix2D((kx, ky), -90, 1.0)
        fuss = cv2.warpAffine(fuss, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0))
        koerper = auftragen(fuss, koerper)
    # 3) Spaltenweise absenken bis zur Bodenlinie
    a = koerper[..., 3] > 127
    spalten = np.where(a.any(0))[0]
    unten = np.full(W, np.nan)
    for x in spalten:
        unten[x] = np.where(a[:, x])[0].max()
    xs = np.arange(W)
    gut = ~np.isnan(unten)
    unten = np.interp(xs, xs[gut], unten[gut])
    boden = BODEN + oy
    d = np.clip(boden - unten, 0, None)
    d = cv2.GaussianBlur(d.reshape(1, -1).astype(np.float32), (0, 0), 40).ravel()
    d = np.maximum(d, np.clip(boden - unten - 6, 0, None) * 0)  # (weich, nie nach oben)
    my, mx = np.mgrid[0:H, 0:W].astype(np.float32)
    koerper = cv2.remap(koerper, mx, (my - d[None, :]).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    koerper[boden + 1:] = 0
    # 4) Hand mit Fläschchen neben den Kopf, hinter den Kopf gelegt, auf die Bodenlinie
    hy, hx = np.where(hand[..., 3] > 0)
    dy = boden - hy.max()
    dx = (ox + 815) - hx.min()  # Schnittkante am Handgelenk liegt hinter den Haaren
    hand_v = leer(g.shape)
    ziel_y, ziel_x = hy + dy, hx + dx
    ok = (ziel_x < W) & (ziel_y < H)
    hand_v[ziel_y[ok], ziel_x[ok]] = hand[hy[ok], hx[ok]]
    figur = auftragen(hand_v, koerper)
    figur[..., 3] = np.where(figur[..., 3] > 127, 255, 0).astype(np.uint8)
    # 5) Cel-Kontaktschatten unter der Figur
    fa = figur[..., 3] > 0
    xs_f = np.where(fa.any(0))[0]
    schatten = leer(g.shape)
    cx, rx = (xs_f.min() + xs_f.max()) / 2, (xs_f.max() - xs_f.min()) / 2 + 10
    cv2.ellipse(schatten, (int(cx), boden + 1), (int(rx), 4), 0, 0, 360, SCHATTEN, -1, cv2.LINE_8)  # hart, 8–9 px hoch
    out = auftragen(schatten, farbe_ausbluten(figur))  # ausbluten VOR dem Schatten, sonst färbt es ihn
    ys, xs2 = np.where(out[..., 3] > 0)
    yk, xk = ys.min(), xs2.min()
    out = out[yk:ys.max() + 1, xk:xs2.max() + 1]
    speichere(out, os.path.join(KORR, "pip_liegend_rucksack_v9.png"), ausbluten=False)
    # Prüfbild mit Bodenlinie
    pruef = out.copy()
    by = boden - yk
    pruef[by:by + 2, :, :3] = (220, 40, 160)
    pruef[by:by + 2, :, 3] = 255
    vorher = np.pad(np.rot90(quelle, -1), ((0, max(0, out.shape[0] - quelle.shape[1])),
                                           (0, max(0, out.shape[1] - quelle.shape[0])), (0, 0)))
    tafel("L v2 – Pip liegt unter dem Rucksack (Einst. 57), Bodenlinie magenta", vorher, pruef,
          [("Füße", [0, 160, 220, 380]), ("Kopf/Flasche", [600, 200, 900, 421])],
          os.path.join(PRUEF, "L_pip_liegend.png"),
          notiz="Vorher: Bogen gekippt. Nachher: gemeinsame Bodenlinie, Füße: Rückfall Grasbüschel, Flasche neben dem Kopf, Cel-Kontaktschatten",
          nachher_box=lambda b: [b[0] + ox - xk, b[1] + oy - yk, b[2] + ox - xk, b[3] + oy - yk + 60])
    print("ok", out.shape, "Trankpixel", n, "Absenkung max", float(d.max()))


if __name__ == "__main__":
    main()
