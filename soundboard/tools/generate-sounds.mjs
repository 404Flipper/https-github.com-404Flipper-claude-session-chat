// Erzeugt alle mitgelieferten Klänge als WAV (32 kHz, mono, 16 Bit).
// Aufruf: npm run sounds
import { writeFileSync } from 'node:fs';

const SR = 32000;
const OUT = new URL('../sounds/', import.meta.url);
const TAU = Math.PI * 2;

let seed = 1;
const rnd = () => { // mulberry32: reproduzierbarer Zufall
  seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const noise = () => rnd() * 2 - 1;
const buf = s => new Float32Array(Math.round(s * SR));
const make = (s, f) => buf(s).map((_, i) => f(i / SR, i));

// Zustandsvariablen-Filter; Frequenz darf sich je Sample ändern.
function svf(q = 0.7) {
  let a = 0, b = 0;
  return (x, freq) => {
    const g = Math.tan(Math.PI * Math.min(freq, SR * 0.45) / SR), k = 1 / q;
    const v1 = (a + g * (x - b)) / (1 + g * (g + k)), v2 = b + g * v1;
    a = 2 * v1 - a; b = 2 * v2 - b;
    return { lp: v2, bp: v1 * k, hp: x - k * v1 - v2 };
  };
}
// Nahtlose Schleife: Überhang am Ende in den Anfang überblenden.
function seamless(len, f, x = 0.6) {
  const raw = make(len + x, f), n = Math.round(len * SR), m = Math.round(x * SR);
  const out = raw.slice(0, n);
  for (let i = 0; i < m; i++) {
    const p = (i / m) * Math.PI / 2;
    out[i] = raw[i] * Math.sin(p) + raw[n + i] * Math.cos(p);
  }
  return out;
}
// Mischt ein Ereignis ein; bei wrap läuft der Ausklang in den Schleifenanfang.
function add(dst, at, len, f, wrap = false) {
  const o = Math.round(at * SR), n = Math.round(len * SR);
  for (let i = 0; i < n; i++) {
    let j = o + i;
    if (j >= dst.length) { if (!wrap) return; j %= dst.length; }
    dst[j] += f(i / SR) * Math.min(1, (n - i) / 64);
  }
}
const saw = p => 2 * (p - Math.floor(p + 0.5));

function save(name, d, rms = 0.16) {
  const dc = d.reduce((a, x) => a + x, 0) / d.length;
  let peak = 0, sq = 0;
  for (const x of d) { peak = Math.max(peak, Math.abs(x - dc)); sq += (x - dc) ** 2; }
  const g = Math.min(rms / Math.sqrt(sq / d.length), 0.89 / peak);
  const b = Buffer.alloc(44 + d.length * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + d.length * 2, 4); b.write('WAVEfmt ', 8);
  b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34);
  b.write('data', 36); b.writeUInt32LE(d.length * 2, 40);
  d.forEach((x, i) => b.writeInt16LE(Math.round((x - dc) * g * 32767), 44 + i * 2));
  writeFileSync(new URL(name + '.wav', OUT), b);
  console.log(name.padEnd(16), (d.length / SR).toFixed(1) + ' s');
}

// ---------- Schlaginstrumente ----------
const kick = t => Math.sin(TAU * (48 * t + 5.5 * (1 - Math.exp(-t * 28)))) * Math.exp(-t * 9);
const drum = (hz, tone, decay) => { const f = svf(); return t => f(noise(), hz).hp * Math.exp(-t * decay) + tone * Math.sin(TAU * 190 * t) * Math.exp(-t * 26); };

// ---------- Atmosphäre ----------
{ const h = svf(), l = svf();
  const d = seamless(10, () => l(h(noise(), 900).hp, 6500).lp * 0.5);
  for (let i = 0; i < 420; i++) { const f = 1800 + rnd() * 4200, a = 0.1 + rnd() ** 3 * 0.7; add(d, rnd() * 10, 0.03, t => a * Math.sin(TAU * f * t) * Math.exp(-t * 170), true); }
  save('regen', d, 0.11); }
{ const l = svf(), h = svf();
  save('brandung', seamless(12, t => {
    const p = (t % 6) / 6, w = p < 0.35 ? (p / 0.35) ** 2 : Math.exp(-(p - 0.35) * 4.2) * (1 - ((p - 0.35) / 0.65) ** 6);
    const n = noise();
    return l(n, 260 + 2600 * w).lp * (0.22 + w) + h(n, 3000).hp * w * w * 0.25;
  }), 0.15); }
{ const a = svf(5), b = svf(9);
  save('wind', seamless(12, t => {
    const m = 0.5 + 0.28 * Math.sin(TAU * t / 12) + 0.2 * Math.sin(TAU * t / 4 + 1), n = noise();
    return a(n, 220 + 420 * m).bp * (0.3 + m) + b(n, 560 + 800 * m).bp * m * m * 0.5;
  }, 1), 0.14); }
{ const l = svf(), h = svf();
  const d = seamless(10, t => l(noise(), 170).lp * (1.2 + 0.4 * Math.sin(TAU * t * 0.7)) + h(noise(), 1200).bp * 0.05);
  for (let i = 0; i < 130; i++) { const f = 900 + rnd() * 3500, a = 0.15 + rnd() ** 4 * 1.6, k = 120 + rnd() * 400, s = svf(2); add(d, rnd() * 10, 0.05, t => a * s(noise(), f).bp * Math.exp(-t * k), true); }
  save('lagerfeuer', d, 0.11); }
{ const d = buf(8);
  for (const [f, per, a, o] of [[4350, 1, 0.6, 0], [4720, 0.8, 0.35, 0.3], [3980, 1.6, 0.25, 0.7]])
    for (let at = o; at < 8 + o - 0.01; at += per) for (let k = 0; k < 4; k++)
      add(d, (at + k * 0.045) % 8, 0.036, t => a * Math.sin(TAU * f * t) * Math.sin(Math.PI * t / 0.036) ** 2, true);
  const l = svf(); const bed = seamless(8, () => l(noise(), 500).lp * 0.03);
  save('grillen', d.map((x, i) => x + bed[i]), 0.07); }

// ---------- Rhythmus ----------
{ const d = buf(4); const s = 0.125;
  for (const i of [0, 6, 8, 16, 22, 24, 27]) add(d, i * s, 0.5, t => kick(t), true);
  for (const i of [4, 12, 20, 28]) add(d, i * s, 0.3, drum(1500, 0.6, 17), true);
  for (let i = 0; i < 32; i += 2) { const f = drum(7500, 0, i % 8 === 6 ? 16 : 55); add(d, i * s, 0.2, t => 0.35 * f(t), true); }
  save('beat', d, 0.17); }
{ const d = buf(4); const thump = f => t => Math.sin(TAU * (f * t + 1.3 * (1 - Math.exp(-t * 35)))) * Math.exp(-t * 15);
  for (let i = 0; i < 4; i++) { add(d, i, 0.4, thump(52), true); const g = thump(66); add(d, i + 0.28, 0.35, t => 0.65 * g(t), true); }
  save('herzschlag', d, 0.17); }
{ const d = buf(4); const n = [55, 0, 55, 65.4, 0, 82.4, 55, 0, 49, 0, 49, 58.3, 0, 73.4, 98, 0];
  n.forEach((f, i) => { if (!f) return; const s = svf(3); add(d, i * 0.25, 0.32, t => s(saw(f * t) + 0.5 * Math.sin(TAU * f * t), 180 + 1500 * Math.exp(-t * 14)).lp * Math.min(1, t * 200) * Math.exp(-t * 5), true); });
  save('basslauf', d, 0.17); }
{ const L = 12, snap = f => Math.round(f * L) / L; // ganze Perioden pro Schleife = nahtlos
  const v = []; for (const f of [110, 164.8, 220, 277.2, 329.6, 415.3]) for (const e of [-0.25, 0, 0.25]) for (let h = 1; h < 5; h++) v.push([snap((f + e) * h), 1 / h ** 2 / Math.sqrt(f / 110), rnd()]);
  save('flaechenklang', make(L, t => v.reduce((a, [f, g, p]) => a + g * Math.sin(TAU * (f * t + p)), 0) * (1 + 0.2 * Math.sin(TAU * t / 6))), 0.13); }

// ---------- Effekte ----------
{ const a = svf(), b = svf();
  save('donner', make(7, t => { const r = 0.6 + 0.4 * Math.sin(TAU * 1.7 * t + 2 * Math.sin(3 * t)), n = noise();
    return b(n, 60 + 260 * Math.exp(-t)).lp * 3 * r * Math.exp(-t * 0.55) * Math.min(1, t * 8) + a(n, 300 + 5000 * Math.exp(-t * 7)).lp * Math.exp(-t * 5) * Math.min(1, t * 90); })
    .map((x, i, d) => x * Math.min(1, (d.length - i) / SR)), 0.2); }
{ const d = buf(5.5);
  for (let i = 0; i < 1500; i++) { const at = rnd() * 5.4, env = Math.min(1, at / 0.5) * Math.min(1, (5.5 - at) / 2.2); if (rnd() > env) continue;
    const f = 800 + rnd() * 1500, a = 0.2 + rnd() * 0.6, s = svf(1.6), k = 75 + rnd() * 90; add(d, at, 0.05, t => a * s(noise(), f).bp * Math.exp(-t * k)); }
  save('applaus', d, 0.13); }
{ const d = buf(4.6);
  for (let at = 0, i = 0; at < 2.8; at += 0.033 + rnd() * 0.005, i++) { const g = 0.18 + 0.6 * (at / 2.8) ** 2, f = drum(1300, 0.5, 32); add(d, at, 0.12, t => g * f(t)); }
  const c = svf(); add(d, 2.9, 1.7, t => c(noise(), 4200).hp * 1.1 * Math.exp(-t * 2.6)); add(d, 2.9, 0.6, t => 1.3 * kick(t));
  save('trommelwirbel', d, 0.16); }
{ let p = 0; save('laser', make(0.55, t => { p += (180 + 3200 * Math.exp(-t * 9)) / SR; return (Math.sin(TAU * p) + 0.3 * Math.sign(Math.sin(TAU * p))) * Math.exp(-t * 6) * Math.min(1, (0.55 - t) * 40); }), 0.16); }
{ const s = svf(1.4); save('wusch', make(1.1, t => { const e = Math.sin(Math.PI * (t / 1.1) ** 0.75); return s(noise(), 250 + 4200 * e ** 2).bp * e ** 2; }), 0.15); }

// ---------- Signale ----------
{ const s = svf(1.2); save('drucklufthorn', make(1.9, t => { const w = t + 0.0006 * Math.sin(TAU * 6 * t); let x = 0; for (const f of [311, 370, 466, 469]) x += saw(f * w) + 0.4 * saw(f * 1.004 * w);
    return s(Math.tanh(x), 3600).lp * Math.min(1, t * 60) * Math.min(1, (1.9 - t) * 7); }), 0.17); }
{ const p = [[1, 1, .5], [1.48, .7, .7], [2.05, .6, .9], [2.74, .5, 1.3], [3.76, .35, 1.8], [5.1, .25, 2.6], [6.7, .18, 3.6]];
  save('gong', make(7, t => p.reduce((a, [r, g, k]) => a + g * Math.sin(TAU * 98 * r * t + 0.3 * Math.sin(TAU * 0.8 * r * t)) * Math.exp(-t * k) * Math.min(1, t * (r > 2 ? 12 : 80)), 0) * Math.min(1, 7 - t)), 0.17); }
{ const s = svf(); save('buzzer', make(1.1, t => s(Math.sign(Math.sin(TAU * 116 * t)) + Math.sign(Math.sin(TAU * 123 * t)), 2400).lp * Math.min(1, t * 200) * Math.min(1, (1.1 - t) * 30)), 0.17); }
{ let p = 0; const s = svf(); save('sirene', make(6, t => { p += (850 + 420 * -Math.cos(TAU * t / 3)) / SR; return s(Math.tanh(2 * Math.sin(TAU * p)), 2600).lp * Math.min(1, t * 20) * Math.min(1, (6 - t) * 5); }), 0.13); }
{ const d = buf(3); const bell = f => t => (Math.sin(TAU * f * t) + 0.35 * Math.sin(TAU * f * 2.76 * t) * Math.exp(-t * 5) + 0.2 * Math.sin(TAU * f * 5.4 * t) * Math.exp(-t * 12)) * Math.exp(-t * 2.6) * Math.min(1, t * 500);
  add(d, 0, 2, bell(659.3)); add(d, 0.6, 2.4, bell(523.3)); save('tuergong', d, 0.14); }
