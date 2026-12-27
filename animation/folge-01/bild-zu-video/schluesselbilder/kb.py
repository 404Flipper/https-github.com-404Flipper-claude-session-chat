import base64, json, os, sys, urllib.request
K=os.environ["GK"]; M,prompt_f,out=sys.argv[1:4]; bilder=sys.argv[4:]
parts=[{"text":open(prompt_f).read()}]+[{"inline_data":{"mime_type":"image/png" if b.endswith("png") else "image/jpeg","data":base64.b64encode(open(b,"rb").read()).decode()}} for b in bilder]
body={"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9"}}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=400))
for p in d["candidates"][0]["content"]["parts"]:
    if "inlineData" in p: open(out,"wb").write(base64.b64decode(p["inlineData"]["data"])); print("OK", d.get("usageMetadata",{}).get("candidatesTokenCount"))
