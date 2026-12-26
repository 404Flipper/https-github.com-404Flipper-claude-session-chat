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
for m in plan['musik']:
    chunks = []
    for i, ab in enumerate(m['abschnitte']):
        pos = (plan['basis_pos'] if i == 0 else []) + ab['stile']
        chunks.append({'text': ab['text'], 'duration_ms': int(ab['dauer'] * 1000), 'positive_styles': pos,
                       'negative_styles': plan['basis_neg'], 'context_adherence': 'high'})
    jobs.append((f'{API}/music?output_format=mp3_48000_192',
                 {'model_id': 'music_v2_5', 'composition_plan': {'chunks': chunks}},
                 f'cache/{m["name"]}.mp3'))

nur = sys.argv[1:]
if nur:
    jobs = [j for j in jobs if any(n in j[2] for n in nur)]
fehler = 0
with cf.ThreadPoolExecutor(2) as ex:
    for out, st in ex.map(lambda j: post(*j), jobs):
        print(f'{out:34} {st}')
        fehler += st.startswith('FEHLER')
print(f'{len(jobs)} Aufträge, {fehler} Fehler')
sys.exit(1 if fehler else 0)
