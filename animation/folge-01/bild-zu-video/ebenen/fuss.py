"""fuss.py CLIP -> misst je Bild die Sohlen (unterste 4 % der Figur), verfolgt die Standfuß-Bewegung; gibt Gleitgeschwindigkeit px/Bild (Originalclip 1280 breit -> x1.5)."""
import sys,cv2,numpy as np,json
cap=cv2.VideoCapture(sys.argv[1]);pts=[]
while True:
    ok,f=cap.read()
    if not ok:break
    f=f.astype(np.int32); a=(f[...,1]-np.maximum(f[...,0],f[...,2]))<60
    ys,xs=np.where(a); 
    if len(ys)==0: pts.append(None); continue
    y1=ys.max(); h=y1-ys.min(); band=a[int(y1-0.04*h):y1+1]
    n,l,st,c=cv2.connectedComponentsWithStats(band.astype(np.uint8))
    blobs=sorted([(st[k,0],st[k,0]+st[k,2]) for k in range(1,n) if st[k,4]>30])
    pts.append(dict(y1=int(y1),h=int(h),blobs=[list(map(int,b)) for b in blobs]))
# Standfuß: Blob am Boden, verfolge dessen rechte Kante (Zehe) über Folgebilder
d=[]
for i in range(1,len(pts)):
    if not pts[i] or not pts[i-1]: continue
    for b in pts[i]['blobs']:
        # nächster Blob im Vorbild
        c=min(pts[i-1]['blobs'],key=lambda q:abs((q[0]+q[1])/2-(b[0]+b[1])/2))
        dx=(b[0]+b[1])/2-(c[0]+c[1])/2
        if abs(dx)<25: d.append(dx)
d=np.array(d); print('Bilder',len(pts),'Sohlen-dx Median %.2f  Mittel %.2f  (neg = Fuß gleitet nach links)'%(np.median(d),d.mean()),'Figurhöhe',pts[0]['h'] if pts[0] else None)
neg=d[d<-0.5]; print('Standphasen-Gleiten Median %.2f px/Bild bei 1280 -> %.1f px/s in 1920'%(np.median(neg),-np.median(neg)*1.5*24) if len(neg) else 'kein Gleiten')
