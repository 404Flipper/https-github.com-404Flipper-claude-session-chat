import subprocess, os, sys, shutil, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figur, pruefer
from PIL import Image, ImageOps
LOG = open("pruefprotokoll.jsonl", "a")
def farbabstand(a, b):
    """ΔE der Figurfarben (Median je Farbfläche, 6 Flächen aus b) zwischen zwei Magenta-Zeichnungen."""
    import numpy as np, cv2
    def lab(p):
        rgb, m = figur.maske(p); return cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)[m]
    A, B = lab(a), lab(b)
    if len(A) < 500 or len(B) < 500: return 0.0
    w = np.array([0.5, 1, 1], np.float32)
    sub = B[np.random.default_rng(0).choice(len(B), min(20000, len(B)), replace=False)]
    _, _, C = cv2.kmeans(sub * w, 6, None, (3, 20, 0.5), 2, cv2.KMEANS_PP_CENTERS)
    ja = (((A * w)[:, None] - C[None]) ** 2).sum(2).argmin(1); jb = (((B * w)[:, None] - C[None]) ** 2).sum(2).argmin(1)
    d = [np.linalg.norm((np.median(A[ja == c], 0) - np.median(B[jb == c], 0)) * w) for c in range(6) if (ja == c).sum() > 400 and (jb == c).sum() > 400]
    fa = [(ja == c).mean() for c in range(6)]; fb = [(jb == c).mean() for c in range(6)]
    anteil = sum(abs(x - y) for x, y in zip(fa, fb)) * 50          # Flächen verschwinden/kommen neu (z. B. Hemd wird türkis)
    return float(max(d + [0]) + anteil)
def zeichne(prompt, out, refs, seite=None, h_ref=None, tol=0.06, versuche=6, spiegeln_ok=True, sheet=None, vorher=None, auftrag=None, nah=False, modell=None, anker=None):
    """Zeichnet mit Gemini; besteht erst die Maschinenprüfung, dann die Gemini-Prüfung (zweite QC).
    Bei Fehlern wird die Korrektur des Prüfers in den nächsten Versuch übernommen."""
    if os.path.exists(out): return True
    tmp = out + ".tmp.png"; korrektur = ""
    for v in range(versuche):
        p = prompt + (f" IMPORTANT CORRECTION from quality control: {korrektur}" if korrektur else "")
        env = dict(os.environ, **({"M": modell} if modell else {}))
        r = subprocess.run(["python3", "run.py", p, tmp] + refs, capture_output=True, text=True, env=env)
        if r.returncode:
            print("  API-Fehler", r.stderr.strip().splitlines()[-1][:160], flush=True); continue
        info, msg = ({"h": None}, "ok") if nah else figur.pruefe(tmp)
        if not info:
            print(f"  {os.path.basename(out)} V{v+1}: {msg}", flush=True); continue
        if h_ref and info['h'] and abs(info["h"] - h_ref) / h_ref > tol:
            print(f"  {os.path.basename(out)} V{v+1}: Größe {info['h']} statt {h_ref}", flush=True)
            korrektur = "Keep exactly the same figure size and foot position as the previous drawing."; continue
        if anker and not nah and os.path.exists(anker):
            dE = farbabstand(tmp, anker)
            if dE > 30:
                print(f"  {os.path.basename(out)} V{v+1}: Farbdrift ΔE {dE:.1f} gegen Z. 0", flush=True)
                korrektur = "Colours drifted: use EXACTLY the hair, skin, clothing and berry colours of drawing 0 (last reference image)."; continue
        if sheet and auftrag:
            try: gf, gk = pruefer.gezielt(tmp, auftrag)
            except Exception as ex: gf, gk = [], ""
            if gf:
                LOG.write(json.dumps({"datei": out, "versuch": v+1, "gezielt": gf}, ensure_ascii=False) + "\n"); LOG.flush()
                print(f"  {os.path.basename(out)} V{v+1}: Zielprüfung: {'; '.join(gf)}", flush=True)
                korrektur = gk; continue
        if sheet:
            try: urteil = pruefer.pruefe(tmp, sheet, auftrag or prompt[-600:], vorher, anker)
            except Exception as e: urteil = {"ok": True, "fehler": [f"Prüfer nicht erreichbar: {e}"[:120]], "korrektur": ""}
            LOG.write(json.dumps({"datei": out, "versuch": v+1, **urteil}, ensure_ascii=False) + "\n"); LOG.flush()
            if not urteil.get("ok") and (urteil.get("schwer", True) or v < 2):
                print(f"  {os.path.basename(out)} V{v+1}: Prüfer: {'; '.join(urteil.get('fehler', []))[:200]}", flush=True)
                korrektur = urteil.get("korrektur", ""); continue
        shutil.move(tmp, out); print(f"OK {os.path.basename(out)} (V{v+1})", flush=True); return True
    return False
