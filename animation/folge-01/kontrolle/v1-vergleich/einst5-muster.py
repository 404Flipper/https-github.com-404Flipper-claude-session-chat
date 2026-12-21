import sys, numpy as np
from PIL import Image, ImageFilter, ImageOps
src, bgf, out, outbig = sys.argv[1:5]
fig = Image.open(src).convert('RGBA')   # Sheet-Seitenansicht blickt bereits nach links
bg = Image.open(bgf).convert('RGB')
W, H = bg.size
h = int(H*0.55); w = int(fig.width*h/fig.height)
fig = fig.resize((w, h), Image.LANCZOS)
a = np.array(fig).astype(float)
rgb, al = a[..., :3], a[..., 3]/255
m = (al > 0.5)
# Innenfläche: dunkles Violettbraun, Linien des Sheets ganz schwach erhalten
lum = rgb.mean(-1)
line = np.clip((90 - lum)/90, 0, 1)                               # Tuschelinien
base = np.array([38, 24, 34], float)
col = base[None, None]*(1 - 0.30*line[..., None])
# Beeren und Ohrspitzen: im Gegenlicht leicht durchscheinend
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
yy = np.arange(m.shape[0])[:, None]*np.ones((1, m.shape[1]))
berry = (r > 150) & (g < 120) & (b < 90) & m & (yy > 0.40*m.shape[0])
col[berry] = [120, 40, 22]
# Randlicht: Kanten, die zur Sonne (links, leicht oben) zeigen
M = Image.fromarray((m*255).astype(np.uint8))
k = max(3, h//180)
sh = np.array(M.transform(M.size, Image.AFFINE, (1, 0, -k, 0, 1, -k//2)))   # Maske um k nach rechts/unten verschoben
rim = m & (sh < 128)
rimimg = Image.fromarray((rim*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
rim = np.array(rimimg)/255.
glow = np.array([255, 214, 150], float)
col = col*(1 - rim[..., None]) + glow*rim[..., None]
outa = np.dstack([col, al*255]).clip(0, 255).astype(np.uint8)
F = Image.fromarray(outa, 'RGBA')
# weicher Lichthof hinter der Figur (flach, eine Stufe)
halo = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
x0, y0 = 1330 - w//2, 798 - h
canvas = bg.copy().convert('RGBA')
hl = Image.new('RGBA', (w, h), (255, 220, 160, 0)); hl.putalpha(halo.point(lambda v: v*0.35))
canvas.alpha_composite(hl, (x0, y0)); canvas.alpha_composite(F, (x0, y0))
canvas.convert('RGB').save(out, quality=92)
F.save(outbig)
