"""setzen.py BG.png OUT.mp4 SEK  FIGUR:clip.mp4:x_start:geschw_px_s:verzoeg_s [...]  (x = Bildmitte der Figur im Startbild, Clip-Figur steht bei x=960)
Freistellen per Grünschlüssel, weicher Rand, Grün-Entfärbung, Schlagschatten; auf Dreiern."""
import sys,cv2,numpy as np,subprocess
bg=cv2.resize(cv2.imread(sys.argv[1]),(1920,1080)); out=sys.argv[2]; sek=float(sys.argv[3]); N=int(round(sek*24))
figs=[]
for a in sys.argv[4:]:
    name,clip,x0,v,dl=a.split(':'); cap=cv2.VideoCapture(clip); fr=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fr.append(cv2.resize(f,(1920,1080),interpolation=cv2.INTER_LANCZOS4))
    figs.append((name,fr,float(x0),float(v),float(dl)))
def key(f):
    f32=f.astype(np.float32); b,g,r=f32[...,0],f32[...,1],f32[...,2]
    gr=g-np.maximum(r,b)                       # Grünüberhang
    a=np.clip(1-(gr-40)/60,0,1)                # >100 sicher Hintergrund, <40 sicher Figur
    a=cv2.GaussianBlur(a,(3,3),0)
    f32[...,1]=np.minimum(g,np.maximum(r,b)+10) # Grünsaum entfärben
    return f32,a
res=[]
for t in range(N):
    tt=t-(t%3)                                 # auf Dreiern
    o=bg.astype(np.float32).copy()
    for name,fr,x0,v,dl in figs:
        f,a=key(fr[min(tt,len(fr)-1)])
        s=max(0,tt/24-dl); dx=int(round(x0-960+v*s))
        M=np.float32([[1,0,dx],[0,1,0]])
        f=cv2.warpAffine(f,M,(1920,1080),borderValue=(0,0,0)); a=cv2.warpAffine(a,M,(1920,1080),borderValue=0)
        # Schatten: Ellipse unter den Füßen
        ys,xs=np.where(a>0.5)
        if len(ys):
            fy=ys.max(); cx=int(np.median(xs[ys>fy-40])) if (ys>fy-40).any() else int(xs.mean()); w=int((xs.max()-xs.min())*0.45)
            sh=np.zeros((1080,1920),np.float32); cv2.ellipse(sh,(cx+18,fy-4),(max(w,20),max(w//6,6)),0,0,360,1,-1); sh=cv2.GaussianBlur(sh,(31,31),0)
            o=o*(1-0.35*sh[...,None])
        o=o*(1-a[...,None])+f*a[...,None]
    res.append(np.clip(o,0,255).astype(np.uint8))
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in res: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print('OK',out,len(res))
