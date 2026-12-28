"""pruefung.py NR CLIP SCHLUESSELBILD [VORCLIP] -> eNNN_gemini_pruefung.json ; Exit 1 bei REDO.
Prompt aus dem Werkstatt-Auftrag (Feld gemini_pruefung), Sirs Anordnung 00:45 UTC: gut anzusehen, menschlich, nicht künstlich."""
import base64,json,os,subprocess,sys,urllib.request
K=os.environ["GK"]; R="/home/user/https-github.com-404Flipper-claude-session-chat"
nr,clip,kb=sys.argv[1:4]; vor=sys.argv[4] if len(sys.argv)>4 else None
git=lambda p: subprocess.run(["git","-C",R,"show",f"origin/claude/beerenkrieg-assets:animation/folge-01/{p}"],capture_output=True).stdout
a=json.loads(git(f"video-auftraege/e{nr}.json")); b64=lambda b: base64.b64encode(b).decode()
dauer=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",clip],capture_output=True,text=True).stdout)
prompt=a["gemini_pruefung"]["prompt"].replace("5-second",f"{dauer:.1f}-second")
parts=[{"text":prompt},{"text":"The clip:"},{"inline_data":{"mime_type":"video/mp4","data":b64(open(clip,"rb").read())}},
       {"text":"Key frame / shot design:"},{"inline_data":{"mime_type":"image/png","data":b64(open(kb,"rb").read())}}]
for p in a["schluesselbild"]["anhaenge"]:
    if "figuren" in p:
        b=git(p)
        if b: parts+= [{"text":"Model sheet "+p.split('/')[-1]+":"},{"inline_data":{"mime_type":"image/png" if p.endswith("png") else "image/jpeg","data":b64(b)}}]
if vor:
    subprocess.run(["ffmpeg","-loglevel","error","-y","-sseof","-0.05","-i",vor,"-frames:v","1",f"pr_{nr}_vor.jpg"],check=True)
    parts+= [{"text":"Last frame of the previous clip:"},{"inline_data":{"mime_type":"image/jpeg","data":b64(open(f"pr_{nr}_vor.jpg","rb").read())}}]
body={"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json","temperature":0}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=900)); j=json.loads(d["candidates"][0]["content"]["parts"][-1]["text"])
if isinstance(j,list): j=j[0]
sc=[j.get(k,0) for k in ["logic","grounding","human_feel","model","beauty"]]
j["verdict"]="PASS" if min(sc)>=4 else "REDO"; j["clip"]=os.path.basename(clip); j["modell"]="gemini Videoerkennung (flash)"
out=os.path.splitext(clip)[0]+"_gemini_pruefung.json"; json.dump(j,open(out,"w"),ensure_ascii=False,indent=1)
print(nr,j["verdict"],dict(zip(["logic","grounding","human_feel","model","beauty"],sc)))
for p in j.get("problems",[]): print("  ",p)
sys.exit(0 if j["verdict"]=="PASS" else 1)
