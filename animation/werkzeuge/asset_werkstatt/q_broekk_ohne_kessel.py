"""Asset Q: Brökk ohne Kessel, Arme gesenkt (ab Einst. 40; mit Spritzern ab 58).

Aus dem Sheet retuschiert (broekk_ansicht1/2):
- Kessel, Beeren und Kesselschatten auf der Schürze werden entfernt.
- Rumpf neu aus Sheet-Material: Hemd und Schürzenlatz werden mit runden Einzelstücken aus Hemd bzw. Schürze des
  Sheets gefüllt (flaeche_streuen), Träger bis zum Latz fortgesetzt, Nieten, warme Tuschekonturen.
- Die Unterarme mit Händen sind die ORIGINALE des Sheets (mit Kesselresten freigestellt) als eigene Teile mit
  Ellbogen-Drehpunkt und runder Ellbogenkappe; für die Fassung ohne Kessel hängen sie nach unten.
Ausgaben (2-fach) unter assets/korrigiert/:
  broekk_ansicht{n}_ohne_kessel_v9.png, broekk_ansicht{n}_ohne_kessel_spritzer_v9.png
  broekk_ansicht{n}_ohne_unterarme_v9.png (+ _spritzer), broekk_ansicht{n}_unterarm_{l,r}_v9.png (gleiche Leinwand)
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/q_broekk_ohne_kessel.py
"""
import json
import os

import cv2
import numpy as np
from scipy import ndimage as nd

from gemeinsam import (KORR, PRUEF, TUSCHE, Leinwand, auftragen, bezier, farbe_ausbluten, flaeche_streuen, lade,
                       pfad, speichere, tafel)

F = 2
LW = 2.6
RIEMEN = (118, 80, 56)
NIETE = (70, 66, 62)


def s(pts):
    return [(x * F, y * F) for x, y in pts]


def poly_maske(shape, pts, f=F):
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.int32([(x * f, y * f) for x, y in pts])], 1)
    return m.astype(bool)


# ---------------------------------------------------------------- Vorderansicht (Quellpixel von broekk_ansicht1)
V = {
    "arm_l": [(14, 366), (104, 364), (142, 390), (152, 470), (142, 494), (95, 490), (40, 472), (10, 430)],
    "drehpunkt_l": (52, 384),
    "kessel": [(98, 300), (128, 258), (362, 258), (392, 300), (398, 420), (372, 505), (300, 530), (190, 530),
               (116, 505), (92, 420)],
    "rumpf": [(112, 250), (378, 250), (395, 300), (399, 420), (403, 470), (408, 530), (82, 530), (86, 470), (89, 420), (93, 300)],
    "latz": [(150, 262), (338, 262), (346, 330), (372, 470), (404, 600), (86, 600), (116, 470), (142, 330)],
    "hemd_q": (395, 225, 455, 290), "schuerze_q": (125, 585, 375, 685),
    "breite": 488,
}


def spiegel(pts, breite):
    return [(breite - x, y) for x, y in pts]


def unterarm(q, poly, drehpunkt, H2, W2):
    """Unterarm des Sheets als eigenes Teil (2-fach), Kessel-Reste transparent, runde Ellbogenkappe."""
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    m = poly_maske(g.shape[:2], poly)
    rgb = g[..., :3].astype(int)
    lum = rgb.mean(2)
    sat = rgb.max(2) - rgb.min(2)
    kessel = ((lum < 95) & (sat < 40)).astype(np.uint8)
    kessel = cv2.morphologyEx(kessel, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)).astype(bool)
    teil = np.zeros_like(g)
    teil[m & ~kessel] = g[m & ~kessel]
    # Haut-Komponente behalten (Hand + Unterarm), lose Reste weg
    lab, n = nd.label(teil[..., 3] > 127)
    if n:
        k = np.argmax(nd.sum(teil[..., 3] > 127, lab, range(1, n + 1))) + 1
        teil[lab != k] = 0
    # Kanten, die an den Kessel grenzten: Tuschekontur nachziehen
    a = (teil[..., 3] > 127).astype(np.uint8)
    rand = a - cv2.erode(a, np.ones((5, 5), np.uint8))
    teil[rand > 0, :3] = TUSCHE
    # Ellbogenkappe (Haut) im Drehpunkt
    L = Leinwand(W2, H2)
    cx, cy = drehpunkt
    L.kreis(cx * F, cy * F, 17 * F, (226, 170, 140), TUSCHE, LW)
    kappe = L.ergebnis()
    teil = auftragen(kappe, teil)
    teil[..., 3] = cv2.GaussianBlur(np.where(teil[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    return teil


def drehen(teil, drehpunkt, winkel):
    cx, cy = drehpunkt[0] * F, drehpunkt[1] * F
    H, W = teil.shape[:2]
    return cv2.warpAffine(teil, cv2.getRotationMatrix2D((cx, cy), winkel, 1.0), (W, H), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def rumpf_vorn(q):
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
    H, W = g.shape[:2]
    B = V["breite"]
    weg = poly_maske((H, W), V["kessel"]) | poly_maske((H, W), V["arm_l"]) | poly_maske((H, W), spiegel(V["arm_l"], B))
    rumpf = poly_maske((H, W), V["rumpf"])
    latz = poly_maske((H, W), V["latz"])
    rgb = g[..., :3].astype(np.float32)
    hemd = flaeche_streuen(rgb, tuple(v * F for v in V["hemd_q"]), rumpf, groesse=(24, 50), saat=3, dunkel_lum=110,
                           dunkel_max=0.02, anzahl=9000, grund=np.array([204, 150, 75], np.float32))
    schuerze = flaeche_streuen(rgb, tuple(v * F for v in V["schuerze_q"]), latz, groesse=(50, 110), saat=4,
                               dunkel_lum=55, dunkel_max=0.08, anzahl=4000)
    neu = g.copy()
    neu[weg, 3] = 0
    neu[rumpf, :3] = hemd[rumpf].astype(np.uint8)
    neu[rumpf, 3] = 255
    # Latz: unten weich in die echte Schürze (überdeckt auch den Kesselschatten)
    yy = np.mgrid[0:H, 0:W][0] / F
    gew = np.clip((600 - yy) / 40.0, 0, 1)
    gew = np.where(yy < 560, 1.0, gew)
    lat_a = (latz * gew)[..., None]
    neu[..., :3] = (neu[..., :3] * (1 - lat_a) + schuerze * lat_a).astype(np.uint8)
    # Schattenstufe: unter dem Bart auf dem Latz und an den Rumpfseiten
    L = Leinwand(W, H)
    L.poly(s([(150, 262), (338, 262), (330, 292), (244, 300), (158, 292)]), (90, 62, 46))
    # Hemd neben dem Latz: Schattenstufe zur Latzkante hin (Cel)
    L.poly(s([(132, 330), (142, 330), (116, 470), (98, 530), (90, 530), (106, 470)]), (160, 112, 48))
    L.poly(s([(356, 330), (346, 330), (372, 470), (392, 530), (400, 530), (384, 470)]), (160, 112, 48))
    lay = L.ergebnis()
    lay[..., 3] = (lay[..., 3] * 0.55).astype(np.uint8)
    neu = auftragen(neu, lay)
    L = Leinwand(W, H)
    # Träger vom Hals bis zum Latz, Nieten, Konturen
    for x0 in (150, 338):
        sx = 1 if x0 < 244 else -1
        L.poly(s([(x0 - 9 * sx, 200), (x0 + 9 * sx, 200), (x0 + 9 * sx, 268), (x0 - 9 * sx, 268)]), RIEMEN)
        L.linie(s([(x0 - 9 * sx, 200), (x0 - 9 * sx, 268)]), TUSCHE, LW * 0.9)
        L.linie(s([(x0 + 9 * sx, 200), (x0 + 9 * sx, 268)]), TUSCHE, LW * 0.9)
        L.kreis((x0) * F, 270 * F, 5 * F, NIETE, TUSCHE, LW * 0.8)
    L.linie(s(V["latz"][:2]), TUSCHE, LW)  # Oberkante Latz
    L.linie(s(bezier((142, 330), (124, 420), (92, 560))), TUSCHE, LW)
    L.linie(s(bezier((346, 330), (366, 420), (398, 560))), TUSCHE, LW)
    L.linie(s([(150, 262), (142, 330)]), TUSCHE, LW)
    L.linie(s([(338, 262), (346, 330)]), TUSCHE, LW)
    # Rumpfkontur (Hemd) unterhalb der Ärmel
    L.linie(s(bezier((92, 372), (88, 450), (83, 528))), TUSCHE, LW)
    L.linie(s(bezier((396, 372), (400, 450), (407, 528))), TUSCHE, LW)
    # Hemdfalten
    for p in ((108, 300, 120, 360), (380, 300, 368, 360)):
        L.linie(s(bezier((p[0], p[1]), ((p[0] + p[2]) / 2 + 3, (p[1] + p[3]) / 2), (p[2], p[3]))), (150, 104, 44), LW * 0.8)
    # Ärmelumschlag unten schließen (hier saß der Unterarm)
    for (a_, b_) in (((14, 366), (104, 364)), ((388, 364), (474, 366))):
        L.linie(s([a_, ((a_[0] + b_[0]) / 2, a_[1] + 5), b_]), TUSCHE, LW)
    neu = auftragen(neu, L.ergebnis())
    neu[..., 3] = cv2.GaussianBlur(np.where(neu[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    return g, neu


def spritzer(rgba, n, glanz=0.5):
    """Spritzer-Muster aus Asset G auf ein Bild legen (Glanz abgeschwächt)."""
    import g_broekk_spritzer as G
    m = G.fleck_maske(rgba.shape[:2], n)
    rand = np.clip(m - cv2.erode(m, np.ones((5, 5), np.uint8)), 0, 1)
    rgb = rgba[..., :3].astype(np.float32)
    fleck = 0.45 * rgb * (G.SAFT / 255.0) * 1.15 + 0.55 * G.SAFT_DECK
    fleck = np.where(rand[..., None] > 0.3, 0.5 * rgb * (G.SAFT / 255.0) + 0.5 * G.SAFT_RAND, fleck)
    a = m[..., None] * (rgba[..., 3:4] > 0)
    out = rgba.copy()
    out[..., :3] = np.clip(rgb * (1 - a) + fleck * a, 0, 255).astype(np.uint8)
    x0, y0, x1, y1 = G.SCHUERZE[n]
    u, v, r, _ = G.FLECKEN[0]
    gx, gy = (x0 + u * (x1 - x0) - r * 0.35) * F, (y0 + v * (y1 - y0) - r * 0.3) * F
    Lg = Leinwand(out.shape[1], out.shape[0])
    Lg.ellipse(gx, gy, r * 0.18 * F, r * 0.11 * F, (255, 206, 160))
    gl = Lg.ergebnis()
    ga = gl[..., 3:4] / 255.0 * 0.85 * glanz
    out[..., :3] = (out[..., :3] * (1 - ga) + gl[..., :3] * ga).astype(np.uint8)
    return out


def vorn():
    q = farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht1.png")))
    g, koerper = rumpf_vorn(q)
    H, W = koerper.shape[:2]
    B = V["breite"]
    dl = V["drehpunkt_l"]
    dr = (B - dl[0], dl[1])
    arm_l = unterarm(q, V["arm_l"], dl, H, W)
    arm_r = unterarm(q, spiegel(V["arm_l"], B), dr, H, W)
    # hängend: Unterarm zeigt nach unten (links −48°, rechts +48°, cv2-Drehsinn)
    ganz = auftragen(auftragen(koerper, drehen(arm_l, dl, -48)), drehen(arm_r, dr, 48))
    speichere(koerper, os.path.join(KORR, "broekk_ansicht1_ohne_unterarme_v9.png"))
    speichere(arm_l, os.path.join(KORR, "broekk_ansicht1_unterarm_l_v9.png"))
    speichere(arm_r, os.path.join(KORR, "broekk_ansicht1_unterarm_r_v9.png"))
    speichere(ganz, os.path.join(KORR, "broekk_ansicht1_ohne_kessel_v9.png"))
    speichere(spritzer(ganz, 1), os.path.join(KORR, "broekk_ansicht1_ohne_kessel_spritzer_v9.png"))
    speichere(spritzer(koerper, 1), os.path.join(KORR, "broekk_ansicht1_ohne_unterarme_spritzer_v9.png"))
    info = {"drehpunkt_l": [round(dl[0] / B, 4), round(dl[1] / 947, 4)], "drehpunkt_r": [round(dr[0] / B, 4), round(dr[1] / 947, 4)],
            "winkel_halten": 0, "winkel_haengend_l": -48, "winkel_haengend_r": 48}
    with open(os.path.join(KORR, "broekk_ansicht1_unterarme_v9.json"), "w") as f:
        json.dump(info, f, indent=1)
    tafel("Asset Q · Brökk vorn ohne Kessel, Unterarme hängend (Einst. 40 ff.)", g, ganz,
          [("Rumpf", [160, 480, 820, 1100])], os.path.join(PRUEF, "Q_broekk_ansicht1_vergleich.png"), ganz_hoehe=760)
    return ganz


# ---------------------------------------------------------------- Profil (Quellpixel von broekk_ansicht2)
P = {
    "arm": [(84, 418), (180, 408), (232, 420), (262, 446), (304, 452), (304, 484), (246, 504), (180, 508), (88, 506)],
    "drehpunkt": (282, 458),
    "kessel": [(0, 290), (30, 255), (150, 240), (238, 258), (242, 330), (238, 420), (244, 530), (120, 535), (10, 520),
               (0, 420)],
    "rumpf": [(178, 246), (262, 246), (268, 320), (266, 400), (266, 470), (268, 525), (122, 528), (116, 430), (136, 340),
              (158, 288)],
    "latz": [(182, 296), (214, 300), (206, 360), (176, 430), (170, 528), (122, 528), (116, 430), (136, 340), (162, 300)],
    "hemd_q": (300, 260, 350, 330), "schuerze_q": (140, 560, 270, 680),
}


def profil():
    q = farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht2.png")))
    g = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    g[..., 3] = np.where(g[..., 3] > 127, 255, 0).astype(np.uint8)
    H, W = g.shape[:2]
    weg = poly_maske((H, W), P["kessel"]) | poly_maske((H, W), P["arm"])
    nah = cv2.dilate(weg.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    rumpf = poly_maske((H, W), P["rumpf"]) & nah   # nur wo Kessel/Arm war (+7 px), Original sonst unberührt
    latz = poly_maske((H, W), P["latz"]) & nah
    rgb = g[..., :3].astype(np.float32)
    hemd = flaeche_streuen(rgb, tuple(v * F for v in P["hemd_q"]), rumpf, groesse=(24, 50), saat=5, dunkel_lum=110,
                           dunkel_max=0.02, anzahl=6000, grund=np.array([204, 150, 75], np.float32))
    schuerze = flaeche_streuen(rgb, tuple(v * F for v in P["schuerze_q"]), latz, groesse=(40, 90), saat=6,
                               dunkel_lum=55, dunkel_max=0.08, anzahl=3000)
    # Schattierung des Hemds aus der Umgebung fortsetzen: Helligkeit der Hemdfläche ins Loch interpolieren
    hemd_orig = (cv2.cvtColor(g[..., :3], cv2.COLOR_RGB2HSV)[..., 0] < 30) & (g[..., 3] > 0) & ~weg & \
        (rgb.mean(2) > 90)
    lum = cv2.GaussianBlur(rgb.mean(2), (0, 0), 6)
    loch = (~hemd_orig).astype(np.uint8) * 255
    klein = cv2.resize(lum, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    lk = cv2.resize(loch, (W // 4, H // 4), interpolation=cv2.INTER_NEAREST)
    gefuellt = cv2.inpaint(np.clip(klein, 0, 255).astype(np.uint8), lk, 9, cv2.INPAINT_TELEA)
    lum_feld = cv2.GaussianBlur(cv2.resize(gefuellt.astype(np.float32), (W, H)), (0, 0), 10)
    hemd = np.clip(hemd * (lum_feld / max(1.0, hemd[rumpf].mean(1).mean() if rumpf.any() else 1.0))[..., None], 0, 255)
    koerper = g.copy()
    koerper[weg, 3] = 0
    # weiche Übergänge zum Original, wo die Füllung an unberührtes Hemd grenzt (nicht an der Außenkontur)
    rw = cv2.GaussianBlur(rumpf.astype(np.float32), (0, 0), 7)
    rw = np.where(weg, 1.0, np.clip(rw * 2 - 0.2, 0, 1)) * rumpf.astype(np.float32)
    rw = np.maximum(rw, weg & poly_maske((H, W), P["rumpf"]))
    rw3 = rw[..., None]
    koerper[..., :3] = (koerper[..., :3] * (1 - rw3) + hemd * rw3).astype(np.uint8)
    koerper[rumpf, 3] = 255
    koerper[latz, :3] = schuerze[latz].astype(np.uint8)
    # Kesselschatten auf der Schürze unterhalb (y 515–560) mit Schürze überdecken, weich
    yy = np.mgrid[0:H, 0:W][0] / F
    unten = poly_maske((H, W), [(120, 515), (262, 515), (262, 575), (120, 575)])
    koerper[unten & (g[..., 3] > 0), 3] = 255
    sch2 = flaeche_streuen(rgb, tuple(v * F for v in P["schuerze_q"]), unten, groesse=(40, 90), saat=7,
                           dunkel_lum=55, dunkel_max=0.08, anzahl=1500)
    gew = (unten * np.clip((575 - yy) / 30.0, 0, 1) * (g[..., 3] > 0))[..., None]
    koerper[..., :3] = (koerper[..., :3] * (1 - gew) + sch2 * gew).astype(np.uint8)
    L = Leinwand(W, H)
    vorder = bezier((178, 246), (150, 290), (112, 400), (122, 528), n=40)
    L.linie(s(vorder), TUSCHE, LW)  # Bauch-/Brustkontur
    L.linie(s(bezier((214, 300), (206, 360), (176, 430), (170, 528))), TUSCHE, LW * 0.9)  # Latzkante hinten
    L.poly(s([(214, 286), (232, 290), (222, 306), (206, 302)]), RIEMEN)  # Träger am Latz
    L.kreis(214 * F, 300 * F, 4.5 * F, NIETE, TUSCHE, LW * 0.8)
    L.poly(s([(214, 300), (226, 300), (232, 380), (224, 380)]), (150, 106, 46))  # Hemdschatten unter dem Arm
    L.linie(s([(262, 468), (290, 480), (306, 474)]), TUSCHE, LW)  # Ärmelumschlag unten schließen
    koerper = auftragen(koerper, L.ergebnis())
    koerper[..., 3] = cv2.GaussianBlur(np.where(koerper[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    arm = unterarm(q, P["arm"], P["drehpunkt"], H, W)
    ganz = auftragen(koerper, drehen(arm, P["drehpunkt"], 82))
    speichere(koerper, os.path.join(KORR, "broekk_ansicht2_ohne_unterarme_v9.png"))
    speichere(arm, os.path.join(KORR, "broekk_ansicht2_unterarm_v9.png"))
    speichere(ganz, os.path.join(KORR, "broekk_ansicht2_ohne_kessel_v9.png"))
    speichere(spritzer(ganz, 2), os.path.join(KORR, "broekk_ansicht2_ohne_kessel_spritzer_v9.png"))
    speichere(spritzer(koerper, 2), os.path.join(KORR, "broekk_ansicht2_ohne_unterarme_spritzer_v9.png"))
    with open(os.path.join(KORR, "broekk_ansicht2_unterarm_v9.json"), "w") as f:
        json.dump({"drehpunkt": [round(P["drehpunkt"][0] / 385, 4), round(P["drehpunkt"][1] / 960, 4)],
                   "winkel_halten": 0, "winkel_haengend": 82}, f, indent=1)
    tafel("Asset Q · Brökk Profil ohne Kessel, Unterarm hängend (Einst. 40 ff.)", g, ganz,
          [("Rumpf", [160, 460, 660, 1100])], os.path.join(PRUEF, "Q_broekk_ansicht2_vergleich.png"), ganz_hoehe=760)


if __name__ == "__main__":
    vorn()
    profil()
    print("ok")
