// Filmmusik-Bausteine der Musikabteilung (Beerenkrieg): was instruments.js für Werbung und Pop hat,
// hier für Kino und Anime. Jeder Baustein steht für ein Handwerk, das in der Stilstudie belegt ist
// (Skill beerenkrieg-musik, references/stilstudie.md):
//   braam      tiefe, anschwellende Blechfläche (Zimmer, Inception)
//   taiko      große japanische Trommel (Kawai, Ghost in the Shell; Sawano)
//   shepard    endlos steigender oder fallender Ton (Zimmer, Dunkirk)
//   ostinato   kurze Streicher in festem Rhythmus über wechselnden Akkorden (Zimmer, Sawano)
//   pedal      tiefer Liegeton mit Tremolo (Zimmer, The Dark Knight)
//   choir      Chorfläche auf Vokalen (Kawai, Kajiura, Sawano)
//   flute      Holzflöte mit Atem und Vibrato (Hisaishi, Lodoss, Escaflowne)
//   harp       Harfe für Arpeggien (Hisaishi, Fantasy-Anime der 90er)
//   swell      Streicher-Crescendo auf einem Akkord (Williams, Hisaishi)
//   hit        Orchesterschlag: Braam + Taiko + Becken (Trailer, Sawano)
// Alle geben Mono (Float32Array) oder Stereo ({ L, R }) zurück und werden wie die Instrumente mit
// bus.addMono / bus.addStereo gesetzt. Zeiten in Sekunden, Tonhöhen als MIDI-Nummern.
const { SR, TAU, rng, Saw, SVF, OnePole, adsr } = require('./dsp');
const { mtof } = require('../music');
const I = require('./instruments');

const buf = (sec) => new Float32Array(Math.max(1, Math.ceil(sec * SR)));
const stereo = (sec) => ({ L: buf(sec), R: buf(sec) });
function addInto(dst, src, at = 0, gain = 1) {
  const o = Math.round(at * SR);
  for (let i = 0; i < src.L.length && o + i < dst.L.length; i++) { dst.L[o + i] += src.L[i] * gain; dst.R[o + i] += src.R[i] * gain; }
}
const smooth = (x) => { const u = Math.min(1, Math.max(0, x)); return u * u * (3 - 2 * u); };

// ---------- Braam: drei Lagen Blech (Grundton, Oktave tiefer, Quinte), langsam anschwellend, gesättigt ----------
// swell: Sekunden bis zum Höhepunkt; len: Gesamtlänge. Klingt wie eine stark verlangsamte Blechbläser-Gruppe.
function braam(midi, len = 3, { swell = 0.35, bright = 0.8, seed = 1 } = {}) {
  const out = stereo(len + 0.3);
  for (const [dm, g] of [[0, 1], [-12, 0.9], [7, 0.45]]) {
    const b = I.brassNote(midi + dm, len, { bright, seed: seed + dm });
    for (let i = 0; i < b.L.length && i < out.L.length; i++) {
      const t = i / SR;
      const env = smooth(t / swell) * (0.55 + 0.45 * Math.exp(-Math.max(0, t - swell) / (len * 0.6)));
      out.L[i] += b.L[i] * g * env; out.R[i] += b.R[i] * g * env;
    }
  }
  // Sub-Sinus unter dem Grundton gibt den Druck, den man im Kino im Bauch spürt
  const f = mtof(midi - 12);
  for (let i = 0; i < out.L.length; i++) {
    const t = i / SR;
    const env = smooth(t / swell) * Math.exp(-Math.max(0, t - swell) / len);
    const s = Math.sin(TAU * f * t) * 0.35 * env;
    out.L[i] = Math.tanh((out.L[i] + s) * 1.4) * 0.6; out.R[i] = Math.tanh((out.R[i] + s) * 1.4) * 0.6;
  }
  return out;
}

// ---------- Taiko: Fell mit Tonhöhenabfall, Schlag-Geräusch und langem Raum ----------
// size 0.6 (Shime, hell) … 1.4 (Ōdaiko, riesig)
function taiko(size = 1, { seed = 1 } = {}) {
  const len = 0.9 + 0.9 * size, out = buf(len), r = rng(seed), lp = new OnePole(), bp = new SVF();
  const f0 = 95 / size, f1 = 52 / size;
  let ph = 0;
  for (let i = 0; i < out.length; i++) {
    const t = i / SR;
    const f = f1 + (f0 - f1) * Math.exp(-t / 0.06);
    ph += TAU * f / SR;
    const body = Math.sin(ph) * Math.exp(-t / (0.32 * size)) + 0.35 * Math.sin(ph * 1.58) * Math.exp(-t / 0.12);
    const slap = bp.bp(r(), 700 / size, 0.8) * Math.exp(-t / 0.018) * 0.9;
    const air = lp.lp(r(), 260) * Math.exp(-t / (0.25 * size)) * 0.6;
    out[i] = Math.tanh((body + slap + air) * 1.3) * Math.min(1, t / 0.0015) * 0.8;
  }
  return out;
}

// ---------- Shepard-Risset-Glissando: acht Oktaven gleiten, die Lautstärke hängt nur an der Tonhöhe ----------
// dir +1 steigt, -1 fällt; rate: Oktaven pro Sekunde. Das Ohr hört endlos steigende Spannung.
function shepard(len, { dir = 1, rate = 0.12, center = 440, width = 1.6, seed = 1 } = {}) {
  const out = stereo(len), r = rng(seed), K = 8, ph = new Float64Array(K).map(() => Math.abs(r()) * TAU);
  const lo = center / Math.pow(2, K / 2);
  for (let i = 0; i < out.L.length; i++) {
    const t = i / SR;
    let l = 0, rr = 0;
    for (let k = 0; k < K; k++) {
      const oct = (((k + dir * rate * t) % K) + K) % K; // Lage dieser Stimme in Oktaven über lo
      const f = lo * Math.pow(2, oct);
      const x = (oct - K / 2) / width, a = Math.exp(-x * x);
      ph[k] += TAU * f / SR;
      const s = Math.sin(ph[k]) * a;
      if (k % 2) rr += s; else l += s;
      if (k % 2) l += s * 0.4; else rr += s * 0.4;
    }
    const fade = Math.min(1, t / 0.5) * Math.min(1, (len - t) / 0.3);
    out.L[i] = l * 0.25 * fade; out.R[i] = rr * 0.25 * fade;
  }
  return out;
}

// ---------- Spiccato-Streicher: ein kurzer Bogenstrich ----------
function spiccato(midi, { accent = 1, bright = 1.1, seed = 1 } = {}) {
  const s = I.strings(midi, 0.07, { attack: 0.006, release: 0.09, bright: bright * (0.8 + 0.3 * accent), seed });
  if (accent !== 1) for (let i = 0; i < s.L.length; i++) { s.L[i] *= accent; s.R[i] *= accent; }
  return s;
}

// Ostinato: ein festes Rhythmus- und Tonmuster, das sich den Akkorden anpasst.
//   pattern: Liste von [Akkordstufe (0 = tiefster Ton), Oktavsprung, Betonung 0..1] je Schritt (null = Pause)
//   chordAt(t) -> Liste von MIDI-Tönen; step: Sekunden pro Schritt; gainAt(t) für Crescendi
function ostinato(bus, { t0, t1, step, pattern, chordAt, gain = 0.3, gainAt = () => 1, pan = 0, seed = 1 }) {
  let k = 0;
  for (let t = t0; t < t1 - 1e-6; t += step, k++) {
    const p = pattern[k % pattern.length];
    if (!p) continue;
    const [deg, oct = 0, acc = 0.7] = p;
    const ch = chordAt(t);
    const midi = ch[deg % ch.length] + 12 * (oct + Math.floor(deg / ch.length));
    const s = spiccato(midi, { accent: 0.6 + 0.6 * acc, seed: seed + k });
    const g = gain * gainAt(t);
    bus.addMono(s.L, t, g, pan - 0.25);
    bus.addMono(s.R, t, g, pan + 0.25);
  }
}

// ---------- Pedal: tiefer Liegeton, Streicher-Tremolo (schnelles Hin und Her des Bogens) ----------
function pedal(midi, len, { tremolo = 11, depth = 0.35, attack = 1.2, release = 1.2, seed = 1 } = {}) {
  const s = I.strings(midi, len, { attack, release, bright: 0.45, seed });
  const s2 = I.strings(midi - 12, len, { attack, release, bright: 0.25, seed: seed + 3 });
  for (let i = 0; i < s.L.length; i++) {
    const t = i / SR, tr = 1 - depth * (0.5 + 0.5 * Math.sin(TAU * tremolo * t));
    s.L[i] = (s.L[i] + (s2.L[i] || 0) * 0.8) * tr; s.R[i] = (s.R[i] + (s2.R[i] || 0) * 0.8) * tr;
  }
  return s;
}

// ---------- Chor: mehrere leicht verstimmte Formant-Stimmen je Ton ----------
// notes: MIDI-Töne des Akkords; syl: Vokal (a, o, u, e); voices: Sänger pro Ton
function choir(notes, len, { syl = 'a', voices = 5, attack = 0.6, seed = 1 } = {}) {
  const out = stereo(len + 0.6), r = rng(seed);
  notes.forEach((n, k) => {
    const type = n < 60 ? 'tenor' : 'alto';
    for (let v = 0; v < voices; v++) {
      const det = (r() * 2 - 1) * 0.12, lag = Math.abs(r()) * 0.06, pan = Math.max(-0.9, Math.min(0.9, r() * 0.9));
      const x = I.voice(n + det, len, { syl, type, seed: seed * 100 + k * 10 + v, vib: 0.12, breath: 0.06, shout: 0.6 });
      const a = ((pan + 1) * Math.PI) / 4, gl = Math.cos(a), gr = Math.sin(a), o = Math.round(lag * SR);
      for (let i = 0; i < x.length && o + i < out.L.length; i++) {
        const t = i / SR, env = smooth(t / attack) * Math.min(1, Math.max(0, (len + 0.4 - t) / 0.4));
        out.L[o + i] += x[i] * gl * env / voices; out.R[o + i] += x[i] * gr * env / voices;
      }
    }
  });
  return out;
}

// ---------- Holzflöte: Sinus mit etwas Oberton, Atemgeräusch, spät einsetzendem Vibrato ----------
// notes: [[midi, startSek, dauerSek], …] als eine gebundene Phrase
function flute(notes, { breath = 0.12, vib = 0.18, bright = 0.5, seed = 1 } = {}) {
  const end = Math.max(...notes.map(([, s, d]) => s + d)) + 0.4, out = buf(end), r = rng(seed), bp = new SVF();
  let ph = 0;
  const at = (t) => { let cur = notes[0]; for (const n of notes) if (t >= n[1] - 0.03) cur = n; return cur; };
  let fPrev = mtof(notes[0][0]);
  for (let i = 0; i < out.length; i++) {
    const t = i / SR, [m, s, d] = at(t), local = t - s;
    const fT = mtof(m);
    fPrev += (fT - fPrev) * 0.004; // kleines Gleiten zwischen den Tönen (legato)
    const v = local > 0.25 ? vib * Math.min(1, (local - 0.25) / 0.5) * Math.sin(TAU * 5.2 * t) : 0;
    const f = fPrev * Math.pow(2, v / 12);
    ph += TAU * f / SR;
    const tone = Math.sin(ph) + bright * 0.18 * Math.sin(2 * ph) + bright * 0.06 * Math.sin(3 * ph);
    const air = bp.bp(r(), f * 2, 1.5) * breath;
    // Lautstärke: jede Note atmet ein wenig, die Phrase hat ein Ein- und Ausschwingen
    const inNote = Math.min(1, local / 0.05) * (0.85 + 0.15 * Math.exp(-local / 0.3));
    const phrase = Math.min(1, t / 0.08) * Math.min(1, Math.max(0, (end - 0.35 - t) / 0.25));
    const gap = t > s + d + 0.02 && notes.every(([, s2]) => s2 > t || s2 <= s) ? Math.exp(-(t - s - d) / 0.06) : 1;
    out[i] = (tone + air) * inNote * phrase * gap * 0.35;
  }
  return out;
}

// ---------- Harfe: gezupfte Saite mit langem Nachklang und hellem Anriss ----------
function harp(midi, { decay = 0.9965, bright = 0.65, seed = 1 } = {}) {
  return I.guitar(midi, 1.6, { bright, sustain: decay, seed });
}
// Harfen-Arpeggio: Töne nacheinander, je Ton ein Abstand von `gap` Sekunden
function arpeggio(bus, notes, t, { gap = 0.12, gain = 0.25, pan = 0.3, seed = 1 } = {}) {
  notes.forEach((n, k) => bus.addMono(harp(n, { seed: seed + k }), t + k * gap, gain, pan));
}

// ---------- Swell: Streicher-Akkord von leise zu laut (und optional wieder zurück) ----------
function swell(notes, len, { peak = 0.7, bright = 0.8, seed = 1 } = {}) {
  const out = stereo(len + 0.8);
  notes.forEach((n, k) => {
    const s = I.strings(n, len, { attack: len * peak, release: 0.7, bright, seed: seed + k });
    addInto(out, s, 0, 1 / Math.sqrt(notes.length));
  });
  return out;
}

// ---------- Hit: Orchesterschlag aus Braam, Taiko, Becken und Pauke ----------
function hit(midi, { len = 2.5, seed = 1 } = {}) {
  const out = stereo(len + 0.6);
  addInto(out, braam(midi, len, { swell: 0.04, bright: 1, seed }), 0, 0.9);
  const tk = taiko(1.3, { seed }), cr = I.crash(seed), tp = I.timpani(midi - 12, { decay: 1.4, seed });
  for (const [x, g] of [[tk, 0.9], [cr, 0.25], [tp, 0.5]]) for (let i = 0; i < x.length && i < out.L.length; i++) { out.L[i] += x[i] * g; out.R[i] += x[i] * g; }
  return out;
}

module.exports = { braam, taiko, shepard, spiccato, ostinato, pedal, choir, flute, harp, arpeggio, swell, hit, addInto };
