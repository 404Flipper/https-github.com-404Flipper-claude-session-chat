import base64, json, os, sys, urllib.request
K=os.environ["GK"]; src, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
body={"contents":[{"parts":[{"text":text},{"inline_data":{"mime_type":"image/png","data":base64.b64encode(open(src,"rb").read()).decode()}}]+[{"inline_data":{"mime_type":"image/png" if f.endswith("png") else "image/jpeg","data":base64.b64encode(open(f,"rb").read()).decode()}} for f in sys.argv[4:]]}],
      "generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9","imageSize":"2K"}}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent?key={K}",json.dumps(body).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=400))
for p in d["candidates"][0]["content"]["parts"]:
    if "inlineData" in p: open(out,"wb").write(base64.b64decode(p["inlineData"]["data"])); print("OK")
