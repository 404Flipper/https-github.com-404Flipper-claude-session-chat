// Exportiert die gemalten Hintergründe aus film.js als PNG-Ebenen für die Zeichenwerkstatt.
//   node tools/export_plates.js   -> ../../kulissen-ebenen/alter-baum-totale_00_himmel-huegel.png, hain-der-wacht_00.png
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..');
const OUT = path.join(ROOT, '..', '..', 'kulissen-ebenen');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0, async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  for (const [key, name] of [['sky1', 'alter-baum-totale_00_himmel-huegel.png'], ['bg4', 'hain-der-wacht_00.png'], ['bg5', 'donnerfelsen_00_himmel.png']]) {
    const url = await p.evaluate((k) => globalThis.__CACHE[k].toDataURL('image/png'), key);
    fs.writeFileSync(path.join(OUT, name), Buffer.from(url.split(',')[1], 'base64'));
    console.log('wrote', name);
  }
  {
    const url = await p.evaluate(() => globalThis.__bg5(true).toDataURL('image/png'));
    fs.writeFileSync(path.join(OUT, 'donnerfelsen_00_himmel_ohne_fels.png'), Buffer.from(url.split(',')[1], 'base64'));
    console.log('wrote donnerfelsen_00_himmel_ohne_fels.png');
  }
  await b.close(); srv.close();
});
