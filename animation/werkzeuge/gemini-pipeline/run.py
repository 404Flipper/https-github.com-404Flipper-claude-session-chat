import sys, os, json, base64, mimetypes, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import gemini
K = os.environ["GK"]
def _anfrage(pfad, daten=None):
    sep = "&" if "?" in pfad else "?"
    req = urllib.request.Request(f"{gemini.API}/{pfad}{sep}key={K}", data=json.dumps(daten).encode() if daten else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())
gemini._anfrage = _anfrage
auftrag, aus, *refs = sys.argv[1:]
print(gemini.zeichnen(auftrag, refs, aus, modell=os.environ.get("M", "gemini-3-pro-image")))
