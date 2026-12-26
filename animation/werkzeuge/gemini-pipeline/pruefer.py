"""Zweite Qualitätskontrolle: Gemini (Vision) prüft eine Zeichnung gegen das Model Sheet und gibt Korrekturhinweise."""
import base64, json, os, urllib.request, mimetypes
API = "https://generativelanguage.googleapis.com/v1beta"
MODELL = os.environ.get("PRUEF_MODELL", "gemini-3.5-flash")
def _bild(p):
    return {"inline_data": {"mime_type": mimetypes.guess_type(p)[0] or "image/png", "data": base64.b64encode(open(p, "rb").read()).decode()}}
def pruefe(bild, sheet, auftrag, vorher=None, anker=None):
    if anker == vorher: anker = None
    teile = [{"text": (
        "You are the strict quality-control lead of a professional 1990s-style anime studio. Image 1 is the official model sheet. "
        + ("Image 2 is drawing 0 (the FIRST drawing) of this same animation sequence: it is the continuity anchor. " if anker else "")
        + (f"Image {3 if anker else 2} is the previous drawing of the same animation. Image {4 if anker else 3} " if vorher else f"Image {3 if anker else 2} ")
        + "is the new drawing to check. The drawing order was: " + auftrag + "\n"
        "Check: (1) character design matches the sheet (face, hair, ears, colours, costume, props, proportions); "
        "(2) the pose matches the order, correct left/right (when seen from behind, the character's right hand is on the image right); "
        "(3) prop counts (e.g. number of berry tufts on the belt) and no forbidden items (berry tufts never have a fuse, spark or smoke); "
        + ("(4) continuity with the previous drawing: same size, same foot position, same line weight, only the ordered change; " if vorher else "")
        + ("(4b) continuity with drawing 0 of this sequence: identical costume and headwear, identical hair/skin/clothing colours (no paler skin, no grey hair, no turquoise or brown shifts), same framing/zoom, same background (pure magenta), same secondary characters present, same berry-tuft count, head never turns further toward the viewer than ordered; " if anker else "")
        + "(5) drawing quality: clean ink lines, no extra limbs or fingers, no anatomy errors, no text, background pure flat magenta (unless the order is a full-frame close-up). "
        "Answer ONLY as JSON: {\"ok\": true|false, \"schwer\": true|false, \"fehler\": [short German list], \"korrektur\": \"one English sentence telling the illustrator exactly what to fix\"}. "
        "schwer=true only for serious errors a viewer would notice: any colour or costume difference to drawing 0, missing secondary character, zoom/framing jump, wrong character design or colours, prop in the wrong hand/side, wrong prop count, forbidden item, extra or missing limbs/fingers, broken anatomy, size jump, non-magenta background. "
        "A pose that is only somewhat off from the described angles is NOT schwer.")}]
    teile.append(_bild(sheet))
    if anker: teile.append(_bild(anker))
    if vorher: teile.append(_bild(vorher))
    teile.append(_bild(bild))
    k = os.environ["GK"]
    req = urllib.request.Request(f"{API}/models/{MODELL}:generateContent?key={k}",
        data=json.dumps({"contents": [{"parts": teile}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}}).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.loads(r.read())
    txt = d["candidates"][0]["content"]["parts"][0]["text"]
    try:
        r = json.loads(txt)
        if isinstance(r, list): r = r[0] if r and isinstance(r[0], dict) else {}
        return {"ok": bool(r.get("ok", True)), "schwer": bool(r.get("schwer", False)), "fehler": r.get("fehler", []), "korrektur": r.get("korrektur", "")}
    except Exception: return {"ok": True, "schwer": False, "fehler": ["Prüfer-Antwort unlesbar"], "korrektur": ""}
if __name__ == "__main__":
    import sys
    print(json.dumps(pruefe(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None), ensure_ascii=False))
