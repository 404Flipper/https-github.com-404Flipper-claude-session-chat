import cv2, numpy as np, sys
ZIEL=cv2.cvtColor(np.uint8([[[0x2A,0x68,0xE8]]]),cv2.COLOR_BGR2LAB)[0,0].astype(np.float32)
def maske(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v=cv2.split(hsv)
    m=((h>=4)&(h<=15)&(s>170)&(v>170)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m); keep=np.zeros(n,bool); keep[1:]=st[1:,cv2.CC_STAT_AREA]<4000
    m=keep[lab]
    if ROI is not None:
        r=np.zeros_like(m)
        for x0,y0,x1,y1 in ROI: r[y0:y1,x0:x1]=True
        m&=r
    return m, h, s
def de(f,m):
    L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32)[m]; L[:,0]*=100/255; L[:,1:]-=128
    Z=ZIEL.copy(); Z[0]*=100/255; Z[1:]-=128; return float(np.linalg.norm(np.median(L,0)-Z))
import json
ROI=json.loads(sys.argv[3]) if len(sys.argv)>3 else None
f=cv2.imread(sys.argv[1]); m,h,s=maske(f)
if m.sum()<100: print(sys.argv[1],'keine Beeren'); cv2.imwrite(sys.argv[2],f); sys.exit()
vor=de(f,m)
for _ in range(3):
    lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32); d=ZIEL-np.median(lab[m],0)
    mw=cv2.GaussianBlur(cv2.dilate(m.astype(np.float32),np.ones((7,7),np.uint8)),(0,0),2.0)
    mw=(mw*((h>=2)&(h<=18)&(s>110))).clip(0,1)
    if ROI is not None:
        r=np.zeros_like(mw)
        for x0,y0,x1,y1 in ROI: r[y0:y1,x0:x1]=1
        mw*=r
    mw=mw[...,None]
    neu=cv2.cvtColor(np.clip(lab+d*mw,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    f=np.where(mw>0.004,neu,f); m,h,s=maske(f)
print(sys.argv[1],'Beerenpixel',int(m.sum()),'dE vorher %.1f nachher %.1f'%(vor,de(f,m)))
cv2.imwrite(sys.argv[2],f)
