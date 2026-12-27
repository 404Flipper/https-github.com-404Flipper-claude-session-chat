"""Schlüsselbilder aus den Video-Aufträgen der Werkstatt. stapel.py NR [NR ...]"""
import base64, json, os, subprocess, sys, urllib.request
R="/home/user/https-github.com-404Flipper-claude-session-chat"; K=os.environ["GK"]
EXTRA=__import__("json").load(open("extra.json"))
ZUSATZ={"cali":" Cali has GREY eyes (not brown) and smooth cheeks without any marks or scar lines."}
def git(p): return subprocess.run(["git","-C",R,"show",f"origin/claude/beerenkrieg-assets:animation/folge-01/{p}"],capture_output=True).stdout
for nr in sys.argv[1:]:
    d=json.loads(git(f"video-auftraege/e{nr}.json")); s=d["schluesselbild"]; prompt=s["prompt"]
    for fig,z in ZUSATZ.items():
        if fig in prompt.lower(): prompt+=z
    prompt+=" "+EXTRA.get(nr,"")+" Draw NO props or objects that are not named in this prompt (no potion bottles, no loose berry piles)."
    parts=[{"text":prompt}]
    for a in s["anhaenge"]:
        b=git(a)
        if not b: print(nr,"Anhang fehlt",a); continue
        parts.append({"inline_data":{"mime_type":"image/png" if a.endswith("png") else "image/jpeg","data":base64.b64encode(b).decode()}})
    body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9","imageSize":"2K"}}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
    try: dd=json.load(urllib.request.urlopen(r,timeout=400))
    except urllib.error.HTTPError as e: print(nr,"FEHLER",e.code,e.read()[:200]); continue
    for p in dd["candidates"][0]["content"]["parts"]:
        if "inlineData" in p: open(f"kb_{nr}_roh2.png","wb").write(base64.b64decode(p["inlineData"]["data"])); print(nr,"OK",flush=True)
    open(f"kb_{nr}_prompt2.txt","w").write(prompt)
