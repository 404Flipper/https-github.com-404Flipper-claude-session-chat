import json, os, subprocess, sys
sys.path.insert(0, '.')
from zeichenwerkstatt import ton, block
F = '../folge-01/'
fassungen = [('Prolog', F+'ergebnis/v11/beerenkrieg-f01-prolog-v11.mp4', None),
             ('Block 01', F+'ergebnis/block-01/v6/block-01.mp4', F+'szenen/block-01/block.json'),
             ('Block 02', F+'ergebnis/block-02/v5/block-02.mp4', F+'szenen/block-02/block.json'),
             ('Block 03', F+'ergebnis/block-03/v6/block-03.mp4', F+'szenen/block-03/block.json'),
             ('Block 04', F+'ergebnis/block-04/v5/block-04.mp4', F+'szenen/block-04/block.json'),
             ('Block 05', F+'ergebnis/block-05/v8/block-05.mp4', F+'szenen/block-05/block.json'),
             ('Block 06', F+'ergebnis/block-06/v9/block-06.mp4', F+'szenen/block-06/block.json'),
             ('Block 07', F+'ergebnis/block-07/v6/block-07.mp4', F+'szenen/block-07/block.json'),
             ('Block 08', F+'ergebnis/block-08/v5/block-08.mp4', F+'szenen/block-08/block.json')]
A = '/tmp/claude-0/s/985919070159/gesamt/'; os.makedirs(A, exist_ok=True)
einst, zeiten = [], []
t0 = 27.0
for name, mp4, bj in fassungen[1:]:
    b = json.load(open(bj)); basis = os.path.dirname(bj)
    for s in b['szenen']:
        sp = json.load(open(os.path.join(basis, s['datei'])))
        einst.append({"dauer": sp["dauer"], "atmo": s.get("atmo", "wind"), "geraeusche": s.get("geraeusche", []), "untertitel": sp.get("untertitel", []),
                      "musik": s.get("musik", True), **({"akkord": s["akkord"]} if "akkord" in s else {})})
        zeiten += [{"text": u["text"], "start": round(t0 + u["start"], 2), "ende": round(t0 + u["ende"], 2)} for u in sp.get("untertitel", [])]
        t0 += sp["dauer"]
ton.block_ton(einst, A+'bloecke.wav', {"lautheit": -16})
# Prolog-Ton (v10, unter den Sätzen ≥ 6 dB geduckt) + Blockton ohne Lücke
PROLOG_TON = F+'ergebnis/v7-musik-12/beerenkrieg-f01-prolog-v7-musik-12.mp4'  # Filmmusik Runde 12 (Musikabteilung 7e9effd, Leitmotive, von Sir abgenommen), unverändert, ohne Limiter
subprocess.run(['ffmpeg','-v','error','-y','-i',PROLOG_TON,'-vn','-ar','48000','-ac','2','-af','apad=whole_dur=27,atrim=end=27',A+'prolog.wav'],check=True)  # AAC-Spur ist 26,987 s: auf 27,0 s auffüllen; Höhen −9 dB ab 2 kHz = Wind (Musik liegt unter 1,1 kHz)
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'prolog.wav','-i',A+'bloecke.wav','-filter_complex','[0:a][1:a]concat=n=2:v=0:a=1[a]','-map','[a]',A+'roh.wav'],check=True)
prolog_saetze = []
_t = 0.0
for _i in range(1, 6):
    _d = json.load(open(F+f'szenen/v9/e0{_i}.json'))
    prolog_saetze += [{'start': _t + u['start'], 'ende': _t + u['ende']} for u in _d.get('untertitel', [])]
    _t += _d['dauer']
# freigegebene Prolog-Mischung bleibt unverändert; die Blöcke sind in block_ton bereits ausgeglichen (10-dB-Fenster, Gate)
import shutil; shutil.copy(A+'roh.wav', A+'gesamt.wav')  # Prolog und Blöcke liegen je bei −16 LUFS; kein Limiter über die freigegebene Prolog-Mischung
# Bild: alle Fassungen aneinander
with open(A+'liste.txt','w') as f:
    for _, mp4, _ in fassungen: f.write(f"file '{os.path.abspath(mp4)}'\n")
# Bildgenau: jede Fassung auf ihre Sollbildzahl (Dauer x 24) getrimmt; der Prolog (646 Bilder) wird in der Abblende
# um geklonte Endbilder auf 27,0 s = 648 Bilder verlängert. Kein concat-Demuxer (der füllt über die Containerdauer auf).
soll = [648] + [round(sum(json.load(open(os.path.join(os.path.dirname(bj), s['datei'])))['dauer'] for s in json.load(open(bj))['szenen']) * 24) for _, _, bj in fassungen[1:]]
# Rohbild-Strom: jede Fassung wird mit genau ihrer Bildzahl dekodiert (fehlende Endbilder = letztes Bild geklont)
# und ohne Zeitstempel in einen Encoder geschrieben. So kann kein Bild hinzukommen oder verloren gehen.
GR = 1920 * 1080 * 3 // 2
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r','24','-i','-',
                        '-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',A+'bild.mp4'], stdin=subprocess.PIPE)
for (_, mp4, _), n in zip(fassungen, soll):
    dec = subprocess.Popen(['ffmpeg','-v','error','-i',mp4,'-map','0:v','-vsync','passthrough','-frames:v',str(n),'-f','rawvideo','-pix_fmt','yuv420p','-'], stdout=subprocess.PIPE)
    k, letztes = 0, None
    while True:
        f = dec.stdout.read(GR)
        if len(f) < GR: break
        enc.stdin.write(f); letztes = f; k += 1
    dec.wait()
    print(os.path.basename(mp4), 'dekodiert', k, 'soll', n)
    assert n - 3 <= k <= n
    for _ in range(n - k): enc.stdin.write(letztes)
enc.stdin.close(); assert enc.wait() == 0
n = int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',A+'bild.mp4'],capture_output=True,text=True).stdout)
assert n == sum(soll), (n, sum(soll)); print('Bilder', n, 'Teilgrenzen', [sum(soll[:k]) for k in range(1, len(soll))])
json.dump({"fassungen":[(n,m) for n,m,_ in fassungen],"saetze":zeiten}, open(A+'meta.json','w'), ensure_ascii=False, indent=1)
print('ok', t0)
