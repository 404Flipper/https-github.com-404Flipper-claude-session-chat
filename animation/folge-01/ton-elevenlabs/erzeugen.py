# Erzeugt alle Klänge aus plan.json bei ElevenLabs und legt sie in cache/ ab (vorhandene werden nicht neu erzeugt).
# Der API-Schlüssel kommt nicht aus diesem Code: In der Cloud hängt ihn der Netzwerk-Proxy an (Netzwerk-Secret),
# lokal liest dieses Skript ELEVENLABS_API_KEY aus der Umgebung.
import json, os, subprocess, sys, concurrent.futures as cf

API = 'https://api.elevenlabs.io/v1'
KEY = os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected')
os.makedirs('cache', exist_ok=True)
plan = json.load(open('plan.json'))


def post(url, body, out):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return out, 'vorhanden'
    tmp = out + '.part'
    r = subprocess.run(['curl', '-s', '-o', tmp, '-w', '%{http_code}', '-X', 'POST', url,
                        '-H', f'xi-api-key: {KEY}', '-H', 'Content-Type: application/json',
                        '--data-binary', '@-', '--max-time', '600'],
                       input=json.dumps(body).encode(), capture_output=True)
    code = r.stdout.decode()
    if code != '200':
        msg = open(tmp, errors='replace').read()[:400] if os.path.exists(tmp) else ''
        return out, f'FEHLER {code}: {msg}'
    os.replace(tmp, out)
    return out, 'neu'


jobs = []
for name, a in plan['atmo'].items():
    jobs.append((f'{API}/sound-generation?output_format=mp3_44100_192',
                 {'text': a['prompt'], 'model_id': 'eleven_text_to_sound_v3', 'duration_seconds': a['dauer'], 'loop': True, 'prompt_influence': 0.5},
                 f'cache/atmo_{name}.mp3'))
for s in plan['sfx']:
    jobs.append((f'{API}/sound-generation?output_format=mp3_44100_192',
                 {'text': s['prompt'], 'model_id': 'eleven_text_to_sound_v3', 'duration_seconds': s['dauer'], 'prompt_influence': 0.6},
                 f'cache/sfx_{s["name"]}.mp3'))
import re
WORTE_NEIN = ['vocals', 'singing', 'lyrics', 'spoken word', 'narration', 'voice', 'rap']
def musik_body(m):
    # `text` ist bei ElevenLabs Liedtext: dort steht NUR der Abschnittsname, sonst wird die Beschreibung gesungen.
    # Die Beschreibung geht als kurze Stilangaben in positive_styles.
    chunks = []
    for i, ab in enumerate(m['abschnitte']):
        label = re.match(r'\[(.*?)\]', ab['text']).group(1)
        beschr = re.sub(r'^\[.*?\]\s*', '', ab['text'])
        teile = [t.strip().lower() for t in re.split(r'[,:;]', beschr) if t.strip()]
        pos = (plan['basis_pos'] if i == 0 else ['instrumental']) + ab['stile'] + teile
        chunks.append({'text': f'[{label}]', 'duration_ms': int(ab['dauer'] * 1000), 'positive_styles': pos,
                       'negative_styles': plan['basis_neg'] + WORTE_NEIN, 'context_adherence': 'high'})
    return {'model_id': 'music_v2_5', 'composition_plan': {'chunks': chunks}}


def worte(f):
    """Spracherkennung (ElevenLabs Scribe): erkannte Wörter außerhalb von [Klammer-Hinweisen] wie [instrumental music]."""
    r = subprocess.run(['curl', '-s', '-X', 'POST', f'{API}/speech-to-text', '-H', f'xi-api-key: {KEY}',
                        '-F', 'model_id=scribe_v1', '-F', f'file=@{f}', '--max-time', '300'], capture_output=True)
    t = json.loads(r.stdout or b'{}').get('text', '') or ''
    t = re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', t)
    return [w for w in re.findall(r"[A-Za-zÄÖÜäöüß']+", t)]


def musik_job(m):
    out = f'cache/{m["name"]}.mp3'
    for versuch in range(4):
        out, st = post(f'{API}/music?output_format=mp3_48000_192', musik_body(m), out)
        if st.startswith('FEHLER'):
            return out, st
        w = worte(out)
        if len(w) <= 2:  # ein, zwei Fehlerkennungen in Instrumentalmusik sind normal
            return out, f'{st}, ohne Worte (Versuch {versuch + 1})'
        os.remove(out)
        print(f'  {out}: Worte erkannt ({" ".join(w[:8])} …), neu erzeugen', flush=True)
    return out, 'FEHLER: nach 4 Versuchen noch Worte'


nur = sys.argv[1:]
if nur:
    jobs = [j for j in jobs if any(n in j[2] for n in nur)]
fehler = 0
auftraege = [(lambda j=j: post(*j)) for j in jobs] + [(lambda m=m: musik_job(m)) for m in plan['musik']
                                                     if not nur or any(n in m['name'] for n in nur)]
with cf.ThreadPoolExecutor(2) as ex:
    for out, st in ex.map(lambda f: f(), auftraege):
        print(f'{out:34} {st}')
        fehler += st.startswith('FEHLER')
print(f'{len(auftraege)} Aufträge, {fehler} Fehler')
sys.exit(1 if fehler else 0)
