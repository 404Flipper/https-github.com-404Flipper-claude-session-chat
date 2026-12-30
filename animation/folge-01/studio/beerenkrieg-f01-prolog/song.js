// Ton des Prologs: Off-Stimmen, Atmo (Wind, Grillen, Blätter, Banner, Umhang, Donner), Trommelschlag,
// Glitzern und die Filmmusik der Musikabteilung (1M1–1M4). Alles hängt an Zeiten aus score.js.
// Die Off-Stimmen werden nur für die Referenz geladen (MIT_STIMME=1); die Tonspur music.wav ist ohne Stimme.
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
// KI=0 baut die Fassung mit Synth-Musik und Synth-Effekten (Runde 9); Standard ist die KI-Fassung (ElevenLabs).
const KI = process.env.KI !== '0';
const KI_MUSIK_GAIN = process.env.KI_MUSIK_GAIN ? +process.env.KI_MUSIK_GAIN : (process.env.MUSIK_R12 ? 1.0 : 0.4); // Komposition R14 ist ≈ 8 dB heißer gemischt als R12
const KI_ATMO = { baum: 3.0, niemandsland: 0.55, hain: 3.6, donnersippe: 0.5 }; // Pegel der Klangräume (Rohpegel −46 / −24 / −35 / −18 LUFS)
// Lautstärke-Charakter je Szene (dB, statisch): Baum intim, Niemandsland neutral, Hain leicht, Donnersippe schwer
const SZENEN_DB = { baum: -2, niemandsland: 0, hain: -1, donnersippe: 1.5 };
const KI_E4 = process.env.KI_E4 ? +process.env.KI_E4 : 17.5, KI_E5 = process.env.KI_E5 ? +process.env.KI_E5 : 18.5; // Sprachband-Absenkung E4 / E5 (dB)
const motive = bus(); // Leitmotive über der KI-Musik (eigene Spur zum Messen)
const LM = process.env.MUSIK_R12 ? { flöte: 0.15, streicher: 0.17, blech: 0.12 } : { flöte: 0.15, streicher: 0.36, blech: 0.15 }; // R14: Antwort +6,5 dB gegen Celesta/Pizzicato der Beeren-Szene, Ruf +2 dB
const voice = bus(), music = bus(), wind = bus(), nature = bus(), fx = bus();
const treffer = bus(); // nur zum Messen: die Träger der Trefferpunkte allein (wird nicht gemischt)

const smooth = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
const inShot = (t, [a, b], f = 0.15) => smooth(a - f, a + f, t) * (1 - smooth(b - f, b + f, t));

// ---------- Off-Stimmen ----------
for (const v of vo) {
  const b = MIX.loadAudio(path.join(__dirname, 'assets', 'vo', `${v.id}.wav`), { at: v.at, length: DURATION });
  b.mixInto(voice, v.who === 'max' ? 0.95 : 1.0);
}

// ---------- Wind: rosa Rauschen, langsam atmendes Bandpass-Filter, Stärke je Einstellung ----------
// Der Wind kommt von links (Bildregel): Grundwind 3 dB nach links, dazu ein heller Hauch (3–9 kHz) links.
// Jede Böe (Banner, Umhang) wandert in 0,8 s von 40 % links nach 30 % rechts, wie der Stoff im Bild.
{
  const r = rng(11), r2 = rng(12), r3 = rng(13), r4 = rng(14), fl = new SVF(), fr = new SVF(), fg = new SVF(), hl = new SVF(), hr = new SVF();
  let pl = 0, pr = 0, pg = 0;
  // Satz 5 (Max) mit 0,3-s-Rampen: unter dem Satz bleibt der Wind auf dem Stand von Runde 2
  const v5 = vo.find((v) => S.s5[0] <= v.at && v.at < S.s5[1]);
  const satzE5 = (t) => (v5 ? inShot(t, [v5.at - 0.15, v5.at + v5.dur + 0.15], 0.15) : 0);
  const level = (t) => 0.55 * inShot(t, S.s1, 0.3) + 0.4 * inShot(t, S.s2, 0.05) + 0.85 * inShot(t, S.s3, 0.05) + 0.7 * inShot(t, S.s4, 0.05) + (1.0 + 0.5 * (1 - satzE5(t))) * inShot(t, S.s5, 0.05); // E5 +3,5 dB, aber nicht unter Satz 5 (Kontrolle v7-musik-3)
  const allGusts = ev.gusts.concat(ev.capeGusts);
  const gustEnv = (t, g) => 0.6 * Math.exp(-(((t - g - 0.4) / 0.7) ** 2));
  const gust = (t) => allGusts.reduce((a, g) => a + gustEnv(t, g), 0);
  const gustPan = (t) => { let best = 0, p = -0.4; for (const g of allGusts) { const e = gustEnv(t, g); if (e > best) { best = e; p = -0.4 + 0.7 * Math.min(1, Math.max(0, (t - g) / 0.8)); } } return p; };
  const GL = KI ? 0.35 : 1.0, GR = KI ? 0.25 : 0.708; // −3 dB rechts; in der KI-Fassung tragen die Klangräume, der Synth-Wind −9 dB
  for (let i = 0; i < N; i++) {
    const t = i / SR;
    pl = 0.985 * pl + 0.12 * r(); pr = 0.985 * pr + 0.12 * r2(); pg = 0.985 * pg + 0.12 * r3();
    const breathe = 0.6 + 0.4 * Math.sin(TAU * t / 5.3) * Math.sin(TAU * t / 2.9 + 1);
    const gu = gust(t);
    const cf = 380 + 520 * breathe + 600 * gu;
    const lv = level(t) * Math.min(1, t / 0.8);
    const base = lv * (0.55 + 0.45 * breathe);
    wind.L[i] = fl.bp(pl, cf, 0.9) * base * GL;
    wind.R[i] = fr.bp(pr, cf * 1.07, 0.9) * base * GR;
    // Böe als eigene, wandernde Schicht (gleichleistungs-Panorama)
    const gx = fg.bp(pg, cf * 1.15, 0.9) * lv * gu, a = (gustPan(t) + 1) * Math.PI / 4;
    wind.L[i] += gx * Math.cos(a) * 1.414; wind.R[i] += gx * Math.sin(a) * 1.414;
    // heller Hauch: Grundanteil links, der Böen-Anteil wandert mit der Böe von links nach rechts
    const nl = hl.hp(r4(), 3800, 0.7), nr = hr.hp(r(), 3800, 0.7);
    const h = 0.22 * Math.max(lv, 0.5 * inShot(t, [S.s1[0], S.s2[1]], 0.3)) * (0.5 + 0.5 * breathe), hg = 0.5 * lv * gu;
    wind.L[i] += nl * (h + hg * Math.cos(a) * 1.414); wind.R[i] += nr * (h * 0.3 + hg * Math.sin(a) * 1.414);
  }
}

// ---------- Klangräume je Gesamtszene (KI-Atmo, ElevenLabs; Prompts in assets/ki/atmo-prompts.tsv) ----------
// Wunsch von Sir (28.12.): Der Ton soll nicht eindimensional sein, sondern sich nach der Stimmung jeder Gesamtszene richten.
// Baum (Einst. 1–2) nah und warm · Niemandsland (3) karg und hohl · Hain (4) hell und luftig · Donnersippe (5) dunkel und schwer.
// Wind von links: rechter Kanal −2,5 dB. An den Schnitten 0,25 s überblendet.
const SZENEN = [
  { n: 'baum', t0: S.s1[0], t1: S.s2[1], g: KI_ATMO.baum, weite: 0.6 },
  { n: 'niemandsland', t0: S.s3[0], t1: S.s3[1], g: KI_ATMO.niemandsland, weite: 1.0 },
  { n: 'hain', t0: S.s4[0], t1: S.s4[1], g: KI_ATMO.hain, weite: 2.2 },
  { n: 'donnersippe', t0: S.s5[0], t1: S.s5[1], g: KI_ATMO.donnersippe, weite: 1.7 },
];
if (KI) for (const z of SZENEN) {
  const b = MIX.loadAudio(path.join(__dirname, 'assets', 'ki', `atmo-${z.n}.flac`)), len = b.n, X = 0.125;
  for (let i = Math.max(0, Math.floor((z.t0 - X) * SR)); i < Math.min(N, Math.ceil((z.t1 + X) * SR)); i++) {
    const t = i / SR, k = (i - Math.floor((z.t0 - X) * SR)) % len; // Schleife, falls die Szene länger ist als die Aufnahme
    const w = smooth(z.t0 - X, z.t0 + X, t) * (1 - smooth(z.t1 - X, z.t1 + X, t)) * Math.min(1, t / 0.6);
    const mi = (b.L[k] + b.R[k]) / 2, si = (b.L[k] - b.R[k]) / 2 * z.weite; // Weite je Szene: Baum eng und nah, Hain weit, Donnersippe breit
    nature.L[i] += (mi + si) * z.g * w; nature.R[i] += (mi - si) * z.g * w * 0.75;
  }
}

// ---------- Grillen (Einst. 1, leiser in 2) ----------
{
  const r = rng(21);
  const chirp = (f) => { const len = 0.2, out = new Float32Array(Math.ceil(len * SR)); for (let i = 0; i < out.length; i++) { const t = i / SR, k = Math.floor(t / 0.045), u = (t - k * 0.045) / 0.022; out[i] = k < 3 && u < 1 ? Math.sin(TAU * f * t) * Math.sin(Math.PI * u) : 0; } return out; };
  for (const [pan, f, seed] of [[-0.6, 4600, 1], [0.3, 4950, 2]]) {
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
    nature.L[i] += x * 1.2; nature.R[i] += x * 0.3; // Wind von links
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
if (!KI) {
  flutter(S.s3, 4.2, 900, 0.35, ev.gusts, 41);
  flutter(S.s4, 3.1, 650, 0.45, ev.capeGusts, 42); // +3,5 dB (Kontrolle v7-musik, Punkt 4)

  // ---------- Trommelschlag (Einst. 1) ----------
  // −7 dB gegenüber v7 (Kontrolle v7-musik, Punkt 1): der zweite Donner soll der lauteste Moment des Prologs sein
  const TROMMEL = 0.45;
  fx.addMono(I.timpani(sc.m('D2'), { decay: 1.6 }), ev.drum, 0.75 * TROMMEL, -0.05);
  fx.addMono(I.tom(62, 0.5, 9), ev.drum, 0.5 * TROMMEL, 0.05);
  fx.addMono(I.thud(55, 0.25), ev.drum, 0.6 * TROMMEL);

  // ---------- Glitzern (Einst. 2) ----------
  ev.glints.forEach((t, k) => {
    const midi = [93, 96, 100][k % 3];
    const g = k === 1 ? 1.259 : 1; // Glitzern 2 +2 dB (Hinweis Kontrolle v7-musik-8, Wunsch des Nutzers)
    fx.addMono(I.bell(440 * Math.pow(2, (midi - 69) / 12), 0.5, 1.4, 3.5), t, 0.1 * g, -0.2 + 0.25 * k);
    fx.addMono(I.musicBox(midi, { decay: 1.2 }), t, 0.06 * g, 0);
  });

  // ---------- Donnergrollen (Einst. 5) ----------
  {
    const r = rng(51), lp1 = new OnePole(), lp2 = new OnePole();
    let br = 0;
    const [a] = S.s5;
    for (let i = Math.floor((a - 0.05) * SR); i < N; i++) {
      const t = i / SR;
      br = 0.995 * br + 0.05 * r();
      const env = ev.thunder.reduce((acc, x, k) => acc + (k ? 2.0 : 1.6) * (t >= x ? (1 - Math.exp(-(t - x) / 0.25)) * Math.exp(-(t - x) / (k ? 1.6 : 0.7)) : 0), 0)
        * (0.75 + 0.25 * Math.sin(TAU * 1.7 * t) * Math.sin(TAU * 0.9 * t + 2));
      const x = lp2.lp(lp1.lp(br, 140), 220) * env * 0.8;
      fx.L[i] += x; fx.R[i] += x;
    }
    fx.addMono(I.subBoom(2.6, 48, 26), ev.thunder[1], 0.5);
  }
} else {
  // KI-Soundeffekte (ElevenLabs, Prompts in assets/ki/sfx-prompts.tsv). Zeiten aus score.js; versetzt um den gemessenen
  // Anschlag bzw. das Maximum der Aufnahme, damit der Höhepunkt auf dem Bildereignis liegt.
  const ki = (n) => MIX.loadAudio(path.join(__dirname, 'assets', 'ki', `sfx-${n}.flac`));
  const put = (n, t, g, pan = 0) => { const b = ki(n); const l = Math.cos((pan + 1) * Math.PI / 4) * 1.414, r = Math.sin((pan + 1) * Math.PI / 4) * 1.414; const o = Math.round(t * SR); for (let i = 0; i < b.n; i++) { const j = o + i; if (j < 0 || j >= N) continue; fx.L[j] += b.L[i] * g * l; fx.R[j] += b.R[i] * g * r; } };
  put('trommel', ev.drum - 0.03, 0.55);
  ['glitzer1', 'glitzer2', 'glitzer3'].forEach((n, k) => put(n, ev.glints[k], [1.0, process.env.MUSIK_R12 ? 0.6 : 0.85, 0.7][k], -0.2 + 0.25 * k));
  ev.gusts.forEach((g, k) => put(k % 2 ? 'banner_b' : 'banner_a', g + 0.4 - (k % 2 ? 0.73 : 0.95), [0.45, 0.75, 1.0][k], 0.15)); // Maximum auf das Böen-Maximum (g + 0,4 s)
  ev.capeGusts.forEach((g, k) => put(k ? 'umhang_b' : 'umhang_a', g + 0.4 - (k ? 0.25 : 0.28), [0.5, process.env.MUSIK_R12 ? 0.32 : 0.45][k], -0.1));
  put('donner1', ev.thunder[0] - 0.29, 0.59, 0.2); // +3 dB (Kontrolle Runde 10) // Grollen beginnt auf dem Ereignis, schwillt an
  put('donner2', ev.thunder[1] - 0.01, 0.6);
}

if (!KI) {
  // ---------- Filmmusik (Musikabteilung, Leitmotive aus score.js) ----------
  // 1M1 Der Alte Baum (0–11): Liegeton, Harfe, Flöte mit dem Hauptthema, Chor und Taiko auf den Trommelschlag,
  //     Antwort in den Streichern. 1M2 Niemandsland (11–17): Spiccato-Ostinato, Streicher-Crescendo, Paukenwirbel.
  // 1M3 Wacht vom Hain (17–22): hell, Harfe auf die Böen, Calis Motiv auf der Flöte.
  // 1M4 Donnersippe (22–27): Braam auf den Donner, Taiko-Puls unter Max, Orchesterschlag auf den zweiten Donner.
  {
    const C = require('./engine/audio/cinematic');
    const M = sc.musik;
    const at = (t) => M.chords.find((c) => t >= c.t0 && t < c.t1);
    const add = (s, t, g) => music.addStereo(s.L, s.R, t, g);

    // Streicherflächen je Akkord (in 1M2 trägt das Ostinato, dort nur leise)
    for (const c of M.chords) {
      const quiet = c.t0 >= S.s3[0] && c.t0 < S.s3[1] ? 0.5 : 1;
      if (c.t0 >= ev.thunder[0]) continue; // 1M4 trägt Braam und Chor
      add(C.swell(c.midi, c.t1 - c.t0 + 0.3, { peak: 0.45, bright: 0.55, seed: Math.round(c.t0 * 10) }), c.t0, 0.09 * quiet); // setzt auf dem Schnitt ein, nicht davor
    }
    // Liegeton D unter 1M1 und 1M2
    add(C.pedal(sc.m('D2'), S.s1[1] - S.s1[0] + 0.2, { tremolo: 0, depth: 0, attack: 1.5 }), S.s1[0], 0.06);
    add(C.pedal(sc.m('D2'), S.s3[1] - S.s3[0] + 0.2, { tremolo: 12, depth: 0.45, attack: 0.8, seed: 4 }), S.s3[0], 0.08);

    // 1M1: Harfe, Hauptthema auf der Flöte, Chor und Taiko auf den Trommelschlag, Streicher-Antwort
    C.arpeggio(music, [50, 57, 62, 64, 65, 69], S.s1[0] + 0.25, { gap: 0.14, gain: 0.12, pan: 0 }); // der Alte Baum steht in der Mitte
    for (const b of [music, treffer]) C.arpeggio(b, [46, 53, 58, 62, 65, 70], S.s2[0] + 0.05, { gap: 0.14, gain: 0.1, pan: 0, seed: 7 });
    const fl1 = C.flute(M.baumThema.map(([n, t, d]) => [n, t - M.baumThema[0][1], d]), { seed: 3 });
    music.addMono(fl1, M.baumThema[0][1], 0.22, -0.15);
    // Trommelschlag: Taiko + Becken + kurzer Streicher-Swell (kein Braam: Kino-Mittel nur beim Donner)
    for (const b of [music, treffer]) b.addMono(C.taiko(1.0, { seed: 2 }), ev.drum, 0.12, 0);
    music.addMono(I.crash(3), ev.drum, 0.04, -0.1);
    add(C.swell([sc.m('D3'), sc.m('A3'), sc.m('D4'), sc.m('F4')], 0.9, { peak: 0.15, bright: 0.7, seed: 2 }), ev.drum, 0.12);
    add(C.choir([sc.m('D4'), sc.m('F4'), sc.m('A4')], 2.6, { syl: 'u', voices: 4, attack: 0.9, seed: 5 }), ev.drum, 0.14);
    for (const [n, t, d] of M.baumAntwort) {
      for (const [o, g] of [[0, 0.11], [-12, 0.07]]) add(C.swell([n + o], d + 0.15, { peak: 0.15, bright: 0.9, seed: n + o }), t, g);
    }

    // 1M2: Ostinato mit Crescendo, darunter steigende Shepard-Spannung
    const O = M.ostinato;
    for (const b of [music, treffer]) C.ostinato(b, {
      t0: O.t0, t1: O.t1 - 0.3, step: O.step, chordAt: M.chordAt, gain: 0.13, // endet 0,3 s vor dem Schnitt (Luft vor der Wacht)
      gainAt: (t) => 0.45 + 0.3 * ((t - O.t0) / (O.t1 - O.t0)),
      pattern: [[0, 0, 1], [2, 0, 0.4], [1, 0, 0.4], [2, 0, 0.4], [0, 1, 0.8], [2, 0, 0.4], [1, 0, 0.4], [2, 0, 0.5]],
    });
    // Spannung: Streicher-Crescendo über den ganzen Schwenk und ein Paukenwirbel in der zweiten Hälfte (statt Shepard)
    add(C.swell([sc.m('D3'), sc.m('A3'), sc.m('D4')], O.t1 - O.t0, { peak: 0.95, bright: 0.6, seed: 9 }), O.t0, 0.03);
    { const w0 = (O.t0 + O.t1) / 2; const w1 = O.t1 - 0.3; for (let t = w0, k = 0; t < w1; t += 0.07, k++) { const u = (t - w0) / (w1 - w0); music.addMono(I.timpani(sc.m('D2'), { decay: 0.5, seed: 60 + k }), t, 0.012 + 0.02 * u * u, k % 2 ? 0.08 : -0.08); } } // Wirbel endet 0,3 s vor dem Schnitt
    for (const b of [music, treffer]) C.ostinato(b, { t0: O.verdichtung, t1: O.t1 - 0.3, step: O.step * 2, chordAt: (t) => M.chordAt(t).map((n) => n - 12), pattern: [[0, 0, 1], [0, 0, 0.6]], gain: 0.08 });

    // 1M3: Harfe auf die Umhang-Böen, Calis Motiv
    for (const b of [music, treffer]) ev.capeGusts.forEach((g, k) => C.arpeggio(b, at(g).midi.concat(at(g).midi.map((n) => n + 12)), g, { gap: 0.1, gain: 0.045, pan: -0.3 + 0.6 * k, seed: 20 + k }));
    const fl2 = C.flute(M.wachtMotiv.map(([n, t, d]) => [n, t - M.wachtMotiv[0][1], d]), { bright: 0.7, seed: 6 });
    music.addMono(fl2, M.wachtMotiv[0][1], 0.05, -0.2); // Wacht: leicht links, leise genug für den Umhang

    // 1M4: Der erste Donner gehört dem Grollen: leiser Taiko darauf, der Braam schwillt erst danach an.
    // Puls unter Max' Satz (Donnersippe leicht rechts), dann Luft, dann der Schlag auf den zweiten Donner.
    const nachDonner = ev.thunder[0] + 0.5; // erst grollt es allein, dann antwortet die Donnersippe
    add(C.braam(sc.m('D2'), ev.thunder[1] - nachDonner - 0.5, { swell: 0.6, bright: 0.6, seed: 11 }), nachDonner, 0.08);
    for (const b of [music, treffer]) b.addMono(C.taiko(1.2, { seed: 12 }), ev.thunder[0], 0.035, 0.15); // nur eine Verstärkung des Grollens
    // tiefer Chor auf „o“ unter Max' Satz: D2/A2, also unter der Stimmlage (Grundton < 200 Hz)
    add(C.choir([sc.m('D2'), sc.m('A2')], ev.thunder[1] - nachDonner - 0.5, { syl: 'o', voices: 5, attack: 1.2, seed: 13 }), nachDonner + 0.1, 0.18);
    const P = M.donnerPuls;
    for (let t = P.t0 + P.step, k = 1; t < P.t1; t += P.step, k++) music.addMono(C.taiko(k % 4 === 0 ? 1.1 : 0.8, { seed: 30 + k }), t, k % 4 === 0 ? 0.16 : 0.09, k % 2 ? 0.1 : 0.3);
    { const h = C.hit(sc.m('D2'), { len: 1.4, seed: 14 }); add(h, ev.thunder[1], 0.5); treffer.addStereo(h.L, h.R, ev.thunder[1], 0.5); }
    add(C.choir([sc.m('D4'), sc.m('F4'), sc.m('A4'), sc.m('D5')], 1.2, { syl: 'a', voices: 5, attack: 0.08, seed: 15 }), ev.thunder[1], 0.3);
  }
  // Konzertsaal-Hall auf die Musik (vor dem Ducking, damit der Hall mit abtaucht)
  {
    const { reverb } = require('./engine/audio/dsp');
    const wet = reverb(music, { room: 0.88, damp: 0.3, predelay: 0.025, hp: 220, lp: 7000 });
    if (!process.env.NOVERB && !KI) wet.mixInto(music, 0.6); // die KI-Musik bringt ihren Raum mit
  }
} else {
  // KI-Filmmusik (ElevenLabs Music, Abschnittsplan assets/ki/musik-prolog-plan.json mit den Schnittzeiten aus score.js).
  // Ihr Schlag auf dem Schnitt 6 s lag bei 6,04 s und der auf Donner 2 bei 26,04 s: um 70 ms vorgezogen, beide auf ±1 Bild.
  // MUSIK_R12=1 nimmt die von Sir abgenommene Komposition aus Runde 12 (70 ms vorgezogen). Standard ist die vielfältigere Komposition
  // aus Runde 14 (Fassung b von drei): um 0,2 s vorgezogen, dann liegen ihre Akzente auf Donner 2 (±0), den Böen 11,6/13,9 s und Glitzern 9,0 s.
  const R12 = !!process.env.MUSIK_R12, KI_VOR = R12 ? 0.07 : 0.2;
  // Platz für die Sprecher ohne Satzlücken: feste Absenkung NUR im Sprachband je Musikabschnitt (zwei breite Glocken-EQs
  // bei 600 Hz und 2 kHz). Bass (Taiko, Blech-Fundament) und Höhen bleiben voll. Werte aus der Probemischung mit den
  // Platzhalter-Stimmen (Ziel: Stimme ≥ 10 dB über der Musik im Band 300–3400 Hz). Auf Donner 2 öffnet sich das Band ganz.
  // Umsetzung: je Absenkungsstufe eine mit ffmpeg entzerrte Fassung, an den Abschnittsgrenzen übergeblendet.
  const SPRACHBAND = [[S.s1[0], 0], [S.s2[0], -3], [S.s3[0], -6], [S.s4[0], -KI_E4], [ev.thunder[0], -KI_E5], [ev.thunder[1] - 0.05, 0]];
  const sbAt = (t) => { let k = 0; while (k + 1 < SPRACHBAND.length && t >= SPRACHBAND[k + 1][0]) k++; const [t0, g0] = SPRACHBAND[k];
    if (k > 0) { const gp = SPRACHBAND[k - 1][1], len = k === SPRACHBAND.length - 1 ? 0.1 : Math.max(0.4, Math.abs(g0 - gp) / 6); if (t < t0 + len) return gp + (g0 - gp) * smooth(t0, t0 + len, t); }
    return g0; };
  const stufen = [...new Set(SPRACHBAND.map((x) => x[1]))].sort((a, b) => b - a);
  const src = path.join(__dirname, 'assets', 'ki', R12 ? 'musik-prolog-r12.flac' : 'musik-prolog.flac');
  fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  const fassung = stufen.map((g) => {
    if (g === 0) return MIX.loadAudio(src, { at: -KI_VOR, length: DURATION });
    const tmp = path.join(__dirname, 'out', `ki-sprachband${g}.wav`);
    require('child_process').spawnSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-af', `equalizer=f=600:t=o:w=1.6:g=${g},equalizer=f=2000:t=o:w=1.6:g=${g}`, '-c:a', 'pcm_f32le', tmp]);
    return MIX.loadAudio(tmp, { at: -KI_VOR, length: DURATION });
  });
  for (let i = 0; i < N; i++) {
    const g = sbAt(i / SR); let k = 0; while (k + 1 < stufen.length && g < stufen[k + 1]) k++;
    const k2 = Math.min(k + 1, stufen.length - 1), u = k2 === k ? 0 : Math.min(1, Math.max(0, (stufen[k] - g) / (stufen[k] - stufen[k2])));
    const sg = R12 ? 1 : 10 ** ((-3.5 * inShot(i / SR, [S.s4[0], ev.thunder[0]], 0.4)) / 20); // R14: Hain-Abschnitt −3,5 dB (dichte Tanzmusik, Calis Satz)
    music.L[i] += KI_MUSIK_GAIN * sg * ((1 - u) * fassung[k].L[i] + u * fassung[k2].L[i]);
    music.R[i] += KI_MUSIK_GAIN * sg * ((1 - u) * fassung[k].R[i] + u * fassung[k2].R[i]);
  }
  // Leitmotive (LEITMOTIVE.md) über der KI-Musik, Wunsch von Sir (28.12.). Die KI-Musik steht in D-Dorisch (gemessen 94–97 %),
  // die Motive passen ohne Reibung. Zeiten aus score.js (musik.*): alle Melodien liegen in den Lücken zwischen den Sätzen;
  // der Donnersippe-Ruf unter Max' Satz liegt unter der Stimmlage (D2/F2, Grundton < 100 Hz).
  if (process.env.LEITMOTIVE !== '0') {
    const C = require('./engine/audio/cinematic');
    const M = sc.musik, mot = motive;
    const fl1 = C.flute(M.baumThema.map(([n, t, d]) => [n, t - M.baumThema[0][1], d]), { seed: 3 });
    mot.addMono(fl1, M.baumThema[0][1], LM.flöte, 0); // der Alte Baum steht in der Mitte
    for (const [n, t, d] of M.baumAntwort) for (const [o, g] of [[0, 1], [-12, 0.6]]) { const w = C.swell([n + o], d + 0.15, { peak: 0.15, bright: 0.9, seed: n + o }); mot.addStereo(w.L, w.R, t, LM.streicher * g); }
    const fl2 = C.flute(M.wachtMotiv.map(([n, t, d]) => [n, t - M.wachtMotiv[0][1], d]), { bright: 0.7, seed: 6 });
    mot.addMono(fl2, M.wachtMotiv[0][1], LM.flöte * 1.5, -0.25); // Wacht leicht links, vom Donner abgebrochen (wachtBis)
    const ruf = (t, okt, g, stab, oktaven = [[0, 1], [12, 0.5]]) => [[sc.m('D2'), 0, 0.28], [sc.m('F2'), 0.32, 0.7]].forEach(([n, d0, d]) => { for (const [o, k] of oktaven) { const b = I.brassNote(n + 12 * okt + o, d, { bright: 0.8, stab, seed: n + o }); mot.addStereo(b.L.map((v) => v * 0.85), b.R, t + d0, g * k); } });
    ruf(ev.thunder[0] + 0.5, 0, LM.blech * 1.5, false, [[0, 1]]); // nur tief: reicht in Max' Satz hinein       // Donnersippe-Ruf tief, nach dem Grollen, leicht rechts
    ruf(ev.thunder[1], 1, LM.blech * 3.2, true);         // auf Donner 2 eine Oktave höher, als Teil des Höhepunkts
    // Luft vor den Treffern (Kontrolle Runde 12): Motive 0,3 s vor Trommel, Glitzern und Donner 1 um 12 dB leiser, weiche Rampen;
    // Ende der Baum-Flöte (6,3–6,65 s) um 3 dB leiser; Wacht-Anfang während der Umhang-Böe 2 um 4 dB leiser.
    const dips = [ev.drum, ...ev.glints, ev.thunder[0]].map((h) => [h - 0.3, h + 0.1, -12]).concat([[6.3, M.baumThema.at(-1)[1] + M.baumThema.at(-1)[2] + 0.1, -3], [ev.capeGusts[1] + 0.1, ev.capeGusts[1] + 1.0, -4]]);
    for (let i = 0; i < N; i++) { const t = i / SR; let db = 0; for (const [a, b, d] of dips) db = Math.min(db, d * inShot(t, [a, b], 0.04)); if (db) { const g = 10 ** (db / 20); motive.L[i] *= g; motive.R[i] *= g; } }
    motive.mixInto(music, 1);
  }
}
// Konzertsaal-Hall auf die Musik (vor dem Ducking, damit der Hall mit abtaucht)
{
  const { reverb } = require('./engine/audio/dsp');
  const wet = reverb(music, { room: 0.88, damp: 0.3, predelay: 0.025, hp: 220, lp: 7000 });
  if (!process.env.NOVERB && !KI) wet.mixInto(music, 0.6); // die KI-Musik bringt ihren Raum mit
}

// Luft vor Donner 2 auch in Klangraum und Wind (KI-Fassung): 0,3 s davor −8 dB, weiche Rampen
if (KI) for (let i = Math.floor((ev.thunder[1] - 0.45) * SR); i < Math.min(N, Math.ceil((ev.thunder[1] + 0.15) * SR)); i++) {
  const g = 10 ** (-8 * inShot(i / SR, [ev.thunder[1] - 0.3, ev.thunder[1] + 0.05], 0.06) / 20);
  for (const b of [nature, wind]) { b.L[i] *= g; b.R[i] *= g; }
}

// ---------- Mischung ----------
// Stimmen bleiben weg: Die Sprachaufnahmen stehen noch aus. Das Ducking hängt deshalb NICHT an der Stimmspur,
// sondern an einer stillen Hüllkurve aus den geplanten Satzzeiten (score.js → musik.voFenster, aus vo[].at/dur).
// Musik und Atmo machen also genau dort Platz, wo die Sätze hinkommen; die Aufnahmen passen später ohne Neumischung.
const key = bus();
for (const f of sc.musik.voFenster) for (let i = Math.max(0, Math.floor(f.t0 * SR)); i < Math.min(N, Math.floor(f.t1 * SR)); i++) { key.L[i] = 1; key.R[i] = 1; }
// Serienregel ab 26.12.: KEINE Satzlücken (SERIENREGELN-entscheidungen.md, 304250b). Die Absenkung ist abgeschaltet;
// SATZLUECKEN=1 baut die alte Fassung (Runde 6) mit Absenkung nach.
const SATZLUECKEN = !!process.env.SATZLUECKEN;
if (SATZLUECKEN) MIX.duck([music], key, { depth: 0.7, attack: 0.06, release: 0.35, threshold: 0.5 }); // Musik ≈ −10,5 dB unter einem Satz
if (SATZLUECKEN) MIX.duck([wind, nature, fx], key, { depth: 0.45, attack: 0.06, release: 0.4, threshold: 0.5 }); // Atmo wie bisher ≈ −5 dB
// MIT_STIMME=1: Referenzmischung mit den Platzhalter-Stimmen aus assets/vo (nur zum Messen und Anhören der Lücken).
const MIT_STIMME = !!process.env.MIT_STIMME;
const GAIN = { voice: 1.0, music: 1.2, wind: KI ? 0.3 : 0.4, nature: 0.9, fx: 0.55 };
const out = path.join(__dirname, 'out');
fs.mkdirSync(out, { recursive: true });
const finish = (b) => {
  MIX.highpass(b, 30);
  for (let i = 0; i < Math.floor(0.6 * SR); i++) { const g = i / (0.6 * SR); b.L[i] *= g; b.R[i] *= g; } // Einblendung
  MIX.fadeOut(b, DURATION - 0.8, DURATION);
};
// Der Master wird an der Referenz MIT Stimme auf −16 LUFS eingemessen; die Tonspur OHNE Stimme bekommt dieselbe
// Verstärkung. So sitzt eine später daraufgelegte Stimme (Pegel wie die Platzhalter) genau im eingemessenen Mix.
const ref = MIX.mixdown({ voice, music, wind, nature, fx }, GAIN);
finish(ref);
const MR = MIX.master(ref, 0.8, undefined, { lufs: process.env.LUFS ? parseFloat(process.env.LUFS) : -16 });
if (STEMS_DIR()) { // Stems mit derselben Verstärkung wie der Master (vor dem Limiter), zum Messen
  const g = MR.drive;
  for (const [k, b] of Object.entries({ voice, music, wind, nature, fx })) { const s = new Bus(N); for (let i = 0; i < N; i++) { s.L[i] = b.L[i] * GAIN[k] * g; s.R[i] = b.R[i] * GAIN[k] * g; } MIX.writeWav(path.join(out, `stem-${k}.wav`), s); }
}
if (STEMS_DIR()) MIX.writeWav(path.join(out, 'stem-treffer.wav'), treffer);
if (STEMS_DIR()) { const s2 = new Bus(N); for (let i = 0; i < N; i++) { s2.L[i] = motive.L[i] * GAIN.music * MR.drive; s2.R[i] = motive.R[i] * GAIN.music * MR.drive; } MIX.writeWav(path.join(out, 'stem-motive.wav'), s2); }
function STEMS_DIR() { return !!process.env.STEMS; }
// Einheitliche Gesamtlautstärke (Wunsch des Nutzers): eine Lautheitsregelung reitet den Pegel der fertigen Mischung
// so, dass die Kurzzeit-Lautheit über den ganzen Prolog gleich bleibt: keine Löcher in den Satzlücken, keine Sprünge
// an Schnitten, Spitzen (Trommelschlag, Donner) abgefangen. Messung: Lautheit über 0,4 s, leicht K-gewichtet
// (Hochpass 120 Hz), Korrektur −15 … +18 dB, ohne Verzögerung (zentriert geglättet über 0,35 s), zweimal angewendet.
function einheitlich(b, { win = 0.4, hop = 0.01, smooth = 0.35, maxCut = 15, maxBoost = 18, t0 = 0.7, t1 = DURATION - 0.9 } = {}) {
  const n = b.n, H = Math.round(hop * SR), W = Math.round(win * SR), a = Math.exp(-2 * Math.PI * 120 / SR);
  const p = new Float64Array(n); let pl = 0, yl = 0, pr = 0, yr = 0;
  for (let i = 0; i < n; i++) { yl = a * (yl + b.L[i] - pl); pl = b.L[i]; yr = a * (yr + b.R[i] - pr); pr = b.R[i]; p[i] = (yl * yl + yr * yr) / 2; }
  const cs = new Float64Array(n + 1); for (let i = 0; i < n; i++) cs[i + 1] = cs[i] + p[i];
  const F = Math.ceil(n / H), lev = new Float64Array(F);
  for (let f = 0; f < F; f++) { const c = f * H, i0 = Math.max(0, c - W / 2), i1 = Math.min(n, c + W / 2); lev[f] = 10 * Math.log10((cs[i1] - cs[i0]) / Math.max(1, i1 - i0) + 1e-12); }
  let acc = 0, k = 0; for (let f = Math.floor(t0 / hop); f < Math.min(F, Math.floor(t1 / hop)); f++) { acc += 10 ** (lev[f] / 10); k++; }
  const target = 10 * Math.log10(acc / k);
  let g = Array.from(lev, (l) => (l < -70 ? 0 : Math.max(-maxCut, Math.min(maxBoost, target - l))));
  const S = Math.round(smooth / hop / 2);
  for (let pass = 0; pass < 2; pass++) { const c = new Float64Array(F + 1); for (let f = 0; f < F; f++) c[f + 1] = c[f] + g[f]; g = g.map((_, f) => { const i0 = Math.max(0, f - S), i1 = Math.min(F, f + S + 1); return (c[i1] - c[i0]) / (i1 - i0); }); }
  for (let i = 0; i < n; i++) { const x = i / H, f = Math.min(F - 2, Math.floor(x)), u = x - f, gl = 10 ** (((1 - u) * g[f] + u * g[f + 1]) / 20); b.L[i] *= gl; b.R[i] *= gl; }
}
// Runde 6 (Vorschlag der Kontrolle, v7-musik-5-bericht.md): Einheitlichkeit ohne Pumpen.
// (1) Leise Einstellungen statisch anheben: Lautheit je Einstellung außerhalb der Satzfenster gemessen, auf die lauteste
//     hin angehoben (höchstens +6 dB, nur anheben), Übergang 0,2 s um den Schnitt. Die Satzlücken bleiben erhalten.
// (2) Sanfte Kompression 2:1, Attack 30 ms, Release 400 ms, höchstens 6 dB Hub. Unter den Sätzen und auf den Treffern
//     (Trommelschlag, Donner) ist sie per Seitenkette ausgenommen, damit Lücken und Schläge stehen bleiben.
// Abschnitte für den statischen Ausgleich: die Einstellungen, zusätzlich geteilt am Trommelschlag, in der Mitte des
// Schwenks (Crescendo) und am ersten Donner (Beginn der Donnersippe). Je Abschnitt EIN fester Wert (kein Regeln),
// Übergang ≥ 0,4 s und ≤ 3 dB/s, endet an der Grenze. Gemessen außerhalb der Satzfenster; ausgeglichen auf den Median der Abschnitte, ±6 dB.
const shotsS = (() => { const g = [0, ev.drum - 0.3, S.s2[0], S.s3[0], (S.s3[0] + S.s3[1]) / 2, S.s4[0], ev.thunder[0] - 0.3, DURATION]; return g.slice(0, -1).map((a, k) => [a, g[k + 1]]); })();
const fenster = (t) => SATZLUECKEN && sc.musik.voFenster.some((f) => t >= f.t0 - 0.3 && t < f.t1 + 0.3);
const treffZeiten = [ev.drum, ...ev.thunder];
function anheben(b, { maxDb = KI ? 3 : 6, ramp = 0.4 } = {}) { // KI-Fassung: höchstens ±3 dB, damit der Aufbau der Musik bleibt
  const lev = shotsS.map(([a, c]) => { let e = 0, k = 0; for (let i = Math.floor(Math.max(a, 0.7) * SR); i < Math.floor(Math.min(c, DURATION - 0.9) * SR); i++) { if (fenster(i / SR)) continue; e += (b.L[i] ** 2 + b.R[i] ** 2) / 2; k++; } return k ? 10 * Math.log10(e / k + 1e-12) : null; });
  const ok = lev.filter((x) => x !== null).sort((x, y) => x - y), med = ok[Math.floor(ok.length / 2)];
  const szeneDb = ([a]) => (!KI ? 0 : a < S.s3[0] - 0.01 ? SZENEN_DB.baum : a < S.s4[0] - 0.01 ? SZENEN_DB.niemandsland : a < ev.thunder[0] - 0.5 ? SZENEN_DB.hain : SZENEN_DB.donnersippe);
  const gdb = lev.map((l, k) => (l === null ? 0 : Math.max(-maxDb, Math.min(maxDb, med - l)) + szeneDb(shotsS[k])));
  anheben.info = shotsS.map(([a, c], k) => `${a.toFixed(1)}–${c.toFixed(1)} s ${gdb[k] >= 0 ? '+' : ''}${gdb[k].toFixed(1)}`).join(' · ');
  // Übergang endet genau an der Grenze (Schnitt bzw. kurz vor Trommel/Donner) und ist höchstens 3 dB/s steil
  const gAt = (t) => { let k = shotsS.findIndex(([a, c]) => t >= a && t < c); if (k < 0) k = shotsS.length - 1;
    if (k < shotsS.length - 1) { const c = shotsS[k][1], d = gdb[k + 1] - gdb[k], len = Math.max(ramp, Math.abs(d) / 3); if (t > c - len) return gdb[k] + d * smooth(c - len, c, t); }
    return gdb[k]; };
  for (let i = 0; i < b.n; i++) { const x = 10 ** (gAt(i / SR) / 20); b.L[i] *= x; b.R[i] *= x; }
}
function verdichten(b, { ratio = 2, attack = 0.03, release = 0.4, maxRed = 6, knee = 0 } = {}) {
  // Schwelle: Lautheit der Spur außerhalb der Sätze (RMS 50 ms), damit nur das obere Drittel verdichtet wird
  const n = b.n, W = Math.round(0.05 * SR);
  const p = new Float64Array(n + 1); for (let i = 0; i < n; i++) p[i + 1] = p[i] + (b.L[i] ** 2 + b.R[i] ** 2) / 2;
  const lvl = (i) => { const i0 = Math.max(0, i - W), i1 = Math.min(n, i + 1); return 10 * Math.log10((p[i1] - p[i0]) / (i1 - i0) + 1e-12); };
  const vals = []; for (let i = Math.floor(0.7 * SR); i < Math.floor((DURATION - 0.9) * SR); i += 480) if (!fenster(i / SR)) vals.push(lvl(i));
  vals.sort((x, y) => x - y); const thr = vals[Math.floor(vals.length * (process.env.QUANTIL ? +process.env.QUANTIL : 0.6))] + knee;
  const aA = Math.exp(-1 / (attack * SR)), aR = Math.exp(-1 / (release * SR));
  // Ausnahme-Hüllkurve (0 = verdichten, 1 = ausnehmen), weich mit 0,15 s
  const aus = (t) => Math.max(SATZLUECKEN ? sc.musik.voFenster.reduce((m, f) => Math.max(m, inShot(t, [f.t0, f.t1], 0.15)), 0) : 0, treffZeiten.reduce((m, x) => Math.max(m, inShot(t, [x - 0.05, x === ev.thunder[1] ? DURATION + 1 : x + 1.2], 0.15)), 0)); // Donner 2 bis zum Ende ausgenommen (Ausklang)
  let red = 0, maxR = 0;
  for (let i = 0; i < n; i++) {
    const over = Math.max(0, lvl(i) - thr), want = Math.min(maxRed, over * (1 - 1 / ratio)) * (1 - aus(i / SR));
    red = want > red ? aA * red + (1 - aA) * want : aR * red + (1 - aR) * want;
    maxR = Math.max(maxR, red);
    const x = 10 ** (-red / 20); b.L[i] *= x; b.R[i] *= x;
  }
  verdichten.info = `Schwelle ${thr.toFixed(1)} dB, größte Absenkung ${maxR.toFixed(1)} dB`;
}
// PLATZ_FUER_STIMME=1: die bisherige Fassung (Master an der Referenz mit Stimme eingemessen, Satzlücken abgesenkt),
// als Grundlage für die Endmischung mit Phils Aufnahmen. Standard ist jetzt die einheitliche Fassung.
const PLATZ = !!process.env.PLATZ_FUER_STIMME;
let mix = ref, NAME = 'music_mit_stimme.wav', info = '', M2LAST = null;
if (!MIT_STIMME) {
  mix = MIX.mixdown({ music, wind, nature, fx }, GAIN);
  if (PLATZ) { finish(mix); MIX.master(mix, MR.drive); NAME = 'music_platz_fuer_stimme.wav'; }
  else {
    MIX.highpass(mix, 30);
    if (process.env.RADIKAL) { einheitlich(mix); einheitlich(mix, { win: 0.3, smooth: 0.25, maxCut: 6, maxBoost: 6 }); } // Runde 5, nicht freigegeben
    else { anheben(mix); verdichten(mix); } // Runde 6
    finish(mix);
    // Ziel −16 LUFS im fertigen MP4. Das AAC-MP4 misst bei dieser Spur 0,5 LU leiser als die WAV (ffmpeg ebur128), daher −15,5.
    const M2 = MIX.master(mix, 0.8, KI ? 0.75 : undefined, { lufs: process.env.LUFS ? parseFloat(process.env.LUFS) : (KI ? -15.8 : -15.5) }); // KI-Fassung: Limiter-Grenze −2,5 dBTP (dichtes Blech schwingt bei AAC über), −16 LUFS im MP4 für True-Peak-Reserve (Kontrolle Runde 10)
    M2LAST = M2;
    info = `, gemastert: ${M2.lufs.toFixed(1)} LUFS${anheben.info ? `; anheben: ${anheben.info}; verdichten: ${verdichten.info}` : ''}`;
    NAME = 'music.wav';
  }
}
MIX.writeWav(path.join(out, NAME), mix);
// PRUEF_VO=1: Prüf-Mischung für die Kontrolle – die fertige Spur plus Platzhalter-Stimmen (assets/vo), Stimme so laut
// wie in der Referenz eingemessen (Verstärkung des Masters aus der Referenz × Verhältnis der beiden Master).
if (process.env.PRUEF_VO && !MIT_STIMME && !PLATZ) {
  const pv = new Bus(N), gv = GAIN.voice * MR.drive * (M2LAST.drive / MR.drive);
  for (let i = 0; i < N; i++) { pv.L[i] = mix.L[i] + voice.L[i] * gv; pv.R[i] = mix.R[i] + voice.R[i] * gv; }
  MIX.master(pv, 1, undefined, { lufs: -15.5 }); // Endmischung auf −16 LUFS im MP4 (AAC misst 0,5 LU leiser)
  MIX.writeWav(path.join(out, 'pruef_mit_platzhalterstimme.wav'), pv);
  console.log('wrote out/pruef_mit_platzhalterstimme.wav');
}
console.log(`wrote out/${NAME} (${DURATION.toFixed(2)}s, Referenz mit Stimme: ${MR.lufs.toFixed(1)} LUFS, Spur: ${MIX.lufs(mix).toFixed(1)} LUFS${info})`);
