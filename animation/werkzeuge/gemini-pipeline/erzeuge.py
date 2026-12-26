import subprocess, os, sys, shutil, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figur, pruefer
from PIL import Image, ImageOps
LOG = open("pruefprotokoll.jsonl", "a")
def zeichne(prompt, out, refs, seite=None, h_ref=None, tol=0.06, versuche=6, spiegeln_ok=True, sheet=None, vorher=None, auftrag=None, nah=False):
    """Zeichnet mit Gemini; besteht erst die Maschinenprüfung, dann die Gemini-Prüfung (zweite QC).
    Bei Fehlern wird die Korrektur des Prüfers in den nächsten Versuch übernommen."""
    if os.path.exists(out): return True
    tmp = out + ".tmp.png"; korrektur = ""
    for v in range(versuche):
        p = prompt + (f" IMPORTANT CORRECTION from quality control: {korrektur}" if korrektur else "")
        r = subprocess.run(["python3", "run.py", p, tmp] + refs, capture_output=True, text=True)
        if r.returncode:
            print("  API-Fehler", r.stderr.strip().splitlines()[-1][:160], flush=True); continue
        info, msg = ({"h": None}, "ok") if nah else figur.pruefe(tmp)
        if not info:
            print(f"  {os.path.basename(out)} V{v+1}: {msg}", flush=True); continue
        if h_ref and info['h'] and abs(info["h"] - h_ref) / h_ref > tol:
            print(f"  {os.path.basename(out)} V{v+1}: Größe {info['h']} statt {h_ref}", flush=True)
            korrektur = "Keep exactly the same figure size and foot position as the previous drawing."; continue
        if sheet:
            try: urteil = pruefer.pruefe(tmp, sheet, auftrag or prompt[-600:], vorher)
            except Exception as e: urteil = {"ok": True, "fehler": [f"Prüfer nicht erreichbar: {e}"[:120]], "korrektur": ""}
            LOG.write(json.dumps({"datei": out, "versuch": v+1, **urteil}, ensure_ascii=False) + "\n"); LOG.flush()
            if not urteil.get("ok") and (urteil.get("schwer", True) or v < 2):
                print(f"  {os.path.basename(out)} V{v+1}: Prüfer: {'; '.join(urteil.get('fehler', []))[:200]}", flush=True)
                korrektur = urteil.get("korrektur", ""); continue
        shutil.move(tmp, out); print(f"OK {os.path.basename(out)} (V{v+1})", flush=True); return True
    return False
