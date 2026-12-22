// Messung der Tonspur des Prologs (Musikabteilung). Aufruf aus dem Projektordner nach `STEMS=1 node song.js`:
//   node ../../../musik/werkzeuge/messung.js
// Misst: Pegel je Einstellung und Stem, Musik gegen Platzhalter-Stimme je Off-Satz, Musik gegen Soundeffekte
// je Bildereignis, Trefferpunkte (Einsatz der Musik am Ereignis, ±1 Bild = ±42 ms).
const fs = require('fs');
const path = require('path');
const sc = require(path.join(process.cwd(), 'score.js'));
const SR = 48000;
const read = (f) => { const b = fs.readFileSync(f); const n = (b.length - 44) / 8; const x = new Float32Array(n); for (let i = 0; i < n; i++) x[i] = 0.5 * (b.readFloatLE(44 + i * 8) + b.readFloatLE(48 + i * 8)); return x; };
const out = path.join(process.cwd(), 'out');
const W = {}; for (const k of ['music', 'voice', 'wind', 'nature', 'fx']) W[k] = read(path.join(out, `stem-${k}.wav`));
W.mix = read(path.join(out, 'music.wav'));
W.atmo = W.wind.map((v, i) => v + W.nature[i]);
const rms = (x, a, b) => { let s = 0; const i0 = Math.max(0, Math.floor(a * SR)), i1 = Math.min(x.length, Math.floor(b * SR)); for (let i = i0; i < i1; i++) s += x[i] * x[i]; return 10 * Math.log10(s / Math.max(1, i1 - i0) + 1e-12); };
const f1 = (v) => (v < -99 ? '  -∞ ' : v.toFixed(1).padStart(6));
const R = { shots: [], vo: [], fx: [], hits: [] };

console.log('Pegel je Einstellung (RMS dBFS)');
console.log('        ' + ['mix', 'music', 'wind', 'nature', 'fx'].map((s) => s.padStart(7)).join(''));
for (const s of sc.shots) {
  const row = ['mix', 'music', 'wind', 'nature', 'fx'].map((k) => rms(W[k], s.t0, s.t1));
  R.shots.push({ n: s.n, t0: s.t0, t1: s.t1, mix: row[0], music: row[1], wind: row[2], nature: row[3], fx: row[4] });
  console.log(`Einst.${s.n} ` + row.map((v) => f1(v).padStart(7)).join(''));
}

console.log('\nMusik gegen geplante Stimme je Off-Satz (Platzhalter assets/vo; Ziel Musik ≥ 10 dB darunter)');
for (const v of sc.vo) {
  const vv = rms(W.voice, v.at, v.at + v.dur), mm = rms(W.music, v.at, v.at + v.dur), aa = rms(W.atmo, v.at, v.at + v.dur), ff = rms(W.fx, v.at, v.at + v.dur);
  R.vo.push({ id: v.id, at: v.at, dur: v.dur, voice: vv, music: mm, abstand: vv - mm, atmo: aa, fx: ff });
  console.log(`${v.id} ${v.at.toFixed(2)}–${(v.at + v.dur).toFixed(2)} s  Stimme ${f1(vv)}  Musik ${f1(mm)}  Abstand ${(vv - mm).toFixed(1)} dB ${vv - mm >= 10 ? 'ok' : 'ZU KNAPP'}  (Atmo ${f1(aa)}, Fx ${f1(ff)})`);
}

const { ev, S } = sc;
const events = [
  ['Trommelschlag', ev.drum, 0.5],
  ...ev.glints.map((t, k) => [`Glitzern ${k + 1}`, t, 0.3]),
  ...ev.gusts.map((t, k) => [`Banner-Böe ${k + 1}`, t + 0.2, 0.8]),
  ...ev.capeGusts.map((t, k) => [`Umhang-Böe ${k + 1}`, t + 0.2, 0.8]),
  ...ev.thunder.map((t, k) => [`Donner ${k + 1}`, t, 1.0]),
];
console.log('\nMusik gegen Soundeffekt je Ereignis (RMS im Fenster; Fx − Musik > 0 heißt: Effekt liegt oben)');
for (const [name, t, len] of events) {
  const f = rms(W.fx, t, t + len), m = rms(W.music, t, t + len), w = rms(W.wind, t, t + len);
  R.fx.push({ name, t, len, fx: f, music: m, wind: w, abstand: f - m });
  console.log(`${name.padEnd(15)} ${t.toFixed(2)}–${(t + len).toFixed(2)} s  Fx ${f1(f)}  Musik ${f1(m)}  Wind ${f1(w)}  Fx−Musik ${(f - m).toFixed(1).padStart(5)} dB`);
}

// Trefferpunkte: Einsatz = stärkster Anstieg der Kurzzeitenergie (5-ms-Raster) im Fenster −0,10…+0,15 s ums Ereignis
const HOP = Math.round(0.005 * SR);
const env = (x) => { const e = []; for (let i = 0; i + HOP <= x.length; i += HOP) { let s = 0; for (let j = i; j < i + HOP; j++) s += x[j] * x[j]; e.push(10 * Math.log10(s / HOP + 1e-12)); } return e; };
// Hochpass ~1,5 kHz vor der Hüllkurve: Anschläge (Taiko-Fell, Harfe, Spiccato) sind breitbandig, die langsam
// anschwellenden Flächen nicht; so stört eine einschwingende Fläche die Einsatzmessung nicht.
const hp = (x, fc) => { const y = new Float32Array(x.length), a = Math.exp(-2 * Math.PI * fc / SR); let px = 0, py = 0; for (let i = 0; i < x.length; i++) { py = a * (py + x[i] - px); px = x[i]; y[i] = py; } return y; };
// Gemessen auf der Treffer-Messspur (stem-treffer.wav: nur die Träger der Trefferpunkte, ungemischt) – so stört
// keine gleichzeitig einschwingende Fläche die Erkennung. Zusätzlich: stärkster Einsatz im Mix um jeden Schnitt.
const TR = read(path.join(out, 'stem-treffer.wav'));
const EV = { voll: env(TR), hoch: env(hp(TR, 1500)) };
const onset = (t, band = 'voll') => { const EM = EV[band]; let best = -1e9, bt = t; const a = Math.max(3, Math.floor((t - 0.1) * SR / HOP)), b = Math.floor((t + 0.15) * SR / HOP); for (let k = a; k < b; k++) { const d = EM[k] - Math.max(EM[k - 1], EM[k - 2], EM[k - 3]); if (d > best) { best = d; bt = k * HOP / SR; } } return bt; };
const M = sc.musik;
const hits = [
  ['1M1 Taiko/Chor auf Trommelschlag', ev.drum],
    ['1M1 Harfe Schnitt Einst. 2', S.s2[0] + 0.05, 'hoch'],
  ['1M2 Ostinato auf Schnitt Einst. 3', M.ostinato.t0, 'hoch'],
  ['1M2 Verdichtung (Bässe)', M.ostinato.verdichtung],
  ['1M3 Harfe Umhang-Böe 1', ev.capeGusts[0], 'hoch'],
  ['1M3 Harfe Umhang-Böe 2', ev.capeGusts[1], 'hoch'],
  ['1M4 Taiko/Braam auf Donner 1', ev.thunder[0]],
  ['1M4 Orchesterschlag auf Donner 2', ev.thunder[1]],
];
console.log('\nTrefferpunkte (Treffer-Messspur; Ziel ±42 ms = ±1 Bild; Harfe/Spiccato über 1,5-kHz-Hochpass gemessen)');
for (const [name, t, band] of hits) {
  const o = onset(t, band), d = (o - t) * 1000;
  R.hits.push({ name, soll: t, ist: o, ms: d });
  console.log(`${name.padEnd(34)} soll ${t.toFixed(3)}  ist ${o.toFixed(3)}  ${d >= 0 ? '+' : ''}${d.toFixed(0).padStart(4)} ms ${Math.abs(d) <= 42 ? 'ok' : 'DANEBEN'}`);
}
fs.writeFileSync(path.join(out, 'messung.json'), JSON.stringify(R, null, 1));

// ---- Ergänzungen nach Kontrollbericht v7-musik ----
const readLR = (f) => { const b = fs.readFileSync(f); const n = (b.length - 44) / 8; const L = new Float32Array(n), Rr = new Float32Array(n); for (let i = 0; i < n; i++) { L[i] = b.readFloatLE(44 + i * 8); Rr[i] = b.readFloatLE(48 + i * 8); } return { L, R: Rr }; };
const lp = (x, fc) => { const y = new Float32Array(x.length), a = Math.exp(-2 * Math.PI * fc / SR); let p = 0; for (let i = 0; i < x.length; i++) { p = (1 - a) * x[i] + a * p; y[i] = p; } return y; };
const band = (x) => lp(lp(hp(hp(x, 3000), 3000), 9000), 9000);
const MX = readLR(path.join(out, 'music.wav'));
const BL = band(MX.L), BR = band(MX.R);
console.log('\nHöhenband 3–9 kHz im Mix je Einstellung (Wind von links: Ziel L−R ≥ +2 dB; E5 innerhalb 3 dB von E4)');
R.hoehenband = [];
for (const s of sc.shots) { const l = rms(BL, s.t0, s.t1), r = rms(BR, s.t0, s.t1), m = 10 * Math.log10((10 ** (l / 10) + 10 ** (r / 10)) / 2); R.hoehenband.push({ n: s.n, pegel: m, lr: l - r }); console.log(`Einst.${s.n}  Pegel ${f1(m)} dB  L−R ${(l - r).toFixed(1).padStart(5)} dB ${l - r >= 2 ? 'ok' : 'ZU WENIG'}`); }
console.log('Böen-Wanderung im Höhenband (L−R in 0,2-s-Schritten ab Böe):');
for (const g of ev.gusts.concat(ev.capeGusts)) console.log(`  ${g.toFixed(2)} s: ` + [0, 0.2, 0.4, 0.6, 0.8, 1.0].map((d) => (rms(BL, g + d, g + d + 0.2) - rms(BR, g + d, g + d + 0.2)).toFixed(1)).join(' / '));
const max100 = (a, b) => { let m = -200; for (let t = a; t < b - 0.0999; t += 0.01) m = Math.max(m, 10 * Math.log10((10 ** (rms(MX.L, t, t + 0.1) / 10) + 10 ** (rms(MX.R, t, t + 0.1) / 10)) / 2)); return m; };
const mDrum = max100(3.6, 4.2), mT2 = max100(25.9, 26.4), mAll = max100(0, sc.DURATION);
R.maxima = { trommel: mDrum, donner2: mT2, gesamt: mAll };
console.log(`\nMaxima 100-ms-RMS: Trommelschlag 3,6–4,2 s ${mDrum.toFixed(1)} · Donner 2 25,9–26,4 s ${mT2.toFixed(1)} · ganzer Prolog ${mAll.toFixed(1)} dB → Abstand ${(mT2 - mDrum).toFixed(1)} dB ${mT2 - mDrum >= 3 ? 'ok' : 'ZU KNAPP'}, Donner 2 ${Math.abs(mT2 - mAll) < 0.05 ? 'ist' : 'ist NICHT'} der lauteste Moment`);
fs.writeFileSync(path.join(out, 'messung.json'), JSON.stringify(R, null, 1));

// Nichts darf vor einem Schnitt anschlagen: stärkster Einsatz der Musik im Mix im Fenster −0,3…+0,1 s um jeden Schnitt
const EMIX = env(hp(W.music, 300));
console.log('\nStärkster Musik-Einsatz um die Schnitte (Mix, −0,3…+0,1 s; Ziel: kein Anstieg ≥ 3 dB früher als 42 ms vor dem Schnitt)');
R.schnitte = [];
for (const sh of sc.shots.slice(1)) { const t = sh.t0; let best = -1e9, bt = t; for (let k = Math.floor((t - 0.3) * SR / HOP); k < Math.floor((t + 0.1) * SR / HOP); k++) { const d = EMIX[k] - Math.max(EMIX[k - 1], EMIX[k - 2], EMIX[k - 3]); if (d > best) { best = d; bt = k * HOP / SR; } } const ms = (bt - t) * 1000; const gewollt = [ev.drum, ...ev.thunder].some((x) => Math.abs(x - bt) < 0.042); const urteil = ms >= -42 || best < 3 ? 'ok' : gewollt ? 'gewollt (Bildereignis vor dem Schnitt)' : 'VOR DEM SCHNITT'; R.schnitte.push({ t, ist: bt, ms, anstieg: best, urteil }); console.log(`Schnitt ${t.toFixed(2)} s: stärkster Einsatz ${bt.toFixed(3)} s (${ms >= 0 ? '+' : ''}${ms.toFixed(0)} ms, Anstieg ${best.toFixed(1)} dB) ${urteil}`); }
fs.writeFileSync(path.join(out, 'messung.json'), JSON.stringify(R, null, 1));
