import cv2, numpy as np, subprocess
cap=cv2.VideoCapture('e075a_zweier.mp4'); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
def grau(f):
    o=f.astype(np.float32).copy(); yy,xx=np.mgrid[:f.shape[0],:f.shape[1]]
    lum=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    for cx,cy,rx,ry in [(1207,429,8.5,10.5),(1143,425,7.5,9)]:
        e=((xx-cx)/rx)**2+((yy-cy)/ry)**2<1
        m=e&(lum<175)
        w=cv2.GaussianBlur(m.astype(np.float32),(0,0),0.6)
        g=np.clip(lum*1.45+18,0,235)
        tgt=np.stack([g*0.98,g*0.99,g*1.0],-1)   # Neutralgrau wie #8A8784
        o=o*(1-w[...,None])+tgt*w[...,None]
    return o.astype(np.uint8)
f28,f29=grau(fr[28]),grau(fr[29])
seq=fr[:28]+[f28,f29]+[f29]*34    # 64 Bilder = 2,67 s, Halte 28+29+34 = 36 Bilder = 1,5 s
cv2.imwrite('iris_cmp3.png',cv2.resize(np.hstack([fr[29][380:480,1110:1260],f29[380:480,1110:1260]]),(900,300),interpolation=cv2.INTER_NEAREST))
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','e075a_zweier_2_67s.mp4'],stdin=subprocess.PIPE)
for f in seq: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(len(seq),'Bilder',len(seq)/24,'s', 'gleich 28/29:', np.abs(fr[28].astype(int)-fr[29]).mean())
