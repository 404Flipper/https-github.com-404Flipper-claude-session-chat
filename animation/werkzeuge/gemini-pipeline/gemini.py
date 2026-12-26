"""Optional: neue Zeichnungen (Posen, Rückansichten, Zwischenbilder) aus Referenzbildern mit der
Gemini-Bild-API von Google zeichnen lassen. Braucht einen API-Schlüssel:
  - entweder als Umgebungsvariable GEMINI_API_KEY,
  - oder als Netzwerk-Geheimnis der Cloud-Umgebung für generativelanguage.googleapis.com
    (Header x-goog-api-key); dann setzt der Proxy den Schlüssel ein.
Das Modell ist über GEMINI_BILDMODELL einstellbar; `modelle` listet, welche Bildmodelle der Schlüssel kennt."""
import base64
import json
import mimetypes
import os
import urllib.request

API = "https://generativelanguage.googleapis.com/v1beta"

STIL = ("Hand-drawn 1990s TV anime cel animation frame. Clean dark ink outlines, flat cel colors with one "
        "hard-edged shadow tone, warm painted watercolor backgrounds, subtle film grain. Keep the character design, "
        "proportions, colors, costume and props EXACTLY as in the reference model sheets. No text, no watermark.")


def _anfrage(pfad, daten=None):
    schluessel = os.environ.get("GEMINI_API_KEY", "platzhalter-der-proxy-setzt-ihn-ein")
    req = urllib.request.Request(f"{API}/{pfad}", data=json.dumps(daten).encode() if daten else None,
                                 headers={"Content-Type": "application/json", "x-goog-api-key": schluessel})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def modelle():
    return [m["name"] for m in _anfrage("models?pageSize=200").get("models", [])
            if "image" in m["name"] and "generateContent" in m.get("supportedGenerationMethods", [])]


def zeichnen(auftrag, referenzen, ausgabe, modell=None, seitenverhaeltnis="16:9"):
    """auftrag: was gezeichnet werden soll (Pose, Blickrichtung, Einstellung). referenzen: Bildpfade."""
    modell = modell or os.environ.get("GEMINI_BILDMODELL") or (modelle() or [None])[0]
    if not modell:
        raise RuntimeError("Kein Bildmodell verfügbar. Schlüssel prüfen oder GEMINI_BILDMODELL setzen.")
    modell = modell.replace("models/", "")
    teile = [{"text": STIL + "\n\nTask: " + auftrag}]
    for r in referenzen:
        mime = mimetypes.guess_type(r)[0] or "image/png"
        with open(r, "rb") as f:
            teile.append({"inline_data": {"mime_type": mime, "data": base64.b64encode(f.read()).decode()}})
    antwort = _anfrage(f"models/{modell}:generateContent", {
        "contents": [{"parts": teile}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": seitenverhaeltnis}},
    })
    for kand in antwort.get("candidates", []):
        for teil in kand.get("content", {}).get("parts", []):
            daten = teil.get("inline_data") or teil.get("inlineData")
            if daten:
                with open(ausgabe, "wb") as f:
                    f.write(base64.b64decode(daten["data"]))
                return ausgabe
    raise RuntimeError("Keine Zeichnung erhalten: " + json.dumps(antwort)[:500])
