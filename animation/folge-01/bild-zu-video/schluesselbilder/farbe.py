"""Maskierte Farbangleichung: Pixel nahe Ist-Farbe (ΔE < radius) Richtung Soll verschieben, weich, optional ROI.
farbe.py ein aus IST SOLL RADIUS [ROI-JSON]"""
import cv2, numpy as np, sys, json
def lab_hex(h):
    b=np.uint8([[[int(h[5:7],16),int(h[3:5],16),int(h[1:3],16)]]]); return cv2.cvtColor(b,cv2.COLOR_BGR2LAB)[0,0].astype(np.float32)
def norm(L): L=L.copy(); L[...,0]*=100/255; L[...,1:]-=128; return L
f=cv2.imread(sys.argv[1]); ist,soll,rad=lab_hex(sys.argv[3]),lab_hex(sys.argv[4]),float(sys.argv[5])
roi=json.loads(sys.argv[6]) if len(sys.argv)>6 else None
lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32)
dist=np.linalg.norm(norm(lab)-norm(ist),axis=2)
w=np.clip(1-(dist/rad)**2,0,1)
if roi:
    r=np.zeros_like(w)
    for x0,y0,x1,y1 in roi: r[y0:y1,x0:x1]=1
    w*=cv2.GaussianBlur(r,(0,0),3)
w=cv2.GaussianBlur(w,(0,0),1.0)
m=w>0.5; vor=np.linalg.norm(np.median(norm(lab)[m],0)-norm(soll)) if m.sum() else -1
neu=np.clip(lab+(soll-ist)*w[...,None],0,255).astype(np.uint8)
out=np.where(w[...,None]>0.004,cv2.cvtColor(neu,cv2.COLOR_LAB2BGR),f)
lab2=cv2.cvtColor(out,cv2.COLOR_BGR2LAB).astype(np.float32)
nach=np.linalg.norm(np.median(norm(lab2)[m],0)-norm(soll)) if m.sum() else -1
print(sys.argv[3],'->',sys.argv[4],'Pixel',int(m.sum()),'dE vorher %.1f nachher %.1f'%(vor,nach))
cv2.imwrite(sys.argv[2],out)
