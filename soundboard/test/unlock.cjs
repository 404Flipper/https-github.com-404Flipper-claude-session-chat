// Stellt Browser nach, die Ton nur bei bestimmten Gesten freigeben.
// BASE_DIR zeigt optional auf eine andere Fassung der App.
const { chromium, devices } = require('playwright');
const http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const root = process.env.BASE_DIR || path.join(__dirname, '..');
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.wav': 'audio/wav' };
const cases = [
  ['Maus, Freigabe nur bei click', {}, ['click'], 0],
  ['iPhone, Freigabe nur bei touchend', devices['iPhone 13'], ['touchend'], 0],
  ['gedrückt, bevor die Datei geladen ist', {}, ['pointerdown', 'mousedown', 'click'], 700],
  ['nie freigegeben: Hinweis erscheint', {}, [], 0],
];
(async () => {
  const srv = http.createServer((q, r) => {
    const p = path.join(root, q.url === '/' ? 'index.html' : q.url.split('?')[0]);
    fs.readFile(p, (e, b) => e ? r.writeHead(404).end() : r.writeHead(200, { 'content-type': MIME[path.extname(p)] || 'application/octet-stream' }).end(b));
  }).listen(0);
  const url = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const bad = (await Promise.all(cases.map(async ([name, { defaultBrowserType, ...opt }, ok, delay]) => {
    const c = await b.newContext({ ...opt, serviceWorkers: 'block' });
    await c.addInitScript(ok => {
      const AC = window.AudioContext;
      let allowed = false;
      for (const t of ok) addEventListener(t, () => { allowed = true; setTimeout(() => { allowed = false; }, 0); }, true);
      window.AudioContext = class extends AC {
        constructor(o) { super(o); window.ac = this; super.suspend(); }
        resume() { return allowed ? super.resume() : new Promise(() => {}); }
      };
    }, ok);
    const p = await c.newPage();
    if (delay) await p.route('**/*.wav', async r => { await new Promise(f => setTimeout(f, delay)); r.continue(); });
    await p.goto(url); await p.waitForSelector('.hit');
    if (!delay) await p.waitForTimeout(800);
    const hit = p.locator('.hit').first();
    await (opt.hasTouch ? hit.tap() : hit.click());
    await p.waitForTimeout(2300);
    const t = await p.evaluate(() => ac.currentTime), banner = await p.locator('#blocked:visible').count();
    const good = ok.length ? t > 0.5 && !banner : banner === 1;
    console.log(good ? 'ok    ' : 'FEHLER', name, `(Audio-Uhr ${t.toFixed(2)} s)`);
    if (process.env.SHOTS && !ok.length) await p.screenshot({ path: process.env.SHOTS + '/blocked.png' });
    return good;
  }))).filter(x => !x).length;
  await b.close(); srv.close(); process.exit(bad ? 1 : 0);
})();
