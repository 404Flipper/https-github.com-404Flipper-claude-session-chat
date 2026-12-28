"""setzen3.py BG OUT SEK NAME:clip:startbild:dx:dy ...  Figuren gehen selbst (feste Kamera auf Grün), keine Verschiebung -> Fußhaftung aus dem Clip. Auf Dreiern. Reihenfolge = hinten nach vorn."""
import sys,cv2,numpy as np,subprocess
bg=cv2.resize(cv2.imread(sys.argv[1]),(1920,1080)); out=sys.argv[2]; N=int(round(float(sys.argv[3])*24))
def key(f):
    f32=f.astype(np.float32); b,g,r=f32[...,0],f32[...,1],f32[...,2]
    a=np.clip(1-((g-np.maximum(r,b))-40)/60,0,1); a=cv2.GaussianBlur(a,(3,3),0)
    f32[...,1]=np.minimum(g,np.maximum(r,b)+10); return f32,a
bgf=bg.astype(np.float32); hsvb=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)
lap=np.abs(cv2.Laplacian(cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY),cv2.CV_32F,ksize=3))
GRAS=(((hsvb[...,0]>=30)&(hsvb[...,0]<=85)&(hsvb[...,1]>60)&(hsvb[...,2]>110))&(lap>18)).astype(np.float32)   # helle Grashalme mit Struktur
figs=[]
for arg in sys.argv[4:]:
    n,c,s0,dx,dy=arg.split(':'); cap=cv2.VideoCapture(c); fr=[]
    while True:
        ok,f=cap.read()
        if not ok:break
        fr.append(f)
    figs.append((fr[int(s0):],float(dx),float(dy)))
res=[]
for t in range(N):
    tt=t-(t%3); o=bg.astype(np.float32).copy()
    for fr,dx,dy in figs:
        if tt>=len(fr): continue
        f,a=key(cv2.resize(fr[tt],(1920,1080),interpolation=cv2.INTER_LANCZOS4))
        M=np.float32([[1,0,dx],[0,1,dy]]); f=cv2.warpAffine(f,M,(1920,1080)); a=cv2.warpAffine(a,M,(1920,1080))
        ys,xs=np.where(a>0.5)
        if len(ys):
            fy=ys.max(); hh=fy-ys.min(); w=int((xs.max()-xs.min())*0.42); cx=int(xs[ys>fy-60].mean())
            sh=np.zeros((1080,1920),np.float32); cv2.ellipse(sh,(cx+12,fy-3),(max(w,20),max(w//6,6)),0,0,360,1,-1); sh=cv2.GaussianBlur(sh,(41,41),0)
            o=o*(1-0.25*sh[...,None])
            # Kontaktschatten je Sohle: Sohlenkante (unterste 3 %) nach unten verschmiert
            sole=np.zeros((1080,1920),np.float32); band=(a>0.5); band[:int(fy-0.03*hh)]=False
            sole[band]=1; sole=cv2.dilate(sole,np.ones((5,25),np.uint8)); sole=np.roll(sole,6,0); sole=cv2.GaussianBlur(sole,(0,0),5)
            o=o*(1-0.45*np.clip(sole,0,1)[...,None])
        o=o*(1-a[...,None])+f*a[...,None]
        # Füße im Gras: Grasspitzen der Kulisse über die untersten 14 px der Figur legen
        if len(ys):
            gz=np.zeros((1080,1920),np.float32); y0g=int(fy-14); gz[y0g:fy+4,max(0,xs.min()-10):xs.max()+10]=1
            gz*=GRAS; gz=cv2.GaussianBlur(gz,(3,3),0)
            o=o*(1-gz[...,None])+bgf*gz[...,None]
    res.append(np.clip(o,0,255).astype(np.uint8))
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in res: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print('OK',out,len(res))
