"""90er-Filter: Zelschattierung (Helligkeit in Stufen), kräftigere Konturen, gedämpfte Farben, Filmkorn, leichte Weichheit.
neunziger.py IN.mp4 OUT.mp4"""
import sys,cv2,numpy as np,subprocess
src,out=sys.argv[1:3]
cap=cv2.VideoCapture(src); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
rng=np.random.default_rng(7); korn=None
def filt(f,i):
    g=cv2.bilateralFilter(f,9,40,7)                      # Flächen beruhigen
    lab=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]
    stufen=np.array([60,120,175,225],np.float32)         # harte Licht-/Schattenkante
    q=stufen[np.argmin(np.abs(L[...,None]-stufen),axis=2)]
    lab[...,0]=0.30*q+0.70*L                              # nicht ganz flach, Aquarell bleibt erkennbar
    lab[...,1]=128+(lab[...,1]-128)*0.92; lab[...,2]=128+(lab[...,2]-128)*0.92   # 15 % weniger Sättigung
    o=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    # Konturen: dunkle Linien des Originals verstärken
    grau=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    linie=cv2.adaptiveThreshold(grau,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,11,20)
    linie=cv2.GaussianBlur(cv2.dilate(linie,np.ones((2,2),np.uint8)),(3,3),0).astype(np.float32)[...,None]/255
    o=o*(1-0.45*linie)+np.array([40,30,42],np.float32)*0.45*linie   # Pflaumen-Tinte #2A1E28
    # Fernsehbild: leichte Weichheit, Schwarzwert angehoben, warmer Stich
    o=cv2.GaussianBlur(o,(0,0),0.6)
    o=o*0.95+8; o[...,2]*=1.03; o[...,0]*=0.97
    # Filmkorn, auf Zweiern mit dem Bild wechselnd
    n=rng.normal(0,3,(540,960,1)).astype(np.float32); n=cv2.resize(n,(1920,1080))[...,None]
    o=o+n
    return np.clip(o,0,255).astype(np.uint8)
res=[]; last=None
for i,f in enumerate(fr):
    if i%2==0 or last is None or np.abs(f.astype(np.int16)-fr[i-1]).mean()>0.5: last=filt(f,i)
    res.append(last)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in res: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
k=len(fr)*3//4; cv2.imwrite(out.replace('.mp4','_bild.png'),np.hstack([fr[k],res[k]]))
