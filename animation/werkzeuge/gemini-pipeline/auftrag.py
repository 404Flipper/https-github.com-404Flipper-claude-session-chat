"""Führt einen Zeichenauftrag (eNNN.json der Werkstatt) mit Gemini aus und legt freigestellte PNG-Folgen ab."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from erzeuge import zeichne
import figur
import numpy as np
from PIL import Image
from scipy import ndimage
REF = "ref"; KUL = "kulissen"
BASE = ("{name} from the model sheet (reference 1), {ansicht}, FULL BODY unless stated otherwise, on a perfectly flat solid pure magenta (#FF00FF) background filling the whole image, nothing else: no shadow, no ground, no glow, no gradient. "
        "1990s TV anime cel look, clean dark ink lines, flat cel colours with one hard shadow tone, light from the upper left. Berry tufts never have a fuse or spark. {fest} ")
def freistellen_folge(ordner, namen, ziel, figurname, nr):
    """Alle Zeichnungen einer Folge auf gleiche Leinwand, Unterkante = Bodenlinie, mit Alpha."""
    os.makedirs(ziel, exist_ok=True)
    W, H = 1600, 1000; BODEN = 980
    erst = None
    for i, n in enumerate(namen):
        a, m = figur.maske(f"{ordner}/{n}.png")
        m = ndimage.binary_opening(m, iterations=1)
        lab, k = ndimage.label(m)
        if k > 1:
            s = ndimage.sum(m, lab, range(1, k+1)); m = np.isin(lab, [j+1 for j, v in enumerate(s) if v > 150])
        al = ndimage.gaussian_filter(m.astype(float), 0.7)
        rgb = a.astype(float); edge = (al > 0.02) & (al < 0.98)
        # Magenta-Säume entfernen
        rgb[edge, 0] = np.minimum(rgb[edge, 0], rgb[edge, 1] + 30); rgb[edge, 2] = np.minimum(rgb[edge, 2], rgb[edge, 1] + 30)
        ring = ndimage.binary_dilation(m, iterations=2) & ~ndimage.binary_erosion(m, iterations=2)
        spill = ring & (rgb[..., 0] > rgb[..., 1] + 40) & (rgb[..., 2] > rgb[..., 1] + 40)
        rgb[spill, 0] = rgb[spill, 1]; rgb[spill, 2] = rgb[spill, 1]
        ys, xs = np.where(m); y1 = ys.max()
        if erst is None:
            leg = ys > y1 - 0.15*(y1-ys.min()); erst = ((xs[leg].min()+xs[leg].max())/2, y1)
        im = Image.fromarray(np.dstack([rgb.clip(0,255).astype(np.uint8), (al*255).astype(np.uint8)]), "RGBA")
        can = Image.new("RGBA", (W, H), (0,0,0,0))
        # gleiche Lage wie die Quelle: Quelle ist überall 1376x768, Fußpunkt der ersten Zeichnung → Mitte/Boden
        can.alpha_composite(im, (int(W/2 - erst[0]), int(BODEN - erst[1])))
        can.save(f"{ziel}/e{nr}_{figurname}_{i:03d}.png")
def ausfuehren(pfad, ausgabe="lieferung"):
    A = json.load(open(pfad)); nr = A["nr"]
    roh = f"roh/e{nr}"; os.makedirs(roh, exist_ok=True)
    xsheet = {"nr": nr, "dauer_s": A.get("dauer_s"), "figuren": {}}
    for f in A.get("figuren", []):
        name = f["name"]; sheet = f"{REF}/{f['sheet']}"
        nah = any(k in (f.get("ansicht","")+" "+f["folge"][0].get("pose","")).lower() for k in ["close-up","close up","extreme"])
        base = (("{n} from the model sheet (reference 1), {a}. FULL-FRAME 16:9 close-up filling the whole image, painted soft background matching the scene, "
                 "1990s TV anime cel look, clean dark ink lines, flat cel colours with one hard shadow tone. Berry tufts never have a fuse or spark. {fe} ").format(n=name.capitalize(), a=f.get("ansicht",""), fe=f.get("fest",""))
                if nah else None) or BASE.format(name=name.capitalize(), ansicht=f.get("ansicht", ""), fest=f.get("fest", ""))
        prev = None; h_ref = None; namen = []; takte = []
        BIB = "bibliothek"; os.makedirs(BIB, exist_ok=True)
        for i, s in enumerate(f["folge"]):
            out = f"{roh}/{name}_{s['id']}.png"
            if "wie" in s:                      # Wiederholung einer Zeichnung derselben Folge
                namen.append(f"{name}_{s['wie']}"); takte.append([i, s.get("halten", 3)]); continue
            if "von" in s and "transform" in s and not os.path.exists(out):
                src = Image.open(f"{roh}/{name}_{s['von']}.png"); t = s["transform"]
                if t == "spiegeln": src = src.transpose(Image.FLIP_LEFT_RIGHT)
                elif t.startswith("drehen:"): src = src.rotate(-float(t.split(":")[1]), resample=Image.BICUBIC, fillcolor=(255, 0, 255))
                src.convert("RGB").save(out)
            bibpfad = f"{BIB}/{s['bib']}.png" if s.get("bib") else None
            if bibpfad and os.path.exists(bibpfad) and not os.path.exists(out):
                Image.open(bibpfad).save(out); print("BIB", s["bib"], flush=True)
            if not os.path.exists(out):
                refs = [sheet] + ([prev] if prev else [])
                extra = (" Reference 2 is the PREVIOUS drawing of this animation: keep design, size on the canvas, foot position, proportions, colours and line style IDENTICAL and make only the change described."
                         if prev else " Place the figure so the feet are near the bottom of the image and the figure fills about 85% of the image height.")
                ok = zeichne(base + "Pose: " + s["pose"] + extra, out, refs, seite=(s.get("seite") if name in ("max","cali") and not nah else None), h_ref=(None if nah else h_ref), tol=0.08, versuche=6, nah=nah, spiegeln_ok=False,
                             sheet=sheet, vorher=prev, auftrag=f"{name}, {f.get('ansicht','')}. {f.get('fest','')} Pose: {s['pose']}")
                if not ok:
                    print("FEHLT", nr, name, s["id"], flush=True); return False
                if bibpfad and not os.path.exists(bibpfad): Image.open(out).save(bibpfad)
            if h_ref is None and not s.get("hoehe_frei") and not nah:
                info, _ = figur.pruefe(out); h_ref = info["h"] if info else None
            prev = out; namen.append(f"{name}_{s['id']}"); takte.append([i, s.get("halten", 3)])
        if nah:
            os.makedirs(f"{ausgabe}/e{nr}", exist_ok=True)
            for j, n in enumerate(namen): Image.open(f"{roh}/{n}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS).save(f"{ausgabe}/e{nr}/e{nr}_{name}_{j:03d}.png")
        else:
            freistellen_folge(roh, namen, f"{ausgabe}/e{nr}", name, nr)
        xsheet["figuren"][name] = {"dateien": f"e{nr}_{name}_###.png", "takte": takte}
    json.dump(xsheet, open(f"{ausgabe}/e{nr}/xsheet.json", "w"), ensure_ascii=False, indent=1)
    print("FERTIG", nr, flush=True); return True
if __name__ == "__main__":
    for p in sys.argv[1:]: ausfuehren(p)
