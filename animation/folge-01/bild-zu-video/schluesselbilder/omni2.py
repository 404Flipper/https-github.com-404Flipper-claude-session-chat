import base64, json, os, sys, time, urllib.request
K=os.environ["GK"]; out=sys.argv[1]; prompt=open(sys.argv[2]).read(); bild=sys.argv[3]
U="https://generativelanguage.googleapis.com/v1beta/interactions"
def req(url, body=None):
    r=urllib.request.Request(url+("&" if "?" in url else "?")+"key="+K, json.dumps(body).encode() if body else None, {"Content-Type":"application/json"})
    try: return json.load(urllib.request.urlopen(r, timeout=900))
    except urllib.error.HTTPError as e: print(e.code, e.read().decode()[:800]); sys.exit(1)
body={"model":"gemini-omni-1.2-flash","input":[{"type":"text","text":prompt},{"type":"image","data":base64.b64encode(open(bild,"rb").read()).decode(),"mime_type":"image/png"}]+([{"type":"text","text":"The NEXT image is the required LAST frame of the clip: end exactly on this image."},{"type":"image","data":base64.b64encode(open(sys.argv[4],"rb").read()).decode(),"mime_type":"image/png"}] if len(sys.argv)>4 else []),"response_modalities":["video"]}
d=req(U, body)
while d.get("status") in ("in_progress","queued","running"):
    time.sleep(10); d=req(f"{U}/{d['id']}")
print(json.dumps(d.get("usage",{}).get("output_tokens_by_modality")), d.get("status"), d.get("id"))
def walk(o):
    if isinstance(o,dict):
        if o.get("type")=="video" and o.get("data"):
            open(out,"wb").write(base64.b64decode(o["data"])); print("OK",out); return True
        return any(walk(v) for v in o.values())
    if isinstance(o,list): return any(walk(v) for v in o)
    return False
if not walk(d): print("KEIN VIDEO", json.dumps(d)[:500])
