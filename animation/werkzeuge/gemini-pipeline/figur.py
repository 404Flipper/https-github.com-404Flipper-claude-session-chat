"""Freistellen und automatische Prüfung von Gemini-Figurenzeichnungen auf Magenta."""
import numpy as np
from PIL import Image, ImageOps
def maske(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    r,g,b = a[...,0],a[...,1],a[...,2]
    mag = ((r>170)&(b>170)&(g<110)&(abs(r-b)<70)) | ((r>g+55)&(b>g+55)&(abs(r-b)<60))
    return a, ~mag
def pruefe(path):
    a, m = maske(path)
    h, w = m.shape
    rand = np.concatenate([m[:8].ravel(), m[-8:].ravel(), m[:, :8].ravel(), m[:, -8:].ravel()])
    if rand.mean() > 0.02: return None, "Hintergrund nicht magenta"
    ys, xs = np.where(m)
    if len(ys) < 2000: return None, "keine Figur"
    y0,y1,x0,x1 = ys.min(), ys.max(), xs.min(), xs.max()
    # Beerenrot oberhalb der Hüfte (oberste 45 % der Figur)
    r,g,b = a[...,0],a[...,1],a[...,2]
    rot = m & (r>150) & (g<90) & (b<90)
    oben = rot.copy(); oben[int(y0+0.45*(y1-y0)):] = False
    ry, rx = np.where(oben)
    mitte = (x0+x1)/2
    seite = None if len(rx) < 40 else ("rechts" if rx.mean() > mitte else "links")
    return dict(h=y1-y0, y1=y1, x0=x0, x1=x1, seite=seite, mitte=mitte), "ok"
def freistellen(path, out, ziel_h=None, leinwand=(1376, 900), fuss_y=870, cx=688):
    a, m = maske(path)
    from scipy import ndimage
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m); 
    if n > 1:
        groesse = ndimage.sum(m, lab, range(1, n+1))
        keep = np.isin(lab, [i+1 for i,s in enumerate(groesse) if s > 150])
        m = keep
    alpha = ndimage.gaussian_filter(m.astype(float), 0.6)
    rgba = np.dstack([a.astype(np.uint8), (alpha*255).astype(np.uint8)])
    # Magenta-Säume entfärben
    rand = (alpha > 0.02) & (alpha < 0.98)
    rgba[rand, 0] = np.minimum(rgba[rand, 0], rgba[rand, 1] + 40); rgba[rand, 2] = np.minimum(rgba[rand, 2], rgba[rand, 1] + 40)
    im = Image.fromarray(rgba, "RGBA")
    ys, xs = np.where(m); y0, y1 = ys.min(), ys.max()
    s = 1.0 if not ziel_h else ziel_h / (y1 - y0)
    im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
    fy = int(y1*s); fx = int(np.median(xs[ys > y1-40])*s) if False else int(((xs.min()+xs.max())/2)*s)
    can = Image.new("RGBA", leinwand, (0,0,0,0))
    can.alpha_composite(im, (cx - fx, fuss_y - fy))
    can.save(out)
