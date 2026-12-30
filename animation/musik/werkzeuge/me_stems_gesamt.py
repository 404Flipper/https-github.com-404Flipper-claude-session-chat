"""M&E-Stems der ganzen Folge 1 (Sprecherpaket Teil 6, Musikabteilung).

Setzt Prolog-Stems (aus song.js, Runde 12, ME_STEMS-Ausgabe me-*.wav) und Block-Stems (me_stems_bloecke.py)
aneinander, in der Reihenfolge und Länge von szenen/gesamt_zusammensetzen.py (v12):
  Gesamt-M&E = Prolog-Mischung Runde 12 (verlustfreie WAV, 27,0 s; v12 nimmt deren AAC-Kopie) + Blockmischung.
Die Stem-Summe weicht davon nur durch die Begrenzer (Prolog-Master, Block-Normierung) ab; dieser Unterschied wird als
eigener Stem „rest“ ausgegeben. Atmo + Musik + Effekte + Rest = Gesamt-M&E (bis auf Rundung).

Aufruf: python3 me_stems_gesamt.py <prolog-out> <prolog-mischung.wav> <bloecke-ordner> <ausgabe>
Schreibt FLAC 48 kHz / 24 bit, Stereo: F01_ME_gesamt, F01_ME_musik, F01_ME_atmo, F01_ME_effekte, F01_ME_rest, dazu me-messung.json.
"""
import json
import subprocess
import sys

import numpy as np

SR = 48000
PRO, PRO_MP4, BLK, AUS = sys.argv[1:5]
PROLOG_S = 27.0


def lade(f, af=None):
    a = ['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def laenge(x, n):
    y = np.zeros((n, 2), np.float32); k = min(n, len(x)); y[:k] = x[:k]; return y


NP = int(round(PROLOG_S * SR))
pro = {k: laenge(lade(f'{PRO}/me-{k}.wav'), NP) for k in ('musik', 'atmo', 'fx')}
blk = {k: lade(f'{BLK}/bloecke_{k}.wav') for k in ('musik', 'atmo', 'fx')}
pro_mix = laenge(lade(PRO_MP4), NP)  # verlustfreie Prolog-Mischung Runde 12 (27,0 s)
blk_mix = lade(f'{BLK}/bloecke_mix.wav')
NB = len(blk_mix)
stems = {k: np.concatenate([pro[k], laenge(blk[k], NB)]) for k in pro}
gesamt = np.concatenate([pro_mix, blk_mix])
stems['rest'] = gesamt - sum(stems.values())
db = lambda x: 10 * np.log10(np.mean(x.astype(np.float64) ** 2) + 1e-20)
mess = {'laenge_s': len(gesamt) / SR, 'bilder_24fps': len(gesamt) / SR * 24,
        'rest_unter_gesamt_db': round(db(stems['rest']) - db(gesamt), 1),
        'summe_gleich_gesamt_max_abweichung': float(np.abs(sum(stems.values()) - gesamt).max())}
namen = {'musik': 'F01_ME_musik', 'atmo': 'F01_ME_atmo', 'fx': 'F01_ME_effekte', 'rest': 'F01_ME_rest'}
for k, x in list(stems.items()) + [('gesamt', gesamt)]:
    name = namen.get(k, 'F01_ME_gesamt')
    raw = f'{AUS}/{name}.f32'; x.astype(np.float32).tofile(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw, '-c:a', 'flac', '-sample_fmt', 's32', '-bits_per_raw_sample', '24', f'{AUS}/{name}.flac'], check=True)
    subprocess.run(['rm', raw])
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f'{AUS}/{name}.flac', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    import re
    mess[name] = {'lufs': float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), 'true_peak_dbtp': float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', r)[-1].replace('-inf', '-200'))}
json.dump(mess, open(f'{AUS}/me-messung.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(mess, indent=1, ensure_ascii=False))
