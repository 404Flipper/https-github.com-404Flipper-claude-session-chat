"""M&E-Stems Folge 1 aus ElevenLabs-Ton Fassung 5 (Blöcke) + Prolog Runde 14 (Sprecherpaket Teil 6, Musikabteilung).

Entscheidung Sir (30.12.): Blöcke mit ElevenLabs-Ton Fassung 5 (claude/beerenkrieg-elevenlabs 5634a21, Stems b5384fe),
Prolog Musik Runde 14 (claude/beerenkrieg-musik dc3959c).

Blöcke: Die ElevenLabs-Stems (musik, atmo, sfx) liegen VOR dem Begrenzer und tragen schon die Master-Verstärkung.
Der Master von mischen.py wird hier nachgebaut: ab 27,0 s (vorher Prolog), Ausblenden der letzten 2,5 s,
dann derselbe Begrenzer (aresample 192 kHz, alimiter limit=0.56 attack=1 release=80 level=false, aresample 48 kHz).
Die Stems werden auf diesen Master abgeglichen wie in me_stems_bloecke.py:
  1) Versatz der Begrenzer-Vorausschau (gemessen, 48 Samples = 1 ms) -> der Master wird zurückgeschoben (Versatz 0 zum Bild);
  2) Reduktion des Begrenzers als Kurve (Hüllkurven-Verhältnis Master / Stem-Summe, höchstens 1, geglättet).
Prolog: me-*.wav aus song.js (Runde 14, me_prolog_r14_stems.patch); Gesamt = dessen music.wav.
Rest = Gesamt − Summe der Stems, damit Musik + Atmo + Effekte + Rest = Gesamt aufgeht.

Aufruf: python3 me_stems_el.py <el-stem-ordner mit musik/atmo/sfx.flac> <prolog-out> <ausgabe>
Schreibt FLAC 48 kHz / 24 bit, Stereo: F01_ME_gesamt, F01_ME_musik, F01_ME_atmo, F01_ME_effekte, F01_ME_rest, dazu me-messung.json.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

SR = 48000
EL, PRO, AUS = sys.argv[1:4]
AB = int(round(27.0 * SR))


def lade(f, af=None):
    a = ['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def laenge(x, n):
    y = np.zeros((n, 2), np.float32); k = min(n, len(x)); y[:k] = x[:k]; return y


db = lambda x: 10 * np.log10(np.mean(x.astype(np.float64) ** 2) + 1e-20)

# --- Blöcke: ElevenLabs-Stems, Master nachbauen ---
S = {k: lade(f'{EL}/{k}.flac') for k in ('musik', 'atmo', 'sfx')}
N = len(S['musik'])
fo = int(2.5 * SR)
r = np.linspace(1, 0, fo, dtype=np.float32)[:, None]
for k in S:
    S[k][:AB] = 0          # 0–27,0 s ersetzt der Prolog
    S[k][-fo:] *= r        # Ausblenden wie der Master
summe = sum(S.values())
raw = f'{AUS}/_summe.f32'; summe.astype(np.float32).tofile(raw)
mix = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw, '-af',
                                    'aresample=192000,alimiter=limit=0.56:attack=1:release=80:level=false,aresample=48000',
                                    '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout,
                    np.float32).reshape(-1, 2).copy()
os.remove(raw)
mix = laenge(mix, N)
a = mix[60 * SR:70 * SR, 0]; b = summe[60 * SR:70 * SR, 0]
vers = max(range(-400, 401), key=lambda o: float(np.dot(a[400:-400], b[400 - o:len(b) - 400 - o])))


def schiebe(x, o):
    y = np.zeros_like(x)
    if o > 0: y[o:] = x[:-o]
    elif o < 0: y[:o] = x[-o:]
    else: y = x.copy()
    return y


mix = schiebe(mix, -vers)  # Versatz 0 zum Bild: der Master wird um die Begrenzer-Vorausschau zurückgeschoben, die Stems bleiben bildgenau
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
gr = np.concatenate([gr, np.ones(N - n, np.float32)])
for k in S:
    S[k] = S[k] * gr[:, None]
summe_b = sum(S.values())
blk_info = {'begrenzer_versatz_samples': vers, 'begrenzer_reduktion_max_db': round(float(20 * np.log10(gr[AB:N - SR].min())), 1),  # nur Blöcke, ohne die letzte Sekunde (Ausblende)
            'bloecke_rest_unter_master_db': float(round(db(summe_b[AB:] - mix[AB:]) - db(mix[AB:]), 1))}
print(blk_info)

# --- Prolog Runde 14 ---
pro = {k: laenge(lade(f'{PRO}/me-{k}.wav'), AB) for k in ('musik', 'atmo', 'fx')}
pro_mix = laenge(lade(f'{PRO}/music.wav'), AB)
stems = {'musik': S['musik'], 'atmo': S['atmo'], 'fx': S['sfx']}
for k in stems:
    stems[k] = stems[k].copy(); stems[k][:AB] = pro[k]
gesamt = mix.copy(); gesamt[:AB] = pro_mix
NZ = 10516 * SR // 24  # 10 516 Bilder; die ElevenLabs-Stems sind 16 Samples länger (438,167 s gerundet)
stems = {k: x[:NZ] for k, x in stems.items()}; gesamt = gesamt[:NZ]
stems['rest'] = gesamt - sum(stems.values())
mess = {'laenge_s': len(gesamt) / SR, 'bilder_24fps': len(gesamt) / SR * 24, **blk_info,
        'rest_unter_gesamt_db': float(round(db(stems['rest']) - db(gesamt), 1)),
        'prolog_rest_unter_gesamt_db': float(round(db(stems['rest'][:AB]) - db(gesamt[:AB]), 1)),
        'summe_gleich_gesamt_max_abweichung': float(np.abs(sum(stems.values()) - gesamt).max())}
namen = {'musik': 'F01_ME_musik', 'atmo': 'F01_ME_atmo', 'fx': 'F01_ME_effekte', 'rest': 'F01_ME_rest'}
for k, x in list(stems.items()) + [('gesamt', gesamt)]:
    name = namen.get(k, 'F01_ME_gesamt')
    raw = f'{AUS}/{name}.f32'; x.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw, '-c:a', 'flac', '-sample_fmt', 's32',
                    '-bits_per_raw_sample', '24', f'{AUS}/{name}.flac'], check=True)
    os.remove(raw)
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f'{AUS}/{name}.flac', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    mess[name] = {'lufs': float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]),
                  'true_peak_dbtp': float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', o)[-1].replace('-inf', '-200'))}
json.dump(mess, open(f'{AUS}/me-messung.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(mess, indent=1, ensure_ascii=False))
