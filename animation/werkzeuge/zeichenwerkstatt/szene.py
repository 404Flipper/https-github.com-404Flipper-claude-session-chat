"""Rendert eine Einstellung aus einer JSON-Beschreibung: Kulissen-Ebenen mit Parallaxe, Figuren als
Puppen, Effekte, Untertitel, Ton. Figuren laufen auf Zweien/Dreien, die Kamera auf Einsen (wie im
Zelluloid-Anime: Folie steht, Kamera fährt)."""
import json
import math
import os
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import figuren, stil

def _schrift(*kandidaten):
    for k in kandidaten:
        if os.path.exists(k):
            return k
    return kandidaten[-1]


SCHRIFT = _schrift("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
UT_SCHRIFT = _schrift("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf")
UT_SCHRIFT_KURSIV = _schrift("/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf", "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf")
SCHRIFT_KURSIV = _schrift("/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf",
                          "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf", SCHRIFT)


def _weich(p):
    p = min(1.0, max(0.0, p))
    return p * p * (3 - 2 * p)


def _wert(spur, p):
    """[a, b] linear (weich) über die Dauer, oder fester Wert."""
    if isinstance(spur, (list, tuple)) and len(spur) == 2 and not isinstance(spur[0], (list, tuple)):
        return spur[0] + (spur[1] - spur[0]) * _weich(p)
    if isinstance(spur, (list, tuple)) and len(spur) == 2:
        a, b = np.array(spur[0], float), np.array(spur[1], float)
        return a + (b - a) * _weich(p)
    return spur


def farbe_ausbluten(rgba):
    """Transparente Pixel bekommen die Farbe der nächsten deckenden Pixel. Sonst ziehen Skalieren, Verformen und
    Weichzeichnen die (oft grauen oder weißen) Farbwerte unsichtbarer Pixel als Saum an die Kontur."""
    a = rgba[:, :, 3].astype(np.float32) / 255
    if a.min() > 0.99:
        return rgba
    rgb = rgba[:, :, :3].astype(np.float32)
    deck = (a > 0.5).astype(np.float32)
    aus = rgb.copy()
    offen = deck < 0.5
    for sigma in (2, 6, 18, 54):
        z = cv2.GaussianBlur(rgb * deck[..., None], (0, 0), sigma)
        n = cv2.GaussianBlur(deck, (0, 0), sigma)
        gut = offen & (n > 1e-3)
        aus[gut] = z[gut] / n[gut][:, None]
        offen &= ~gut
        if not offen.any():
            break
    rgba = rgba.copy()
    rgba[:, :, :3] = np.clip(aus, 0, 255).astype(np.uint8)
    return rgba


def _farbe(hexwert):
    f = hexwert.lstrip("#")
    return np.array([int(f[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def kontur(rgba, einziehen=0, haerten=0, tusche=None, oberkante=None):
    """Konturregeln für freigestellte Ebenen und Figuren:
    einziehen: Alpha um n px nach innen ziehen (entfernt helle/dunkle Säume der Freistellung);
    haerten: Breite der weichen Alpha-Kante auf höchstens n px begrenzen;
    tusche: {"farbe": "#2F3A24", "breite": 1.5} zeichnet eine Tuschelinie innen an der Kontur."""
    a = rgba[:, :, 3]
    if einziehen:
        a = cv2.erode(a, np.ones((2 * einziehen + 1, 2 * einziehen + 1), np.uint8))
    if haerten:
        a = np.clip((a.astype(np.float32) - 128) * (255 / (haerten * 32)) + 128, 0, 255).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0.6)
    rgba = rgba.copy()
    rgba[:, :, 3] = a
    if tusche:
        farbe = _farbe(tusche.get("farbe", "#2F3A24"))
        b = max(1, int(round(tusche.get("breite", 1.5))))
        innen = cv2.erode((a > 128).astype(np.uint8), np.ones((2 * b + 1, 2 * b + 1), np.uint8))
        linie = ((a > 128) & (innen == 0)).astype(np.float32)
        linie = cv2.GaussianBlur(linie, (3, 3), 0.5)[..., None] * tusche.get("deckkraft", 0.9)
        rgba[:, :, :3] = (rgba[:, :, :3] * (1 - linie) + farbe * linie).astype(np.uint8)
    if oberkante:  # gemalte Lichtkante nur an der Oberseite (Licht von oben/hinten), innen auf der Fläche
        b = max(1, int(round(oberkante.get("breite", 2.5))))
        deck = (rgba[:, :, 3] > 128).astype(np.uint8)
        oben = np.zeros_like(deck)
        for k in range(1, b + 1):
            oben |= (deck == 1) & (np.roll(deck, k, axis=0) == 0)
        oben[:b] = 0
        lin = cv2.GaussianBlur(oben.astype(np.float32), (3, 3), 0.5)[..., None] * oberkante.get("deckkraft", 0.9)
        rgba[:, :, :3] = (rgba[:, :, :3] * (1 - lin) + _farbe(oberkante.get("farbe", "#FFAD66")) * lin).astype(np.uint8)
    return farbe_ausbluten(rgba)


def _lade(pfad, spez=None):
    rgba = np.array(Image.open(pfad).convert("RGBA"))
    spez = spez or {}
    if spez.get("alpha_einziehen") or spez.get("kante_haerten") or spez.get("tuschelinie") or spez.get("lichtkante_oben"):
        return kontur(rgba, spez.get("alpha_einziehen", 0), spez.get("kante_haerten", 0), spez.get("tuschelinie"), spez.get("lichtkante_oben"))
    return farbe_ausbluten(rgba)


def _ueber(ziel, rgba, matrix):
    """Legt rgba mit der Affin-Matrix über ziel (float32 RGB)."""
    h, w = ziel.shape[:2]
    bild = cv2.warpAffine(rgba, matrix, (w, h), flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = bild[:, :, 3:4].astype(np.float32) / 255
    ziel *= 1 - a
    ziel += bild[:, :, :3].astype(np.float32) * a


class Kamera:
    def __init__(self, spez, W, H):
        self.s, self.W, self.H = spez or {}, W, H

    def matrix(self, p, tiefe, quell_b, quell_h, welt_box):
        """welt_box = (u0, v0, u1, v1) in Weltanteilen, wohin das Quellbild bei Zoom 1 gehört."""
        z = float(_wert(self.s.get("zoom", 1.0), p))
        c = np.array(_wert(self.s.get("zentrum", [0.5, 0.5]), p), float)
        wackel = self.s.get("wackeln", 0)
        par = 0.35 + 0.65 * tiefe  # ferne Ebenen bewegen sich weniger
        zl = 1 + (z - 1) * par
        cl = 0.5 + (c - 0.5) * par
        if wackel:
            cl = cl + np.array([math.sin(p * 91.0), math.cos(p * 77.0)]) * 0.004 * wackel
        u0, v0, u1, v1 = welt_box
        sx = (u1 - u0) * self.W / quell_b * zl
        sy = (v1 - v0) * self.H / quell_h * zl
        bx = ((u0 - cl[0]) * zl + 0.5) * self.W
        by = ((v0 - cl[1]) * zl + 0.5) * self.H
        return np.float32([[sx, 0, bx], [0, sy, by]])


def _umfaerben(rgba, liste):
    rgba = rgba.copy()
    hsv = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2HSV).astype(np.int32)
    h, w = rgba.shape[:2]
    for u in liste:
        x0, y0, x1, y1 = [int(v * s) for v, s in zip(u.get("bereich", [0, 0, 1, 1]), (w, h, w, h))]
        a, b = u["von_farbton"]  # OpenCV-Farbton 0..179
        m = np.zeros((h, w), bool)
        sub = hsv[y0:y1, x0:x1]
        m[y0:y1, x0:x1] = (sub[..., 0] >= a) & (sub[..., 0] <= b) & (sub[..., 1] > u.get("min_saettigung", 50))
        hsv[..., 0][m] = u["nach"]
        if "saettigung" in u:
            hsv[..., 1][m] = np.clip(hsv[..., 1][m] * u["saettigung"], 0, 255)
    rgba[:, :, :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    return rgba


def _flaechenschatten(rgba, liste):
    rgba = rgba.copy()
    h, w = rgba.shape[:2]
    for sch in liste:
        m = np.zeros((h, w), np.float32)
        cx, cy, rx, ry = sch["ellipse"]
        cv2.ellipse(m, (int(cx * w), int(cy * h)), (int(rx * w), int(ry * h)), sch.get("winkel", 0), 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), max(1, w * 0.004))[..., None] * sch.get("staerke", 0.7)
        farbe = np.array(sch.get("farbe", [38, 34, 48]), np.float32)
        rgba[:, :, :3] = (rgba[:, :, :3] * (1 - m) + farbe * m).astype(np.uint8)
    return rgba


def _folge_plan(fo, fps):
    """X-Sheet einer Zeichnungsfolge: Liste (Bildindex je Filmbild).
    "takte": [[index, filmbilder], ...] gibt den Plan direkt vor; sonst steht jede Zeichnung "auf" Filmbilder
    (2 = Zweier, 3 = Dreier), einzelne mit "halten": {"index": filmbilder} länger."""
    if fo.get("takte"):
        plan = [int(i) for i, k in fo["takte"] for _ in range(int(k))]
    else:
        auf = int(fo.get("auf", 2)); halten = {int(k): int(v) for k, v in fo.get("halten", {}).items()}
        plan = [i for i in range(fo["_anzahl"]) for _ in range(halten.get(i, auf))]
    return plan


_FLATTERN_CACHE = {}


def _flattern(b, t, fl, schluessel):
    """Laub und Gras flattern (Standard v2: Nebenbewegung als echte Ebenenbewegung, nicht unter der Messschwelle).
    Animiertes, örtlich verschiedenes Verschiebungsfeld (glattes Zufallsfeld + in Windrichtung laufende Böe),
    nur dort, wo die Maske greift: "gruen" = Gras-/Laubtöne (Farbton 35–110°, gesättigt; Holz, Fels und Himmel bleiben ruhig), "alle", oder [y0, y1] (Bildanteil).
    fl = {"staerke": px bezogen auf 1080 Bildhöhe, "mass": Größe der Laubbüschel in px, "takt": Schwingungen/s,
          "boe": Böen-Wellenlänge in Bildbreiten, "richtung": 1 (nach rechts) / -1, "maske": "gruen"}."""
    h, w = b.shape[:2]
    if schluessel not in _FLATTERN_CACHE:
        rng = np.random.default_rng(fl.get("saat", 3))
        mass = max(2.0, fl.get("mass", 18) * h / 1080)
        phase = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), mass)
        phase = (phase - phase.min()) / max(1e-6, phase.max() - phase.min()) * 2 * np.pi * 3
        phase2 = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), mass * 1.7)
        phase2 = (phase2 - phase2.min()) / max(1e-6, phase2.max() - phase2.min()) * 2 * np.pi * 3
        maske = fl.get("maske", "gruen")
        if maske == "gruen":
            hsv = cv2.cvtColor(b[:, :, :3], cv2.COLOR_RGB2HSV).astype(np.float32)
            hue = hsv[..., 0] * 2; sat = hsv[..., 1] / 255; val = hsv[..., 2] / 255
            m = ((hue > 35) & (hue < 110) & (sat > 0.18) & (val > 0.12)).astype(np.float32)
        elif isinstance(maske, (list, tuple)):
            m = np.zeros((h, w), np.float32); m[int(maske[0] * h):int(maske[1] * h)] = 1
        else:
            m = np.ones((h, w), np.float32)
        if b.shape[2] == 4:
            m *= (b[:, :, 3] > 20).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), max(1.5, mass * 0.4))
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        _FLATTERN_CACHE[schluessel] = (phase, phase2, m, xx, yy)
    phase, phase2, m, xx, yy = _FLATTERN_CACHE[schluessel]
    A = fl.get("staerke", 3.0) * h / 1080
    f = fl.get("takt", 1.3); r = fl.get("richtung", 1)
    boe = 0.6 + 0.4 * np.sin(2 * np.pi * (xx / (w * fl.get("boe", 0.7)) - r * 0.25 * t))   # durchlaufende Böe
    dx = A * boe * m * (np.sin(2 * np.pi * f * t + phase) * 0.8 + 0.6 * r)
    dy = A * 0.45 * boe * m * np.sin(2 * np.pi * f * 1.3 * t + phase2)
    return cv2.remap(b, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def _lichtrichtung(bild):
    """Lichtrichtung der Kulisse schätzen: Helligkeitsgefälle links/rechts und oben/unten (Einheitsvektor, zeigt ZUM Licht)."""
    g = bild.mean(2)
    h, w = g.shape
    dx = g[:, w // 2:].mean() - g[:, :w // 2].mean()
    dy = g[h // 2:, :].mean() - g[:h // 2, :].mean()
    v = np.array([dx, dy * 0.5], np.float32)
    n = float(np.hypot(*v))
    return (v / n) if n > 1.0 else np.array([0.0, -1.0], np.float32)


def _licht_angleichen(z, m, bild, ls):
    """Lichtangleichung einer Figur an die Kulisse (Standard v2: eine Bildsprache):
    Farbstich und Helligkeit der Umgebung teilweise übernehmen, dazu ein Licht-Schatten-Verlauf quer über die Figur
    aus der (geschätzten oder vorgegebenen) Lichtrichtung. ls = {"farbe": 0.18, "hell": 0.12, "verlauf": 0.12, "richtung": [x, y]}."""
    H, W = bild.shape[:2]
    hh, ww = z.shape[:2]
    ecken = np.array([[0, 0, 1], [ww, 0, 1], [0, hh, 1], [ww, hh, 1]], np.float32) @ np.asarray(m, np.float32).T
    x0, y0 = np.floor(ecken.min(0)).astype(int); x1, y1 = np.ceil(ecken.max(0)).astype(int)
    rx, ry = int((x1 - x0) * 0.6), int((y1 - y0) * 0.3)
    x0, y0, x1, y1 = max(0, x0 - rx), max(0, y0 - ry), min(W, x1 + rx), min(H, y1 + ry)
    if x1 - x0 < 4 or y1 - y0 < 4:
        return z
    umg = bild[y0:y1, x0:x1].reshape(-1, 3).mean(0) + 1e-3
    a = z[:, :, 3:4].astype(np.float32) / 255
    rgb = z[:, :, :3].astype(np.float32)
    fig = (rgb * a).reshape(-1, 3).sum(0) / max(1.0, float(a.sum())) + 1e-3
    k_f, k_h, k_v = ls.get("farbe", 0.18), ls.get("hell", 0.12), ls.get("verlauf", 0.12)
    stich_u = umg / umg.mean()
    faktor = stich_u ** k_f                                               # Farbstich der Umgebung (relativ zu Grau) übernehmen, Eigenfarbe bleibt
    faktor *= np.clip((umg.mean() / fig.mean()) ** k_h, 0.75, 1.25)      # Helligkeit annähern (begrenzt)
    rgb = rgb * faktor[None, None, :]
    rich = np.asarray(ls.get("richtung") or _lichtrichtung(bild), np.float32)
    rich = rich / max(1e-6, float(np.hypot(*rich)))
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    proj = ((xx / ww - 0.5) * rich[0] + (yy / hh - 0.5) * rich[1])     # -0,5 (vom Licht weg) … +0,5 (zum Licht)
    rgb = rgb * (1 + k_v * 2 * proj)[..., None]
    aus = z.copy(); aus[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    return aus


class Figur:
    def __init__(self, spez, H):
        self.s = spez
        if spez.get("folge"):  # gezeichnete Bildfolge (Schlüsselposen + Zwischenbilder) statt eines Einzelbildes
            fo = spez["folge"]
            liste = fo["bilder"]
            if isinstance(liste, str):
                import glob as _glob
                liste = sorted(_glob.glob(liste))
            assert liste, f"Folge ohne Bilder: {fo['bilder']}"
            fo["_anzahl"] = len(liste)
            self.plan = _folge_plan(fo, spez.get("_fps", 24))
            self.folge_start = int(round(fo.get("start", 0.0) * spez.get("_fps", 24)))
            unter = dict(spez); unter.pop("folge"); unter.setdefault("atmen", 0)
            self.folge = []
            for pfad_i in liste:
                unter["bild"] = pfad_i
                f = Figur(unter, H)
                self.folge.append(f.bild)
            hmax = max(b.shape[0] for b in self.folge); wmax = max(b.shape[1] for b in self.folge)
            # gemeinsame Leinwand: unten mittig ausrichten (Bodenlinie = Unterkante der Zeichnung)
            gl = []
            for b in self.folge:
                dy, dx = hmax - b.shape[0], wmax - b.shape[1]
                gl.append(cv2.copyMakeBorder(b, dy, 0, dx // 2, dx - dx // 2, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)))
            self.folge = gl
            self.bild = gl[0]
            self.s = dict(spez, atmen=spez.get("atmen", 0))
            self.rig = None; self.cache = {}; self.nr = 0
            self.fuss = [self._fusspunkt(b) for b in gl]
            return
        roh = _lade(spez["bild"], spez)
        if spez.get("ausschnitt"):  # Teil der Figur (Hand, Augen) für Nahaufnahmen; Hochrechnen mit Lanczos und Nachschärfen
            x0, y0, x1, y1 = spez["ausschnitt"]
            hh, ww = roh.shape[:2]
            roh = roh[int(y0 * hh):int(y1 * hh), int(x0 * ww):int(x1 * ww)].copy()
            if spez.get("ausschnitt_rand_weich", True):  # Bildränder des Ausschnitts weich auslaufen lassen, wo Inhalt anstößt
                r = max(2, int(min(roh.shape[:2]) * 0.04))
                yy, xx = np.mgrid[0:roh.shape[0], 0:roh.shape[1]].astype(np.float32)
                f = np.clip(np.minimum.reduce([xx, yy, roh.shape[1] - 1 - xx, roh.shape[0] - 1 - yy]) / r, 0, 1)
                roh[:, :, 3] = (roh[:, :, 3] * f).astype(np.uint8)
            fak = spez.get("hochrechnen", 3)
            roh = cv2.resize(roh, None, fx=fak, fy=fak, interpolation=cv2.INTER_LANCZOS4)
            weich = cv2.GaussianBlur(roh[:, :, :3], (0, 0), 1.2)
            roh[:, :, :3] = cv2.addWeighted(roh[:, :, :3], 1.6, weich, -0.6, 0)
        if spez.get("ausblenden"):  # Requisiten aus der Figur nehmen (z. B. Calis Schleuder): Rechtecke [x0,y0,x1,y1] transparent
            hh, ww = roh.shape[:2]
            roh = roh.copy()
            for x0, y0, x1, y1 in spez["ausblenden"]:
                roh[int(y0 * hh):int(y1 * hh), int(x0 * ww):int(x1 * ww), 3] = 0
            roh = farbe_ausbluten(roh)
        if spez.get("umfaerben"):  # Farbton in einem Bereich ändern, z. B. Pips Trank Lila -> Orange (Serienregel)
            roh = _umfaerben(roh, spez["umfaerben"])
        if spez.get("flaechenschatten"):  # flache Schattenfläche (eine Stufe), z. B. Kapuzenschatten über Mund und Nase
            roh = _flaechenschatten(roh, spez["flaechenschatten"])
        if spez.get("spiegeln"):
            roh = roh[:, ::-1].copy()
        variante = spez.get("variante", "normal")
        if variante == "rueck":
            roh = figuren.rueckansicht(roh, spez.get("stoff_bereich"))
        if spez.get("cel", True) and variante not in ("silhouette", "silhouette_muster"):
            roh = np.dstack([stil.cel(roh[:, :, :3], spez.get("farben", 14)), roh[:, :, 3]])
        if variante == "silhouette":
            roh = figuren.silhouette(roh, licht_von=tuple(spez.get("licht_von", (1, -0.3))))
        if variante == "silhouette_muster":
            roh = figuren.silhouette_muster(roh, licht=tuple(spez.get("licht_von", (-1, -0.5))), saum_aus_unten=spez.get("saum_aus_unten", 0.0))
        # Arbeitsgröße: so groß wie auf dem Bild maximal nötig (spart Rechenzeit)
        ziel_h = int(H * spez.get("hoehe", 0.6) * max(1.0, spez.get("max_zoom", 1.4)))
        f = min(1.0, ziel_h / roh.shape[0])
        self.bild = cv2.resize(roh, (int(roh.shape[1] * f), int(roh.shape[0] * f)), interpolation=cv2.INTER_AREA)
        if spez.get("pendel"):  # Rand, damit beim Drehen nichts abgeschnitten wird
            r = int(max(self.bild.shape[:2]) * 0.15)
            self.bild = cv2.copyMakeBorder(self.bild, r, r, r, r, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
            self.pendel_rand = r
        self.rig = figuren.lade_rig(spez.get("rig"))
        self.cache = {}

    @staticmethod
    def _fusspunkt(b):
        """(x-Mitte, Breite, Abstand zur Unterkante) der untersten deckenden Pixel, je als Anteil der Zeichnung."""
        a = b[:, :, 3] > 128
        zeilen = np.flatnonzero(a.any(1))
        if not len(zeilen):
            return (0.5, 0.4, 0.0)
        unten = zeilen[-1]; band = a[max(0, unten - int(0.06 * b.shape[0])):unten + 1].any(0)
        sp = np.flatnonzero(band)
        return ((sp[0] + sp[-1]) / 2 / b.shape[1], (sp[-1] - sp[0] + 1) / b.shape[1], (b.shape[0] - 1 - unten) / b.shape[0])

    def folge_index(self, nr):
        k = nr - self.folge_start
        if k < 0:
            return self.plan[0] if self.plan else 0
        if self.s["folge"].get("schleife"):
            return self.plan[k % len(self.plan)]
        return self.plan[min(k, len(self.plan) - 1)]

    def zeichnung(self, t):
        if getattr(self, "folge", None) is not None:
            i = self.folge_index(self.nr)
            if ("f", i, t) in self.cache:
                return self.cache[("f", i, t)]
            img = self.folge[i]
            s = self.s
            if s.get("atmen", 0):
                img = figuren.atmen(img, t, s["atmen"])
            if s.get("wind", 0):
                img = figuren.wind(img, t, s["wind"], s.get("wind_richtung", 1), s.get("wind_ab", 0.45), s.get("wind_achse", "unten"), s.get("wind_bereiche"))
            self.cache = {("f", i, t): img}
            return img
        if t in self.cache:
            return self.cache[t]
        s, img = self.s, self.bild
        posen = s.get("posen", [])
        if posen and self.rig:
            vor = max([k for k in posen if k["t"] <= t] or [posen[0]], key=lambda k: k["t"])
            nach = min([k for k in posen if k["t"] >= t] or [posen[-1]], key=lambda k: k["t"])
            q = 0 if nach["t"] == vor["t"] else _weich((t - vor["t"]) / (nach["t"] - vor["t"]))
            pose = {n: [(1 - q) * vor["pose"].get(n, [0, 0])[i] + q * nach["pose"].get(n, [0, 0])[i] for i in (0, 1)]
                    for n in set(vor["pose"]) | set(nach["pose"])}
            img = figuren.pose_anwenden(img, self.rig, pose)
        if s.get("lider"):  # Augen verengen: Band um die Augenlinie senkrecht stauchen (Lider senken sich)
            ld = s["lider"]
            q = _weich((t - ld.get("von", 0.5)) / max(0.01, ld.get("bis", 1.5) - ld.get("von", 0.5)))
            img = figuren.lider(img, ld["y"], ld.get("hoehe", 0.08), ld.get("zu", 0.35) * q)
        if s.get("atmen", 1):
            img = figuren.atmen(img, t, s.get("atmen", 1))
        if s.get("wind", 0):
            img = figuren.wind(img, t, s["wind"], s.get("wind_richtung", 1), s.get("wind_ab", 0.45), s.get("wind_achse", "unten"), s.get("wind_bereiche"))
        if s.get("pendel"):
            pd = s["pendel"]
            h, w = img.shape[:2]
            r = self.pendel_rand
            px = r + pd.get("punkt", [0.5, 0.0])[0] * (w - 2 * r)
            py = r + pd.get("punkt", [0.5, 0.0])[1] * (h - 2 * r)
            if pd.get("schluessel"):  # Drehung nach Schlüsselbildern [[t, winkel], ...], dazwischen weich (z. B. Wurfarm)
                ks = pd["schluessel"]
                ang = ks[-1][1] if t >= ks[-1][0] else ks[0][1]
                for (t0, w0), (t1, w1) in zip(ks, ks[1:]):
                    if t0 <= t < t1:
                        u = (t - t0) / max(1e-6, t1 - t0); u = u * u * (3 - 2 * u)
                        ang = w0 + (w1 - w0) * u; break
            else:
                ang = pd.get("mitte", 0.0) + pd.get("winkel", 6.0) * math.sin(2 * math.pi * t / pd.get("periode", 2.4))
            img = cv2.warpAffine(img, cv2.getRotationMatrix2D((px, py), ang, 1.0), (w, h), flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        self.cache = {t: img}
        return img

    def weg_pos(self, t):
        """"weg": [{"t": s, "pos": [x, y]}, ...] – Schlüsselpunkte; dazwischen weich (Bogen über "bogen": Höhe)."""
        w = self.s["weg"]
        if t <= w[0]["t"]:
            return w[0]["pos"]
        for a, b in zip(w, w[1:]):
            if a["t"] <= t <= b["t"]:
                q = (t - a["t"]) / max(1e-6, b["t"] - a["t"])
                q = q if b.get("linear") else _weich(q)
                x = a["pos"][0] + (b["pos"][0] - a["pos"][0]) * q
                y = a["pos"][1] + (b["pos"][1] - a["pos"][1]) * q - b.get("bogen", 0) * 4 * q * (1 - q)
                return [x, y]
        return w[-1]["pos"]

    def welt_box(self, W, H, p, t=None):
        h_anteil = self.s.get("hoehe", 0.6)
        sk = self.s.get("skala")
        if sk:  # Größe über die Einstellung: hoehe × (von + (bis − von) · p^exponent), z. B. Büschel fliegt auf die Kamera zu
            h_anteil *= sk.get("von", 1.0) + (sk.get("bis", 1.0) - sk.get("von", 1.0)) * max(0.0, min(1.0, p)) ** sk.get("exponent", 1.0)
        pos = self.s.get("pos", [0.5, 0.95])
        if self.s.get("weg") and t is not None:
            x, y = self.weg_pos(t)
        else:
            x, y = _wert(pos, p) if isinstance(pos[0], (list, tuple)) else pos
        wp = self.s.get("wippen")
        if wp and t is not None and wp.get("von", 0) <= t <= wp.get("bis", 1e9):  # Auf und Ab im Schritttakt (Laufen/Hüpfen)
            y -= wp.get("hoehe", 0.015) * abs(math.sin(math.pi * wp.get("takt", 4) * (t - wp.get("von", 0))))
        bh, bw = self.bild.shape[:2]
        w_anteil = h_anteil * bw / bh * H / W
        if self.s.get("anker") == "mitte":  # pos ist die Bildmitte der Figur (z. B. skalierendes Objekt im Raum)
            y += h_anteil / 2
        return (x - w_anteil / 2, y - h_anteil, x + w_anteil / 2, y)


def _gegenlicht(img, e, p, nr):
    H, W = img.shape[:2]
    x, y = e.get("x", 0.7) * W, e.get("y", 0.3) * H
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(xx - x, yy - y) / max(W, H)
    flacker = 1 + 0.05 * math.sin(nr * 1.7)
    glanz = np.exp(-(r / 0.22) ** 2) * 120 * e.get("staerke", 1) * flacker
    farbe = np.array(e.get("farbe", [255, 214, 150]), np.float32) / 255
    img += glanz[..., None] * farbe


def _partikel(img, e, p, nr, dauer, fps):
    H, W = img.shape[:2]
    rng = np.random.default_rng(e.get("saat", 3))
    n = e.get("anzahl", 24)
    t = (nr // e.get("stufe", 2)) * e.get("stufe", 2) / fps
    start = rng.random((n, 2))
    tempo = 0.04 + rng.random(n) * 0.06
    farben = {"beeren": [(232, 100, 28), (200, 70, 20)], "blaetter": [(70, 110, 45), (232, 100, 28), (110, 140, 60)]}
    pal = farben.get(e.get("farbe", "blaetter"), farben["blaetter"])
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    if e.get("farbe") == "staub":  # feiner Staub in der Luft (Aufsicht, Staubboden): weiche Pünktchen ohne Kontur, langsam treibend
        ebene = np.zeros((H, W), np.float32)
        for i in range(n):
            x = (start[i, 0] + t * tempo[i] * 0.35 * e.get("wind", 1.0) + 0.01 * math.sin(t * 1.7 + i)) % 1.0
            y = (start[i, 1] + 0.012 * math.sin(t * 1.1 + i * 2.3)) % 1.0
            cv2.circle(ebene, (int(x * W), int(y * H)), max(1, int((2.5 + (i % 4)) * W / 1280)), 0.5 + 0.3 * ((i * 7) % 3) / 2, -1)
        ebene = cv2.GaussianBlur(ebene, (0, 0), 1.2 * W / 1280)[..., None]
        img[:] = img * (1 - ebene) + np.array([236, 214, 170], np.float32) * ebene
        return
    for i in range(n):
        x = (start[i, 0] + t * tempo[i] * e.get("wind", 1.0) + 0.02 * math.sin(t * 2 + i)) % 1.1 - 0.05
        y = (start[i, 1] + t * tempo[i] * 0.8) % 1.1 - 0.05
        gr = (4 + (i % 3) * 2) * W / 1280
        dreh = math.sin(t * 3 + i) * gr
        f = pal[i % len(pal)]
        d.ellipse([x * W - gr, y * H - abs(dreh) * 0.5 - 2, x * W + gr, y * H + abs(dreh) * 0.5 + 2],
                  fill=f, outline=(40, 30, 24), width=max(1, int(W / 900)))
    img[:] = np.array(pil, np.float32)


def _speedlines(img, e, nr):
    H, W = img.shape[:2]
    rng = np.random.default_rng(nr // 2)
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    cx, cy = e.get("x", 0.5) * W, e.get("y", 0.5) * H
    for _ in range(e.get("anzahl", 60)):
        a = rng.random() * 2 * math.pi
        r0 = (0.32 + rng.random() * 0.2) * max(W, H)
        d.line([cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * W, cy + math.sin(a) * W],
               fill=(255, 250, 235), width=int(1 + rng.random() * 4))
    img[:] = np.array(pil, np.float32)


def _untertitel(rgb, eintraege, t, W, H):
    aktiv = [u for u in eintraege if u["start"] <= t < u.get("ende", 1e9)]
    if not aktiv:
        return rgb
    pil = Image.fromarray(rgb)
    d = ImageDraw.Draw(pil)
    for u in aktiv[-1:]:
        # Serien-Standard: Inter SemiBold 46 px (bei 1080), Kontur 3 px, unten mittig, Off-Sätze kursiv
        font = ImageFont.truetype(UT_SCHRIFT_KURSIV if u.get("kursiv") else UT_SCHRIFT, int(round(H * 46 / 1080)))
        tw = d.textlength(u["text"], font=font)
        x, y = (W - tw) / 2, H * 0.88
        d.text((x, y), u["text"], font=font, fill=(255, 248, 232), stroke_width=max(2, int(round(H * 3 / 1080))), stroke_fill=(10, 8, 6))
    return np.array(pil)


def _leuchten(ziel, rgba, matrix, staerke):
    """Additive Ebene: Farbe * Alpha * staerke wird aufaddiert (Licht, kein Deckweiß)."""
    if staerke <= 0:
        return
    h, w = ziel.shape[:2]
    bild = cv2.warpAffine(rgba, matrix, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    ziel += bild[:, :, :3].astype(np.float32) * (bild[:, :, 3:4].astype(np.float32) / 255) * staerke


def _puls(sp, t):
    """{"basis": 0.2, "schwingen": 0.06, "zeit": 3.75, "spitze": 0.35, "abklingen": 0.55}: Grundleuchten + Aufflammen."""
    v = sp.get("basis", 0.2) + sp.get("schwingen", 0.0) * math.sin(t * 2.1)
    if "zeit" in sp and t >= sp["zeit"]:
        v += sp.get("spitze", 0.35) * math.exp(-(t - sp["zeit"]) / sp.get("abklingen", 0.55))
    return max(0.0, v)


def _glitzer(img, e, nr, stufe, fps):
    """Vierzackige Glanzsterne, je einer pro Zeit, gezeichnet auf Zweien: {"zeiten": [...], "punkte": [[x,y],...]}."""
    t = (nr // stufe) * stufe / fps
    H, W = img.shape[:2]
    leben = e.get("dauer", 0.42)
    pil = None
    for i, z in enumerate(e.get("zeiten", [])):
        a = t - z
        if not (0 <= a <= leben):
            continue
        s = math.sin(math.pi * a / leben)
        x, y = e["punkte"][i % len(e["punkte"])]
        R = e.get("groesse", 0.03) * W * s
        if pil is None:
            pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
            d = ImageDraw.Draw(pil)
        pts = []
        for k in range(8):
            ang = k / 8 * 2 * math.pi
            rr = R if k % 2 == 0 else R * 0.14
            pts.append((x * W + math.cos(ang) * rr, y * H + math.sin(ang) * rr))
        d.polygon(pts, fill=(255, 251, 230), outline=(160, 90, 30))
    if pil is not None:
        img[:] = np.array(pil, np.float32)


def _schrift_effekt(img, e, nr, stufe, fps):
    """Titelschrift: {"text", "x", "y", "groesse" (Anteil Bildhöhe), "farbe", "kontur", "von", "bis", "einblenden"}"""
    t = (nr // stufe) * stufe / fps
    a = 1.0
    if e.get("einblenden"):
        a = min(1.0, max(0.0, (t - e.get("von", 0)) / e["einblenden"]))
    if a <= 0:
        return
    H, W = img.shape[:2]
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    ebene = Image.new("RGBA", pil.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ebene)
    font = ImageFont.truetype(e.get("schrift", SCHRIFT), int(H * e.get("groesse", 0.16)))
    tw = d.textlength(e["text"], font=font)
    x, y = e.get("x", 0.5) * W - tw / 2, e.get("y", 0.4) * H
    farbe = tuple(e.get("farbe", [255, 160, 60])) + (int(255 * a),)
    kontur = tuple(e.get("kontur", [40, 20, 10])) + (int(255 * a),)
    d.text((x, y), e["text"], font=font, fill=farbe, stroke_width=int(H * e.get("konturbreite", 0.012)), stroke_fill=kontur)
    pil = Image.alpha_composite(pil.convert("RGBA"), ebene).convert("RGB")
    img[:] = np.array(pil, np.float32)


def _zeichnung(img, e, nr, stufe, fps):
    """Linie, die gezeichnet wird: {"punkte": [[x,y],...], "von", "bis", "farbe", "breite", "stock": true}
    Der Anteil wächst von "von" bis "bis" (auf der Stufe). Mit "stock" zeichnet eine Stockspitze die Linie."""
    t = (nr // stufe) * stufe / fps
    q = min(1.0, max(0.0, (t - e.get("von", 0)) / max(0.01, e.get("bis", 1) - e.get("von", 0))))
    if q <= 0 and not e.get("immer_sichtbar"):
        return
    H, W = img.shape[:2]
    pts = np.array(e["punkte"], np.float32) * [W, H]
    seg = np.hypot(*np.diff(pts, axis=0).T)
    ziel = seg.sum() * q
    weg = [pts[0]]
    for i, l in enumerate(seg):
        if ziel >= l:
            weg.append(pts[i + 1]); ziel -= l
        else:
            weg.append(pts[i] + (pts[i + 1] - pts[i]) * (ziel / max(l, 1e-6))); break
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    b = int(e.get("breite", 0.006) * H)
    if len(weg) > 1:
        d.line([tuple(p) for p in weg], fill=tuple(e.get("farbe", [92, 66, 44])), width=b, joint="curve")
        if e.get("pfeil") and q >= 1:
            a, z = np.array(weg[-2]), np.array(weg[-1]); r = (z - a) / (np.hypot(*(z - a)) + 1e-6); n = np.array([-r[1], r[0]])
            k = b * 4
            d.polygon([tuple(z), tuple(z - r * k + n * k * 0.6), tuple(z - r * k - n * k * 0.6)], fill=tuple(e.get("farbe", [92, 66, 44])))
    if e.get("stock") and 0 < q < 1:
        z = weg[-1]
        d.line([tuple(z), (z[0] + W * 0.12, z[1] - H * 0.55)], fill=(110, 78, 46), width=int(H * 0.018))
        d.line([tuple(z), (z[0] + W * 0.12, z[1] - H * 0.55)], fill=(60, 40, 26), width=max(1, int(H * 0.004)))
    img[:] = np.array(pil, np.float32)


def _blitzstrahl(img, e, nr, stufe, fps):
    """{"zeiten": [s,...], "x": 0.5, "von_y": 0.0, "bis_y": 0.6, "saat": 1, "kern": 8}
    Blitz vom Himmel bis zum Einschlag (bis_y): weißer Kern ("kern" px bei 1080), hellblaues Glühen,
    beim Einschlag 1 Bild Weißblitz über das ganze Bild, danach 3 Bilder Nachglühen (auf Einsen)."""
    H, W = img.shape[:2]
    for i, z in enumerate(e.get("zeiten", [])):
        f = nr - int(round(z * fps))
        if not 0 <= f <= 3:
            continue
        rng = np.random.default_rng(e.get("saat", 1) + i)
        x, y = e.get("x", 0.5) * W, e.get("von_y", 0.0) * H
        ende = e.get("bis_y", 0.6) * H
        pts = [(x, y)]
        while y < ende:
            y += rng.uniform(0.04, 0.09) * H; x += rng.uniform(-0.04, 0.04) * W; pts.append((x, min(y, ende)))
        x_ende = e.get("x_ende")
        if x_ende is not None:  # Einschlagspunkt genau setzen
            dx = x_ende * W - pts[-1][0]
            pts = [(px + dx * k / (len(pts) - 1), py) for k, (px, py) in enumerate(pts)]
        staerke = 1.0 if f <= 1 else (0.55 if f == 2 else 0.25)
        kern = max(2, int(e.get("kern", 8) * H / 1080))
        glut = np.zeros((H, W), np.uint8)
        cv2.polylines(glut, [np.array(pts, np.int32)], False, 255, kern * 5, cv2.LINE_AA)
        glut = cv2.GaussianBlur(glut.astype(np.float32) / 255, (0, 0), kern * 3)
        img += glut[..., None] * np.array([150, 200, 255], np.float32) * staerke
        k = np.zeros((H, W), np.uint8)
        cv2.polylines(k, [np.array(pts, np.int32)], False, 255, kern, cv2.LINE_AA)
        a = k.astype(np.float32)[..., None] / 255 * staerke
        img[:] = img * (1 - a) + 255 * a
        if f == 0:  # ein Bild Weißblitz
            img[:] = img * 0.25 + 255 * 0.75


def _impact(rgb, k, e):
    """Impact-Frame (Anime-Schockbild) auf dem fertigen Bild, k = Bild seit dem Treffer.
    k=0: Negativ in harter Zweitonfläche (helle Tusche auf tiefem Violett) mit Strahlen vom Trefferpunkt;
    k=1: Rot-Schwarz-Zweiton mit Strahlen; k=2: Weißblitz über dem Originalbild (klingt ab)."""
    H, W = rgb.shape[:2]
    if k >= 2:
        a = max(0.0, 0.75 - 0.3 * (k - 2))
        return (rgb.astype(np.float32) * (1 - a) + 255 * a).astype(np.uint8)
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), e.get("glatt", 2.0))  # bei feinem Muster (Gras in der Totale) stärker glätten
    schwelle = float(np.percentile(g, e.get("schwelle", 55)))
    t = np.clip((g - schwelle) / 18.0 + 0.5, 0, 1)                      # harter, kantenweicher Zweiton
    kanten = cv2.Canny(g.astype(np.uint8), 40, 110).astype(np.float32) / 255 * (1.0 if e.get("kanten", True) else 0.0)
    kanten = cv2.dilate(kanten, np.ones((2, 2), np.uint8))
    cx, cy = int(e.get("x", 0.5) * W), int(e.get("y", 0.5) * H)
    strahl = np.zeros((H, W), np.float32)
    rng = np.random.default_rng(int(e.get("saat", 7)) + k)
    for w in np.linspace(0, 2 * np.pi, int(e.get("strahlen", 34)), endpoint=False) + rng.uniform(0, 0.15, int(e.get("strahlen", 34))):
        b = rng.uniform(0.006, 0.02)
        r0 = rng.uniform(0.12, 0.3) * H; r1 = 2.2 * max(W, H)
        pts = np.array([[cx + np.cos(w - b) * r0, cy + np.sin(w - b) * r0], [cx + np.cos(w) * r1, cy + np.sin(w) * r1],
                        [cx + np.cos(w + b) * r0, cy + np.sin(w + b) * r0]], np.int32)
        cv2.fillConvexPoly(strahl, pts, 1.0)
    if e.get("fokus"):  # Totale: nur die Umgebung des Treffers im Zweiton, außen ruhige Grundfläche
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.hypot(xx - cx, yy - cy) / (e["fokus"] * H)
        nah = np.clip(1.6 - r, 0, 1)[...]
        t = t * nah + (1.0 if k == 0 else 0.0) * (1 - nah)
        kanten = kanten * nah
    if k == 0:  # Negativ: Dunkles und Konturen werden helle Tusche auf tiefem Violett, Strahlen hell
        hell, dunkel = np.array([250, 244, 228], np.float32), np.array([28, 14, 52], np.float32)
        m = np.maximum.reduce([1 - t, kanten, strahl * 0.85])
    else:       # Rot auf Schwarz: Helles wird rot, Konturen schwarz, Strahlen rot
        hell, dunkel = np.array([214, 34, 30], np.float32), np.array([12, 6, 8], np.float32)
        m = np.maximum(np.where(kanten > 0, 0.0, t), strahl)
    aus = dunkel[None, None, :] * (1 - m[..., None]) + hell[None, None, :] * m[..., None]
    return np.clip(aus, 0, 255).astype(np.uint8)


def _effekte(bild, liste, p, nr, stufe, dauer, fps):
    for e in liste:
        if e["art"] == "impact":  # wird am fertigen Bild angewandt (siehe rendern)
            continue
        if not (e.get("von", 0) <= nr / fps <= e.get("bis", 1e9)) and not (e["art"] == "zeichnung" and nr / fps > e.get("bis", 1e9)):
            continue  # Zeichnungen bleiben nach "bis" stehen (fertig gezogen)
        if e["art"] == "gegenlicht":
            _gegenlicht(bild, e, p, nr // stufe)
        elif e["art"] == "partikel":
            _partikel(bild, e, p, nr, dauer, fps)
        elif e["art"] == "speedlines":
            _speedlines(bild, e, nr)
        elif e["art"] == "zeichnung":
            _zeichnung(bild, e, nr, stufe, fps)
        elif e["art"] == "blitzstrahl":
            _blitzstrahl(bild, e, nr, stufe, fps)
        elif e["art"] == "schrift":
            _schrift_effekt(bild, e, nr, stufe, fps)
        elif e["art"] == "glitzer":
            _glitzer(bild, e, nr, stufe, fps)
        elif e["art"] == "blitz":
            bild += 255 * max(0.0, 1 - abs(nr / fps - e.get("zeit", 0)) * 8)
        else:  # alle übrigen Arten aus effekte_kampf.py (Explosion, Druckwelle, Leuchtspur, Fiederblätter, Titel, Looks …)
            from . import effekte_kampf
            effekte_kampf.anwenden(bild, e, nr, stufe, dauer, fps)


class _ClipLeser:
    """Liest Bilder eines fertigen Clips (z. B. Bild-zu-Video) bildgenau, skaliert auf die Szenengröße.
    Fortlaufendes Lesen über eine Pipe; bei Sprüngen (Vorschau) wird neu geöffnet."""
    def __init__(self, pfad, W, H, fps):
        self.pfad, self.W, self.H, self.fps = pfad, W, H, fps
        self.proc, self.pos, self.letztes = None, 0, None

    def _oeffnen(self, ab):
        if self.proc:
            self.proc.kill()
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ab / self.fps:.6f}", "-i", self.pfad,
                                      "-vf", f"scale={self.W}:{self.H}:flags=lanczos,fps={self.fps}", "-f", "rawvideo",
                                      "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.pos = ab

    def bild(self, nr):
        if self.proc is None or nr < self.pos or nr > self.pos + 48:
            self._oeffnen(nr)
        n = self.W * self.H * 3
        while self.pos <= nr:
            roh = self.proc.stdout.read(n)
            if len(roh) < n:  # Clip zu Ende: letztes Bild halten
                break
            self.letztes = np.frombuffer(roh, np.uint8).reshape(self.H, self.W, 3); self.pos += 1
        return self.letztes


def rendern(spez_pfad, ausgabe, vorschau_bilder=None, nur_zeiten=None):
    basis = os.path.dirname(os.path.abspath(spez_pfad))
    with open(spez_pfad, encoding="utf8") as f:
        s = json.load(f)

    def pfad(p):
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(basis, p))

    W, H = s.get("groesse", [1280, 720])
    fps, dauer, stufe = s.get("fps", 24), s["dauer"], s.get("stufe", 2)
    kamera = Kamera(s.get("kamera"), W, H)
    ebenen = []
    for e in s.get("ebenen", []):
        bild = _lade(pfad(e["bild"]), e)
        if e.get("malerei", True):
            bild = np.dstack([stil.hintergrund_malerei(bild[:, :, :3], e.get("malerei_staerke", 1.0)), bild[:, :, 3]])
        if e.get("lichter_max"):  # Aufhellung mit weichem Knie: Lichter höchstens lichter_max, Konturen bleiben
            lm = float(e["lichter_max"]); knie = lm - 45
            v = bild[:, :, :3].astype(np.float32)
            if "helligkeit" in e or "toenung" in e:
                v = v * np.array(e.get("toenung", [1, 1, 1]), np.float32) * e.get("helligkeit", 1.0)
            mx = v.max(-1, keepdims=True)  # farbtonerhaltend: nach dem hellsten Kanal skalieren (kein Gelbstich)
            neu = np.where(mx > knie, knie + (lm - knie) * np.tanh((mx - knie) / (lm - knie)), mx)
            v = v * (neu / np.maximum(mx, 1e-3))
            bild = np.dstack([np.clip(v, 0, 255).astype(np.uint8), bild[:, :, 3]])
        elif "helligkeit" in e or "toenung" in e:  # z. B. Felsen im Gegenlicht abdunkeln, dunkle Ausschnitte aufhellen
            f = np.array(e.get("toenung", [1, 1, 1]), np.float32) * e.get("helligkeit", 1.0)
            bild = np.dstack([np.clip(bild[:, :, :3].astype(np.float32) * f, 0, 255).astype(np.uint8), bild[:, :, 3]])
        if e.get("unschaerfe"):  # Tiefenunschärfe für Hintergründe hinter Nahaufnahmen (Sigma in Pixeln des Bildes)
            sg = float(e["unschaerfe"])
            rgb_u = cv2.GaussianBlur(bild[:, :, :3].astype(np.float32) * (bild[:, :, 3:4] / 255.0), (0, 0), sg)
            a_u = cv2.GaussianBlur(bild[:, :, 3].astype(np.float32) / 255.0, (0, 0), sg)
            bild = np.dstack([np.clip(rgb_u / np.maximum(a_u[..., None], 1e-3), 0, 255), np.clip(a_u * 255, 0, 255)]).astype(np.uint8)
        rand = e.get("rand", 0.08)
        ih, iw = bild.shape[:2]
        ws = max((1 + rand) * W / iw, (1 + rand) * H / ih)  # "cover" mit Rand für Parallaxe
        bw, bh = iw * ws / W, ih * ws / H
        box = e.get("box", (0.5 - bw / 2 + e.get("versatz", [0, 0])[0], 0.5 - bh / 2 + e.get("versatz", [0, 0])[1],
                            0.5 + bw / 2 + e.get("versatz", [0, 0])[0], 0.5 + bh / 2 + e.get("versatz", [0, 0])[1]))
        ebenen.append((e, bild, box))
    figs = []
    for fsp in s.get("figuren", []):
        if fsp.get("folge"):
            fo = dict(fsp["folge"])
            fo["bilder"] = pfad(fo["bilder"]) if isinstance(fo["bilder"], str) else [pfad(b) for b in fo["bilder"]]
            fsp = dict(fsp, folge=fo, bild=fo["bilder"] if isinstance(fo["bilder"], str) else fo["bilder"][0], _fps=fps)
        fsp = dict(fsp, bild=pfad(fsp["bild"]), rig=pfad(fsp["rig"]) if fsp.get("rig") else None)
        figs.append(Figur(fsp, H))
    nach = s.get("nachbearbeitung", {})
    os.makedirs(os.path.dirname(os.path.abspath(ausgabe)) or ".", exist_ok=True)
    stumm = ausgabe + ".stumm.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                           "-crf", "17", stumm], stdin=subprocess.PIPE)
    gesamt = int(round(dauer * fps))
    vorschau = set(vorschau_bilder or [0, gesamt // 2, gesamt - 1])
    nummern = range(gesamt)
    if nur_zeiten:  # Vorschau: nur diese Zeitpunkte als PNG, kein Video
        nummern = [min(gesamt - 1, int(round(z * fps))) for z in nur_zeiten]
        vorschau = set(nummern)
        ff.stdin.close(); ff.wait()
        ff = None
    clip = _ClipLeser(pfad(s["clip"]), W, H, fps) if s.get("clip") else None  # fertiger Clip als Bild (Bild-zu-Video)
    for nr in nummern:
        p = nr / max(1, gesamt - 1)
        t_zeichnung = (nr // stufe) * stufe / fps  # Folie wechselt nur alle `stufe` Bilder
        bild = np.zeros((H, W, 3), np.float32)
        objekte = [(e.get("tiefe", 0.5), "ebene", (e, b, box)) for e, b, box in ebenen]
        if clip is not None:  # Clip-Einstellung: das Bild kommt fertig aus dem Clip; Untertitel, Effekte, Blende wie gewohnt
            bild = clip.bild(nr).astype(np.float32); objekte = []
        objekte += [(f.s.get("tiefe", 0.7), "figur", f) for f in figs]
        objekte.sort(key=lambda o: o[0])
        hinter_fertig = False
        korn_maske = None
        for tiefe, art, obj in objekte:
            if art == "figur" and not hinter_fertig:  # Effekte hinter den Figuren (z. B. Gegenlicht)
                _effekte(bild, [e for e in s.get("effekte", []) if e.get("hinter_figuren")], p, nr, stufe, dauer, fps)
                hinter_fertig = True
            if art == "ebene":
                e, b, box = obj
                if e.get("flattern"):  # Laub/Gras flattern örtlich (auf der Stufe)
                    b = _flattern(b, t_zeichnung, e["flattern"], (id(b), e["bild"]))
                if e.get("wind"):  # schaukelnde Zweige, Gras: auf Zweien wie die Figuren
                    b = figuren.wind(b, t_zeichnung, e["wind"], e.get("wind_richtung", 1), e.get("wind_ab", 0.0), e.get("wind_achse", "unten"))
                m = kamera.matrix(p, tiefe, b.shape[1], b.shape[0], box)
                if e.get("freilegen"):  # zweite Kulisse nur innerhalb eines wachsenden Kreises (z. B. flachgedrücktes Gras hinter der Druckwelle)
                    fl = e["freilegen"]
                    ks = fl["radius"]  # [[t, r], ...], r als Anteil der Bildhöhe
                    tt = nr / fps
                    r = ks[-1][1] if tt >= ks[-1][0] else (ks[0][1] if tt <= ks[0][0] else next(
                        r0 + (r1 - r0) * (tt - t0) / max(1e-6, t1 - t0) for (t0, r0), (t1, r1) in zip(ks, ks[1:]) if t0 <= tt <= t1))
                    if r > 0:  # Kreis im Bildraum der Ebene (läuft mit Kamera und Parallax mit); mitte/radius als Anteil der Ebene
                        ih, iw = b.shape[:2]
                        kreis = np.zeros((ih, iw), np.float32)
                        cv2.circle(kreis, (int(fl.get("mitte", [0.5, 0.5])[0] * iw), int(fl.get("mitte", [0.5, 0.5])[1] * ih)), int(r * ih), 1.0, -1)
                        kreis = cv2.GaussianBlur(kreis, (0, 0), max(1.0, fl.get("rand", 0.02) * ih))
                        kreis = cv2.warpAffine(kreis, m, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
                        lag = cv2.warpAffine(b, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
                        a = lag[:, :, 3].astype(np.float32) / 255 * kreis
                        bild[:] = bild * (1 - a[..., None]) + lag[:, :, :3].astype(np.float32) * a[..., None]
                    continue
                if e.get("puls"):  # additive Leuchtebene (z. B. Beeren im Gegenlicht), auf Zweien
                    _leuchten(bild, b, m, _puls(e["puls"], t_zeichnung))
                else:
                    _ueber(bild, b, m)
            else:
                if obj.s.get("sichtbar") and not (obj.s["sichtbar"][0] <= t_zeichnung < obj.s["sichtbar"][1]):
                    continue  # Figur nur in diesem Zeitfenster (z. B. Wechsel der Blickrichtung beim Landen)
                obj.nr = nr  # Zeichnungsfolgen wechseln bildgenau nach ihrem X-Sheet
                z = obj.zeichnung(round(t_zeichnung, 4))
                if obj.s.get("ausblenden_zeit"):  # Figur über [t0, t1] ausblenden (z. B. letzte Explosionszeichnung)
                    a0, a1 = obj.s["ausblenden_zeit"]; tt = nr / fps
                    if tt >= a1:
                        continue
                    if tt > a0:
                        z = z.copy(); z[:, :, 3] = (z[:, :, 3] * (1 - (tt - a0) / max(1e-6, a1 - a0))).astype(np.uint8)
                p_folie = min(1.0, (t_zeichnung * fps) / max(1, gesamt - 1))  # Figurenwege auf der Stufe (12 Bilder/s)
                m = kamera.matrix(p, tiefe, z.shape[1], z.shape[0], obj.welt_box(W, H, p_folie, t_zeichnung))
                if obj.s.get("smear") == "streck" and obj.s.get("weg"):  # gestreckte Smear-Form: bei schneller Bewegung länger und schmaler
                    alt = obj.welt_box(W, H, p_folie, max(0.0, t_zeichnung - stufe / fps))
                    neu = obj.welt_box(W, H, p_folie, t_zeichnung)
                    v = abs(alt[0] - neu[0]) + abs(alt[1] - neu[1])
                    if v > 0.015:
                        sy = 1 + min(0.7, v * 5); sx = 1 / math.sqrt(sy)
                        hh, ww = z.shape[:2]
                        z = cv2.resize(z, (max(1, int(ww * sx)), max(1, int(hh * sy))), interpolation=cv2.INTER_LINEAR)
                        versatz = np.array([[1, 0, -(z.shape[1] - ww) / 2], [0, 1, -(z.shape[0] - hh) / 2], [0, 0, 1]], np.float32)
                        m = (np.vstack([m, [0, 0, 1]]) @ versatz)[:2]
                elif obj.s.get("smear") and obj.s.get("weg"):  # Smear: zwei blasse Nachbilder entlang des Weges (schnelle Bewegung)
                    for k, alpha in ((2, 0.22), (1, 0.4)):
                        tv = max(0.0, t_zeichnung - k * stufe / fps)
                        alt = obj.welt_box(W, H, p_folie, tv)
                        neu = obj.welt_box(W, H, p_folie, t_zeichnung)
                        if abs(alt[0] - neu[0]) + abs(alt[1] - neu[1]) > 0.02:
                            zz = z.copy(); zz[:, :, 3] = (zz[:, :, 3] * alpha).astype(np.uint8)
                            _ueber(bild, zz, kamera.matrix(p, tiefe, z.shape[1], z.shape[0], alt))
                if obj.s.get("additiv"):  # Leuchtfigur (z. B. Iris-Glanz): Licht wird aufaddiert, optional mit "puls"
                    st = _puls(obj.s["puls"], t_zeichnung) if obj.s.get("puls") else obj.s.get("staerke", 1.0)
                    if obj.s.get("flackern"):  # Glimmen: Stärke springt auf der Stufe (z. B. Zündschnur)
                        st *= 0.55 + 0.45 * ((math.sin(int(t_zeichnung * fps / stufe) * 12.9898) * 43758.5453) % 1.0)
                    _leuchten(bild, z, m, st)
                    continue
                licht = obj.s.get("licht", "auto" if getattr(obj, "folge", None) is not None else None)
                if licht:  # Lichtangleichung an die Kulisse (Standard für Zeichnungsfolgen)
                    ls = licht if isinstance(licht, dict) else {}
                    z = _licht_angleichen(z, m, bild, ls)
                    licht_rich = np.asarray(ls.get("richtung") or _lichtrichtung(bild), np.float32)
                else:
                    licht_rich = None
                if obj.s.get("schatten", 0.45):  # weicher Bodenschatten unter den Füßen
                    fx, fy = m @ np.array([z.shape[1] / 2, z.shape[0] * 0.985, 1])
                    sb = z.shape[1] * m[0, 0] * obj.s.get("schatten_breite", 0.42)
                    st_sch = 1.0
                    if getattr(obj, "folge", None) is not None:  # Schatten unter den Füßen der aktuellen Zeichnung
                        mx, br, luft = obj.fuss[obj.folge_index(nr)]
                        fx, fy = m @ np.array([z.shape[1] * mx, z.shape[0] * 0.995, 1])
                        sb = z.shape[1] * m[0, 0] * max(0.12, br * 0.6) * (1 - min(0.6, luft * 2.5))
                        st_sch = 1 - min(0.7, luft * 3)  # abgehoben: kleiner und blasser
                    schatten = np.zeros((H, W), np.float32)
                    if licht_rich is not None:  # Schatten fällt vom Licht weg
                        fx -= float(licht_rich[0]) * sb * 0.35
                    cv2.ellipse(schatten, (int(fx), int(fy)), (int(sb), int(sb * 0.16)), 0, 0, 360, 1.0, -1)
                    schatten = cv2.GaussianBlur(schatten, (0, 0), max(2, sb * 0.12)) * obj.s.get("schatten", 0.45) * st_sch
                    bild *= 1 - schatten[..., None]
                _ueber(bild, z, m)
                if obj.s.get("ohne_korn"):
                    km = cv2.warpAffine(z[:, :, 3], m, (W, H), flags=cv2.INTER_LINEAR, borderValue=0).astype(np.float32) / 255
                    korn_maske = km if korn_maske is None else np.maximum(korn_maske, km)
        _effekte(bild, [e for e in s.get("effekte", []) if not e.get("hinter_figuren")], p, nr, stufe, dauer, fps)
        rgb = np.clip(bild, 0, 255).astype(np.uint8)
        # Korn und Bildstand wechseln mit der Folie (auf Zweien), damit die Abtastung keine 24 eigenen Bilder/s erzeugt
        bnr = nr // stufe if nach.get("korn_auf_stufe", True) else nr
        mit_korn = stil.endbearbeitung(rgb, bnr, nach.get("korn", 0.035), nach.get("wackeln", 0.8), nach.get("waerme", 1.0))
        if korn_maske is not None:  # Figuren mit "ohne_korn": gleiche Abtastung, aber kein Filmkorn auf der Fläche
            ohne = stil.endbearbeitung(rgb, bnr, 0.0, nach.get("wackeln", 0.8), nach.get("waerme", 1.0))
            km = stil.bildstand(np.dstack([korn_maske * 255] * 3).astype(np.uint8), bnr, nach.get("wackeln", 0.8))[..., :1].astype(np.float32) / 255
            mit_korn = (mit_korn * (1 - km) + ohne * km).astype(np.uint8)
        rgb = mit_korn
        if clip is not None:  # freigegebener Clip bleibt unverändert (keine Vignette, kein Farbstich, kein Bildstand/Korn)
            rgb = np.clip(bild, 0, 255).astype(np.uint8)
        for e in s.get("effekte", []):  # Impact-Frames: 2 Schockbilder + abklingender Weißblitz ab dem Trefferbild
            if e.get("art") == "impact":
                k = nr - int(round(e["zeit"] * fps))
                if 0 <= k < e.get("bilder", 2) + e.get("blitz", 2):
                    kk = k if k < e.get("bilder", 2) else 2 + (k - e.get("bilder", 2))
                    quelle = rgb if k >= e.get("bilder", 2) else np.clip(bild, 0, 255).astype(np.uint8)  # Schockbilder aus dem Bild vor Vignette/Korn
                    stufe_k = (min(kk, 1) if e.get("rot", True) else 0) if k < e.get("bilder", 2) else kk  # "rot": false = ohne Rot/Schwarz-Bild
                    rgb = _impact(quelle, stufe_k, e)
        blende = s.get("blende", {})
        tq = (nr // stufe) * stufe / fps
        f = max(1 - tq / blende["ein"] if blende.get("ein") else 0, (tq - (dauer - blende["aus"])) / blende["aus"] if blende.get("aus") else 0)
        if f > 0:
            rgb = (rgb.astype(np.float32) * (1 - min(1.0, f))).astype(np.uint8)
        rgb = _untertitel(rgb, s.get("untertitel", []), nr / fps, W, H)
        if ff is not None:
            ff.stdin.write(rgb.tobytes())
        if nr in vorschau:
            Image.fromarray(rgb).save(os.path.splitext(ausgabe)[0] + f"_bild{nr:04d}.png")
    if ff is None:
        if os.path.exists(stumm):
            os.remove(stumm)
        return ausgabe
    ff.stdin.close()
    ff.wait()
    ton = s.get("ton", [])
    if ton:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", stumm]
        filter_teile, marken = [], []
        for i, t in enumerate(ton, 1):
            cmd += ["-i", pfad(t["datei"])]
            ms = int(t.get("start", 0) * 1000)
            filter_teile.append(f"[{i}:a]adelay={ms}|{ms},volume={t.get('lautstaerke', 1.0)}[a{i}]")
            marken.append(f"[a{i}]")
        filter_teile.append(f"{''.join(marken)}amix=inputs={len(ton)}:normalize=0,apad[aus]")
        cmd += ["-filter_complex", ";".join(filter_teile), "-map", "0:v", "-map", "[aus]",
                "-c:v", "copy", "-c:a", "aac", "-shortest", ausgabe]
        subprocess.run(cmd, check=True)
        os.remove(stumm)
    else:
        os.replace(stumm, ausgabe)
    return ausgabe
