"""Asset L: Pip liegt flach auf dem Bauch unter seinem Rucksack, seitlich (Einst. 57), Mund verdeckt, Trank orange.

Aus dem Bogen pip_ansicht2 (Profil) abgeleitet: um 90° gekippt (Kopf rechts, Rucksack oben, Zehen zum Boden).
Das Gesicht zeigt zum Boden; der Profilbogen hat keinen gezeichneten Mund, also kein Lippensync
(gedämpftes „Ist es vorbei?“). Eine Kopfdrehung (v1) riss den Hals auf und bleibt aus. Trank im gehaltenen Fläschchen von Blau/Lila auf Orange.
Ausgabe: assets/korrigiert/pip_liegend_rucksack_v9.png
Aufruf aus animation/werkzeuge/:  python3 asset_werkstatt/l_pip_liegend.py
"""
import os

import cv2
import numpy as np

from gemeinsam import KORR, PRUEF, auftragen, lade, pfad, speichere, tafel

HALS = (652, 262)        # Drehpunkt des Kopfes (gekipptes Bild)
KOPF_WINKEL = 0          # Kopf bleibt: im Profilbogen ist kein Mund gezeichnet; Drehung riss den Hals auf (v1)
FLASCHE = (380, 325, 580, 421)


def kopf_maske(shape):
    m = np.zeros(shape[:2], np.uint8)
    poly = np.array([(640, 330), (640, 200), (662, 150), (708, 88), (933, 70), (933, 421), (640, 421)], np.int32)
    cv2.fillPoly(m, [poly], 255)
    return m


def orange(rgba):
    x0, y0, x1, y1 = FLASCHE
    teil = rgba[y0:y1, x0:x1]
    hsv = cv2.cvtColor(teil[..., :3], cv2.COLOR_RGB2HSV)
    h, s, v = [hsv[..., i].astype(np.int32) for i in range(3)]
    trank = (h >= 80) & (h <= 170) & (s > 60) & (teil[..., 3] > 0)
    trank = cv2.morphologyEx(trank.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
    neu = hsv.copy()
    # Farbton 12–18 (Orange), dunkle Stellen etwas röter
    neu[..., 0] = np.where(trank, np.clip(10 + v // 40, 10, 18), h).astype(np.uint8)
    neu[..., 1] = np.where(trank, np.clip(s * 1.05, 0, 235), s).astype(np.uint8)
    neu[..., 2] = np.where(trank, np.clip(v * 1.08, 0, 255), v).astype(np.uint8)
    teil[..., :3] = cv2.cvtColor(neu, cv2.COLOR_HSV2RGB)
    return int(trank.sum())


def main():
    quelle = lade(pfad("figuren", "pip", "pip_ansicht2.png"))
    gekippt = np.ascontiguousarray(np.rot90(quelle, -1))  # Kopf nach rechts, Rücken nach oben
    H, W = gekippt.shape[:2]
    pad = 60
    bild = np.pad(gekippt, ((pad, pad), (0, pad), (0, 0)))
    km = np.pad(kopf_maske(gekippt.shape), ((pad, pad), (0, pad)))
    kopf = bild.copy()
    kopf[km == 0] = 0
    rumpf = bild.copy()
    rumpf[km > 0] = 0
    piv = (HALS[0], HALS[1] + pad)
    M = cv2.getRotationMatrix2D(piv, KOPF_WINKEL, 1.0)
    kopf_r = cv2.warpAffine(kopf, M, (bild.shape[1], bild.shape[0]), flags=cv2.INTER_CUBIC,
                            borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    # Halsansatz: ein Stück Hals aus dem Rumpf bleibt unter dem gedrehten Kopf liegen
    out = auftragen(kopf_r, rumpf)
    # Hand und Fläschchen liegen vor dem Gesicht
    x0, y0, x1, y1 = FLASCHE
    vorn = np.zeros_like(bild)
    vorn[y0 + pad:y1 + pad, x0:x1] = bild[y0 + pad:y1 + pad, x0:x1]
    out = auftragen(out, vorn)
    out[..., 3] = np.where(out[..., 3] > 127, 255, 0).astype(np.uint8)
    n = orange(out[pad:])
    ys, xs = np.where(out[..., 3] > 0)
    out = out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    ziel = os.path.join(KORR, "pip_liegend_rucksack_v9.png")
    speichere(out, ziel)
    vorher = np.pad(gekippt, ((0, max(0, out.shape[0] - H)), (0, max(0, out.shape[1] - W)), (0, 0)))
    tafel("L – Pip liegt unter dem Rucksack (Einst. 57)", vorher, out,
          [("Gesicht/Mund", [600, 200, 860, 421]), ("Trank", list(FLASCHE))],
          os.path.join(PRUEF, "L_pip_liegend.png"),
          notiz="Vorher: Bogen pip_ansicht2 um 90° gekippt. Nachher: Gesicht zum Boden ohne Mundlinie, Trank orange, Alpha hart",
          nachher_box=lambda b: [b[0] - xs.min(), b[1] + pad - ys.min(), b[2] - xs.min(), b[3] + pad - ys.min()])
    print("ok", out.shape, "Trankpixel", n)


if __name__ == "__main__":
    main()
