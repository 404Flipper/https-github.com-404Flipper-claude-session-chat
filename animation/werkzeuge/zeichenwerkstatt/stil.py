"""90er-Anime-Look: Cel-Flächen, Tuschelinien, Filmkorn, Farbstich, Bildstand-Wackeln."""
import cv2
import numpy as np


def cel(rgb, farben=14, linie=0.55, glaetten=2):
    """Figuren auf Cel-Optik bringen: Farbflächen quantisieren, dunkle Kanten als Tusche verstärken."""
    img = rgb.copy()
    for _ in range(glaetten):
        img = cv2.bilateralFilter(img, 7, 40, 7)
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).reshape(-1, 3).astype(np.float32)
    k = min(farben, max(2, len(np.unique(lab[::97], axis=0))))
    _, lbl, zentren = cv2.kmeans(lab[::7].copy(), k, None,
                                 (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 12, 1.0), 2, cv2.KMEANS_PP_CENTERS)
    d = ((lab[:, None, :] - zentren[None]) ** 2).sum(-1)
    flach = zentren[d.argmin(1)].reshape(img.shape).astype(np.uint8)
    flach = cv2.cvtColor(flach, cv2.COLOR_LAB2RGB)
    grau = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    tusche = cv2.adaptiveThreshold(cv2.medianBlur(grau, 3), 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 6)
    tusche = (255 - tusche).astype(np.float32) / 255 * linie
    tusche = cv2.GaussianBlur(tusche, (3, 3), 0)[..., None]
    return (flach * (1 - tusche) + np.array([38, 28, 24]) * tusche).astype(np.uint8)


def hintergrund_malerei(rgb, staerke=1.0):
    """Gemalte Hintergründe: Details leicht zu Pinselflächen zusammenziehen, nicht quantisieren."""
    img = rgb
    for _ in range(int(round(2 * staerke))):
        img = cv2.bilateralFilter(img, 9, 30, 9)
    return img


def farbstich(rgb, waerme=1.0, saettigung=0.92, schwarz_hoch=14, schatten=(18, 6, 22)):
    """Typische Zelluloid-Abtastung: angehobene Schwarzwerte, warme Lichter, lila Schatten."""
    img = rgb.astype(np.float32)
    grau = img.mean(2, keepdims=True)
    img = grau + (img - grau) * saettigung
    hell = grau / 255
    img += (1 - hell) * np.array(schatten, np.float32) * 0.6
    img[..., 0] *= 1 + 0.035 * waerme
    img[..., 2] *= 1 - 0.035 * waerme
    img = schwarz_hoch + img * (255 - schwarz_hoch) / 255
    return np.clip(img, 0, 255).astype(np.uint8)


def filmkorn(rgb, bild_nr, staerke=0.035, weich=0.6):
    rng = np.random.default_rng(bild_nr * 7919 + 13)
    h, w = rgb.shape[:2]
    korn = rng.normal(0, 255 * staerke, (h // 2 + 1, w // 2 + 1)).astype(np.float32)
    korn = cv2.resize(korn, (w, h), interpolation=cv2.INTER_LINEAR)[..., None]
    img = rgb.astype(np.float32) + korn
    if weich:
        img = cv2.GaussianBlur(img, (0, 0), weich)
    return np.clip(img, 0, 255).astype(np.uint8)


def vignette(rgb, staerke=0.28):
    h, w = rgb.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    f = 1 - staerke * np.clip(r - 0.55, 0, 1) ** 1.5
    return (rgb * f[..., None]).astype(np.uint8)


def bildstand(rgb, bild_nr, staerke=0.8):
    """Leichtes Wackeln des Filmstreifens im Projektor."""
    rng = np.random.default_rng(bild_nr // 2 * 31 + 5)
    dx, dy = rng.normal(0, staerke, 2)
    h, w = rgb.shape[:2]
    return cv2.warpAffine(rgb, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=cv2.BORDER_REFLECT)


def endbearbeitung(rgb, bild_nr, korn=0.035, wackeln=0.8, waerme=1.0):
    img = farbstich(rgb, waerme)
    img = vignette(img)
    img = bildstand(img, bild_nr, wackeln)
    return filmkorn(img, bild_nr, korn)
