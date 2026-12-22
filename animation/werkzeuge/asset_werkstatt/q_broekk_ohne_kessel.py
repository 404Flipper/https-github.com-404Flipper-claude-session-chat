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
    "arm_l": [(14, 380), (88, 380), (118, 404), (152, 470), (142, 494), (95, 490), (40, 472), (10, 430)],
    "drehpunkt_l": (60, 376),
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
    yy_r = np.mgrid[0:rand.shape[0], 0:rand.shape[1]][0]
    rand[yy_r < (drehpunkt[1] + 22) * F] = 0  # oben (unter dem Ärmel) keine Kante
    teil[rand > 0, :3] = TUSCHE
    # Ellbogenkappe (Haut) im Drehpunkt
    L = Leinwand(W2, H2)
    cx, cy = drehpunkt
    L.kreis(cx * F, cy * F, 26 * F, (206, 146, 122))  # Haut im Schatten unter dem Ärmel
    kappe = L.ergebnis()
    teil = auftragen(kappe, teil)
    teil[..., 3] = cv2.GaussianBlur(np.where(teil[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    return teil


AERMEL, AERMEL_SCH = (222, 184, 123), (182, 145, 105)
KAPPE = 40


def aermelkappe(W2, H2, drehpunkt, r=KAPPE):
    """Runde Ärmelkappe (Umschlag) um den Drehpunkt – drehinvariant, liegt auf Rumpf UND Unterarm gleich."""
    cx, cy = drehpunkt
    L = Leinwand(W2, H2)
    L.kreis(cx * F, cy * F, r * F, AERMEL)
    L.poly([(cx * F + r * F * np.cos(t), cy * F + r * F * np.sin(t)) for t in np.linspace(0.15, np.pi - 0.15, 30)], AERMEL_SCH)
    L.kreis(cx * F, cy * F, r * F, None, TUSCHE, LW)
    L.linie([(cx * F + r * F * 0.55 * np.cos(t), cy * F + r * F * 0.55 * np.sin(t)) for t in np.linspace(3.6, 5.2, 12)],
            (150, 112, 70), LW * 0.7)  # Stofffalte
    return L.ergebnis()


AERMEL_POLY = [(0, 330), (40, 318), (102, 330), (106, 372), (96, 384), (60, 388), (14, 384), (0, 372)]


def aermel_ueberlage(g, breite, rechts):
    """Ärmelumschlag des Sheets als Überlage: liegt über dem Unterarm-Teil und verdeckt dessen Ansatz bei jedem
    Winkel. Unterkante mit Tuschelinie geschlossen."""
    H, W = g.shape[:2]
    poly = spiegel(AERMEL_POLY, breite) if rechts else AERMEL_POLY
    m = poly_maske((H, W), poly) & (g[..., 3] > 0)
    rgb = g[..., :3].astype(int)
    haut = (rgb[..., 0] > 200) & (rgb[..., 0] - rgb[..., 2] > 60) & (rgb[..., 1] > 150) & (rgb[..., 1] < 200)
    m &= ~(haut & (np.mgrid[0:H, 0:W][0] > 370 * F))
    m &= ~((rgb.mean(2) < 90) & ((rgb.max(2) - rgb.min(2)) < 40))  # Kesselreste
    lay = np.zeros_like(g)
    lay[m] = g[m]
    lay[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    # Unterkante als Tusche nachziehen, damit der Ärmel als geschlossene Form liest
    L = Leinwand(W, H)
    unten = [(10, 380), (36, 386), (60, 388), (84, 385), (100, 378)]
    if rechts:
        unten = spiegel(unten, breite)
    lay = auftragen(lay, L.ergebnis())
    lay[..., 3] = cv2.GaussianBlur(np.where(lay[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    return lay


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
    nah = cv2.dilate(weg.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    rumpf = poly_maske((H, W), V["rumpf"]) & nah
    latz = poly_maske((H, W), V["latz"])
    rgb = g[..., :3].astype(np.float32)
    # Hemd im Cel-Look gemalt: Grundton, Schattenstufe (zur Schürze, unter den Ärmeln), Falten
    Lh = Leinwand(W, H)
    Lh.maske(rumpf, (204, 150, 75))
    for sx in (1, -1):
        def X(x):
            return x if sx == 1 else V["breite"] - x
        Lh.poly(s([(X(140), 300), (X(150), 300)] + [(X(x), y) for x, y in bezier((142, 330), (124, 420), (92, 560), n=16)] +
                  [(X(84), 560), (X(86), 470), (X(96), 380), (X(118), 372)]), (166, 116, 50))
        for (a_, b_, c_) in (((104, 400), (112, 440), (106, 488)), ((118, 382), (124, 420), (116, 462))):
            Lh.linie(s([(X(a_[0]), a_[1]), (X(b_[0]), b_[1]), (X(c_[0]), c_[1])]), (140, 96, 40), LW * 0.8)
    hemd = Lh.ergebnis()[..., :3].astype(np.float32)
    # leichte Stoffstruktur aus dem Hemd des Sheets (Hochpass), damit es zum gemalten Original passt
    hq = rgb[V["hemd_q"][1] * F:V["hemd_q"][3] * F, V["hemd_q"][0] * F:V["hemd_q"][2] * F]
    hp = hq - cv2.GaussianBlur(hq, (0, 0), 5)
    hemd = np.clip(hemd + 0.6 * np.tile(hp, (H // hp.shape[0] + 1, W // hp.shape[1] + 1, 1))[:H, :W], 0, 255)
    schuerze = flaeche_streuen(rgb, tuple(v * F for v in V["schuerze_q"]), latz, groesse=(50, 110), saat=4,
                               dunkel_lum=55, dunkel_max=0.08, anzahl=4000)
    neu = g.copy()
    neu[weg, 3] = 0
    dist = nd.distance_transform_edt(rumpf)
    rw = np.where(weg, 1.0, np.clip(dist / 12.0, 0, 1)) * rumpf
    neu[..., :3] = (neu[..., :3] * (1 - rw[..., None]) + hemd * rw[..., None]).astype(np.uint8)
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
    g2 = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    ae_l, ae_r = aermel_ueberlage(g2, B, False), aermel_ueberlage(g2, B, True)
    aermel = auftragen(ae_l, ae_r)

    def zus(w_):
        return auftragen(auftragen(auftragen(koerper, drehen(arm_l, dl, w_)), drehen(arm_r, dr, -w_)), aermel)
    ganz = zus(-48)
    speichere(aermel, os.path.join(KORR, "broekk_ansicht1_aermel_ueberlage_v9.png"))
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
    kacheln = []
    for w_ in (0, -24, -48):
        b_ = zus(w_)
        bg = np.zeros_like(b_)
        bg[..., :3] = (0x6E, 0x96, 0xC8)
        bg[..., 3] = 255
        kacheln.append(auftragen(bg, b_)[600:1100, 0:420, :3])
    T = np.concatenate([np.pad(k, ((0, 0), (0, 12), (0, 0)), constant_values=240) for k in kacheln], 1)
    cv2.imwrite(os.path.join(PRUEF, "Q_broekk_ansicht1_arm_winkel.png"), cv2.cvtColor(T, cv2.COLOR_RGB2BGR))
    tafel("Asset Q · Brökk vorn ohne Kessel, Unterarme hängend (Einst. 40 ff.)", g, ganz,
          [("Rumpf", [160, 480, 820, 1100])], os.path.join(PRUEF, "Q_broekk_ansicht1_vergleich.png"), ganz_hoehe=760)
    return ganz


# ---------------------------------------------------------------- Profil (Quellpixel von broekk_ansicht2)
P = {
    "arm": [(84, 418), (180, 408), (232, 420), (262, 446), (304, 452), (304, 484), (246, 504), (180, 508), (88, 506)],
    "drehpunkt": (242, 442),
    "kessel": [(0, 290), (30, 255), (150, 240), (238, 258), (242, 330), (238, 420), (244, 530), (120, 535), (10, 520),
               (0, 420)],
    "rumpf": [(178, 246), (262, 246), (268, 320), (270, 400), (312, 420), (312, 470), (300, 545), (122, 545), (116, 430),
              (136, 340), (158, 288)],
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
    # Cel-Look: Hemd flach gemalt (Grundton, eine Schattenstufe zum Rücken/unter dem Arm, zwei Falten)
    Lh = Leinwand(W, H)
    Lh.maske(rumpf, (204, 150, 75))
    Lh.poly(s([(214, 300), (268, 300), (270, 400), (312, 420), (312, 470), (300, 545), (232, 545), (226, 440),
               (222, 380)]), (166, 116, 50))
    Lh.linie(s(bezier((196, 360), (204, 420), (200, 480))), (140, 96, 40), LW * 0.8)
    Lh.linie(s(bezier((240, 330), (236, 380), (242, 430))), (140, 96, 40), LW * 0.8)
    hemd = Lh.ergebnis()[..., :3].astype(np.float32)
    hq = rgb[P["hemd_q"][1] * F:P["hemd_q"][3] * F, P["hemd_q"][0] * F:P["hemd_q"][2] * F]
    hp = hq - cv2.GaussianBlur(hq, (0, 0), 5)
    hemd = np.clip(hemd + 0.6 * np.tile(hp, (H // hp.shape[0] + 1, W // hp.shape[1] + 1, 1))[:H, :W], 0, 255)
    # Schürzenlatz mit Textur aus der Schürze der Vorderansicht, gebogene Vorderkante
    gv = cv2.resize(farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht1.png"))), None, fx=F, fy=F,
                    interpolation=cv2.INTER_LANCZOS4)[..., :3].astype(np.float32)
    latz = poly_maske((H, W), [(162, 296), (214, 300)] + bezier((214, 300), (206, 380), (180, 460), (176, 530), n=16) +
                      [(176, 590), (124, 590), (126, 530)] + bezier((126, 530), (118, 440), (136, 350), (162, 296), n=16)) & (g[..., 3] > 0)
    schuerze = flaeche_streuen(gv, tuple(v * F for v in V["schuerze_q"]), latz, groesse=(40, 90), saat=6,
                               dunkel_lum=55, dunkel_max=0.08, anzahl=3000)
    koerper = g.copy()
    koerper[weg, 3] = 0
    # weiche Übergänge zum Original, wo die Füllung an unberührtes Hemd grenzt (nicht an der Außenkontur)
    dist = nd.distance_transform_edt(rumpf)
    rw = np.where(weg, 1.0, np.clip(dist / 12.0, 0, 1)) * rumpf
    rw3 = rw[..., None]
    koerper[..., :3] = (koerper[..., :3] * (1 - rw3) + hemd * rw3).astype(np.uint8)
    koerper[rumpf, 3] = 255
    # Latz unten weich in die echte Schürze (y 540–590), überdeckt auch den Kesselschatten
    yy = np.mgrid[0:H, 0:W][0] / F
    koerper[latz, 3] = 255
    lg = (latz * np.clip((590 - yy) / 50.0, 0, 1))[..., None]
    koerper[..., :3] = (koerper[..., :3] * (1 - lg) + schuerze * lg).astype(np.uint8)
    L = Leinwand(W, H)
    vorder = bezier((178, 246), (150, 290), (112, 400), (122, 528), n=40)
    L.linie(s(vorder), TUSCHE, LW)  # Bauch-/Brustkontur
    L.linie(s(bezier((214, 300), (206, 380), (180, 460), (176, 530))), TUSCHE, LW * 0.9)  # Latzkante hinten
    L.linie(s([(162, 296), (214, 300)]), TUSCHE, LW)  # Latz oben
    L.poly(s([(206, 250), (222, 252), (222, 302), (206, 300)]), RIEMEN)  # Träger von der Schulter bis zum Latz
    L.linie(s([(206, 250), (206, 300)]), TUSCHE, LW * 0.8)
    L.linie(s([(222, 252), (222, 302)]), TUSCHE, LW * 0.8)
    L.kreis(214 * F, 300 * F, 4.5 * F, NIETE, TUSCHE, LW * 0.8)
    koerper = auftragen(koerper, L.ergebnis())
    koerper[..., 3] = cv2.GaussianBlur(np.where(koerper[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    arm = unterarm(q, P["arm"], P["drehpunkt"], H, W)
    # Ärmelumschlag des Profils als Überlage über dem Unterarm (deckt Ansatz und Loch bei jedem Winkel)
    ap = [(224, 362), (300, 372), (330, 420), (318, 454), (290, 464), (258, 456), (232, 420)]
    am = poly_maske((H, W), ap) & (g[..., 3] > 0)
    rgb_i = g[..., :3].astype(int)
    am &= ~((rgb_i.mean(2) < 90) & ((rgb_i.max(2) - rgb_i.min(2)) < 40))
    am &= ~((rgb_i[..., 0] > 200) & (rgb_i[..., 0] - rgb_i[..., 2] > 60) & (rgb_i[..., 1] < 200) & (yy > 446))
    aermel = np.zeros_like(g)
    aermel[am] = g[am]
    La = Leinwand(W, H)
    La.linie(s(bezier((262, 454), (282, 466), (316, 452))), TUSCHE, LW)
    aermel = auftragen(aermel, La.ergebnis())
    aermel[..., 3] = cv2.GaussianBlur(np.where(aermel[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    speichere(aermel, os.path.join(KORR, "broekk_ansicht2_aermel_ueberlage_v9.png"))
    ganz = auftragen(auftragen(koerper, drehen(arm, P["drehpunkt"], 82)), aermel)
    kacheln = []
    for w_ in (0, 40, 82):
        b_ = auftragen(auftragen(koerper, drehen(arm, P["drehpunkt"], w_)), aermel)
        bg = np.zeros_like(b_)
        bg[..., :3] = (0x6E, 0x96, 0xC8)
        bg[..., 3] = 255
        kacheln.append(auftragen(bg, b_)[560:1120, 150:700, :3])
    T = np.concatenate([np.pad(k, ((0, 0), (0, 12), (0, 0)), constant_values=240) for k in kacheln], 1)
    cv2.imwrite(os.path.join(PRUEF, "Q_broekk_ansicht2_arm_winkel.png"), cv2.cvtColor(T, cv2.COLOR_RGB2BGR))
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


# ---------------------------------------------------------------- v3: statisch hängend (kein Rig)
def ellbogen_malen(bild, koerper, arm_rot, aermel, drehpunkt, winkel):
    """Ellbogenpartie für genau einen Winkel sauber malen: Unterarm oben rund unter dem Umschlag, flache Haut
    mit Schattenstufe, geschlossene Tuschekontur, Umschlag-Unterkante als Tusche."""
    H, W = bild.shape[:2]
    cx, cy = drehpunkt[0] * F, drehpunkt[1] * F
    yy, xx = np.mgrid[0:H, 0:W]
    R = ((xx - cx) ** 2 + (yy - cy) ** 2 <= (70 * F) ** 2)
    arm_m = arm_rot[..., 3] > 127
    # Arm oben rund: Silhouette glätten und eine runde Kuppe (Kreis) am Ansatz ergänzen
    a = np.deg2rad(-winkel)
    d = np.array([np.sin(a), np.cos(a)])  # Richtung des Unterarms (nach unten gedreht)
    kx, ky = cx + d[0] * 14 * F, cy + d[1] * 14 * F
    kuppe = (xx - kx) ** 2 + (yy - ky) ** 2 <= (36 * F) ** 2
    arm_r = (arm_m & R) | (kuppe & R & ~((yy - cy) * 1.0 < -10 * F))
    arm_r = cv2.morphologyEx(arm_r.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    arm_r = (cv2.GaussianBlur(arm_r.astype(np.float32), (0, 0), 4) > 0.5) & R
    cuff = aermel[..., 3] > 127
    flaeche = arm_r & ~cuff
    # Hautton: hell, Schattenstufe auf der körpernahen Seite (Querrichtung)
    quer = np.array([d[1], -d[0]])
    seite = (xx - kx) * quer[0] + (yy - ky) * quer[1]
    rechts = 1 if winkel < 0 else -1
    schatten = seite * rechts > 14 * F
    out = bild.copy()
    hell, dunkel = np.array([238, 186, 151]), np.array([212, 152, 124])
    # Übergang nach unten (zum Original-Unterarm) weich: Abstand entlang der Armachse
    laengs = (xx - cx) * d[0] + (yy - cy) * d[1]
    gew = np.clip((62 * F - laengs) / (14 * F), 0, 1) * flaeche
    farbe = np.where(schatten[..., None], dunkel, hell).astype(np.float32)
    out[..., :3] = (out[..., :3] * (1 - gew[..., None]) + farbe * gew[..., None]).astype(np.uint8)
    out[flaeche, 3] = 255
    # Kontur des Arms (nur in R, nicht unter dem Umschlag) und Unterkante des Umschlags
    rand = (flaeche.astype(np.uint8) - cv2.erode(flaeche.astype(np.uint8), np.ones((5, 5), np.uint8))) > 0
    aussen = cv2.dilate((~arm_r).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    k_arm = rand & aussen & (laengs < 62 * F)
    c = cuff.astype(np.uint8)
    unterk = (c - cv2.erode(c, np.ones((5, 5), np.uint8))) > 0
    unterk &= R & (yy > cy - 6 * F) & (cv2.dilate(flaeche.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    linie = (k_arm | unterk).astype(np.float32)
    linie = cv2.GaussianBlur(linie, (3, 3), 0.6)[..., None]
    out[..., :3] = (out[..., :3] * (1 - linie) + np.array(TUSCHE, np.float32) * linie).astype(np.uint8)
    return out


def haengend():
    q = farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht1.png")))
    g, koerper = rumpf_vorn(q)
    H, W = koerper.shape[:2]
    B = V["breite"]
    dl = V["drehpunkt_l"]
    dr = (B - dl[0], dl[1])
    arm_l = unterarm(q, V["arm_l"], dl, H, W)
    arm_r = unterarm(q, spiegel(V["arm_l"], B), dr, H, W)
    g2 = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    ae_l, ae_r = aermel_ueberlage(g2, B, False), aermel_ueberlage(g2, B, True)
    rl, rr = drehen(arm_l, dl, -48), drehen(arm_r, dr, 48)
    bild = auftragen(auftragen(koerper, rl), rr)
    bild = auftragen(bild, auftragen(ae_l, ae_r))
    bild = ellbogen_malen(bild, koerper, rl, ae_l, dl, -48)
    bild = ellbogen_malen(bild, koerper, rr, ae_r, dr, 48)
    bild[..., 3] = cv2.GaussianBlur(np.where(bild[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    speichere(bild, os.path.join(KORR, "broekk_ansicht1_haengend_v9.png"))
    speichere(spritzer(bild, 1), os.path.join(KORR, "broekk_ansicht1_haengend_spritzer_v9.png"))
    tafel("Asset Q v3 · Brökk vorn, Unterarme fest hängend (statisch, Einst. 40 ff.)", g, bild,
          [("Ellbogen links", [0, 620, 320, 900]), ("Ellbogen rechts", [656, 620, 976, 900])],
          os.path.join(PRUEF, "Q_broekk_haengend_vergleich.png"), ganz_hoehe=760)
    return bild


def haende_hinten():
    """Statische Fassung ohne Unterarm-Rig: Brökk hält die Hände hinter dem Rücken. Unter dem Umschlag führt ein
    kurzes, gemaltes Unterarmstück schräg nach innen hinter den Rumpf (Haut mit Schattenstufe, Tusche)."""
    q = farbe_ausbluten(lade(pfad("figuren", "broekk", "broekk_ansicht1.png")))
    g, koerper = rumpf_vorn(q)
    H, W = koerper.shape[:2]
    B = V["breite"]
    g2 = cv2.resize(q, None, fx=F, fy=F, interpolation=cv2.INTER_LANCZOS4)
    aermel = auftragen(aermel_ueberlage(g2, B, False), aermel_ueberlage(g2, B, True))
    L = Leinwand(W, H)
    for rechts in (False, True):
        stub = [(16, 376), (100, 376)] + bezier((100, 376), (102, 396), (96, 412), n=8)[1:] + \
            bezier((96, 412), (80, 424), (56, 420), (34, 404), n=10)[1:] + [(18, 392)]
        schatten = [(70, 376), (100, 376)] + bezier((100, 376), (102, 396), (96, 412), n=8)[1:] + [(84, 420), (76, 396)]
        kontur = [(18, 392)] + bezier((18, 392), (34, 404), (56, 420), (80, 424), n=12)[1:] + [(96, 412)]
        if rechts:
            stub, schatten, kontur = spiegel(stub, B), spiegel(schatten, B), spiegel(kontur, B)
        L.poly(s(stub), (238, 186, 151))
        L.poly(s(schatten), (212, 152, 124))
        L.linie(s(kontur), TUSCHE, LW)
    arme = L.ergebnis()
    # Rumpf liegt vor dem Unterarmstück: Rumpfkante wieder darüber
    bild = auftragen(arme, koerper)
    # Umschlag-Unterkante als Tusche schließen
    La = Leinwand(W, H)
    for rechts in (False, True):
        unten = [(12, 380), (36, 386), (60, 388), (84, 385), (102, 376)]
        if rechts:
            unten = spiegel(unten, B)
        La.linie(s(unten), TUSCHE, LW)
    bild = auftragen(auftragen(bild, aermel), La.ergebnis())
    bild[..., 3] = cv2.GaussianBlur(np.where(bild[..., 3] > 127, 255, 0).astype(np.uint8), (3, 3), 0.5)
    speichere(bild, os.path.join(KORR, "broekk_ansicht1_haengend_v9.png"))
    speichere(spritzer(bild, 1), os.path.join(KORR, "broekk_ansicht1_haengend_spritzer_v9.png"))
    tafel("Asset Q v3 · Brökk vorn ohne Kessel, Hände hinter dem Rücken (statisch, Einst. 40 ff.)", g, bild,
          [("Ellbogen links", [0, 620, 320, 900]), ("Ellbogen rechts", [656, 620, 976, 900])],
          os.path.join(PRUEF, "Q_broekk_haengend_vergleich.png"), ganz_hoehe=760)
    return bild
