// Prüft App und Safari-Skript zusammen mit einem Ersatz-Player, dessen
// Lautstärke wie auf iOS nicht veränderbar ist. YouTube und iOS selbst prüft das nicht.
const { chromium } = require('playwright');
const { spawn } = require('node:child_process');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path');
const wav = fs.readFileSync(path.join(__dirname, '../sounds/regen.wav')).toString('base64');
const script = fs.readFileSync(path.join(__dirname, '../safari/soundboard-fader.user.js'), 'utf8');
const API = `window.YT={PlayerState:{ENDED:0,PLAYING:1,PAUSED:2,BUFFERING:3},Player:class{
 constructor(el,o){const f=this.f=document.createElement('iframe');f.allow='autoplay';f.src=o.host+'/embed/'+o.videoId;el.replaceWith(f);
  addEventListener('message',e=>{if(e.source===f.contentWindow&&'yt'in e.data)o.events.onStateChange({data:e.data.yt})});f.onload=()=>o.events.onReady()}
 _c(c){this.f.contentWindow.postMessage({cmd:c},'*')} getIframe(){return this.f} playVideo(){this._c('play')} pauseVideo(){this._c('pause')}
 seekTo(){} unMute(){} destroy(){} setVolume(){} getVideoData(){return{title:'Video'}}}};onYouTubeIframeAPIReady();`;
const embed = withScript => `<body style="margin:0"><video style="width:100%;height:200px" loop></video><script>
 const v=document.querySelector('video');Object.defineProperty(v,'volume',{get:()=>1,set(){}});
 v.src=URL.createObjectURL(new Blob([Uint8Array.from(atob('${wav}'),c=>c.charCodeAt(0))],{type:'audio/wav'}));
 addEventListener('message',e=>{if(e.data.cmd==='play')v.play();if(e.data.cmd==='pause')v.pause()});
 v.onplaying=()=>parent.postMessage({yt:1},'*');v.onpause=()=>parent.postMessage({yt:2},'*');
 const c=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d){if(d instanceof AudioDestinationNode){window.an=new AnalyserNode(this.context);c.call(this,an)}return c.apply(this,arguments)};
 window.rms=()=>{if(!window.an)return -1;const x=new Float32Array(2048);an.getFloatTimeDomainData(x);return Math.sqrt(x.reduce((s,y)=>s+y*y,0)/2048)};
</script>${withScript ? `<script>${script}</script>` : ''}`;

(async () => {
  const srv = spawn('node', [path.join(__dirname, '../server.mjs')], { env: { ...process.env, PORT: 8080 }, stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const b = await chromium.launch();
  try {
    await Promise.all([true, false].map(async withScript => {
      const c = await b.newContext({ serviceWorkers: 'block' });
      await c.route('https://www.youtube.com/iframe_api', r => r.fulfill({ contentType: 'text/javascript', body: API }));
      await c.route('https://www.youtube-nocookie.com/**', r => r.fulfill({ contentType: 'text/html', body: embed(withScript) }));
      const p = await c.newPage();
      p.on('pageerror', e => { throw e; });
      await p.goto('http://localhost:8080/');
      await p.click('#yt-add'); await p.fill('#yt-link', 'https://youtu.be/jNQXAC9IVRw'); await p.click('#yt-save');
      const status = p.locator('.yt .status'), hit = p.locator('.yt .hit');
      await p.waitForTimeout(500); await hit.click(); await p.waitForTimeout(900);
      if (!withScript) { assert.equal(await status.textContent(), 'Läuft'); return; }
      assert.match(await status.textContent(), /einmal ins Video tippen/);
      await p.frameLocator('.yt iframe').locator('video').click();
      await p.waitForTimeout(500);
      assert.match(await status.textContent(), /Skript regelt/);
      const f = p.frames().find(f => f.url().includes('nocookie')), rms = () => f.evaluate(() => rms());
      const levels = [await rms()];
      await hit.click();
      for (let i = 0; i < 3; i++) { await p.waitForTimeout(500); levels.push(await rms()); }
      console.log('Fade-out:', levels.map(x => x.toFixed(4)).join(' > '));
      assert.ok(levels.every((x, i) => !i || x < levels[i - 1]) && levels[0] > 0.01);
      await hit.click(); await p.waitForTimeout(900);
      const back = await rms();
      console.log('zurückgeholt:', back.toFixed(4));
      assert.ok(Math.abs(back / levels[0] - 1) < 0.35);
      await hit.click(); await p.waitForTimeout(2500);
      assert.equal(await p.locator('.yt').getAttribute('data-state'), 'idle');
      await hit.click(); await p.waitForTimeout(150);
      const early = await rms(); await p.waitForTimeout(900);
      console.log('Fade-in:', early.toFixed(4), '>', (await rms()).toFixed(4));
      assert.ok(early < await rms() * 0.7);
    }));
    console.log('Fader-Test bestanden');
  } finally { await b.close(); srv.kill(); }
})().catch(e => { console.error(e); process.exit(1); });
