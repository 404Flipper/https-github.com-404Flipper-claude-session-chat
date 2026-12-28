"""lauf.py NR KEY PROMPT SEK BLICK(links|rechts|-) VERSUCHE [NACHBARN...] : erzeugen -> Zweier -> Richtung -> Logik; behält den ersten bestandenen."""
import sys,subprocess,json,re,numpy as np,cv2,os
sys.path.insert(0,'/tmp/claude-0/s/198282508977/scratchpad/gem'); import video_nach as v
nr,key,prompt,sek,blick,vers=sys.argv[1:7]; nb=sys.argv[7:]; sek=float(sek)
def bgdx(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=480:270,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,270,480).astype(float); t=0
    for i in range(0,len(a)-2,2):
        x,y=a[i][:90],a[i+2][:90]; F=np.fft.fft2(x)*np.conj(np.fft.fft2(y)); r=np.abs(np.fft.ifft2(F/(np.abs(F)+1e-9)))
        dy,dx=np.unravel_index(np.argmax(r),r.shape); t+= dx-480 if dx>240 else dx
    return t
for k in range(int(vers)):
    roh=f'clipL_{nr}_{k}.mp4'
    r=subprocess.run(['python3','omni.py',roh,prompt,key],capture_output=True,text=True); print(r.stdout.strip()[-80:],flush=True)
    open('../pilot53/kassenbuch.txt','a').write(f"Video {nr} Versuch {k} ({sek}s) ~{0.42*sek:.2f} EUR\n")
    if not os.path.exists(roh): continue
    anker=cv2.imread(key); fr=v.bilder(roh)[:int(round(sek*24))]
    fr=[v.farbstich_weg(cv2.resize(f,(1920,1080),interpolation=cv2.INTER_LANCZOS4),anker) for f in fr]
    fr=v.auf_zweien(fr); out=f'e{nr}_L{k}.mp4'
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    d=bgdx(out); ok_r = blick=='-' or (blick=='links' and d<=10) or (blick=='rechts' and d>=-10)
    print(nr,k,'Hintergrund dx',d,'Richtung',('ok' if ok_r else 'RUECKWAERTS'),json.dumps(v.urteil(v.messen(fr,fr[0]))),flush=True)
    if not ok_r: continue
    l=subprocess.run(['python3','logik.py',nr,out]+nb,capture_output=True,text=True); print(l.stdout,flush=True)
    os.replace(f'e{nr}_logik.json',f'e{nr}_L{k}_logik.json')
    if l.returncode==0: print(nr,'BESTANDEN',out); sys.exit(0)
print(nr,'NICHT BESTANDEN'); sys.exit(1)
