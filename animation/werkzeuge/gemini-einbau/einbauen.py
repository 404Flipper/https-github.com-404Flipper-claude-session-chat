"""Gemini-Lieferung in eine Einstellung einbauen (Qualitätsstandard v2).

python3 einbauen.py 028 [--nur max] [--hg]   (aus animation/werkzeuge/gemini-einbau/)

- Liest animation/folge-01/gemini/eNNN/xsheet.json und die PNG-Folgen.
- Sichert die Werkstatt-Szene als eNNN_werkstatt.json (einmalig) und baut eNNN.json neu:
  Jede gelieferte Figur ersetzt alle Werkstatt-Teile derselben Figur. Größe und Fußpunkt werden so gesetzt,
  dass die sichtbare Figur (Alpha-Hülle über alle Zeichnungen) so hoch ist und dort steht wie in der freigegebenen
  Werkstatt-Fassung. Licht "auto", Bodenschatten, X-Sheet ("takte" direkt; sonst Zweier/Dreier aus dem Text).
- --hg: eine mitgelieferte Gemini-Kulisse (xsheet "hintergrund" als PNG im Lieferordner) ersetzt die Ebenen
  (eine Ebene, Gras/Laub flattert).
"""
import glob, json, os, re, sys
import numpy as np
from PIL import Image

A = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
F = os.path.join(A, 'folge-01')
NAMEN = ['max', 'cali', 'toni', 'grimm', 'pip', 'broekk', 'brokk', 'fenja', 'selin']


def szene_pfad(nr):
    m = re.match(r'(\d+)([a-z]?)', nr); n, z = int(m.group(1)), m.group(2)
    if n <= 5 and not z:
        return os.path.join(F, f'szenen/v9/e0{n}.json')
    for p in glob.glob(os.path.join(F, f'szenen/block-*/e{n:03d}{z}.json')):
        return p
    raise SystemExit(f'Szene {nr} nicht gefunden')


def huelle(pfade):
    """Alpha-Hülle über alle Bilder: (x0, y0, x1, y1) in Pixeln und Leinwandgröße."""
    x0 = y0 = 1e9; x1 = y1 = -1; groesse = None
    for p in pfade:
        a = np.asarray(Image.open(p).convert('RGBA'))[..., 3] > 128
        groesse = a.shape[::-1]
        ys, xs = np.where(a)
        if len(xs):
            x0, y0, x1, y1 = min(x0, xs.min()), min(y0, ys.min()), max(x1, xs.max()), max(y1, ys.max())
    return (x0, y0, x1, y1), groesse


def sichtbar_alt(fig, basis):
    """Sichtbare Figur der Werkstatt-Fassung in Weltanteilen: (x_mitte, y_fuss, hoehe_sichtbar)."""
    p = os.path.normpath(os.path.join(basis, fig['bild']))
    (x0, y0, x1, y1), (w, h) = huelle([p])
    if fig.get('ausschnitt'):
        return None
    H = fig.get('hoehe', 0.6)
    pos = fig.get('pos', [0.5, 0.95])
    if isinstance(pos[0], (list, tuple)):
        pos = pos[0]
    if fig.get('weg'):
        pos = fig['weg'][0]['pos']
    bw = H * w / h * 1080 / 1920
    xm = pos[0] - bw / 2 + ((x0 + x1) / 2 / w) * bw
    if fig.get('spiegeln'):
        xm = pos[0] + bw / 2 - ((x0 + x1) / 2 / w) * bw
    return xm, pos[1] - (1 - (y1 + 1) / h) * H, (y1 - y0 + 1) / h * H


def takte_aus(td, anzahl):
    if isinstance(td, list):
        return {"takte": td}
    t = str(td).lower()
    auf = 3 if 'dreier' in t else 2
    return {"auf": auf, "schleife": 'schleife' in t or 'zyklus' in t}


def main():
    nr = sys.argv[1]; nur = None
    if '--nur' in sys.argv:
        nur = sys.argv[sys.argv.index('--nur') + 1]
    lief = os.path.join(F, f'gemini/e{nr}')
    xs = json.load(open(os.path.join(lief, 'xsheet.json')))
    sp = szene_pfad(nr); basis = os.path.dirname(sp)
    sich = sp.replace('.json', '_werkstatt.json')
    if not os.path.exists(sich):
        json.dump(json.load(open(sp)), open(sich, 'w'), ensure_ascii=False, indent=1)
    alt = json.load(open(sich))
    neu = json.loads(json.dumps(alt))
    rel = os.path.relpath(lief, basis)
    for name, fd in xs.get('figuren', {}).items():
        if nur and name != nur:
            continue
        muster = fd['dateien'].replace('###', '*')
        bilder = sorted(glob.glob(os.path.join(lief, muster)))
        if not bilder:
            print('keine Bilder für', name); continue
        (x0, y0, x1, y1), (w, h) = huelle(bilder)
        kern = name.split('_')[0]
        alte = [f for f in alt.get('figuren', []) if os.path.basename(f['bild']).lower().startswith(kern)]
        ziel = None
        for f in sorted(alte, key=lambda f: -f.get('hoehe', 0)):
            ziel = sichtbar_alt(f, basis)
            if ziel:
                tiefe = f.get('tiefe', 0.65); spiegel = False; break
        if not ziel:
            ziel = (0.5, 0.92, 0.5); tiefe = 0.65
        xm, yf, hs = ziel
        H = hs * h / (y1 - y0 + 1)                      # Leinwandhöhe, damit die sichtbare Figur gleich hoch ist
        bw = H * w / h * 1080 / 1920
        posx = xm - ((x0 + x1) / 2 / w - 0.5) * bw
        posy = yf + (1 - (y1 + 1) / h) * H
        neu['figuren'] = [f for f in neu.get('figuren', []) if not os.path.basename(f['bild']).lower().startswith(kern)]
        neu['figuren'].append({"bild": os.path.join(rel, os.path.basename(bilder[0])),
                               "folge": dict({"bilder": os.path.join(rel, muster)}, **takte_aus(fd.get('takte', 'Zweier'), len(bilder))),
                               "pos": [round(posx, 4), round(posy, 4)], "hoehe": round(H, 4), "tiefe": tiefe,
                               "cel": False, "licht": "auto", "schatten": 0.4, "schatten_breite": 0.3})
        print(f'{name}: {len(bilder)} Zeichnungen, hoehe {H:.3f}, pos [{posx:.3f}, {posy:.3f}], ersetzt {len(alte)} Werkstatt-Teil(e)')
    if '--hg' in sys.argv and isinstance(xs.get('hintergrund'), str) and xs['hintergrund'].split()[0].endswith('.png'):
        hg = os.path.join(rel, xs['hintergrund'].split()[0])
        neu['ebenen'] = [{"bild": hg, "tiefe": 0.6, "box": [-0.03, -0.03, 1.03, 1.03], "flattern": {"staerke": 2.5, "mass": 16, "takt": 1.2}}]
        print('Kulisse:', hg)
    if '--vorbereiten' in sys.argv:  # vor der Freigabe: als eNNN_gemini.json ablegen, eNNN.json bleibt unverändert
        sp = sp.replace('.json', '_gemini.json')
    json.dump(neu, open(sp, 'w'), ensure_ascii=False, indent=1)
    print('geschrieben:', os.path.relpath(sp, A))


if __name__ == '__main__':
    main()
