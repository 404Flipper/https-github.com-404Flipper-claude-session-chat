import cv2, numpy as np, subprocess
cap=cv2.VideoCapture('clip_a.mp4'); src=[]
while True:
    ok,f=cap.read()
    if not ok: break
    src.append(f)
src=src[:144]
ZIEL=cv2.cvtColor(np.uint8([[[0x2A,0x68,0xE8]]]),cv2.COLOR_BGR2LAB)[0,0].astype(np.float32)  # #E8682A in BGR
def licht(f):
    f=cv2.resize(f,(1920,1080),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    f*=np.array([0.92,1.05,1.10],np.float32); return np.clip(f,0,255).astype(np.uint8)
def bmaske(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v=cv2.split(hsv)
    m=((h>=4)&(h<=15)&(s>170)&(v>170)).astype(np.uint8)
    m[:, 1350:]=0; m[:420, 1150:]=0
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros(n,bool); keep[1:]=st[1:,cv2.CC_STAT_AREA]<2500
    return keep[lab]
def beeren(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v=[c.astype(np.float32) for c in cv2.split(hsv)]
    m=bmaske(f).astype(np.float32)
    if m.sum()<200: return f,None
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32); med=np.median(lab[m>0],0)
    d=ZIEL-med; d=np.clip(d,-0.10*np.abs(med),0.10*np.abs(med))
    # weiche Maske, auch Schatten der Beeren (dunklere Töne) mitnehmen, aber schwächer
    mw=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)),(0,0),2.0)
    mw=(mw*((h>=2)&(h<=18)&(s>110))).clip(0,1)[...,None]
    out=np.clip(lab+d*mw,0,255).astype(np.uint8); return cv2.cvtColor(out,cv2.COLOR_LAB2BGR),med
def de(f):
    m=bmaske(f)
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32)[m]
    if len(lab)<200: return None
    L=lab.copy(); L[:,0]*=100/255; L[:,1:]-=128; Z=ZIEL.copy(); Z[0]*=100/255; Z[1:]-=128
    return float(np.linalg.norm(np.median(L,0)-Z))
idx=[i-(i%2) for i in range(144)]
idx=[71 if j==72 else j for j in idx]   # Auflage 1: Geisterbild 72 ersetzen
fertig={}; vor=[];nach=[]
for j in sorted(set(idx)):
    f=licht(src[j]); a=de(f); g,_=beeren(f); b=de(g); fertig[j]=g
    if a is not None: vor.append(a); nach.append(b)
print('Beeren dE vorher median %.1f max %.1f | nachher median %.1f max %.1f'%(np.median(vor),max(vor),np.median(nach),max(nach)))
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','pilot53_zweier_v2.mp4'],stdin=subprocess.PIPE)
for j in idx: p.stdin.write(fertig[j].tobytes())
p.stdin.close(); p.wait()
cv2.imwrite('key_v2.png', beeren(licht(src[0]))[0])
