"""segment.py BILD PREFIX 'beschreibung1;beschreibung2;...' -> PREFIX_i.png Masken (Gemini-Segmentierung)"""
import sys,os,json,base64,urllib.request,cv2,numpy as np,io
img=cv2.resize(cv2.imread(sys.argv[1]),(1920,1080)); pre=sys.argv[2]; namen=sys.argv[3].split(';')
ok,buf=cv2.imencode('.jpg',img)
t=("Give the segmentation masks for these characters, one entry per character in this order: "+"; ".join(f"[{i}] {n}" for i,n in enumerate(namen))+
   ". Output a JSON list, each entry with keys \"label\" (the index as string), \"box_2d\" [ymin,xmin,ymax,xmax] normalised 0-1000 and \"mask\" (a base64 PNG probability mask for the box). The mask must cover the whole body incl. clothes, props held and feet, but not shadows.")
body={"contents":[{"parts":[{"inline_data":{"mime_type":"image/jpeg","data":base64.b64encode(buf).decode()}},{"text":t}]}],"generationConfig":{"responseMimeType":"application/json","temperature":0,"maxOutputTokens":65536,"thinkingConfig":{"thinkingBudget":0}}}
r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key="+os.environ["GK"],json.dumps(body).encode(),{"Content-Type":"application/json"})
try: d=json.load(urllib.request.urlopen(r,timeout=600))
except urllib.error.HTTPError as e: print(e.read()[:500]); raise
c=d["candidates"][0]; print("Ende",c.get("finishReason"),d.get("usageMetadata",{}).get("candidatesTokenCount")); j=json.loads(c["content"]["parts"][-1]["text"])
for e in j:
    i=int(e["label"]); y0,x0,y1,x1=e["box_2d"]; y0,y1=int(y0*1.08),int(y1*1.08); x0,x1=int(x0*1.92),int(x1*1.92)
    s=e["mask"].split(",")[-1]; m=cv2.imdecode(np.frombuffer(base64.b64decode(s),np.uint8),cv2.IMREAD_GRAYSCALE)
    full=np.zeros((1080,1920),np.uint8); full[y0:y1,x0:x1]=cv2.resize(m,(x1-x0,y1-y0))
    cv2.imwrite(f"{pre}_{i}.png",full); print(i,namen[i],(x0,y0,x1,y1),int((full>127).sum()))
