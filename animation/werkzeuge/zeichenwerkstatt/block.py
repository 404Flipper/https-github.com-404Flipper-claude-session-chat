"""Ganzen Block (mehrere Einstellungen) rendern, schneiden und vertonen.
  python3 -m zeichenwerkstatt block BLOCK.json AUSGABE_ORDNER [--parallel 3] [--neu]

BLOCK.json:
  {"name": "Block 01", "szenen": [{"nr": "6", "datei": "e006.json", "atmo": "hain",
     "geraeusche": [{"art": "herzschlag", "zeit": 1.0}], "akkord": ["D3","A3","F4"]}, ...],
   "ton": {"lautheit": -16}}
Dauer und Untertitel kommen aus den Szenen. Jede Szene wird stumm gerendert (Zwischenstand in
`arbeit/` neben der Block-Datei, nur neu, wenn sich die Szene oder ein benutztes Bild geändert hat),
dann aneinandergehängt, mit der Tonspur aus ton.py versehen und auf < 50 MB komprimiert.
Ergebnis: AUSGABE/<name>.mp4, AUSGABE/keyframes/*.jpg (Anfang, Mitte, Ende je Einstellung)."""
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from . import ton


def _hash(pfad, spez, basis):
    h = hashlib.sha1(json.dumps(spez, sort_keys=True).encode())
    bilder = []
    for e in spez.get("ebenen", []) + spez.get("figuren", []):
        bilder.append(e.get("bild"))
    for b in bilder:
        p = b if os.path.isabs(b) else os.path.normpath(os.path.join(basis, b))
        if os.path.exists(p):
            h.update(str(os.path.getmtime(p)).encode())
    h.update(str(os.path.getmtime(os.path.join(os.path.dirname(__file__), "szene.py"))).encode())
    h.update(str(os.path.getmtime(os.path.join(os.path.dirname(__file__), "figuren.py"))).encode())
    return h.hexdigest()[:12]


def rendern(block_pfad, ausgabe, parallel=3, neu=False):
    basis = os.path.dirname(os.path.abspath(block_pfad))
    with open(block_pfad, encoding="utf8") as f:
        b = json.load(f)
    arbeit = os.path.join(basis, "arbeit")
    os.makedirs(arbeit, exist_ok=True)
    os.makedirs(os.path.join(ausgabe, "keyframes"), exist_ok=True)
    auftraege, einst = [], []
    for s in b["szenen"]:
        sp = os.path.join(basis, s["datei"])
        with open(sp, encoding="utf8") as f:
            spez = json.load(f)
        clip = os.path.join(arbeit, f"e{s['nr']}_{_hash(sp, spez, os.path.dirname(sp))}.mp4")
        auftraege.append((sp, clip))
        einst.append({"nr": s["nr"], "dauer": spez["dauer"], "atmo": s.get("atmo", "wind"), "geraeusche": s.get("geraeusche", []),
                      "untertitel": spez.get("untertitel", []), "clip": clip, "musik": s.get("musik", True),
                      **({"akkord": s["akkord"]} if "akkord" in s else {})})

    def eins(a):
        sp, clip = a
        if os.path.exists(clip) and not neu:
            return clip
        r = subprocess.run([sys.executable, "-m", "zeichenwerkstatt", "szene", sp, clip], capture_output=True, text=True,
                           cwd=os.path.dirname(os.path.dirname(__file__)))
        if r.returncode:
            raise RuntimeError(f"{sp}: {r.stderr[-800:]}")
        return clip

    with ThreadPoolExecutor(parallel) as ex:
        list(ex.map(eins, auftraege))
    liste = os.path.join(arbeit, "liste.txt")
    with open(liste, "w") as f:
        f.writelines(f"file '{e['clip']}'\n" for e in einst)
    stumm = os.path.join(arbeit, "block_stumm.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste, "-c", "copy", stumm], check=True)
    wav = os.path.join(arbeit, "block_ton.wav")
    ton.block_ton(einst, wav, b.get("ton"))
    name = b.get("datei", "block") + ".mp4"
    ziel = os.path.join(ausgabe, name)
    for crf in (23, 26, 29):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", stumm, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                        "-crf", str(crf), "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", ziel], check=True)
        if os.path.getsize(ziel) < 49 * 1024 * 1024:
            break
    t0 = 0.0
    for e in einst:
        for name_k, dt in (("a", 0.3), ("m", e["dauer"] / 2), ("z", e["dauer"] - 0.3)):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + dt:.3f}", "-i", ziel, "-frames:v", "1", "-q:v", "3",
                            os.path.join(ausgabe, "keyframes", f"e{e['nr']}_{name_k}_{t0 + dt:06.2f}s.jpg")], check=True)
        t0 += e["dauer"]
    zeiten = []
    t0 = 0.0
    for e in einst:
        zeiten.append({"nr": e["nr"], "start": round(t0, 3), "dauer": e["dauer"],
                       "saetze": [{"text": u["text"], "start": round(t0 + u["start"], 2), "ende": round(t0 + u["ende"], 2)} for u in e["untertitel"]]})
        t0 += e["dauer"]
    with open(os.path.join(ausgabe, "zeiten.json"), "w", encoding="utf8") as f:
        json.dump(zeiten, f, ensure_ascii=False, indent=1)
    pruefung = ton_pruefen(ziel, [s for z in zeiten for s in z["saetze"]])
    with open(os.path.join(ausgabe, "ton_pruefung.json"), "w", encoding="utf8") as f:
        json.dump(pruefung, f, ensure_ascii=False, indent=1)
    print(f"Ton: {pruefung['lufs']} LUFS, True Peak {pruefung['true_peak']} dBTP, "
          f"Absenkung unter Sätzen min. {pruefung['absenkung_min_db']} dB")
    return ziel


def ton_pruefen(datei, saetze):
    """Misst den Serien-Standard: Lautheit, True Peak und wie weit das Bett unter jedem Satz tiefer liegt
    (Pegel im Satzfenster gegen 1 s davor bzw. danach, ohne die Rampen)."""
    import re
    import numpy as np
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", datei, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r)[-1])
    sr = 8000
    roh = subprocess.run(["ffmpeg", "-v", "error", "-i", datei, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(roh, np.float32)
    def pegel(a, b):
        a, b = max(0, int(a * sr)), min(len(x), int(b * sr))
        return 10 * np.log10(np.mean(x[a:b] ** 2) + 1e-12) if b - a > sr * 0.2 else None
    # Sätze mit weniger als 1,5 s Abstand bilden eine Gruppe (das Bett bleibt dazwischen unten)
    gruppen = []
    for s in sorted(saetze, key=lambda s: s["start"]):
        if gruppen and s["start"] - gruppen[-1]["ende"] < 1.5:
            gruppen[-1] = {"text": gruppen[-1]["text"] + " / " + s["text"], "start": gruppen[-1]["start"], "ende": s["ende"]}
        else:
            gruppen.append(dict(s))
    saetze = gruppen
    werte = []
    for s in saetze:
        innen = pegel(s["start"] + 0.1, s["ende"] - 0.1)
        # Referenz wie bei der Kontrolle: das Bett davor; nur am Blockanfang das Bett danach
        davor = pegel(s["start"] - 1.6, s["start"] - 0.6)
        if s["start"] - 1.6 < 0.5 and s["start"] >= 1.0:  # Satz am Blockanfang: Bett nach der Einblendung bis kurz vor dem Satz
            davor = pegel(0.5, s["start"] - 0.25)
        danach = pegel(s["ende"] + 0.6, s["ende"] + 1.6)
        innen_vorab = pegel(s["start"] + 0.1, s["ende"] - 0.1)
        if davor is not None and innen_vorab is not None and davor < innen_vorab and danach is not None:
            davor = None  # davor liegt eine stille Einstellung (z. B. Titelkarte): Referenz ist dann das Bett danach
        aussen = [davor] if davor is not None else [v for v in (danach,) if v is not None]
        if innen is not None and aussen:
            werte.append({"satz": s["text"], "start": s["start"], "absenkung_db": round(float(max(aussen) - innen), 1)})
    return {"lufs": lufs, "true_peak": tp, "absenkung_min_db": min((w["absenkung_db"] for w in werte), default=None), "saetze": werte}
