"""gesicht.py CLIP VON BIS -> JSON {bild:[y0,x0,y1,x1] in 1920x1080, mund_offen}"""
import sys,os,json,base64,cv2,urllib.request
cap=cv2.VideoCapture(sys.argv[1]);fr=[]
while True:
    ok,f=cap.read()
    if not ok:break
    fr.append(f)
a,b=int(sys.argv[2]),int(sys.argv[3]);res={};prev=None
for i in range(a,b+1):
    if prev is not None and (abs(fr[i].astype(int)-prev).mean()<0.5): continue
    prev=fr[i].astype(int)
    ok,buf=cv2.imencode('.jpg',fr[i])
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"image/jpeg","data":base64.b64encode(buf).decode()}},{"text":"Find the face of the hooded character (head only, from hairline/cap brim to chin). Return JSON {\"box_2d\":[ymin,xmin,ymax,xmax] normalised 0-1000, \"mund_offen\": true if the mouth is visibly open (teeth or dark mouth interior visible), \"mund_box\":[ymin,xmin,ymax,xmax] 0-1000 of the mouth or null}. If no face visible, box_2d null."}]}],"generationConfig":{"responseMimeType":"application/json"}}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key="+os.environ["GK"],data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    j=json.loads(json.loads(urllib.request.urlopen(r,timeout=120).read())["candidates"][0]["content"]["parts"][0]["text"])
    if isinstance(j,list): j=j[0]
    res[i]=j; print(i,j,flush=True)
json.dump(res,open(sys.argv[1].replace('.mp4','_gesichter.json'),'w'))
