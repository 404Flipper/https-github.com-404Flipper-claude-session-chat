"""Logikprüfung mit Gemini-Bilderkennung (Anordnung Sir 28.12.).
logik.py NR CLIP.mp4 [NACHBAR_CLIP ...]  -> eNNN_logik.json ; Exit 1 bei einem einzigen 'nein'.
Schickt: Video, Kontaktbogen jedes 4. Bild, Sheets der Figuren aus dem Auftrag, Kontaktbögen der Nachbarn."""
import base64, json, os, subprocess, sys, urllib.request
K=os.environ["GK"]; R="/home/user/https-github.com-404Flipper-claude-session-chat"
nr, clip, nachbarn = sys.argv[1], sys.argv[2], sys.argv[3:]
def git(p): return subprocess.run(["git","-C",R,"show",f"origin/claude/beerenkrieg-assets:animation/folge-01/{p}"],capture_output=True).stdout
auftrag=json.loads(git(f"video-auftraege/e{nr}.json"))
def bogen(v,out,n=4):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",v,"-vf",f"select='not(mod(n\\,{n}))',scale=384:-1,drawtext=text='%{{n}}':x=6:y=6:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5","-frames:v","1",out],check=True)
    return open(out,"rb").read()
b64=lambda b: base64.b64encode(b).decode()
parts=[]
FR=("You are a strict animation continuity checker for a 1990s-style 2D anime. You get: (1) the clip as video, (2) a contact sheet of every 4th frame with frame numbers, "
"(3) official character model sheets, (4) contact sheets of the neighbouring shots. The shot order says:\n"+auftrag["bewegung"]["prompt"]+"\n\n"
"For EACH character visible in the clip answer nine questions with 'ja' or 'nein' plus a short reason with frame numbers:\n"
"1 blick_bewegung: does the direction the character FACES match the direction they MOVE (relative to the ground/background)? Walking backwards = nein.\n"
"2 vorankommen: if walking/running, does the character actually make progress over the ground (camera locked: crosses the frame; camera tracking: background scrolls opposite to the facing direction)? Walking in place on a static background = nein. Not walking at all = ja.\n"
"3 gliedmassen: exactly two arms and two legs in every frame, no third/duplicated limb, sleeve lengths constant and as on the sheet?\n"
"4 figurentreue: face, build, costume, colours match the model sheet in every frame (no hood/snout morphing, no costume change)?\n"
"5 geschoss_zahl: any projectile is a small ORANGE rowan berry/bunch (no apple, no weapon, not red); counts of bunches/berries stay constant?\n"
"6 mund: the mouth never visibly moves/talks (closed and unchanged, or hidden; a short clenched grimace is allowed)?\n"
"7 anschluss: where the SAME characters continue in the SAME place in a neighbouring shot, do screen direction, position and costume connect logically? A cut to a different scene/location is normal and counts as ja. SPATIAL GROUND RULE of this episode: the guards (Cali, Wacht) throw FROM the tree towards the RIGHT; the attackers (Toni, Max, Grimm, Fenja, Pip, Brökk, Selin) run/walk to the LEFT towards the tree; only the retreat in shots 076/077 goes to the RIGHT. Violating this = nein.\n9 objekt_permanenz: nothing appears out of nowhere or vanishes; every object is in the first frame, crosses the frame edge, or is visibly picked up/put down?\n"
"8 bewegungscharakter: reads as hand-drawn limited animation (held key poses, no rubbery floaty AI morphing, no frames sliding)?\n"
"Return JSON: {\"figuren\":[{\"name\":str,\"antworten\":{\"blick_bewegung\":{\"ok\":\"ja|nein\",\"grund\":str},...all 9...}}],\"gesamt\":\"ja|nein\"}. gesamt is 'nein' if any answer is 'nein'. Be strict.")
parts.append({"text":FR})
parts.append({"inline_data":{"mime_type":"video/mp4","data":b64(open(clip,"rb").read())}})
parts.append({"text":"Contact sheet of this clip (every 4th frame):"}); parts.append({"inline_data":{"mime_type":"image/jpeg","data":b64(bogen(clip,f"lg_{nr}_bogen.jpg"))}})
for a in auftrag["schluesselbild"]["anhaenge"]:
    if "figuren" in a:
        b=git(a)
        if b: parts.append({"text":"Model sheet "+a.split('/')[-1]+":"}); parts.append({"inline_data":{"mime_type":"image/png" if a.endswith("png") else "image/jpeg","data":b64(b)}})
for i,nb in enumerate(nachbarn):
    parts.append({"text":f"Neighbouring shot {os.path.basename(nb)}:"}); parts.append({"inline_data":{"mime_type":"image/jpeg","data":b64(bogen(nb,f"lg_{nr}_nb{i}.jpg",8))}})
body={"contents":[{"parts":parts}],"generationConfig":{"responseMimeType":"application/json","temperature":0}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=900)); txt=d["candidates"][0]["content"]["parts"][-1]["text"]; j=json.loads(txt)
j["clip"]=os.path.basename(clip); j["modell"]="gemini Bilderkennung (flash)"; j["tokens"]=d.get("usageMetadata",{}).get("totalTokenCount")
nein=[(f["name"],k,v["grund"]) for f in j["figuren"] for k,v in f["antworten"].items() if v["ok"]!="ja"]
j["gesamt"]="nein" if nein else "ja"
json.dump(j,open(f"e{nr}_logik.json","w"),ensure_ascii=False,indent=1)
print(nr,"GESAMT",j["gesamt"]); [print("  NEIN",*x) for x in nein]
sys.exit(1 if nein else 0)
