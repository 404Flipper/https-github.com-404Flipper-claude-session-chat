"""M&E-Stems der Blöcke 01–08 (Sprecherpaket Teil 6, Musikabteilung).

Baut den Blockton genau wie das Studio (zeichenwerkstatt/ton.py, block_ton) und greift Atmo, Musik und Geräusche
VOR dem Zusammenmischen ab. Jede Verstärkungskurve des Studios (Satzabsenkung, Treffer-Platz, Ausgleich,
gleichmaessig, Blenden, Normierung) wird identisch auf jeden Stem angewendet. Die Summe der Stems entspricht damit
der Blockmischung vor dem Begrenzer am Ende von normieren(); die Abweichung durch den Begrenzer wird gemessen.

Aufruf (im Ordner animation/werkzeuge eines Checkouts der Studio-Fassung, z. B. v12 = 5b67c0f):
  python3 me_stems_bloecke.py <ausgabeordner>
Schreibt: bloecke_atmo.wav, bloecke_musik.wav, bloecke_fx.wav (48 kHz, 32 bit float, Stereo) und bloecke_mix.wav.
"""
import inspect
import json
import os
import sys

import numpy as np

sys.path.insert(0, '.')
from zeichenwerkstatt import ton  # noqa: E402

AUS = sys.argv[1]
os.makedirs(AUS, exist_ok=True)
F = '../folge-01/'

# Einstellungsliste wie in szenen/gesamt_zusammensetzen.py (v12)
fassungen = [F + f'szenen/block-0{k}/block.json' for k in range(1, 9)]
einst = []
for bj in fassungen:
    b = json.load(open(bj)); basis = os.path.dirname(bj)
    for s in b['szenen']:
        sp = json.load(open(os.path.join(basis, s['datei'])))
        einst.append({"dauer": sp["dauer"], "atmo": s.get("atmo", "wind"), "geraeusche": s.get("geraeusche", []),
                      "untertitel": sp.get("untertitel", []), "musik": s.get("musik", True),
                      **({"akkord": s["akkord"]} if "akkord" in s else {})})

# gleichmaessig() und normieren() so umbauen, dass sie ihre Verstärkung zurückgeben
ns = vars(ton).copy()
src = inspect.getsource(ton.gleichmaessig).replace("def gleichmaessig(", "def gleichmaessig_gain(")
src = src.replace("return m * (gain[:, None] if m.ndim == 2 else gain)", "return gain")
assert "return gain" in src
exec(src, ns)
src = inspect.getsource(ton.normieren).replace("def normieren(", "def normieren_gain(")
src = src.replace("    return ausgabe", "    return gain")
assert "return gain" in src
exec(src, ns)

# block_ton: Stems mitführen
src = inspect.getsource(ton.block_ton).replace("def block_ton(", "def block_ton_stems(")
rep = [
    ("    mix = bett * (absenkung * platz)[:, None] + (musik * absenkung * platz)[:, None] * 0.8 + fx * fx_ab[:, None]",
     "    ST = {'atmo': bett * (absenkung * platz)[:, None], 'musik': (musik * absenkung * platz)[:, None] * np.ones((1, 2), np.float32) * 0.8, 'fx': fx * fx_ab[:, None]}\n"
     "    mix = ST['atmo'] + ST['musik'] + ST['fx']"),
    ("        mix *= g[:, None]", "        mix *= g[:, None]\n        for k_ in ST: ST[k_] = ST[k_] * g[:, None]"),
    ("        mix = gleichmaessig(mix, duck=absenkung, frei=frei)",
     "        gg_ = gleichmaessig_gain(mix, duck=absenkung, frei=frei)\n        mix = mix * gg_[:, None]\n        for k_ in ST: ST[k_] = ST[k_] * gg_[:, None]"),
    ("    mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-fade:] *= np.linspace(1, 0, fade)[:, None]",
     "    mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-fade:] *= np.linspace(1, 0, fade)[:, None]\n"
     "    for k_ in ST: ST[k_][:fade] *= np.linspace(0, 1, fade)[:, None]; ST[k_][-fade:] *= np.linspace(1, 0, fade)[:, None]"),
    ("    normieren(roh, ausgabe, ton.get(\"lautheit\", -16), roh=True)",
     "    gdb_ = normieren_gain(roh, ausgabe, ton.get(\"lautheit\", -16), roh=True)\n"
     "    for k_ in ST: ST[k_] = ST[k_] * np.float32(10 ** (gdb_ / 20))"),
    ("    return ausgabe", "    return ST, gdb_"),
]
for a, b in rep:
    assert a in src, a
    src = src.replace(a, b)
exec(src, ns)

ST, gdb = ns['block_ton_stems'](einst, os.path.join(AUS, 'bloecke_mix.wav'), {"lautheit": -16})
print('Normierung', round(gdb, 2), 'dB; Länge', round(len(ST['atmo']) / ton.SR, 3), 's;', len(einst), 'Einstellungen')
import subprocess  # noqa: E402
for k, x in ST.items():
    raw = os.path.join(AUS, f'bloecke_{k}.f32')
    x.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(ton.SR), '-ac', '2', '-i', raw, '-c:a', 'pcm_f32le', os.path.join(AUS, f'bloecke_{k}.wav')], check=True)
    os.remove(raw)
print('ok')

# --- Abgleich auf die fertige Mischung -------------------------------------------------------------
# 1) Der Begrenzer in normieren() verzögert die Mischung um seine Vorausschau (gemessen 48 Samples = 1 ms):
#    die Stems werden um denselben Betrag verschoben.
# 2) Seine Pegelreduktion wird als Kurve übertragen: Verhältnis der Hüllkurven (Spitze je 1 ms, geglättet) von
#    Mischung zu Stem-Summe, höchstens 1. So übersteuert die Summe der Stems nicht und trifft die Mischung.
def lade(f):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(ton.SR), '-'],
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)

mix = lade(os.path.join(AUS, 'bloecke_mix.wav'))
S = {k: lade(os.path.join(AUS, f'bloecke_{k}.wav')) for k in ST}
summe = sum(S.values())
a = mix[60 * ton.SR:70 * ton.SR, 0]; b = summe[60 * ton.SR:70 * ton.SR, 0]
vers = max(range(-400, 401), key=lambda o: float(np.dot(a[400:-400], b[400 - o:len(b) - 400 - o])))
def schiebe(x, o):
    y = np.zeros_like(x)
    if o > 0: y[o:] = x[:-o]
    elif o < 0: y[:o] = x[-o:]
    else: y = x.copy()
    return y[:len(mix)]
S = {k: schiebe(x, vers) for k, x in S.items()}
summe = sum(S.values())
H = 48
def huell(x):
    m = np.abs(x).max(1); n = len(m) // H * H
    p = m[:n].reshape(-1, H).max(1)
    p = np.maximum.reduce([np.roll(p, s) for s in (-2, -1, 0, 1, 2)])  # 5 ms Spitzenhalt
    return np.repeat(p, H), n
pm, n = huell(mix); ps, _ = huell(summe)
gr = np.minimum(1.0, (pm + 1e-6) / (ps + 1e-6)).astype(np.float32)
fen = np.hanning(9); fen /= fen.sum()
gr = np.convolve(gr, fen, mode='same')
gr = np.concatenate([gr, np.ones(len(mix) - n, np.float32)])
for k in S:
    S[k] = S[k] * gr[:, None]
summe = sum(S.values())
db = lambda x: 10 * np.log10(np.mean(x.astype(np.float64) ** 2) + 1e-20)
print('Begrenzer-Versatz', vers, 'Samples; Reduktion max', round(20 * np.log10(gr.min()), 1), 'dB;',
      'Rest Summe gegen Mischung', round(db(summe - mix) - db(mix), 1), 'dB; Spitze Summe', round(20 * np.log10(np.abs(summe).max()), 1), 'dBFS')
for k, x in S.items():
    raw = os.path.join(AUS, f'bloecke_{k}.f32'); x.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(ton.SR), '-ac', '2', '-i', raw, '-c:a', 'pcm_f32le', os.path.join(AUS, f'bloecke_{k}.wav')], check=True)
    os.remove(raw)
print('abgeglichen')
