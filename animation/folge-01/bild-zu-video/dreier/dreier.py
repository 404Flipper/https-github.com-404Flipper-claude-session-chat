"""dreier.py IN.mp4 OUT.mp4 [SEK] : auf Dreiern (8 Zeichnungen/s), Schlüsselposen (Bewegungsminima/-umkehr) 5 Bilder gehalten; kein Standbild > 1,5 s."""
import sys,cv2,numpy as np,subprocess
src,out=sys.argv[1:3]; cap=cv2.VideoCapture(src); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
n=len(fr) if len(sys.argv)<4 else int(round(float(sys.argv[3])*24)); fr=fr[:n]
klein=[cv2.resize(f,(240,135)).astype(np.int16) for f in fr]
e=[0.0]+[float(np.abs(klein[i]-klein[i-1]).mean()) for i in range(1,n)]
# geglättete Bewegungsenergie; Schlüsselposen = lokale Minima mit Bewegung davor und danach
es=np.convolve(e,np.ones(5)/5,'same')
keys=[]
for i in range(6,n-6):
    if es[i]==es[i-6:i+7].min() and es[i-6:i].max()>es[i]*1.4:
        if not keys or i-keys[-1]>=10: keys.append(i)
res=[];i=0
while len(res)<n:
    src_i=min(i,n-1)
    halt=5 if any(abs(src_i-k)<=1 for k in keys) else 3
    res+=[fr[src_i]]*halt; i+=halt
res=res[:n]
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{fr[0].shape[1]}x{fr[0].shape[0]}','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in res: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
zeich=1+sum(1 for a,b in zip(res,res[1:]) if np.abs(a.astype(np.int16)-b).mean()>0.5)
print(out,'Bilder',n,'Zeichnungen',zeich,'je s',round(zeich/(n/24),1),'Schlüsselposen',keys)
