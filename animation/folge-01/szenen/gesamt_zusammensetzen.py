import json, os, subprocess, sys
sys.path.insert(0, '.')
from zeichenwerkstatt import ton, block
F = '../folge-01/'
fassungen = [('Prolog', F+'ergebnis/v10/beerenkrieg-f01-prolog-v10.mp4', None),
             ('Block 01', F+'ergebnis/block-01/v2/block-01.mp4', F+'szenen/block-01/block.json'),
             ('Block 02', F+'ergebnis/block-02/v3/block-02.mp4', F+'szenen/block-02/block.json'),
             ('Block 03', F+'ergebnis/block-03/v2/block-03.mp4', F+'szenen/block-03/block.json'),
             ('Block 04', F+'ergebnis/block-04/v3/block-04.mp4', F+'szenen/block-04/block.json'),
             ('Block 05', F+'ergebnis/block-05/v3/block-05.mp4', F+'szenen/block-05/block.json'),
             ('Block 06', F+'ergebnis/block-06/v4/block-06.mp4', F+'szenen/block-06/block.json'),
             ('Block 07', F+'ergebnis/block-07/v2/block-07.mp4', F+'szenen/block-07/block.json'),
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
subprocess.run(['ffmpeg','-v','error','-y','-i',fassungen[0][1],'-vn','-ar','48000','-ac','2',A+'prolog.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'prolog.wav','-i',A+'bloecke.wav','-filter_complex','[0:a][1:a]concat=n=2:v=0:a=1[a]','-map','[a]',A+'roh.wav'],check=True)
ton.normieren(A+'roh.wav', A+'gesamt.wav', -16.0)
# Bild: alle Fassungen aneinander
with open(A+'liste.txt','w') as f:
    for _, mp4, _ in fassungen: f.write(f"file '{os.path.abspath(mp4)}'\n")
# Bildgenau: jede Fassung auf ihre Sollbildzahl (Dauer x 24) getrimmt; der Prolog (646 Bilder) wird in der Abblende
# um geklonte Endbilder auf 27,0 s = 648 Bilder verlängert. Kein concat-Demuxer (der füllt über die Containerdauer auf).
soll = [648] + [round(sum(json.load(open(os.path.join(os.path.dirname(bj), s['datei'])))['dauer'] for s in json.load(open(bj))['szenen']) * 24) for _, _, bj in fassungen[1:]]
eing, filt = [], []
for i, ((_, mp4, _), n) in enumerate(zip(fassungen, soll)):
    eing += ['-i', mp4]
    filt.append(f"[{i}:v]tpad=stop_mode=clone:stop=24,trim=end_frame={n},setpts=PTS-STARTPTS,fps=24[v{i}]")
filt.append(''.join(f'[v{i}]' for i in range(len(soll))) + f"concat=n={len(soll)}:v=1:a=0[v]")
subprocess.run(['ffmpeg','-v','error','-y',*eing,'-filter_complex',';'.join(filt),'-map','[v]','-an','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',A+'bild.mp4'],check=True)
n = int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',A+'bild.mp4'],capture_output=True,text=True).stdout)
assert n == sum(soll), (n, sum(soll)); print('Bilder', n, 'Teilgrenzen', [sum(soll[:k]) for k in range(1, len(soll))])
json.dump({"fassungen":[(n,m) for n,m,_ in fassungen],"saetze":zeiten}, open(A+'meta.json','w'), ensure_ascii=False, indent=1)
print('ok', t0)
