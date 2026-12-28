# Mischt die ElevenLabs-Klänge aus cache/ nach plan.json zur Tonspur der Gesamtfassung (ohne Stimmen).
#   python3 mischen.py            -> out/ton.wav (Master), out/stem-*.wav, out/messung.json
# Fassung (Umgebung FASSUNG): v12 (Standard) = Gesamtfassung v12 des Studios, 438,17 s. plan.py ist auf der Zeitleiste v8
#   (zeitleiste.json, 440 s) geschrieben; jede Zeit wird über ihre Einstellung auf zeitleiste_v12.json umgerechnet, die neuen
#   Clip-Treffer des Studios (61, 75, 75a) sind als TREFFER_V12 eingetragen. FASSUNG=v8 baut die alte Fassung.
# Prolog (Umgebung PROLOG_WAV): die von Sir gewählte Prolog-Tonspur Runde 12 der Musikabteilung (song.js, Branch
#   claude/beerenkrieg-musik) wird unverändert auf 0–27 s gelegt; ElevenLabs-Ton ab Block 1.
# Regeln (Musik-Bibel LEITMOTIVE.md, Rezeptbuch, Entscheidungen des Nutzers):
#   * Unter jedem geplanten Satz treten Musik und Atmo zurück (Satzlücke), damit die Stimmen später ohne Neumischung passen.
#   * Geräusche sitzen mit ihrem Einsatz auf der Trefferzeit, nicht mit dem Dateianfang.
#   * Master: −16 LUFS integriert, True Peak ≤ −1 dBTP.
import json, os, subprocess
import numpy as np

SR = 48000
plan = json.load(open('plan.json'))
FASSUNG = os.environ.get('FASSUNG', 'v12')
PROLOG_WAV = os.environ.get('PROLOG_WAV')
zl_alt = json.load(open('zeitleiste.json'))
zl = json.load(open('zeitleiste_v12.json')) if FASSUNG == 'v12' else zl_alt
N = int(round(zl['dauer'] * SR))
AB = 27.0 if PROLOG_WAV else 0.0  # ab hier ElevenLabs-Ton
# Neue Clip-Treffer in v12 (GESAMT-NOTIZ v12 des Studios, Weißblitze im Bild nachgemessen): (Geräusch, Zeit v8) -> Zeit v12
TREFFER_V12 = {('explosion', 273.3): 272.9,     # 055 Explosion: Impact-Frame 272,92 s, Knall des Studios 272,90 s
               ('wurf', 308.6): 309.25,          # 061 Wurf 1,75 s nach Einstellungsbeginn
               ('explosion', 377.5): 376.54,     # 075 Einschlag, Impact-Frame 376,54 s
               ('druckwelle', 381.0): 379.6,     # 075a Explosion 0,1 s
               ('rollen', 381.5): 380.04}        # 075a Aufprall, Impact-Frame 380,04 s
SCHLUSS_V12 = {273.3: 272.9, 377.5: 376.54}      # Musik reißt vor den Explosionen 55 und 75 ab


def neu(t):
    """Zeit der Zeitleiste v8 auf die gewählte Fassung umrechnen: gleiche Einstellung, gleicher Abstand zum Einstellungsbeginn."""
    if zl is zl_alt:
        return t
    alt = zl_alt['einstellungen']
    nd = {(e['block'], e['nr']): e for e in zl['einstellungen']}
    for e in alt:
        if e['start'] <= t < e['start'] + e['dauer'] or (e is alt[-1] and t >= e['start']):
            n = nd[(e['block'], e['nr'])]
            return round(n['start'] + min(t - e['start'], n['dauer']), 3)
    return t


if zl is not zl_alt:
    for sx in plan['sfx']:
        for e in sx['einsaetze']:
            e['t'] = TREFFER_V12.get((sx['name'], e['t']), neu(e['t']))
    for m in plan['musik']:
        ende = m['start'] + sum(a['dauer'] for a in m['abschnitte'])
        m['schluss'] = SCHLUSS_V12.get(m['schluss'], neu(m['schluss'])) if m['schluss'] else None
        m['laenge_neu'] = neu(ende) - neu(m['start'])
        m['start'] = neu(m['start'])
    for a in plan['atmo_spur']:
        a['von'], a['bis'] = neu(a['von']), neu(a['bis'])
if AB:
    plan['sfx'] = [dict(sx, einsaetze=[e for e in sx['einsaetze'] if e['t'] >= AB]) for sx in plan['sfx']]
    plan['musik'] = [m for m in plan['musik'] if m['start'] >= AB]
    plan['atmo_spur'] = [dict(a, von=max(a['von'], AB)) for a in plan['atmo_spur'] if a['bis'] > AB]
os.makedirs('out', exist_ok=True)


def lade(f):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def db(x):
    return 20 * np.log10(max(x, 1e-9))


def rms_spitze(x, win=0.4):
    """RMS des lautesten 400-ms-Fensters (Pegel eines Geräuschs)."""
    m = (x ** 2).mean(1)
    w = int(win * SR)
    if len(m) <= w:
        return np.sqrt(m.mean())
    c = np.convolve(m, np.ones(w) / w, 'valid')
    return np.sqrt(c.max())


def einsatz(x, unter=30):
    """Erstes Sample, das weniger als `unter` dB unter der Spitze liegt (Anfangsstille überspringen)."""
    a = np.abs(x).max(1)
    s = np.nonzero(a > a.max() * 10 ** (-unter / 20))[0]
    return int(s[0]) if len(s) else 0


def setze(bus, x, t, gain=1.0, pan=0.0):
    a = (pan + 1) * np.pi / 4
    g = np.array([np.cos(a), np.sin(a)]) * np.sqrt(2) * gain
    i = int(round(t * SR))
    j0, j1 = max(0, i), min(N, i + len(x))
    if j1 > j0:
        bus[j0:j1] += x[j0 - i:j1 - i] * g


def rampe(n, a, b):
    return np.linspace(a, b, n, dtype=np.float32) if n > 0 else np.zeros(0, np.float32)


musik, atmo, sfx = (np.zeros((N, 2), np.float32) for _ in range(3))

# ---------- Musik ----------
for m in plan['musik']:
    x = lade(f'cache/{m["name"]}.mp3')
    soll = m.get('laenge_neu', sum(a['dauer'] for a in m['abschnitte']))
    ende = m['schluss'] if m['schluss'] else m['start'] + soll
    n = int(round((ende - m['start']) * SR))
    x = x[:n]
    # Pegel: Mittelwert über das Stück auf den Planwert
    x *= 10 ** (m['db'] / 20) / max(np.sqrt((x ** 2).mean()), 1e-9)
    fi = int(0.4 * SR)
    x[:fi] *= rampe(min(fi, len(x)), 0, 1)[:, None]
    fo = int((0.12 if m['schluss'] else 1.5) * SR)  # harter Schluss vor einem Schlag, sonst ausklingen
    x[-fo:] *= rampe(fo, 1, 0)[:, None]
    setze(musik, x, m['start'])

# ---------- Atmo: geloopte Flächen je Abschnitt, 1 s Überblendung ----------
flaechen = {k: lade(f'cache/atmo_{k}.mp3') for k in plan['atmo']}
xf = int(1.0 * SR)
for a in plan['atmo_spur']:
    src = flaechen[a['flaeche']]
    src = src * (10 ** (a['db'] / 20) / max(np.sqrt((src ** 2).mean()), 1e-9))
    i0, i1 = int(a['von'] * SR) - xf // 2, int(a['bis'] * SR) + xf // 2
    i0c, i1c = max(0, i0), min(N, i1)
    off = int(a['von'] * SR) % len(src)  # Lage im Loop hängt an der Zeit: gleiche Fläche läuft über Schnitte durch
    idx = (np.arange(i0c, i1c) + off - int(a['von'] * SR)) % len(src)
    seg = src[idx].copy()
    env = np.ones(len(seg), np.float32)
    if i0 >= 0:
        env[:xf] = rampe(xf, 0, 1)
    if i1 <= N:
        env[-xf:] = np.minimum(env[-xf:], rampe(xf, 1, 0))
    if a['flaeche'] != 'rueckblende':  # Serienregel: Wind immer von links
        seg = seg * np.array([10 ** (3.0 / 20), 10 ** (-3.0 / 20)], np.float32)
    atmo[i0c:i1c] += seg * env[:, None]

# ---------- Geräusche ----------
for s in plan['sfx']:
    x = lade(f'cache/sfx_{s["name"]}.mp3')
    x = x[einsatz(x):]
    fo = min(int(0.05 * SR), len(x))
    x[-fo:] *= rampe(fo, 1, 0)[:, None]
    x /= max(rms_spitze(x), 1e-9)
    for e in s['einsaetze']:
        setze(sfx, x, e['t'], 10 ** (e['db'] / 20), e['pan'])

# ---------- Satzlücken: Musik und Atmo unter den geplanten Sätzen absenken ----------
# Entscheidung von Sir (26.12.): KEINE Absenkung mehr unter den geplanten Sätzen. Musik, Atmo und Geräusche laufen
# in voller Lautstärke durch. Mit SATZLUECKEN=1 lässt sich die alte Absenkung wieder einschalten (z. B. für die
# Endmischung mit Stimmen).
SATZLUECKEN = os.environ.get('SATZLUECKEN') == '1'
TIEFE = 10 ** (-9 / 20) if SATZLUECKEN else 1.0
huelle = np.ones(N, np.float32)
saetze = [s for e in zl['einstellungen'] for s in e['saetze']]
for s in saetze:
    a, b = int((s['start'] - 0.15) * SR), int((s['ende'] + 0.25) * SR)
    r = int(0.2 * SR)
    seg = np.ones(b - a + 2 * r, np.float32) * TIEFE
    seg[:r] = rampe(r, 1, TIEFE)
    seg[-r:] = rampe(r, TIEFE, 1)
    lo = max(0, a - r)
    huelle[lo:b + r] = np.minimum(huelle[lo:b + r], seg[lo - (a - r):][:len(huelle[lo:b + r])])
musik *= huelle[:, None]
atmo *= huelle[:, None]
# Obergrenze im ganzen Mix (Musik + Atmo + Geräusche): Im Satzfenster darf die 100-ms-Hüllkurve höchstens SATZ_MAX dBFS
# erreichen. Ein Geräusch, das in einen Satz hineinragt (Windstoß, Klopfen, Kratzen), wird dort mit abgesenkt; sonst
# würde es die Stimme später zudecken (Kontrollbericht elevenlabs-ton-v1, Muss). Rampe 0,3 s vor Satzbeginn,
# am Satzbeginn voll abgesenkt.
SATZ_MAX = -30.0  # vor dem Master; die Anhebung im Master liegt bei etwa 0 dB, die Kontrolle fordert ≤ −28 dBFS
H = int(0.1 * SR)
def huellmax(x):
    m = (x ** 2).mean(1)
    if len(m) < H:
        return db(np.sqrt(m.mean() + 1e-12))
    return db(np.sqrt(np.convolve(m, np.ones(H) / H, 'valid').max()))
for _ in range(3 if SATZLUECKEN else 0):
    for s in saetze:
        a, b = int((s['start'] - 0.05) * SR), int((s['ende'] + 0.2) * SR)
        lv = huellmax((musik + atmo + sfx)[a:b])
        if lv > SATZ_MAX:
            k = 10 ** ((SATZ_MAX - lv) / 20)
            r = int(0.3 * SR)
            env = np.ones(b - a + 2 * r, np.float32) * k
            env[:r] = rampe(r, 1, k); env[-r:] = rampe(r, k, 1)
            lo = max(0, a - r)
            e = env[lo - (a - r):][:, None]
            for bus in (musik, atmo, sfx):
                bus[lo:b + r] *= e[:len(bus[lo:b + r])]

# ---------- Master ----------
mix = musik + atmo + sfx
if not AB:
    mix[:int(0.6 * SR)] *= rampe(int(0.6 * SR), 0, 1)[:, None]
fo = int(2.5 * SR)
mix[-fo:] *= rampe(fo, 1, 0)[:, None]
prolog = None
if AB:
    prolog = lade(PROLOG_WAV)[:int(AB * SR)]
    assert len(prolog) == int(AB * SR), 'Prolog-Tonspur kürzer als 27 s'

def schreibe(f, x):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', f],
                   input=x.astype(np.float32).tobytes(), check=True)


def lautheit(f):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = o[o.rfind('Summary'):]
    i = float(tail.split('I:')[1].split('LUFS')[0])
    tp = float(tail.split('Peak:')[1].split('dBFS')[0])
    return i, tp


schreibe('out/roh.wav', mix)
i0, _ = lautheit('out/roh.wav')
gain = -16.0 - i0
# Pegel setzen, dann Spitzen begrenzen (4-fach überabgetastet). Grenze −5 dBFS: die AAC-Kodierung schwingt an harten
# Schlägen bis zu 3 dB über, so bleibt die fertige MP4 unter −1 dBTP. Der Prolog (Runde 12) bleibt unverändert; geregelt
# wird nur der ElevenLabs-Teil, bis die ganze Folge bei −16 ± 0,2 LUFS liegt.
for _ in range(5):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'out/roh.wav', '-af',
                    f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.56:attack=1:release=80:level=false,aresample=48000',
                    '-c:a', 'pcm_s24le', 'out/ton.wav'], check=True)
    if prolog is not None:
        t = lade('out/ton.wav')
        t[:len(prolog)] = prolog
        schreibe('out/ton.wav', t)
    I, TP = lautheit('out/ton.wav')
    if abs(I + 16.0) <= 0.2:
        break
    gain += -16.0 - I
os.remove('out/roh.wav')
g = 10 ** (gain / 20)
for name, bus in (('musik', musik), ('atmo', atmo), ('sfx', sfx)):
    schreibe(f'out/stem-{name}.wav', bus * g)

# ---------- Messung: Satzlücken (Bett im Satz gegen 0,8 s davor) ----------
bett = (musik + atmo) * g
def pegel(a, b):
    seg = bett[max(0, int(a * SR)):int(b * SR)]
    return db(np.sqrt((seg ** 2).mean())) if len(seg) else -120
luecken = []
fenster = [(x['start'] - 0.35, x['ende'] + 0.45) for x in saetze]
def frei(t):  # Ende eines 0,8-s-Vergleichsfensters vor t, das in keinem Satzfenster liegt
    for e in np.arange(t, t - 4, -0.05):
        if all(not (fa < e and e - 0.8 < fb) for fa, fb in fenster) and e - 0.8 >= 0:
            return e
    return None
for s in saetze:
    e = frei(s['start'] - 0.35)
    vor = pegel(e - 0.8, e) if e is not None else None
    im = pegel(s['start'] + 0.1, s['ende'])
    if vor is None:
        luecken.append({'satz': s['text'], 'start': s['start'], 'absenkung_db': None, 'bett_im_satz_db': round(float(im), 1)}); continue
    luecken.append({'satz': s['text'], 'start': s['start'], 'absenkung_db': round(float(vor - im), 1), 'bett_im_satz_db': round(float(im), 1)})
mess = {'lufs': I, 'true_peak_dbtp': TP, 'gain_db': round(gain, 2), 'saetze': len(saetze),
        'absenkung_min_db': min(l['absenkung_db'] for l in luecken if l['absenkung_db'] is not None),
        'bett_max_db': max(l['bett_im_satz_db'] for l in luecken),
        'satz_huelle_max_db': round(max(huellmax(((musik + atmo + sfx) * g)[int(x['start'] * SR):int(x['ende'] * SR)]) for x in saetze), 1), 'luecken': luecken}
json.dump(mess, open('out/messung.json', 'w'), ensure_ascii=False, indent=1)
print(f'out/ton.wav: {I:.1f} LUFS, True Peak {TP:.1f} dBTP, Anhebung {gain:+.1f} dB, {len(saetze)} Sätze, '
      f'kleinste Absenkung {mess["absenkung_min_db"]} dB, Mix im Satz (100 ms) höchstens {mess["satz_huelle_max_db"]} dBFS')
