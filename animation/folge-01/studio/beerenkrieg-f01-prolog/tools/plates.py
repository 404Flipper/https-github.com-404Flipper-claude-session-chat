# Bereitet die Bildebenen aus den verbindlichen Referenzen vor (einmalig, deterministisch).
#   python3 -I tools/plates.py  (aus dem Projektordner)
# -> assets/tree.png      Vogelbeerbaum freigestellt (Himmel/Wolken raus), Krone oben/seitlich gerundet
#    assets/tree_glow.png Maske der Beerendolden (für das Glühen im Gegenlicht)
#    assets/wiese.png     Niemandsland 2x hochskaliert, alter Wimpel entfernt (wird animiert neu gezeichnet)
import os, sys
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.normpath(os.path.join(ROOT, '..', '..', 'referenzen', 'kulissen'))
OUT = os.path.join(ROOT, 'assets')
os.makedirs(OUT, exist_ok=True)


def tree():
    img = cv2.imread(os.path.join(REF, 'vogelbeerbaum-nah.jpg'))
    h, w = img.shape[:2]
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.int32)
    b, g, r = [img[..., i].astype(np.int32) for i in range(3)]
    H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    yy, xx = np.mgrid[0:h, 0:w]
    sky = (b - r > 12) & (b > 140)                       # blauer Himmel
    low = yy > 640                                       # unten: warme, cremige Wolken
    cloud = (V > 165) & (np.abs(b - r) < 45) & ((S < 40) | (low & (S < 75)))
    # Rinde hat helle, graue Lichter: dort nie Wolke (Stamm schmal, Wurzeln unten breiter)
    trunk = ((xx > 385) & (xx < 610) & (yy > 430)) | ((xx > 250) & (xx < 665) & (yy > 790))
    cloud_tr = (V > 196) & (S < 50)                      # im Stammbereich nur sehr helle, graue Wolken
    m = (sky | (cloud & ~trunk) | (cloud_tr & trunk)) & (yy < 880)
    # unter der Krone, seitlich vom Stamm, ist nur Himmel (bis zur Graskante)
    m |= (yy > 705) & (xx > 690) & (yy < 868)
    m |= (yy > 765) & (xx < 245) & (yy < 878)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # kleine Himmelsinseln (Lücken in der Krone) behalten, aber Rauschen in Blättern entfernen
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 25:
            keep[lab == i] = 1
    alpha = (1 - keep).astype(np.float32)
    # Krone: abgeschnittene Bildränder (oben, links, rechts) zu einer runden, gezackten Kuppel formen
    cx, cy = 512, 470
    ang = np.arctan2(yy - cy, xx - cx)
    rr = np.hypot((xx - cx) / 520.0, (yy - cy) / 480.0)
    rng = np.random.RandomState(7)
    lobes = np.zeros_like(ang)
    for k, a in zip([9, 17, 31, 53], [0.035, 0.022, 0.014, 0.008]):
        ph = rng.uniform(0, 6.28)
        lobes += a * np.abs(np.sin(k * ang / 2 + ph))
    dome = np.clip((1.0 - lobes - rr) / 0.015, 0, 1)
    dome[yy > 600] = 1  # unten (Stamm, Boden) nicht beschneiden
    alpha = np.minimum(alpha, dome)
    # Boden: Grasband unten weich auslaufen lassen (der Hügel wird im Film gemalt)
    fade = np.clip((940 - yy) / 70.0, 0, 1)
    alpha = np.minimum(alpha, fade)
    # Grasband auch seitlich auslaufen lassen (keine harten Bildkanten), helle Wolkenreste an der Graskante raus
    side = np.clip(np.minimum(xx - 170, 880 - xx) / 110.0, 0, 1)
    alpha = np.where(yy > 820, np.minimum(alpha, side), alpha)
    rest = (yy > 820) & (S < 60) & (V > 170) & ~trunk
    alpha[rest] = 0
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    # Farbsaum am Rand (blaue Reste) wärmer ziehen
    edge = (alpha > 0.05) & (alpha < 0.95)
    out = img.copy()
    out[edge] = (out[edge] * np.array([0.85, 0.95, 1.05])).clip(0, 255).astype(np.uint8)
    rgba = np.dstack([out, (alpha * 255).astype(np.uint8)])
    up = cv2.resize(rgba, (w * 2, h * 2), interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(os.path.join(OUT, 'tree.png'), up)
    # Beeren: orange-rote Pixel
    berry = ((H < 16) | (H > 172)) & (S > 140) & (V > 150)
    berry = berry.astype(np.float32) * alpha
    berry = cv2.dilate(berry, np.ones((3, 3), np.uint8))
    glow = cv2.GaussianBlur(berry, (0, 0), 6) * 1.6 + berry * 0.6
    glow = np.clip(glow, 0, 1)
    col = np.zeros((h, w, 4), np.uint8)
    col[..., 0], col[..., 1], col[..., 2] = 60, 170, 255  # BGR: warmes Orange-Gelb
    col[..., 3] = (glow * 255).astype(np.uint8)
    cv2.imwrite(os.path.join(OUT, 'tree_glow.png'), cv2.resize(col, (w * 2, h * 2), interpolation=cv2.INTER_LINEAR))


def wiese():
    img = cv2.imread(os.path.join(REF, 'wiese-mauer-baum.jpg'))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.int32)
    H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    # alter Wimpel (wird im Film neu und bewegt gezeichnet)
    flag = ((H < 18) | (H > 170)) & (S > 90) & (xx > 491) & (xx < 590) & (yy > 460) & (yy < 515)
    mask = flag.astype(np.uint8) * 255
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
    # mit echter Grastextur von weiter oben füllen (statt verschmiertem Inpainting), weich überblendet
    src = np.roll(img, 58, axis=0)
    a = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), 2.5)[..., None]
    a[:, :492] = 0
    clean = (img * (1 - a) + src * a).astype(np.uint8)
    up = cv2.resize(clean, (2048, 2048), interpolation=cv2.INTER_LANCZOS4)
    # leicht nachschärfen, damit die 2x-Vergrößerung nicht weich wirkt (keine Tiefenunschärfe)
    blur = cv2.GaussianBlur(up, (0, 0), 1.6)
    up = cv2.addWeighted(up, 1.45, blur, -0.45, 0)
    cv2.imwrite(os.path.join(OUT, 'wiese.png'), up)
    cv2.imwrite(os.path.join(ROOT, 'out', 'wiese_mask.png'), mask) if os.path.isdir(os.path.join(ROOT, 'out')) else None


if __name__ == '__main__':
    tree()
    wiese()
    print('plates ok')
