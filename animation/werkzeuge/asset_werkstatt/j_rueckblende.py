"""Asset J: Rückblende Einst. 72 – Max und Cali (jünger, letzten Sommer) von hinten, Max' Arm um Calis Schulter.

Aus abgenommenen Assets abgeleitet, nicht neu gezeichnet:
- Max: max_rueck_v9_ohne_rarm (Asset C), Cali: cali_rueck34_v8 (2-fach). Beide „kindlicher“: Körper unterhalb des
  Halses um 12 % gestaucht (Kopf bleibt gleich groß → größerer Kopf im Verhältnis), Größenverhältnis wie im
  Größenvergleich (Cali ≈ 0,86 × Max).
- Max' rechter Arm (Arm-Teil aus C) liegt waagerecht über Calis Schultern, die Faust auf Calis ferner Schulter.
  Reihenfolge: Max → Cali → Arm (der Arm liegt über Calis Robe).
- Rückblenden-Look als feste Fassung: Sättigung 50 %, warmer Schleier (12 % #F4D9A8), Konturen bleiben scharf
  (kein Weichzeichner). Zusätzlich eine Fassung ohne Look, falls das Studio den Effekt `look: rueckblende` nutzt.
Ausgaben unter assets/korrigiert/: rueckblende_max_cali_v9.png, rueckblende_max_cali_roh_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/j_rueckblende.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, auftragen, farbe_ausbluten, lade, pfad, speichere

F = 2


def kindlich(img, hals_y, faktor=0.88):
    """Körper unterhalb von hals_y vertikal stauchen (Kopf bleibt) → kindlichere Proportion."""
    oben, unten = img[:hals_y], img[hals_y:]
    unten = cv2.resize(unten, (unten.shape[1], int(unten.shape[0] * faktor)), interpolation=cv2.INTER_AREA)
    return np.concatenate([oben, unten], 0)


def main():
    import c_max_rueck as C
    maxb = lade(os.path.join(KORR, "max_rueck_v9_ohne_rarm.png"))
    cali = farbe_ausbluten(lade(pfad("figuren", "cali", "cali_rueck34_v8.png")))
    cali = cv2.resize(cali, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    cali[..., 3] = np.where(cali[..., 3] > 127, 255, 0).astype(np.uint8)
    maxb = kindlich(maxb, 420)
    cali = kindlich(cali, 330)
    s_c = 0.86 * maxb.shape[0] / cali.shape[0]
    cali = cv2.resize(cali, None, fx=s_c, fy=s_c, interpolation=cv2.INTER_AREA)
    arm = C.arm_zeichnen()
    arm_k = cv2.resize(arm, None, fx=0.88, fy=0.88, interpolation=cv2.INTER_AREA)
    # Leinwand
    H = maxb.shape[0] + 40
    W = maxb.shape[1] + cali.shape[1] - 260
    bild = np.zeros((H, W, 4), np.uint8)
    mx0, my0 = 0, H - maxb.shape[0]
    cx0, cy0 = maxb.shape[1] - 300, H - cali.shape[0]
    lage_m = np.zeros_like(bild)
    lage_m[my0:, mx0:mx0 + maxb.shape[1]] = maxb
    lage_c = np.zeros_like(bild)
    lage_c[cy0:, cx0:cx0 + cali.shape[1]] = cali
    # Arm: Drehpunkt Max' rechte Schulter (im Rücken-Bild rechts), waagerecht nach rechts, leicht abfallend
    sx = mx0 + (403 - C.SCHULTER[0]) * F
    sy = my0 + C.SCHULTER[1] * F
    ac = arm_k.shape[0]
    rot = cv2.warpAffine(arm_k, cv2.getRotationMatrix2D((ac / 2, ac / 2), 64, 1.0), (ac, ac),
                         flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    lage_a = np.zeros((H + ac, W + ac, 4), np.uint8)
    x0, y0 = int(sx - ac / 2 + ac / 2), int(sy - ac / 2 + ac / 2)
    lage_a[y0:y0 + ac, x0:x0 + ac] = rot
    lage_a = lage_a[ac // 2:ac // 2 + H, ac // 2:ac // 2 + W]
    roh = auftragen(auftragen(auftragen(bild, lage_m), lage_c), lage_a)
    roh[..., 3] = cv2.GaussianBlur(np.where(roh[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    ys, xs = np.where(roh[..., 3] > 0)
    roh = roh[ys.min() - 4:, max(0, xs.min() - 4):xs.max() + 4]
    speichere(roh, os.path.join(KORR, "rueckblende_max_cali_roh_v9.png"))
    # Rückblenden-Look
    hsv = cv2.cvtColor(roh[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] *= 0.5
    look = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    look = look * 0.88 + np.array([0xF4, 0xD9, 0xA8], np.float32) * 0.12
    rb = roh.copy()
    rb[..., :3] = np.clip(look, 0, 255).astype(np.uint8)
    speichere(rb, os.path.join(KORR, "rueckblende_max_cali_v9.png"))
    bg = np.zeros_like(rb)
    bg[..., :3] = (180, 196, 150)
    bg[..., 3] = 255
    v = np.concatenate([auftragen(bg, roh), auftragen(bg, rb)], 1)[..., :3]
    cv2.imwrite(os.path.join(PRUEF, "J_rueckblende_max_cali.png"), cv2.cvtColor(cv2.resize(v, None, fx=0.4, fy=0.4), cv2.COLOR_RGB2BGR))
    print("ok", rb.shape)


if __name__ == "__main__":
    main()
