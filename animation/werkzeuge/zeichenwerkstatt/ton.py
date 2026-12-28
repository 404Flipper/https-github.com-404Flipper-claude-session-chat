"""Tonspur für einen Block: Atmo je Einstellung, Geräusche zu festen Zeiten, leise Musik.
Ohne Sprechausgabe (Vorgabe von Phil): an den Satzstellen (Untertiteln) werden Musik und Atmo abgesenkt,
damit die späteren Aufnahmen Platz haben. Alles synthetisch und deterministisch (feste Saat).

Beschreibung im Block-JSON unter "ton":
  {"musik": [["D3","A3","F4"], ...]  (ein Akkord je Einstellung, optional; sonst d-Moll-Kadenz),
   "lautheit": -16}
Je Einstellung im Block: "atmo": "wind" | "hain" | "fels" | "wiese" | "stille" | "realitaet" | "rueckblende",
  "geraeusche": [{"art": "herzschlag"|"orchesterschlag"|"trommel"|"donner"|"wusch"|"ziing"|"glitzer"|
                  "gong"|"zuendschnur"|"rascheln"|"plopp"|"klirren"|"explosion"|"aufprall"|"wasser"|"kichern"|"rad",
                  "zeit": s (relativ zur Einstellung), "staerke": 1.0}]
"""
import math
import subprocess

import numpy as np

SR = 48000
NOTEN = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _midi(name):
    n = NOTEN[name[0]] + (1 if "#" in name else -1 if name[1:2] == "b" and len(name) > 2 else 0)
    return 12 * (int(name[-1]) + 1) + n


def _hz(name):
    return 440.0 * 2 ** ((_midi(name) - 69) / 12)


def _rausch(n, saat):
    return np.random.default_rng(saat).standard_normal(n).astype(np.float32)


def _tiefpass(x, hz):
    a = math.exp(-2 * math.pi * hz / SR)
    y = np.empty_like(x)
    z = 0.0
    for i in range(len(x)):  # kurz genug für Blöcke < 2 min; vektorisiert über lfilter wäre schneller
        z = x[i] * (1 - a) + z * a
        y[i] = z
    return y


def _tp(x, hz):
    try:
        from scipy.signal import lfilter
        a = math.exp(-2 * math.pi * hz / SR)
        return lfilter([1 - a], [1, -a], x).astype(np.float32)
    except ImportError:
        return _tiefpass(x, hz)


def _hp(x, hz):
    return (x - _tp(x, hz)).astype(np.float32)


def _bp(x, lo, hi):
    return _hp(_tp(x, hi), lo)


def _env(n, a, r):
    t = np.arange(n) / SR
    return (np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))).astype(np.float32)


# ---------------------------------------------------------------- Atmo
def atmo(art, dauer, saat):
    n = int(dauer * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2), np.float32)
    if art in ("stille", None):
        return out
    rosa = _tp(_rausch(n, saat), 900) * 3
    rosa2 = _tp(_rausch(n, saat + 1), 900) * 3
    atem = 0.6 + 0.4 * np.sin(2 * np.pi * t / 5.3 + saat) * np.sin(2 * np.pi * t / 2.9)
    stark = {"wind": 0.09, "fels": 0.11, "wiese": 0.08, "hain": 0.05, "realitaet": 0.04, "rueckblende": 0.03}.get(art, 0.06)
    out[:, 0] += _bp(rosa, 250, 1400) * atem * stark
    out[:, 1] += _bp(rosa2, 270, 1500) * atem * stark
    if art in ("hain", "wiese"):  # Grillen
        rng = np.random.default_rng(saat + 7)
        z = 0.3
        while z < dauer - 0.3:
            f = 4600 + rng.integers(0, 500)
            for k in range(3):
                a0 = int((z + k * 0.045) * SR)
                m = int(0.022 * SR)
                if a0 + m < n:
                    s = np.sin(2 * np.pi * f * np.arange(m) / SR) * np.sin(np.pi * np.arange(m) / m) * 0.02
                    out[a0:a0 + m, rng.integers(0, 2)] += s
            z += 0.4 + rng.random() * 0.4
    if art == "hain":  # Blätterrauschen
        out += (_hp(_rausch(n, saat + 3), 3500) * 0.01 * atem)[:, None]
    if art == "realitaet":  # ferne Straße
        out += (_tp(_rausch(n, saat + 4), 300) * 0.05)[:, None]
    return out


# ---------------------------------------------------------------- Geräusche
def geraeusch(art, saat=1):
    rng = np.random.default_rng(saat)
    if art == "herzschlag":
        n = int(0.9 * SR); x = np.zeros(n, np.float32)
        for d, g in ((0.0, 1.0), (0.22, 0.7)):
            a0 = int(d * SR); m = int(0.25 * SR); tt = np.arange(m) / SR
            x[a0:a0 + m] += np.sin(2 * np.pi * (48 + 30 * np.exp(-tt / 0.03)) * tt) * np.exp(-tt / 0.09) * g
        return x * 0.9
    if art in ("orchesterschlag", "trommel", "gong"):
        n = int(2.5 * SR); tt = np.arange(n) / SR
        if art == "gong":
            x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / (1.8 / (k + 1))) * (0.6 / (k + 1)) for k, f in enumerate((110, 167, 231, 297, 415)))
            return (x * np.minimum(1, tt / 0.005)).astype(np.float32) * 0.6
        x = np.sin(2 * np.pi * (70 + 40 * np.exp(-tt / 0.05)) * tt) * np.exp(-tt / 0.35)
        x += _tp(_rausch(n, saat), 1500) * np.exp(-tt / 0.08) * 0.8
        if art == "orchesterschlag":
            for f in (_hz("D3"), _hz("A3"), _hz("D4"), _hz("F4")):  # Blech-Akkord
                x += np.sign(np.sin(2 * np.pi * f * tt)) * 0.12 * np.exp(-tt / 0.6) * np.minimum(1, tt / 0.01)
            x = _tp(x.astype(np.float32), 2500)
        return x.astype(np.float32) * 0.8
    if art == "zuendschnur":  # Drehbuch „SFX: Zündschnur“: knisterndes Zischen (nur Ton, keine sichtbare Schnur)
        n = int(2.5 * SR); tt = np.arange(n) / SR
        rausch = rng.standard_normal(n).astype(np.float32)
        zisch = rausch - _tp(rausch, 2500)            # Höhen: Zischen
        zisch = _tp(zisch, 7000) * (0.55 + 0.45 * np.sin(2 * np.pi * 9 * tt + rng.random() * 6.28) ** 2)
        knister = np.zeros(n, np.float32)
        for k0 in rng.integers(0, n - 400, size=int(2.5 * 38)):  # ca. 38 Knackser je Sekunde
            lz = int(rng.integers(40, 160)); knister[k0:k0 + lz] += rng.standard_normal(lz).astype(np.float32) * np.exp(-np.arange(lz) / (lz / 4)) * rng.uniform(0.4, 1.0)
        x = 0.28 * zisch + 0.5 * (knister - _tp(knister, 1500))
        return (x * np.minimum(1, tt / 0.03) * np.minimum(1, (2.5 - tt) / 0.15)).astype(np.float32)
    if art in ("donner", "explosion"):
        n = int((3.0 if art == "donner" else 2.2) * SR); tt = np.arange(n) / SR
        br = np.cumsum(_rausch(n, saat)) / 300
        br -= _tp(br, 5)
        x = _tp(br, 160 if art == "donner" else 500) * np.exp(-tt / (1.2 if art == "donner" else 0.5)) * np.minimum(1, tt / (0.25 if art == "donner" else 0.004))
        if art == "explosion":
            x += _tp(_rausch(n, saat + 1), 3000) * np.exp(-tt / 0.15) * 0.6
        return (x / (np.abs(x).max() + 1e-6) * 0.9).astype(np.float32)
    if art in ("wusch", "ziing"):
        n = int(0.6 * SR); tt = np.arange(n) / SR
        if art == "ziing":
            f = 2500 + 3000 * tt / 0.6
            return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.6) * 0.25).astype(np.float32)
        return (_bp(_rausch(n, saat), 300, 3000) * np.sin(np.pi * tt / 0.6) ** 2 * 1.2).astype(np.float32)
    if art == "glitzer":
        n = int(1.2 * SR); tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2093 * tt) * np.exp(-tt / 0.4) * 0.15 + np.sin(2 * np.pi * 3136 * tt) * np.exp(-tt / 0.25) * 0.08).astype(np.float32)
    if art in ("rascheln", "rad"):
        n = int((0.8 if art == "rascheln" else 2.0) * SR); tt = np.arange(n) / SR
        x = _hp(_rausch(n, saat), 2500 if art == "rascheln" else 200) * (np.sin(np.pi * tt / tt[-1]) ** 2)
        if art == "rad":
            x = _tp(x, 1200) * (1 + 0.5 * np.sin(2 * np.pi * 9 * tt))
        return (x * 0.25).astype(np.float32)
    if art in ("plopp", "aufprall", "klirren"):
        n = int(0.5 * SR); tt = np.arange(n) / SR
        if art == "klirren":
            return sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.12) * 0.08 for f in (2800, 3510, 4220, 5100)).astype(np.float32)
        f0 = 180 if art == "plopp" else 70
        return (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt / 0.06) * 0.8 + _tp(_rausch(n, saat), 2000) * np.exp(-tt / 0.02) * 0.3).astype(np.float32)
    if art == "wasser":
        n = int(2.0 * SR)
        return (_bp(_rausch(n, saat), 400, 4000) * 0.3 * (0.7 + 0.3 * np.sin(np.arange(n) / SR * 13))).astype(np.float32)
    if art == "kichern":
        n = int(0.8 * SR); tt = np.arange(n) / SR
        am = (np.sin(2 * np.pi * 7 * tt) > 0.2).astype(np.float32)
        return (np.sin(2 * np.pi * (520 + 60 * np.sin(2 * np.pi * 7 * tt)) * tt) * am * np.sin(np.pi * tt / 0.8) * 0.12).astype(np.float32)
    return np.zeros(1, np.float32)


# ---------------------------------------------------------------- Musik
def akkord(noten, dauer, saat, ein=1.0, aus=0.8):
    n = int(dauer * SR); tt = np.arange(n) / SR
    x = np.zeros(n, np.float32)
    for k, name in enumerate(noten):
        f = _hz(name)
        for v in (-0.12, 0.0, 0.13):  # sanft verstimmte Streicherstimmen
            ph = np.random.default_rng(saat + k).random() * 6.28
            x += (2 * ((f * (1 + v / 100) * tt + ph / 6.28) % 1) - 1) * 0.05
    x = _tp(_tp(x, 1500), 1500)  # zweipolig: warm, ohne Sägezahn-Summen
    hull = np.sin(0.5 * np.pi * np.clip(tt / ein, 0, 1)) * np.sin(0.5 * np.pi * np.clip((dauer - tt) / aus, 0, 1))  # gleichleistende Überblendung
    return (x * hull).astype(np.float32)


def block_ton(einstellungen, ausgabe, ton=None):
    """einstellungen: [{"dauer", "atmo", "geraeusche", "untertitel": [{"start","ende"}], "akkord"}]"""
    ton = ton or {}
    gesamt = sum(e["dauer"] for e in einstellungen)
    n = int(round(gesamt * SR))
    bett = np.zeros((n, 2), np.float32)
    musik = np.zeros(n, np.float32)
    fx = np.zeros((n, 2), np.float32)
    fx_hv = np.zeros(n, np.float32); frei = np.zeros(n, bool)
    absenkung = np.ones(n, np.float32)
    standard = [["D3", "A3", "F4"], ["Bb2", "F3", "D4"], ["F3", "C4", "A4"], ["C3", "G3", "E4"]]
    t0 = 0.0
    for i, e in enumerate(einstellungen):
        a0 = int(round(t0 * SR)); m = int(round(e["dauer"] * SR))
        at = atmo(e.get("atmo", "wind"), e["dauer"] + 0.3, 100 + i)
        rms = float(np.sqrt(np.mean(at ** 2))) if len(at) else 0.0
        if rms > 1e-5:  # Atmo über die Schnitte auf gleichen Pegel bringen (das Bett springt nicht)
            at = at * (ATMO_RMS / rms) * e.get("atmo_pegel", 1.0)
        # weicher Übergang 0,15 s an den Schnitten
        f = np.ones(len(at), np.float32); r = int(0.15 * SR)
        f[:r] = np.linspace(0, 1, r); f[-r:] = np.linspace(1, 0, r)
        seg = at * f[:, None]
        ende = min(n, a0 + len(seg))
        bett[a0:ende] += seg[:ende - a0]
        for g in e.get("geraeusche", []):
            x = geraeusch(g["art"], 31 + i)
            if g.get("dauer"):  # Geräusch auf eine Länge kürzen (weiches Ende 0,1 s), z. B. Zündschnur bis zum Wurf
                m_ = min(len(x), int(g["dauer"] * SR)); x = x[:m_].copy(); r_ = min(m_, int(0.1 * SR))
                x[m_ - r_:] *= np.linspace(1, 0, r_)
            b0 = a0 + int(g["zeit"] * SR); ende = min(n, b0 + len(x))
            pan = g.get("pan", 0.0)
            fx[b0:ende, 0] += x[:ende - b0] * g.get("staerke", 1.0) * (1 - max(0, pan))
            fx[b0:ende, 1] += x[:ende - b0] * g.get("staerke", 1.0) * (1 + min(0, pan))
            if g.get("hervorheben"):  # Treffer soll sich durchsetzen: Ausgleich misst ihn nicht mit, Fenster lässt 6 dB Luft nach oben
                fx_hv[b0:ende] += np.abs(x[:ende - b0]) * g.get("staerke", 1.0)
                frei[max(0, b0 - int(0.05 * SR)):min(n, b0 + int(g.get("hervorheben_dauer", 1.2) * SR))] = True
        for u in e.get("untertitel", []):  # Platz für die Sprachaufnahme: Bett und Musik −12 dB (Standard: mindestens −6 dB)
            s0 = a0 + int((u["start"] - 0.3) * SR); s1 = a0 + int((u["ende"] + 0.3) * SR)
            absenkung[max(0, s0):min(n, s1)] = ABSENKUNG
        t0 += e["dauer"]
    # Musik als durchgehendes Bett: gleiche Akkorde laufen ohne Unterbrechung weiter, Wechsel werden 1,2 s überblendet
    # (früher: eigener Akkord je Einstellung mit Ein-/Ausblendung -> die Musik schwoll an jedem Schnitt an und ab)
    segmente, t0 = [], 0.0
    for i, e in enumerate(einstellungen):
        noten = e.get("akkord", standard[i % 4]) if e.get("musik", True) else None
        if segmente and segmente[-1][0] == noten:
            segmente[-1][2] += e["dauer"]
        else:
            segmente.append([noten, t0, e["dauer"], len(segmente)])
        t0 += e["dauer"]
    UEB = 1.2
    for j, (noten, start, dauer, k) in enumerate(segmente):
        if noten is None:
            continue
        vor = j > 0 and segmente[j - 1][0] is not None
        nach = j + 1 < len(segmente) and segmente[j + 1][0] is not None
        a = start - (UEB / 2 if vor else 0.0); d = dauer + (UEB / 2 if vor else 0.0) + (UEB / 2 if nach else 0.0)
        mu = akkord(noten, d, 7 + k, ein=UEB if vor else 2.0, aus=UEB if nach else 1.5)
        a0 = max(0, int(round(a * SR))); mu = mu[a0 - int(round(a * SR)):]
        ende = min(n, a0 + len(mu)); musik[a0:ende] += mu[:ende - a0]
    # Puls über dem Bett: gezupftes Arpeggio in Achteln (112 BPM) auf den Akkordtönen, Pauke auf jedem Schlag
    # (Akzent auf der Eins), leiser Shaker in Sechzehnteln. Durchgehend im globalen Raster (läuft über Schnitte),
    # wird mit der Musik abgesenkt.
    if ton.get("puls", True):
        ach = 60.0 / ton.get("tempo", 112) / 2
        rng_sh = np.random.default_rng(5)
        ls = int(0.06 * SR); ts = np.arange(ls) / SR
        shaker = np.diff(rng_sh.standard_normal(ls + 1)).astype(np.float32) * np.exp(-ts / 0.018) * np.minimum(1, ts / 0.002)
        lz = int(0.7 * SR); tz = np.arange(lz) / SR
        puls = np.zeros(n, np.float32); an = np.zeros(n, np.float32)
        for noten, start, dauer, k in segmente:
            if noten is None:
                continue
            a0 = int(round(start * SR)); an[a0:min(n, a0 + int(round(dauer * SR)))] = 1.0
            hz = sorted(_hz(x) for x in noten)
            muster = [hz[0] * 2, hz[1] * 2, hz[2] * 2, hz[1] * 2, hz[0] * 4, hz[2] * 2, hz[1] * 2, hz[2] * 2]
            for j in range(int(np.ceil(start / ach)), int(np.floor((start + dauer) / ach))):
                b0 = int(round(j * ach * SR))
                if b0 >= n:
                    break
                f = muster[j % len(muster)]
                zupf = (np.sin(2 * np.pi * f * tz) + 0.3 * np.sin(4 * np.pi * f * tz)) * np.exp(-tz / 0.22) * np.minimum(1, tz / 0.004)
                g = 0.13 if j % 2 == 0 else 0.09
                e = min(n, b0 + lz); puls[b0:e] += (zupf[:e - b0] * g).astype(np.float32)
                if j % 2 == 0:  # Pauke auf jedem Schlag, Akzent auf der Eins
                    f0 = hz[0] / 2
                    pk = np.sin(2 * np.pi * (f0 * tz + 18 * 0.05 * (1 - np.exp(-tz / 0.05)))) * np.exp(-tz / 0.16) * np.minimum(1, tz / 0.003)
                    puls[b0:e] += (pk[:e - b0] * (0.22 if j % 8 == 0 else 0.13)).astype(np.float32)
                for h in (0, 1):  # Shaker in Sechzehnteln, betont auf der Zählzeit „und“
                    c0 = b0 + int(h * ach / 2 * SR); ce = min(n, c0 + ls)
                    if c0 < n:
                        puls[c0:ce] += shaker[:ce - c0] * (0.035 if (j % 2 == 1 and h == 0) else 0.02)
        fen_an = np.hanning(int(2.0 * SR)); fen_an /= fen_an.sum()
        an = np.convolve(an, fen_an, mode="same").astype(np.float32)
        einst = np.minimum(1, np.arange(n) / (4.0 * SR)).astype(np.float32)  # am Anfang 4 s einblenden
        musik += puls * an * einst
    # Lücken unter 1,5 s zwischen zwei Sätzen bleiben abgesenkt (kein kurzes Aufpumpen des Betts)
    unten = absenkung < 1.0
    idx = np.flatnonzero(np.diff(unten.astype(np.int8)))
    for a0, b0 in zip(idx[1::2], idx[2::2]):  # Ende eines Fensters -> Beginn des nächsten
        if (b0 - a0) / SR < 0.9:  # Fenster sind je 0,3 s gepolstert: entspricht Satzabstand < 1,5 s
            absenkung[a0:b0 + 1] = ABSENKUNG
    # weiche Absenkung (Kosinusrampe ~0,3 s): kein hartes Pumpen, bleibt aber vor der Messreferenz (0,6 s vor dem Satz)
    fen = np.hanning(int(0.3 * SR)); fen /= fen.sum()
    absenkung = np.convolve(absenkung, fen, mode="same").astype(np.float32)
    fx_ab = absenkung  # Geräusche unter Sätzen ebenso weit absenken (Platz für die Stimme)
    # Treffer hervorheben: Musik und Atmo unter dem Treffer kurz zurücknehmen (−6 dB, Einsatz 0,04 s, Ausklang 0,6 s)
    platz = np.where(frei, 10 ** (-6 / 20), 1.0).astype(np.float32)
    if frei.any():
        an = int(0.04 * SR); aus = int(0.6 * SR)
        fen = np.concatenate([np.linspace(0, 1, an), np.linspace(1, 0, aus)]); fen /= fen.sum()
        platz = np.convolve(platz, fen, mode="same").astype(np.float32)
    mix = bett * (absenkung * platz)[:, None] + (musik * absenkung * platz)[:, None] * 0.8 + fx * fx_ab[:, None]
    # Langsamer Pegelausgleich über die ganze Strecke: gemessen am Mix OHNE Satzabsenkung (die bleibt so erhalten),
    # Fenster 8 s, Ausgleich höchstens -6/+4 dB, weich geglättet (4 s), langsam genug, um die Satzabsenkung nicht zu verwischen. Laute und leise Passagen gleichen sich an.
    if ton.get("ausgleich", True):
        roh_mix = (bett + musik[:, None] * 0.8 + fx).mean(1)
        sr2 = 100; schritt = SR // sr2
        p = np.sqrt(np.add.reduceat(roh_mix ** 2, np.arange(0, n, schritt)) / schritt + 1e-10)
        fen = np.hanning(8 * sr2); fen /= fen.sum()
        pg = np.sqrt(np.convolve(p ** 2, fen, mode="same"))
        ziel = np.median(pg[pg > 1e-4]) if np.any(pg > 1e-4) else 1.0
        g_db = np.clip(20 * np.log10(ziel / np.maximum(pg, 1e-6)), -6.0, 4.0)
        fen2 = np.hanning(4 * sr2); fen2 /= fen2.sum()
        g_db = np.convolve(np.pad(g_db, len(fen2), mode="edge"), fen2, mode="same")[len(fen2):-len(fen2)]
        g = np.interp(np.arange(n) / schritt, np.arange(len(g_db)), 10 ** (g_db / 20)).astype(np.float32)
        mix *= g[:, None]
    if ton.get("gleichmaessig", True):
        mix = gleichmaessig(mix, duck=absenkung, frei=frei)
    fade = int(0.5 * SR)
    mix[:fade] *= np.linspace(0, 1, fade)[:, None]; mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    roh = ausgabe + ".roh.f32"
    np.clip(mix, -1, 1).astype(np.float32).tofile(roh)
    normieren(roh, ausgabe, ton.get("lautheit", -16), roh=True)
    import os
    os.remove(roh)
    return ausgabe


ABSENKUNG = 1.0  # Entscheidung Sir 26.12., 20:56 (SERIENREGELN 304250b): keine Satzlücken mehr; Wert < 1.0 schaltet die Absenkung wieder ein

FENSTER_DB = 10.0   # Kurzzeitlautheit (0,4 s) bleibt in einem Fenster von höchstens 10 dB
FENSTER_OBEN = 2.5  # davon über dem Median
GATE_DB = -30.0     # Noise-Gate: was mehr als 30 dB unter dem Median liegt, gilt als Stille


def gleichmaessig(mix, sr=None, fenster=FENSTER_DB, oben=FENSTER_OBEN, gate=GATE_DB, satz=None, duck=None, frei=None):
    """Mindestlautstärke + Obergrenze + Noise-Gate (Sir: „Ton schwankt extrem“).
    Die Kurzzeitlautheit (RMS über 0,4 s, Schritt 50 ms) wird in [Median − (fenster − oben), Median + oben] gezwungen:
    Leises wird angehoben, Lautes abgesenkt. Ausnahme Noise-Gate: Abschnitte, die mehr als |gate| dB unter dem Median
    liegen (Stille, Titelkarte, Abblende), werden nicht angehoben, sondern weiter geschlossen (−20 dB), damit kein
    Rauschen hochgezogen wird. Die Verstärkung wird weich geglättet (Hann 0,3 s).
    satz: bool je Sample (True = Satzfenster). Fenster und Gate gelten nur AUSSERHALB der Sätze (Entscheidung Sir 26.12.):
    Median und Schwellen werden am Bett außerhalb gemessen; in den Satzfenstern läuft die Verstärkung der Umgebung weiter,
    die Satzabsenkung bleibt also erhalten."""
    sr = sr or SR
    m = np.asarray(mix, np.float32)
    mono = m.mean(1) if m.ndim == 2 else m
    hop = int(0.05 * sr); w = int(0.4 * sr)
    if duck is None and satz is not None:  # Absenkungskurve aus den Satzfenstern nachbilden (Datei-Variante)
        duck = np.where(np.asarray(satz), ABSENKUNG, 1.0).astype(np.float32)
        fen = np.hanning(int(0.3 * sr)); fen /= fen.sum(); duck = np.convolve(duck, fen, mode="same")
    if duck is not None:  # Messung OHNE Satzabsenkung: der Ausgleich darf die Satzlücken nicht wieder auffüllen
        mono = mono / np.maximum(np.asarray(duck, np.float32), 0.2)
        satz = np.asarray(duck) < 0.999
    q = np.add.reduceat(mono.astype(np.float64) ** 2, np.arange(0, len(mono), hop)) / hop
    k = max(1, w // hop)
    L = 10 * np.log10(np.convolve(q, np.ones(k) / k, mode="same") + 1e-12)
    aktiv = L > L.max() - 60
    if satz is not None:
        sf = np.add.reduceat(np.asarray(satz, np.float32), np.arange(0, len(mono), hop)) > 0
        sf = np.convolve(sf.astype(np.float32), np.ones(k), mode="same") > 0  # Messfenster berühren den Satz nicht
    else:
        sf = np.zeros(len(L), bool)
    aussen = aktiv & ~sf
    M = float(np.median(L[aussen])) if np.any(aussen) else (float(np.median(L[aktiv])) if np.any(aktiv) else float(np.median(L)))
    unten, ob = M - (fenster - oben), M + oben
    obergrenze = np.full(len(L), ob)
    if frei is not None:  # hervorgehobene Treffer: 6 dB mehr Luft nach oben
        ff = np.add.reduceat(np.asarray(frei, np.float32), np.arange(0, len(mono), hop)) > 0
        obergrenze[ff[:len(L)]] = ob + 6.0
    g = np.clip(L, unten, obergrenze) - L
    tor = (L < M + gate) & ~sf
    g[tor] = -20.0  # Gate zu (nie in Satzfenstern)
    # in Satzfenstern gilt derselbe Ausgleich wie außerhalb (gemessen ohne Absenkung), nur das Gate bleibt offen
    gl = np.hanning(max(3, int(0.3 * sr / hop))); gl /= gl.sum()
    g = np.convolve(np.pad(g, len(gl), mode="edge"), gl, mode="same")[len(gl):-len(gl)]
    gain = np.interp(np.arange(len(mono)) / hop, np.arange(len(g)), 10 ** (g / 20)).astype(np.float32)
    return m * (gain[:, None] if m.ndim == 2 else gain)


def gleichmaessig_datei(quelle, ausgabe, saetze=None):
    """gleichmaessig() auf eine WAV-Datei (48 kHz Stereo) anwenden; saetze = [{"start", "ende"}] (s) schützt die Satzfenster."""
    roh = subprocess.run(["ffmpeg", "-v", "error", "-i", quelle, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(roh, np.float32).reshape(-1, 2)
    satz = None
    if saetze:
        satz = np.zeros(len(x), bool)
        for u in saetze:
            satz[max(0, int((u["start"] - 0.45) * SR)):int((u["ende"] + 0.45) * SR)] = True
    x = gleichmaessig(x, satz=satz)
    tmp = ausgabe + ".f32"; np.clip(x, -1, 1).astype(np.float32).tofile(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp, ausgabe], check=True)
    import os; os.remove(tmp)
    return ausgabe
ATMO_RMS = 0.0024  # Wind/Atmo leise unter der Musik (vorher 0,022 -> 0,0095 -> jetzt 0,0024: Sir „Wind viel zu laut“)


def normieren(quelle, ausgabe, ziel=-16.0, roh=False):
    """Serien-Standard: −16 LUFS ± 1, True Peak ≤ −1 dBTP. Lineare Verstärkung (die Absenkungen
    unter den Sätzen bleiben erhalten, anders als bei dynamischem loudnorm) und ein Limiter."""
    import json as _json, re as _re
    eingang = (["-f", "f32le", "-ar", str(SR), "-ac", "2"] if roh else []) + ["-i", quelle]
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *eingang, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    i_ist = float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    gain = ziel - i_ist
    for _ in range(6):  # Limiter mit 4-fach Überabtastung (True Peak), Reserve für den AAC-Encoder
        subprocess.run(["ffmpeg", "-v", "error", "-y", *eingang, "-af",
                        f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.68:attack=1:release=60:level=false,aresample={SR}",
                        "-ar", str(SR), ausgabe], check=True)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", ausgabe, "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        i_neu = float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
        if abs(i_neu - ziel) <= 0.3:
            break
        gain += ziel - i_neu
    return ausgabe
