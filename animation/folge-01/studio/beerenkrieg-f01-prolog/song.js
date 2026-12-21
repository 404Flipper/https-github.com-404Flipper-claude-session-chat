// Ton des Prologs: Off-Stimmen, Atmo (Wind, Grillen, Blätter, Banner, Umhang, Donner), Trommelschlag,
// Glitzern und die Filmmusik der Musikabteilung (1M1–1M4). Alles hängt an Zeiten aus score.js.
//   node song.js     (STEMS=1 schreibt zusätzlich out/stem-*.wav)
const path = require('path');
const fs = require('fs');
const { SR, TAU, Bus, rng, SVF, OnePole } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments');
const MIX = require('./engine/audio/mix');
const sc = require('./score');
const { DURATION, ev, vo, S } = sc;

const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const voice = bus(), music = bus(), wind = bus(), nature = bus(), fx = bus();

const smooth = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
const inShot = (t, [a, b], f = 0.15) => smooth(a - f, a + f, t) * (1 - smooth(b - f, b + f, t));

// ---------- Off-Stimmen ----------
for (const v of vo) {
  const b = MIX.loadAudio(path.join(__dirname, 'assets', 'vo', `${v.id}.wav`), { at: v.at, length: DURATION });
  b.mixInto(voice, v.who === 'max' ? 0.95 : 1.0);
}

// ---------- Wind: rosa Rauschen, langsam atmendes Bandpass-Filter, Stärke je Einstellung ----------
{
  const r = rng(11), r2 = rng(12), fl = new SVF(), fr = new SVF();
  let pl = 0, pr = 0;
  const level = (t) => 0.55 * inShot(t, S.s1, 0.3) + 0.4 * inShot(t, S.s2, 0.05) + 0.85 * inShot(t, S.s3, 0.05) + 0.7 * inShot(t, S.s4, 0.05) + 0.6 * inShot(t, S.s5, 0.05);
  const gust = (t) => ev.gusts.concat(ev.capeGusts).reduce((a, g) => a + 0.6 * Math.exp(-(((t - g - 0.4) / 0.7) ** 2)), 0);
  for (let i = 0; i < N; i++) {
    const t = i / SR;
    pl = 0.985 * pl + 0.12 * r(); pr = 0.985 * pr + 0.12 * r2();
    const breathe = 0.6 + 0.4 * Math.sin(TAU * t / 5.3) * Math.sin(TAU * t / 2.9 + 1);
    const cf = 380 + 520 * breathe + 600 * gust(t);
    const g = level(t) * (0.55 + 0.45 * breathe + gust(t)) * Math.min(1, t / 0.8);
    wind.L[i] = fl.bp(pl, cf, 0.9) * g;
    wind.R[i] = fr.bp(pr, cf * 1.07, 0.9) * g;
  }
}

// ---------- Grillen (Einst. 1, leiser in 2) ----------
{
  const r = rng(21);
  const chirp = (f) => { const len = 0.2, out = new Float32Array(Math.ceil(len * SR)); for (let i = 0; i < out.length; i++) { const t = i / SR, k = Math.floor(t / 0.045), u = (t - k * 0.045) / 0.022; out[i] = k < 3 && u < 1 ? Math.sin(TAU * f * t) * Math.sin(Math.PI * u) : 0; } return out; };
  for (const [pan, f, seed] of [[-0.6, 4600, 1], [0.55, 4950, 2]]) {
    let t = 0.4 + seed * 0.21;
    while (t < S.s2[1]) {
      const amp = t < S.s1[1] ? 0.05 : 0.025;
      nature.addMono(chirp(f), t, amp, pan);
      t += 0.42 + Math.abs(r()) * 0.25;
    }
  }
}

// ---------- Blätterrascheln (Einst. 2): Hochpass-Rauschen im Takt des Schaukelns ----------
{
  const r = rng(31), hp = new SVF();
  const [a, b] = S.s2;
  for (let i = Math.floor(a * SR); i < Math.floor(b * SR); i++) {
    const t = i / SR, sway = Math.abs(Math.cos(TAU * (t - a) / 2.4));
    const g = 0.05 * (0.3 + sway * sway) * inShot(t, S.s2, 0.08);
    const x = hp.hp(r(), 3800, 0.8) * g;
    nature.L[i] += x * 0.9; nature.R[i] += x * 1.1;
  }
}

// ---------- Banner (Einst. 3) und Umhang (Einst. 4): flatternder Stoff ----------
function flutter(range, rate, cf, amp, gusts, seed) {
  const r = rng(seed), bp = new SVF();
  for (let i = Math.floor(range[0] * SR); i < Math.floor(range[1] * SR); i++) {
    const t = i / SR;
    const g = gusts.reduce((acc, x) => acc + Math.exp(-(((t - x - 0.4) / 0.8) ** 2)), 0.35);
    const flap = Math.pow(Math.abs(Math.sin(Math.PI * rate * t)), 6);
    const x = bp.bp(r(), cf, 1.2) * amp * g * (0.25 + flap) * inShot(t, range, 0.06);
    fx.L[i] += x; fx.R[i] += x * 0.85;
  }
}
flutter(S.s3, 4.2, 900, 0.35, ev.gusts, 41);
flutter(S.s4, 3.1, 650, 0.3, ev.capeGusts, 42);

// ---------- Trommelschlag (Einst. 1) ----------
fx.addMono(I.timpani(sc.m('D2'), { decay: 1.6 }), ev.drum, 0.75, -0.05);
fx.addMono(I.tom(62, 0.5, 9), ev.drum, 0.5, 0.05);
fx.addMono(I.thud(55, 0.25), ev.drum, 0.6);

// ---------- Glitzern (Einst. 2) ----------
ev.glints.forEach((t, k) => {
  const midi = [93, 96, 100][k % 3];
  fx.addMono(I.bell(440 * Math.pow(2, (midi - 69) / 12), 0.5, 1.4, 3.5), t, 0.1, -0.2 + 0.25 * k);
  fx.addMono(I.musicBox(midi, { decay: 1.2 }), t, 0.06, 0.2);
});

// ---------- Donnergrollen (Einst. 5) ----------
{
  const r = rng(51), lp1 = new OnePole(), lp2 = new OnePole();
  let br = 0;
  const [a] = S.s5;
  for (let i = Math.floor((a - 0.05) * SR); i < N; i++) {
    const t = i / SR;
    br = 0.995 * br + 0.05 * r();
    const env = ev.thunder.reduce((acc, x, k) => acc + (k ? 1.4 : 0.8) * (t >= x ? (1 - Math.exp(-(t - x) / 0.25)) * Math.exp(-(t - x) / (k ? 1.6 : 0.7)) : 0), 0)
      * (0.75 + 0.25 * Math.sin(TAU * 1.7 * t) * Math.sin(TAU * 0.9 * t + 2));
    const x = lp2.lp(lp1.lp(br, 140), 220) * env * 0.8;
    fx.L[i] += x; fx.R[i] += x;
  }
  fx.addMono(I.subBoom(2.6, 48, 26), ev.thunder[1], 0.35);
}

// ---------- Filmmusik (Musikabteilung, Leitmotive aus score.js) ----------
// 1M1 Der Alte Baum (0–11): Liegeton, Harfe, Flöte mit dem Hauptthema, Chor und Taiko auf den Trommelschlag,
//     Antwort in den Streichern. 1M2 Niemandsland (11–17): Spiccato-Ostinato, steigende Shepard-Spannung.
// 1M3 Wacht vom Hain (17–22): hell, Harfe auf die Böen, Calis Motiv auf der Flöte.
// 1M4 Donnersippe (22–27): Braam auf den Donner, Taiko-Puls unter Max, Orchesterschlag auf den zweiten Donner.
{
  const C = require('./engine/audio/cinematic');
  const M = sc.musik;
  const at = (t) => M.chords.find((c) => t >= c.t0 && t < c.t1);
  const add = (s, t, g) => music.addStereo(s.L, s.R, t, g);

  // Streicherflächen je Akkord (in 1M2 trägt das Ostinato, dort nur leise)
  for (const c of M.chords) {
    const quiet = c.t0 >= 11 && c.t0 < 17 ? 0.5 : 1;
    if (c.t0 >= 22) continue; // 1M4 trägt Braam und Chor
    add(C.swell(c.midi, c.t1 - c.t0 + 0.3, { peak: 0.45, bright: 0.55, seed: Math.round(c.t0 * 10) }), c.t0 - 0.15, 0.09 * quiet);
  }
  // Liegeton D unter 1M1 und 1M2
  add(C.pedal(sc.m('D2'), 6.2, { tremolo: 0, depth: 0, attack: 1.5 }), 0, 0.06);
  add(C.pedal(sc.m('D2'), 6.2, { tremolo: 12, depth: 0.45, attack: 0.8, seed: 4 }), 11, 0.08);

  // 1M1: Harfe, Hauptthema auf der Flöte, Chor und Taiko auf den Trommelschlag, Streicher-Antwort
  C.arpeggio(music, [50, 57, 62, 64, 65, 69], 0.25, { gap: 0.14, gain: 0.12, pan: 0.35 });
  C.arpeggio(music, [46, 53, 58, 62, 65, 70], 6.05, { gap: 0.14, gain: 0.1, pan: 0.35, seed: 7 });
  const fl1 = C.flute(M.baumThema.map(([n, t, d]) => [n, t - M.baumThema[0][1], d]), { seed: 3 });
  music.addMono(fl1, M.baumThema[0][1], 0.22, -0.15);
  music.addMono(C.taiko(1.2, { seed: 2 }), ev.drum, 0.35, 0);
  add(C.braam(sc.m('D2'), 2.6, { swell: 0.5, bright: 0.45, seed: 2 }), ev.drum - 0.25, 0.1);
  add(C.choir([sc.m('D4'), sc.m('F4'), sc.m('A4')], 2.6, { syl: 'u', voices: 4, attack: 0.9, seed: 5 }), ev.drum, 0.18);
  for (const [n, t, d] of M.baumAntwort) {
    for (const [o, g] of [[0, 0.11], [-12, 0.07]]) add(C.swell([n + o], d + 0.15, { peak: 0.15, bright: 0.9, seed: n + o }), t, g);
  }

  // 1M2: Ostinato mit Crescendo, darunter steigende Shepard-Spannung
  const O = M.ostinato;
  C.ostinato(music, {
    t0: O.t0, t1: O.t1, step: O.step, chordAt: M.chordAt, gain: 0.13,
    gainAt: (t) => 0.45 + 0.55 * ((t - O.t0) / (O.t1 - O.t0)),
    pattern: [[0, 0, 1], [2, 0, 0.4], [1, 0, 0.4], [2, 0, 0.4], [0, 1, 0.8], [2, 0, 0.4], [1, 0, 0.4], [2, 0, 0.5]],
  });
  add(C.shepard(O.t1 - O.t0 + 0.3, { dir: 1, rate: 0.16, center: 330, seed: 9 }), O.t0, 0.07);
  C.ostinato(music, { t0: 15.5, t1: 17, step: O.step * 2, chordAt: (t) => M.chordAt(t).map((n) => n - 12), gain: 0.12, pattern: [[0, 0, 1], [0, 0, 0.6]] });

  // 1M3: Harfe auf die Umhang-Böen, Calis Motiv
  ev.capeGusts.forEach((g, k) => C.arpeggio(music, at(g).midi.concat(at(g).midi.map((n) => n + 12)), g, { gap: 0.1, gain: 0.1, pan: -0.3 + 0.6 * k, seed: 20 + k }));
  const fl2 = C.flute(M.wachtMotiv.map(([n, t, d]) => [n, t - M.wachtMotiv[0][1], d]), { bright: 0.7, seed: 6 });
  music.addMono(fl2, M.wachtMotiv[0][1], 0.2, 0.2);

  // 1M4: Braam und Taiko auf den ersten Donner, Puls unter Max' Satz, Schlag auf den zweiten Donner
  add(C.braam(sc.m('D2'), 3.4, { swell: 0.3, bright: 0.6, seed: 11 }), ev.thunder[0], 0.16);
  music.addMono(C.taiko(1.4, { seed: 12 }), ev.thunder[0], 0.45);
  add(C.choir([sc.m('D3'), sc.m('A3')], 3.6, { syl: 'o', voices: 5, attack: 1.2, seed: 13 }), ev.thunder[0] + 0.1, 0.16);
  const P = M.donnerPuls;
  for (let t = P.t0 + P.step, k = 1; t < P.t1; t += P.step, k++) music.addMono(C.taiko(k % 4 === 0 ? 1.1 : 0.8, { seed: 30 + k }), t, k % 4 === 0 ? 0.22 : 0.12, k % 2 ? -0.2 : 0.2);
  add(C.hit(sc.m('D2'), { len: 1.4, seed: 14 }), ev.thunder[1], 0.28);
  add(C.choir([sc.m('D4'), sc.m('F4'), sc.m('A4'), sc.m('D5')], 1.2, { syl: 'a', voices: 5, attack: 0.08, seed: 15 }), ev.thunder[1], 0.2);
}
// Konzertsaal-Hall auf die Musik (vor dem Ducking, damit der Hall mit abtaucht)
{
  const { reverb } = require('./engine/audio/dsp');
  const wet = reverb(music, { room: 0.88, damp: 0.3, predelay: 0.025, hp: 220, lp: 7000 });
  if (!process.env.NOVERB) wet.mixInto(music, 0.6);
}

// ---------- Mischung ----------
MIX.duck([music, wind, nature, fx], voice, { depth: 0.45, release: 0.4, threshold: 0.05 });
// OHNE_STIMME=1: Sprache wird nicht eingemischt (Sir liefert die Aufnahmen selbst). Die Absenkung von Musik
// und Atmo unter den Sätzen bleibt, damit die späteren Aufnahmen an derselben Stelle Platz haben.
const OHNE_STIMME = !!process.env.OHNE_STIMME;
const stems = OHNE_STIMME ? { music, wind, nature, fx } : { voice, music, wind, nature, fx };
const GAIN = { voice: 1.0, music: 1.2, wind: 0.4, nature: 0.9, fx: 0.55 };
const out = path.join(__dirname, 'out');
fs.mkdirSync(out, { recursive: true });
const mix = MIX.mixdown(stems, GAIN, { stemDir: process.env.STEMS ? out : null });
MIX.highpass(mix, 30);
// Einblendung am Anfang, Ausblendung am Ende
for (let i = 0; i < Math.floor(0.6 * SR); i++) { const g = i / (0.6 * SR); mix.L[i] *= g; mix.R[i] *= g; }
MIX.fadeOut(mix, DURATION - 0.8, DURATION);
const M = MIX.master(mix, 0.8, undefined, { lufs: process.env.LUFS ? parseFloat(process.env.LUFS) : -16 });
const NAME = OHNE_STIMME ? 'music_ohne_stimme.wav' : 'music.wav';
MIX.writeWav(path.join(out, NAME), mix);
console.log(`wrote out/${NAME} (${DURATION.toFixed(2)}s${M.lufs !== undefined ? `, ${M.lufs.toFixed(1)} LUFS` : ''})`);
