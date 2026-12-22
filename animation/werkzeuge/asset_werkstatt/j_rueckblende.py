"""Asset J v2: Rückblende Einst. 72 – Max und Cali (jünger) von hinten, Max' Arm um Calis Schulter.

Aus abgenommenen Assets abgeleitet:
- Max: max_rueck_v9_ohne_rarm_ohne_bueschel (Asset C, ohne Büschel – keine Kampfmunition in der Erinnerung),
  Cali: cali_rueck34_v8 (2-fach, Kapuzenkante geglättet).
- Jünger: Kopf 12 % größer, Rumpf unter dem Hals 20 % kürzer.
- Arm in zwei Teilen aus dem C-Arm: Oberarm schräg vom Max-Schultergelenk auf Calis nahe Schulter, Unterarm ab dem
  Ellbogenknick quer über Calis Rücken, die Faust auf der fernen Schulter innerhalb ihrer Silhouette.
  Nur eine Schulterkappe (die des Arm-Teils; die Körperkappe von Max wird überdeckt).
- Look: Sättigung 50 %, warmer Schleier (Rot−Blau im Mittel ≥ 30), Tusche ≤ ~50; keine Vignette.
Ausgaben unter assets/korrigiert/: rueckblende_max_cali_v9.png, rueckblende_max_cali_roh_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/j_rueckblende.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, auftragen, farbe_ausbluten, lade, pfad, speichere

F = 2
KOPF, RUMPF = 1.12, 0.80


def kindlich(img, hals_y):
    """Kopf (über hals_y) um KOPF vergrößern, Rumpf um RUMPF verkürzen; horizontale Mitte bleibt.
    Gibt das Bild und eine Abbildung y_alt → y_neu zurück."""
    kopf, rumpf = img[:hals_y], img[hals_y:]
    kopf = cv2.resize(kopf, None, fx=KOPF, fy=KOPF, interpolation=cv2.INTER_LANCZOS4)
    rumpf = cv2.resize(rumpf, (rumpf.shape[1], int(rumpf.shape[0] * RUMPF)), interpolation=cv2.INTER_AREA)
    W = max(kopf.shape[1], rumpf.shape[1])
    out = np.zeros((kopf.shape[0] + rumpf.shape[0], W, 4), np.uint8)
    kx = (W - kopf.shape[1]) // 2
    rx = (W - rumpf.shape[1]) // 2
    out[kopf.shape[0]:, rx:rx + rumpf.shape[1]] = rumpf
    out = auftragen(out, np.pad(kopf, ((0, out.shape[0] - kopf.shape[0]), (kx, W - kx - kopf.shape[1]), (0, 0))))
    out[..., 3] = np.where(out[..., 3] > 127, 255, 0).astype(np.uint8)

    def y_neu(y):
        return y * KOPF if y < hals_y else hals_y * KOPF + (y - hals_y) * RUMPF

    return out, y_neu, rx, (W - img.shape[1]) // 2


def drehe_teil(teil, drehpunkt, winkel, ziel, H, W):
    """Teil (eigene Leinwand) um drehpunkt drehen und drehpunkt auf ziel (Weltkoordinaten) legen."""
    M = cv2.getRotationMatrix2D(drehpunkt, winkel, 1.0)
    M[0, 2] += ziel[0] - drehpunkt[0]
    M[1, 2] += ziel[1] - drehpunkt[1]
    return cv2.warpAffine(teil, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def kapuzenkante_glaetten(roh, y0=300, y1=500, ecke=46, x_faust=1024):
    """Rechte senkrechte Kapuzenkante (über der Faust) als glatte Kurve neu setzen, mit Tuschelinie."""
    ys = np.arange(y0, y1)
    xr = np.array([np.where(roh[y, :, 3] > 0)[0].max() for y in ys])
    k = np.polyfit(ys, xr, 3)
    xf = np.round(np.polyval(k, ys)).astype(int)
    for y, xa, xn in zip(ys, xr, xf):
        if xn < xa:
            roh[y, xn + 1:xa + 1] = 0
        fuell = roh[y, min(xa, xn) - 16].copy()
        roh[y, xn - 12:xn + 1] = fuell  # alte Kanten-Tusche und Stufen überdecken
        roh[y, xn - 12:xn + 1, 3] = 255
        roh[y, xn - 2:xn + 1, :3] = (58, 44, 44)
    # untere Ecke: Viertelellipse von der Kante zur Faust, keine Stufe
    x_e = xf[-1]
    fuell = roh[y1 - 1, x_e - 16].copy()
    punkte = []
    for i in range(1, ecke + 1):
        y = y1 - 1 + i
        x = int(round(x_faust + (x_e - x_faust) * np.sqrt(max(0.0, 1 - (i / ecke) ** 2))))
        roh[y, x + 1:, 3] = 0
        roh[y, x + 1:, :3] = 0
        if x > x_faust + 4:
            roh[y, max(x_faust + 4, x - 12):x + 1] = fuell
            roh[y, max(x_faust + 4, x - 12):x + 1, 3] = 255
            punkte.append((x - 1, y))
    if punkte:
        tusche = roh[..., :3].copy()
        cv2.polylines(tusche, [np.array([(x_e - 1, y1 - 1)] + punkte, np.int32)], False, (58, 44, 44), 3, cv2.LINE_AA)
        innen = roh[..., 3] > 0
        roh[..., :3][innen] = tusche[innen]
    return roh


def main():
    import c_max_rueck as C
    maxb = lade(os.path.join(KORR, "max_rueck_v9_ohne_rarm_ohne_bueschel.png"))
    cali = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_rueck34_v8.png")))
    cali = cv2.resize(cali, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    cali[..., 3] = (cv2.GaussianBlur(cali[..., 3].astype(np.float32), (0, 0), 2.5) > 127).astype(np.uint8) * 255  # Kapuzenkante glatt
    maxb, max_y, _, _ = kindlich(maxb, 400)
    cali, cali_y, _, cali_dx = kindlich(cali, 330)
    s_c = 0.86 * maxb.shape[0] / cali.shape[0]
    cali = cv2.resize(cali, None, fx=s_c, fy=s_c, interpolation=cv2.INTER_AREA)
    # Arm aus C, in Ober- und Unterarm geteilt (Ellbogen bei 136 px unter der Schulter, Quellmaß)
    arm = C.arm_zeichnen()
    A = arm.shape[0]
    m = A / 2
    ell_y = m + 136 * F
    ober = arm.copy()
    ober[int(ell_y) + 8:] = 0
    unter = arm.copy()
    unter[:int(ell_y) - 8] = 0
    s_a = 0.86
    ober = cv2.resize(ober, None, fx=s_a, fy=s_a, interpolation=cv2.INTER_AREA)
    unter = cv2.resize(unter, None, fx=s_a, fy=s_a, interpolation=cv2.INTER_AREA)
    m_s, ell_s = m * s_a, ell_y * s_a
    L1 = ell_s - m_s
    # Leinwand und Positionen
    H = maxb.shape[0] + 40
    W = maxb.shape[1] + cali.shape[1]
    welt_max = (0, H - maxb.shape[0])
    sx = welt_max[0] + (403 - C.SCHULTER[0]) * F + (maxb.shape[1] - 806) // 2
    sy = welt_max[1] + max_y(C.SCHULTER[1] * F)
    a1 = 58.0  # Oberarm nach rechts unten
    ex = sx + L1 * np.sin(np.deg2rad(a1))
    ey = sy + L1 * np.cos(np.deg2rad(a1))
    # Cali so setzen, dass ihre nahe Schulter (Quell 1x ≈ (70, 196)) unter dem Ellbogen liegt
    nah = ((70 * F + cali_dx) * s_c, cali_y(196 * F) * s_c)
    cx0 = int(ex - nah[0])
    cy0 = H - cali.shape[0]
    lage_m = np.zeros((H, W, 4), np.uint8)
    lage_m[welt_max[1]:, :maxb.shape[1]] = maxb
    lage_c = np.zeros((H, W, 4), np.uint8)
    cx1 = min(W, cx0 + cali.shape[1])
    lage_c[cy0:, cx0:cx1] = cali[:, :cx1 - cx0]
    # Ellbogen sitzt auf Calis Schulterhöhe: a1 so anpassen, dass ey ≈ Schulter-y
    schulter_y = cy0 + nah[1]
    if abs(ey - schulter_y) > 4:
        a1 = float(np.rad2deg(np.arccos(np.clip((schulter_y - sy) / L1, -1, 1))))
        ex = sx + L1 * np.sin(np.deg2rad(a1))
        ey = sy + L1 * np.cos(np.deg2rad(a1))
    ober_w = drehe_teil(ober, (m_s, m_s), a1, (sx, sy), H, W)
    a2 = 92.0  # Unterarm waagerecht über den Rücken
    unter_w = drehe_teil(unter, (m_s, ell_s), a2, (ex, ey), H, W)
    roh = auftragen(auftragen(auftragen(np.zeros((H, W, 4), np.uint8), lage_m), lage_c), unter_w)
    roh = auftragen(roh, ober_w)
    roh[..., 3] = cv2.GaussianBlur(np.where(roh[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    ys, xs = np.where(roh[..., 3] > 0)
    roh = roh[max(0, ys.min() - 4):, max(0, xs.min() - 4):xs.max() + 4]
    kapuzenkante_glaetten(roh)
    speichere(roh, os.path.join(KORR, "rueckblende_max_cali_roh_v9.png"))
    # Look
    rgb = roh[..., :3]
    lum = rgb.astype(np.float32).mean(2)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] *= 0.5
    look = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    look = look * 0.78 + np.array([250, 206, 150], np.float32) * 0.22
    dunkel = (lum < 70).astype(np.uint8)
    flaeche = cv2.morphologyEx(dunkel, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    tusche = (dunkel > 0) & (flaeche == 0)  # nur dünne Linien, keine Schattenflächen
    look[tusche] = np.minimum(look[tusche], np.array([52, 40, 40], np.float32))
    rb = roh.copy()
    rb[..., :3] = np.clip(look, 0, 255).astype(np.uint8)
    speichere(rb, os.path.join(KORR, "rueckblende_max_cali_v9.png"))
    deck = rb[..., 3] > 127
    print("Rot−Blau im Mittel:", float((rb[..., 0].astype(int) - rb[..., 2].astype(int))[deck].mean()))
    bg = np.zeros_like(rb)
    bg[..., :3] = (180, 196, 150)
    bg[..., 3] = 255
    v = np.concatenate([auftragen(bg, roh), auftragen(bg, rb)], 1)[..., :3]
    cv2.imwrite(os.path.join(PRUEF, "J_rueckblende_max_cali.png"), cv2.cvtColor(cv2.resize(v, None, fx=0.4, fy=0.4), cv2.COLOR_RGB2BGR))
    print("ok", rb.shape, "a1", round(a1, 1))


if __name__ == "__main__":
    main()
