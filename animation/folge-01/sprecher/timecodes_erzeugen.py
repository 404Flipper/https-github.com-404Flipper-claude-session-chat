"""Timecodes aller Untertitelzeilen der Gesamtfassung aus den Szenen-JSONs (24 fps, TC ab 0).
Aufruf aus animation/folge-01/szenen:  python3 ../sprecher/timecodes_erzeugen.py <alte_csv_fuer_stabile_IDs> <ausgabe.csv>
Untertitel mit "fortsetzung": true verlängern die vorige Zeile über den Schnitt (eine Zeile, eine ID).
Zeilen-IDs bleiben stabil: Eine Zeile, die schon eine ID hatte (gleicher Text), behält sie, auch wenn sie in eine Nachbareinstellung gewandert ist."""
import json, csv, sys
FPS = 24
def tc(f): s, ff = divmod(f, FPS); m, s = divmod(s, 60); h, m = divmod(m, 60); return f"{h:02d}:{m:02d}:{s:02d}:{ff:02d}"
alt = {r['text']: r['zeilen_id'] for r in csv.DictReader(open(sys.argv[1]))} if len(sys.argv) > 2 else {}
Z = []; t0 = 0.0
quellen = [('P00', f'v9/e0{i}.json', f'P0{i}') for i in range(1, 6)]
for b in range(1, 9):
    for s in json.load(open(f'block-{b:02d}/block.json'))['szenen']:
        quellen.append((f'B{b:02d}', f'block-{b:02d}/' + s['datei'], s['nr']))
for blk, datei, nr in quellen:
    d = json.load(open(datei))
    for u in d.get('untertitel', []):
        a, z = round((t0 + u['start']) * FPS), round((t0 + u['ende']) * FPS)
        if u.get('fortsetzung'):
            Z[-1]['z'] = z; Z[-1]['einst'] += '+' + nr; continue
        Z.append(dict(blk=blk, einst=nr, a=a, z=z, s0=round(t0 * FPS), s1=round((t0 + d['dauer']) * FPS), kursiv=u.get('kursiv', False), text=u['text']))
    t0 += d['dauer']
n = {}; rows = []
for r in Z:
    n[r['blk']] = n.get(r['blk'], 0) + 1
    zid = alt.get(r['text'], f"{r['blk']}-{n[r['blk']]:03d}")
    rows.append(dict(block=r['blk'], einstellung=r['einst'], zeilen_id=zid, ein_tc=tc(r['a']), aus_tc=tc(r['z']), ein_s=f"{r['a']/FPS:.3f}", aus_s=f"{r['z']/FPS:.3f}",
                     dauer_s=f"{(r['z']-r['a'])/FPS:.3f}", ein_bild=r['a'], aus_bild=r['z'], einstellung_ein_tc=tc(r['s0']), einstellung_aus_tc=tc(r['s1']),
                     kursiv='ja' if r['kursiv'] else 'nein', text=r['text']))
assert len({r['zeilen_id'] for r in rows}) == len(rows), 'doppelte IDs'
with open(sys.argv[-1], 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'Zeilen, Ende', tc(round(t0 * FPS)))
