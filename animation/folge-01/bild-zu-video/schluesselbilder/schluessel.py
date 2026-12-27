"""Schlüsselbild für Bild-zu-Video aus einem Zeichenauftrag. Aufruf: schluessel.py NR 'Zusatz-Regie'"""
import base64, json, os, sys, urllib.request
G="/tmp/claude-0/s/198282508977/scratchpad/gem"; R="/home/user/https-github.com-404Flipper-claude-session-chat"
K=os.environ["GK"]; nr=sys.argv[1]; regie=sys.argv[2]
d=json.load(open(f"{G}/auftraege/e{nr}.json")); hg=d["hintergrund"]
def part(p, mime=None):
    mime = mime or ("image/png" if p.endswith("png") else "image/jpeg")
    return {"inline_data":{"mime_type":mime,"data":base64.b64encode(open(p,"rb").read()).decode()}}
bilder=[]; texte=[]
ref=hg.get("referenz","")
if ref.endswith((".png",".jpg")):
    bilder.append(part(f"{R}/animation/folge-01/video-prompts/assets/kulissen/{os.path.basename(ref)}"))
    texte.append(f"IMAGE {len(bilder)}: the background painting. Use it as the setting, same painting style and light.")
for fg in d["figuren"]:
    bilder.append(part(f"{G}/ref/{fg['sheet']}")); texte.append(f"IMAGE {len(bilder)}: model sheet of {fg['name'].capitalize()}.")
fig=" ".join(f"{fg['name'].capitalize()} ({fg['ansicht']}): {fg['fest']}. Pose in this key frame: {next(s['pose'] for s in fg['folge'] if 'pose' in s)}." for fg in d["figuren"])
prompt=f"""Draw ONE finished key frame for an anime shot, 16:9, 1990s TV anime cel style: clean dark plum ink outlines, flat cel colours with one hard shadow tone, warm hand-painted background. Figure and background must look like one painting.
{' '.join(texte)}
Setting: {hg.get('beschreibung','')}.
{fig}
Direction: {regie}
Characters must match their model sheets exactly (design, proportions, colours). Berry bunches/berries are orange #E8682A and have NO fuse, no string, no sparks. No text, no extra characters."""
body={"contents":[{"parts":[{"text":prompt}]+bilder}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9","imageSize":"2K"}}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
dd=json.load(urllib.request.urlopen(r,timeout=400))
for p in dd["candidates"][0]["content"]["parts"]:
    if "inlineData" in p: open(f"key_{nr}_roh.png","wb").write(base64.b64decode(p["inlineData"]["data"])); print("OK",nr, dd.get("usageMetadata",{}).get("candidatesTokenCount"))
open(f"key_{nr}_prompt.txt","w").write(prompt)
