// Prüft die echte App in Chromium (braucht Playwright). YouTube wird durch einen
// Attrappen-Player ersetzt, damit der Test ohne Internet läuft.
const { chromium, devices } = require('playwright');
const { spawn } = require('node:child_process');
const assert = require('node:assert/strict');
const path = require('node:path');
const PORT = 8123, URL_ = `http://localhost:${PORT}/`, SHOTS = process.env.SHOTS;

const FAKE = `window.YTLOG=[];window.YT={PlayerState:{ENDED:0,PLAYING:1,PAUSED:2,BUFFERING:3},Player:class{
 constructor(el,o){this.o=o;const f=document.createElement('iframe');el.replaceWith(f);window.fake=this;setTimeout(()=>o.events.onReady(),30)}
 _s(d){setTimeout(()=>this.o.events.onStateChange({data:d}),20)}
 playVideo(){this._s(3);this._s(1)} pauseVideo(){this._s(2)} seekTo(){} unMute(){} destroy(){} setVolume(v){YTLOG.push(v)}
 getVideoData(){return{title:'Testvideo'}}}};onYouTubeIframeAPIReady();`;

(async () => {
  const server = spawn('node', [path.join(__dirname, '../server.mjs')], { env: { ...process.env, PORT }, stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => server.stdout.once('data', r));
  const browser = await chromium.launch({ args: ['--autoplay-policy=user-gesture-required'] });
  try {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 860 } });
    await ctx.route('https://www.youtube.com/iframe_api', r => r.fulfill({ contentType: 'text/javascript', body: FAKE }));
    // Mitschnitt der Summe über einen Analyser am Ausgang
    await ctx.addInitScript(() => {
      const AC = window.AudioContext, conn = AudioNode.prototype.connect;
      window.AudioContext = class extends AC { constructor(o) { super(o); window.ac = this; window.an = this.createAnalyser(); an.fftSize = 8192; } };
      AudioNode.prototype.connect = function (d, ...a) { if (d === window.ac?.destination && this !== window.an) conn.call(this, window.an); return conn.call(this, d, ...a); };
      window.rms = () => { const b = new Float32Array(8192); an.getFloatTimeDomainData(b); return Math.sqrt(b.reduce((s, x) => s + x * x, 0) / b.length); };
    });
    const page = await ctx.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(URL_);
    const pad = n => page.locator('.pad', { has: page.locator('.name', { hasText: new RegExp(`^${n}$`) }) });
    const state = n => pad(n).getAttribute('data-state');
    const is = async (n, s) => { for (let i = 0; i < 100; i++) { if (await state(n) === s) return; await page.waitForTimeout(50); } assert.equal(await state(n), s, n); };
    const rms = () => page.evaluate(() => rms());
    const drag = (l, v) => l.evaluate((e, v) => { e.value = v; e.dispatchEvent(new Event('input')); }, v);

    await pad('Regen').locator('.hit').click();
    await is('Regen', 'playing');
    await page.waitForTimeout(300);
    const loud = await rms();
    assert.ok(loud > 0.01, `hörbar: ${loud}`);

    await drag(pad('Regen').locator('.volume'), 20);
    await page.waitForTimeout(400);
    assert.ok(await rms() < loud * 0.2, 'Lautstärke wirkt während der Wiedergabe');
    await drag(pad('Regen').locator('.volume'), 80);

    await pad('Regen').locator('.hit').click();
    assert.equal(await state('Regen'), 'fadeout');
    await page.waitForTimeout(1300);
    const mid = await rms();
    assert.ok(mid > 0.0005 && mid < loud * 0.6, `mitten im Fade: ${mid}`);
    await pad('Regen').locator('.hit').click();
    await is('Regen', 'playing');
    await page.waitForTimeout(300);
    assert.ok(Math.abs(await rms() / loud - 1) < 0.3, 'nach Rückholen wieder volle Lautstärke');

    await pad('Beat').locator('.hit').click();
    await page.keyboard.press('3'); // Wind
    await is('Wind', 'playing');
    assert.equal(await page.locator('#active').textContent(), '3 Sounds laufen');
    await pad('Beat').locator('.stop').click();
    assert.equal(await state('Beat'), 'idle');
    assert.equal(await state('Regen'), 'playing');

    await pad('Laser').locator('.hit').click();
    await is('Laser', 'idle'); // endet von selbst

    await page.locator('#yt-add').click();
    await page.fill('#yt-link', 'kein link');
    await page.click('#yt-save');
    assert.match(await page.textContent('#yt-error'), /kein Link/);
    await page.fill('#yt-link', 'https://youtu.be/dQw4w9WgXcQ?t=42');
    assert.equal(await page.inputValue('#yt-start'), '42');
    await page.click('#yt-save');
    const yt = page.locator('.pad.yt');
    await yt.locator('.hit').click();
    await is('Testvideo', 'playing');
    if (SHOTS) { await page.screenshot({ path: `${SHOTS}/desktop-yt.png` }); }
    await page.evaluate(() => { YTLOG.length = 0; });
    await page.click('#fade-all');
    assert.equal(await state('Testvideo'), 'fadeout');
    assert.equal(await state('Regen'), 'fadeout');
    if (SHOTS) { await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(500); await page.screenshot({ path: `${SHOTS}/desktop.png` }); }
    await is('Testvideo', 'idle'); await is('Regen', 'idle');
    const log = await page.evaluate(() => YTLOG);
    assert.ok(log.length > 15 && log.every((v, i) => !i || v <= log[i - 1]) && log.at(-1) === 0, `YouTube-Fade: ${log}`);
    await page.waitForTimeout(300);
    assert.ok(await rms() < 1e-4, 'Stille nach dem Ausfaden');

    // Alle zugleich, danach Gesamtstopp
    const before = await page.evaluate(() => { document.querySelectorAll('.pad:not(.yt) .hit').forEach(b => b.click()); return document.querySelectorAll('.pad:not(.yt)').length; });
    await page.waitForTimeout(500);
    assert.ok(before >= 19);
    const peak = await page.evaluate(() => { const b = new Float32Array(8192); an.getFloatTimeDomainData(b); return Math.max(...b.map(Math.abs)); });
    console.log('Spitze mit allen Sounds:', peak.toFixed(2));
    await page.click('#stop-all');
    assert.equal(await page.locator('#active').textContent(), 'Kein Sound läuft');

    // Speicherung und Offline-Betrieb
    await drag(page.locator('#master'), 55);
    await drag(page.locator('#fadeout'), 3.5);
    await page.evaluate(() => navigator.serviceWorker.ready);
    await page.waitForTimeout(300);
    server.kill();
    await page.reload();
    await pad('Gong').locator('.hit').click();
    await is('Gong', 'playing');
    assert.equal(await page.inputValue('#master'), '55');
    assert.equal(await page.inputValue('#fadeout'), '3.5');
    assert.equal(await page.locator('.pad.yt .name').textContent(), 'Testvideo');
    await page.locator('.pad.yt .remove').click();
    assert.equal(await page.locator('.pad.yt').count(), 0);
    await page.click('#undo');
    assert.equal(await page.locator('.pad.yt').count(), 1);
    assert.deepEqual(errors, []);

    if (SHOTS) for (const [name, opt] of [['phone', devices['iPhone 13']], ['tablet-dark', { viewport: { width: 820, height: 1100 }, colorScheme: 'dark' }]]) {
      const s2 = spawn('node', [path.join(__dirname, '../server.mjs')], { env: { ...process.env, PORT }, stdio: ['ignore', 'pipe', 'inherit'] });
      await new Promise(r => s2.stdout.once('data', r));
      const { defaultBrowserType, ...o } = opt;
      const p = await (await browser.newContext(o)).newPage();
      await p.goto(URL_); await p.waitForSelector('.pad');
      await p.locator('.hit').nth(0).click(); await p.locator('.hit').nth(2).click(); await p.waitForTimeout(700);
      await p.locator('.hit').nth(2).click(); await p.waitForTimeout(700);
      assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${name}: kein seitliches Scrollen`);
      await p.screenshot({ path: `${SHOTS}/${name}.png` });
      s2.kill();
    }
    console.log('Browser-Test bestanden');
  } finally { await browser.close(); server.kill(); }
})().catch(e => { console.error(e); process.exit(1); });
