"""Asset I: Grimm trägt Toni über der Schulter (Einst. 67–77), aus den Sheets zusammengesetzt.

- Grimm im Profil (grimm_ansicht2, gespiegelt → Blick und Laufrichtung nach rechts), Schild auf der fernen Seite.
- Toni im Profil mit verschmierter Brille und geschlossenem Mund (Asset H v2, toni_ansicht2_brille_traurig_v9),
  im Größenverhältnis des Größenvergleichs (Toni ≈ 0,57 × Grimm), so gedreht, dass er bäuchlings über der Schulter
  liegt: Kopf hängt hinter Grimms Rücken, Beine vorn über der Brust.
- Grimms nahe Arm (Fell) wird als Überlage ÜBER Toni gelegt und hält ihn an den Beinen; an der Kontaktstelle
  ein flacher Schlagschatten von Toni auf Grimms Schulter.
- Kein Vektor: alle Teile sind Sheet-Pixel; gemalt sind nur Schatten und eine Tuschekante an der Überlage.
Ausgaben (2-fach) unter assets/korrigiert/: grimm_traegt_toni_v9.png; grimm_traegt_toni_klein_v9.png (½, für 76/77)
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/i_grimm_traegt_toni.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, TUSCHE, Leinwand, auftragen, farbe_ausbluten, lade, pfad, speichere, tafel

F = 2
ARM = [(10, 186), (112, 180), (132, 260), (122, 380), (134, 470), (152, 560), (100, 572), (50, 522), (16, 420), (4, 300)]
SCHULTER = (70, 188)          # Auflagepunkt (Quellpixel, gespiegeltes Grimm-Profil)
TONI_HUEFTE = (150, 500)      # Drehpunkt in toni_ansicht2 (Quellpixel): Gürtelhöhe, Körpermitte
TONI_SKAL = 0.50              # Toni-Höhe relativ: 928 px Toni → ~0,57 × 818 px Grimm
TONI_WINKEL = 78              # cv2 (gegen den Uhrzeigersinn): Kopf hinten, Beine vorn leicht nach unten


def main():
    grimm = farbe_ausbluten(lade(pfad("figuren", "grimm", "grimm_ansicht2.png")))[:, ::-1].copy()
    gh, gw = grimm.shape[:2]
    toni = lade(os.path.join(KORR, "toni_ansicht2_brille_traurig_v9.png"))  # 2-fach
    th, tw = toni.shape[:2]
    # Leinwand: Grimm 2-fach, oben und links Platz für Tonis Kopf/Beine
    RO, RL, RR = 120 * F, 220 * F, 320 * F
    H, W = gh * F + RO, gw * F + RL + RR
    g2 = cv2.resize(grimm, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g2[..., 3] = np.where(g2[..., 3] > 127, 255, 0).astype(np.uint8)
    basis = np.zeros((H, W, 4), np.uint8)
    basis[RO:RO + g2.shape[0], RL:RL + g2.shape[1]] = g2
    # Toni skalieren (Toni-Datei ist 2-fach, Ziel 2-fach → nur TONI_SKAL) und um die Hüfte drehen
    ts = cv2.resize(toni, None, fx=TONI_SKAL, fy=TONI_SKAL, interpolation=cv2.INTER_AREA)
    hx, hy = TONI_HUEFTE[0] * F * TONI_SKAL, TONI_HUEFTE[1] * F * TONI_SKAL
    gross = np.zeros((H, W, 4), np.uint8)
    zx, zy = RL + SCHULTER[0] * F, RO + SCHULTER[1] * F + 14 * F  # Toni liegt auf der Schulter
    x0, y0 = int(zx - hx), int(zy - hy)
    ys0, xs0 = max(0, -y0), max(0, -x0)
    y1, x1 = min(H, y0 + ts.shape[0]), min(W, x0 + ts.shape[1])
    gross[max(0, y0):y1, max(0, x0):x1] = ts[ys0:ys0 + (y1 - max(0, y0)), xs0:xs0 + (x1 - max(0, x0))]
    toni_rot = cv2.warpAffine(gross, cv2.getRotationMatrix2D((zx, zy), TONI_WINKEL, 1.0), (W, H),
                              flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    toni_rot[..., 3] = cv2.GaussianBlur(np.where(toni_rot[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    # Schlagschatten von Toni auf Grimm (flache Stufe, nach unten versetzt, nur auf Grimm)
    sch = np.roll(toni_rot[..., 3], 10 * F, axis=0).astype(np.float32) / 255
    sch *= (basis[..., 3] > 0) * (toni_rot[..., 3] < 128) * 0.35
    bild = basis.copy()
    bild[..., :3] = (bild[..., :3] * (1 - sch[..., None]) + np.array([40, 26, 22]) * sch[..., None]).astype(np.uint8)
    bild = auftragen(bild, toni_rot)
    # Grimms naher Arm als Überlage über Toni
    am = np.zeros((H, W), np.uint8)
    cv2.fillPoly(am, [np.int32([(RL + x * F, RO + y * F) for x, y in ARM])], 1)
    arm = np.zeros_like(basis)
    arm[am > 0] = basis[am > 0]
    arm[..., 3] = np.where((am > 0) & (basis[..., 3] > 0), 255, 0).astype(np.uint8)
    # Tuschekante, wo der Arm über Toni liegt
    a8 = (arm[..., 3] > 127).astype(np.uint8)
    kante = (a8 - cv2.erode(a8, np.ones((5, 5), np.uint8))) > 0
    kante &= (toni_rot[..., 3] > 127)
    arm[kante, :3] = TUSCHE
    bild = auftragen(bild, arm)
    bild[..., 3] = cv2.GaussianBlur(np.where(bild[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    ys, xs = np.where(bild[..., 3] > 0)
    bild = bild[max(0, ys.min() - 6):ys.max() + 6, max(0, xs.min() - 6):xs.max() + 6]
    speichere(bild, os.path.join(KORR, "grimm_traegt_toni_v9.png"))
    klein = cv2.resize(bild, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    speichere(klein, os.path.join(KORR, "grimm_traegt_toni_klein_v9.png"))
    tafel("Asset I · Grimm trägt Toni (Profil nach rechts, Einst. 67–77)", np.pad(g2, ((0, 0), (0, 0), (0, 0))), bild,
          [("Schulter", [0, 0, min(600, bild.shape[1]), min(600, bild.shape[0])])],
          os.path.join(PRUEF, "I_grimm_traegt_toni.png"), ganz_hoehe=760, nachher_box=lambda b: b)
    print("ok", bild.shape)


if __name__ == "__main__":
    main()
