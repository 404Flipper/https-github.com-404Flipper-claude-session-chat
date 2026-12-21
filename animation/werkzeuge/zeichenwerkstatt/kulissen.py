"""Kulissen in Tiefenebenen zerlegen (für Parallaxe) und verdeckte Stellen auffüllen."""
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw


def himmel_maske(rgb, toleranz=38):
    """Himmel = helle, wenig strukturierte Fläche, die mit dem oberen Rand verbunden ist."""
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb, (7, 7), 0), cv2.COLOR_RGB2LAB).astype(np.float32)
    oben = np.median(lab[:8].reshape(-1, 3), axis=0)
    dist = np.linalg.norm(lab - oben, axis=2)
    textur = cv2.Laplacian(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY), cv2.CV_32F)
    textur = cv2.GaussianBlur(np.abs(textur), (15, 15), 0)
    kandidat = ((dist < toleranz) & (textur < 6)).astype(np.uint8)
    n, ids = cv2.connectedComponents(kandidat, 8)
    oben_ids = set(np.unique(ids[0])) - {0}
    m = np.isin(ids, list(oben_ids)).astype(np.uint8) * 255
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))


def polygon_maske(groesse, punkte):
    """punkte in Anteilen (0..1)."""
    w, h = groesse
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon([(x * w, y * h) for x, y in punkte], fill=255)
    return np.array(m)


def zerlegen(pfad, ziel_ordner, ebenen=None):
    """ebenen: Liste von {"name", "polygon": [[x,y],...]} von hinten nach vorn (ohne Himmel).
    Ohne Angabe: Himmel + Land. Jede vordere Ebene wird aus den hinteren herausgeschnitten,
    die Lücke in der hinteren Ebene wird aufgefüllt (Inpainting), damit Parallaxe keine Löcher zeigt."""
    rgb = np.array(Image.open(pfad).convert("RGB"))
    h, w = rgb.shape[:2]
    os.makedirs(ziel_ordner, exist_ok=True)
    name = os.path.splitext(os.path.basename(pfad))[0]
    himmel = himmel_maske(rgb)
    masken = [("himmel", himmel)]
    rest = 255 - himmel
    for e in ebenen or []:
        m = polygon_maske((w, h), e["polygon"]) & rest
        masken.append((e["name"], m))
        rest = rest & (255 - m)
    masken.insert(1, ("land", rest))
    ausgaben = []
    for i, (ename, m) in enumerate(masken):  # hinten -> vorn
        vorn = np.zeros((h, w), np.uint8)
        for _, m2 in masken[i + 1:]:
            vorn |= m2
        bild = rgb.copy()
        if vorn.any():  # was vordere Ebenen verdecken, wird hier aufgefüllt
            loch = cv2.dilate(vorn, np.ones((7, 7), np.uint8))
            klein = cv2.resize(bild, (w // 2, h // 2))
            klein = cv2.inpaint(klein, cv2.resize(loch, (w // 2, h // 2)), 7, cv2.INPAINT_TELEA)
            fuell = cv2.resize(klein, (w, h))
            bild = np.where(loch[..., None] > 0, fuell, bild)
        alpha = np.full((h, w), 255, np.uint8) if i == 0 else cv2.GaussianBlur(m | vorn, (3, 3), 0)
        datei = os.path.join(ziel_ordner, f"{name}_{i:02d}_{ename}.png")
        Image.fromarray(np.dstack([bild, alpha])).save(datei)
        ausgaben.append(datei)
    return ausgaben
