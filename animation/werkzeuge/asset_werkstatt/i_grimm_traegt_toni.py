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
ARM = [(10, 186), (60, 176), (98, 186), (120, 214), (128, 260), (122, 380), (134, 470), (152, 560), (100, 572), (50, 522), (16, 420), (4, 300)]
SCHULTER = (70, 188)          # Auflagepunkt (Quellpixel, gespiegeltes Grimm-Profil)
TONI_HUEFTE = (150, 500)      # Drehpunkt in toni_ansicht2 (Quellpixel): Gürtelhöhe, Körpermitte
TONI_SKAL = 0.50              # Toni-Höhe relativ: 928 px Toni → ~0,57 × 818 px Grimm
ARM_WINKEL = 0               # Grimms Arm nach vorn gedreht (über Tonis Oberschenkel)
TONI_WINKEL = 78              # cv2 (gegen den Uhrzeigersinn): Kopf hinten, Beine vorn leicht nach unten


TONI_ARM = [(138, 430), (204, 430), (206, 560), (204, 618), (158, 624), (140, 600), (146, 520)]  # naher Arm (Toni-Quelle)
TONI_SCHULTER = (172, 440)
GRIMM_MUND = (188, 138, 218, 152)  # Mundbereich im gespiegelten Grimm-Profil (Quellpixel)


def grimm_ernst(grimm):
    """Lächeln flach machen: Mundbereich mit Haut schließen (Inpainting), kurzer gerader Mundstrich."""
    x0, y0, x1, y1 = GRIMM_MUND
    m = np.zeros(grimm.shape[:2], np.uint8)
    cv2.rectangle(m, (x0, y0), (x1 - 4, y1), 255, -1)
    m &= (grimm[..., 3] > 200).astype(np.uint8) * 255
    bgr = cv2.cvtColor(grimm[..., :3], cv2.COLOR_RGB2BGR)
    out = grimm.copy()
    out[..., :3] = cv2.cvtColor(cv2.inpaint(bgr, m, 4, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
    cv2.line(out, (196, 147), (210, 147), (*TUSCHE, 255), 1, cv2.LINE_AA)
    return out


def main():
    grimm = farbe_ausbluten(lade(pfad("figuren", "grimm", "grimm_ansicht2.png")))[:, ::-1].copy()
    grimm = grimm_ernst(grimm)
    gh, gw = grimm.shape[:2]
    toni = lade(os.path.join(KORR, "toni_ansicht2_brille_traurig_v9.png"))  # 2-fach
    th, tw = toni.shape[:2]
    from gemeinsam import flaeche_streuen
    am_t = np.zeros((th, tw), np.uint8)
    cv2.fillPoly(am_t, [np.int32([(x * F, y * F) for x, y in TONI_ARM])], 1)
    am_t = am_t.astype(bool) & (toni[..., 3] > 0)
    toni_arm = np.zeros_like(toni)
    toni_arm[am_t] = toni[am_t]
    rgb_t = toni[..., :3].astype(np.float32)
    hemd = flaeche_streuen(rgb_t, (70 * F, 330 * F, 130 * F, 420 * F), am_t, groesse=(20, 44), saat=2,
                           dunkel_lum=60, dunkel_max=0.05, anzahl=2500)
    toni = toni.copy()
    rechts_aussen = (np.mgrid[0:th, 0:tw][1] > 200 * F)
    toni[am_t, :3] = hemd[am_t].astype(np.uint8)
    toni[am_t & rechts_aussen, 3] = 0  # was über die Rückenkontur hinaus Arm war, wird transparent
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
    zx, zy = RL + SCHULTER[0] * F, RO + SCHULTER[1] * F + 22 * F  # Toni liegt auf der Schulter und sinkt leicht ein
    x0, y0 = int(zx - hx), int(zy - hy)
    ys0, xs0 = max(0, -y0), max(0, -x0)
    y1, x1 = min(H, y0 + ts.shape[0]), min(W, x0 + ts.shape[1])
    gross[max(0, y0):y1, max(0, x0):x1] = ts[ys0:ys0 + (y1 - max(0, y0)), xs0:xs0 + (x1 - max(0, x0))]
    toni_rot = cv2.warpAffine(gross, cv2.getRotationMatrix2D((zx, zy), TONI_WINKEL, 1.0), (W, H),
                              flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    toni_rot[..., 3] = cv2.GaussianBlur(np.where(toni_rot[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    # Tonis Arm hängt schlaff nach unten (nicht mitgedreht), an der gedrehten Schulter angesetzt
    ta = cv2.resize(toni_arm, None, fx=TONI_SKAL, fy=TONI_SKAL, interpolation=cv2.INTER_AREA)
    sx_, sy_ = TONI_SCHULTER[0] * F * TONI_SKAL, TONI_SCHULTER[1] * F * TONI_SKAL
    # Schulter in Weltkoordinaten nach der Drehung
    M = cv2.getRotationMatrix2D((zx, zy), TONI_WINKEL, 1.0)
    wx, wy = M @ np.array([x0 + sx_, y0 + sy_, 1.0])
    arm_lage = np.zeros((H, W, 4), np.uint8)
    ax0, ay0 = int(wx - sx_), int(wy - sy_)
    arm_lage[max(0, ay0):ay0 + ta.shape[0], max(0, ax0):ax0 + ta.shape[1]] = ta[max(0, -ay0):, max(0, -ax0):][
        :H - max(0, ay0), :W - max(0, ax0)]
    arm_lage = cv2.warpAffine(arm_lage, cv2.getRotationMatrix2D((wx, wy), -28, 1.0), (W, H))  # leicht nach hinten
    toni_arm_lage = arm_lage  # wird nach Grimms Arm aufgetragen (hängt über Grimms Rücken)
    # Schlagschatten von Toni auf Grimm (flache Stufe, nach unten versetzt, nur auf Grimm)
    sch = np.roll(toni_rot[..., 3], 10 * F, axis=0).astype(np.float32) / 255
    sch *= (basis[..., 3] > 0) * (toni_rot[..., 3] < 128) * 0.35
    bild = basis.copy()
    bild[..., :3] = (bild[..., :3] * (1 - sch[..., None]) + np.array([40, 26, 22]) * sch[..., None]).astype(np.uint8)
    bild = auftragen(bild, toni_rot)
    # Grimms naher Arm: aus dem Körper lösen, Stelle mit Fell füllen, Arm um Tonis Oberschenkel legen
    am = np.zeros((H, W), np.uint8)
    cv2.fillPoly(am, [np.int32([(RL + x * F, RO + y * F) for x, y in ARM])], 1)
    am = am.astype(bool) & (basis[..., 3] > 0)
    arm = np.zeros_like(basis)
    arm[am] = basis[am]
    fell = flaeche_streuen(basis[..., :3].astype(np.float32), (RL + 150 * F, RO + 220 * F, RL + 230 * F, RO + 330 * F),
                           am, groesse=(30, 70), saat=3, dunkel_lum=40, dunkel_max=0.1, anzahl=4000)
    koerper_neu = basis.copy()
    unten_y = RO + 186 * F
    if ARM_WINKEL == 0:  # Arm bleibt am Körper: nichts herauslösen
        am_fill = np.zeros_like(am)
    else:
        am_fill = am
    sel = am_fill & (np.mgrid[0:H, 0:W][0] > unten_y)
    koerper_neu[sel, :3] = fell[sel].astype(np.uint8)
    # Rückenkontur, wo der Arm über den Rücken hinausragte: transparent außerhalb der Körperkante
    ruecken_x = RL + 34 * F
    if ARM_WINKEL:
        koerper_neu[am & (np.mgrid[0:H, 0:W][1] < ruecken_x), 3] = 0
        Lk = Leinwand(W, H)
        Lk.linie([(ruecken_x + 6 * F * np.sin(t), RO + (200 + 330 * t / 3.2) * F) for t in np.linspace(0, 3.2, 30)], TUSCHE, 2.6)
        koerper_neu = auftragen(koerper_neu, Lk.ergebnis())
    # Bild neu aufbauen: Körper → Schatten → Toni → Arm (gedreht, nach vorn über die Beine)
    sch = np.roll(toni_rot[..., 3], 10 * F, axis=0).astype(np.float32) / 255
    sch *= (koerper_neu[..., 3] > 0) * (toni_rot[..., 3] < 128) * 0.35
    bild = koerper_neu.copy()
    bild[..., :3] = (bild[..., :3] * (1 - sch[..., None]) + np.array([40, 26, 22]) * sch[..., None]).astype(np.uint8)
    bild = auftragen(bild, toni_rot)
    sp = (RL + 62 * F, RO + 214 * F)  # Schultergelenk
    arm_v = cv2.warpAffine(arm, cv2.getRotationMatrix2D(sp, ARM_WINKEL, 1.0), (W, H), flags=cv2.INTER_LINEAR,
                           borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a8 = (arm_v[..., 3] > 127).astype(np.uint8)
    kante = ((a8 - cv2.erode(a8, np.ones((5, 5), np.uint8))) > 0) & (toni_rot[..., 3] > 127)
    arm_v[kante, :3] = TUSCHE
    bild = auftragen(bild, arm_v)
    bild = auftragen(bild, toni_arm_lage)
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
