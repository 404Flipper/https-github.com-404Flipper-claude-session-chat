// Prüft eine Tonspur (WAV/MP4) gegen die Ziele der Kontrolle für eine einheitliche Lautstärke (v7-musik-5-bericht.md).
//   node einheitlich-pruefen.js <spur> [<vergleichsspur>]   (aus dem Projektordner, liest score.js)
const path = require('path'), { spawnSync } = require('child_process');
const sc = require(path.join(process.cwd(), 'score.js'));
const SR = 48000;
const load = (f) => { const r = spawnSync('ffmpeg', ['-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', String(SR), '-'], { maxBuffer: 2 ** 31 }); const x = new Float32Array(r.stdout.buffer.slice(r.stdout.byteOffset, r.stdout.byteOffset + r.stdout.length)); const n = x.length / 2, L = new Float32Array(n), R = new Float32Array(n); for (let i = 0; i < n; i++) { L[i] = x[2 * i]; R[i] = x[2 * i + 1]; } return { L, R, n }; };
const ebu = (f) => { const r = spawnSync('ffmpeg', ['-i', f, '-af', 'ebur128=metadata=1,ametadata=print:key=lavfi.r128.S', '-f', 'null', '-'], { encoding: 'utf8', maxBuffer: 2 ** 28 }); const t = r.stderr; const S = [...t.matchAll(/lavfi\.r128\.S=(-?[\d.]+)/g)].map((m) => +m[1]); const I = +(/I:\s+(-?[\d.]+) LUFS\n\s+Threshold[\s\S]*?LRA:\s+([\d.]+)/.exec(t) || [])[1]; const LRA = +(/LRA:\s+([\d.]+) LU/.exec(t) || [])[1]; return { S, I, LRA }; };
const db = (b, a, c) => { let s = 0, k = 0; for (let i = Math.floor(a * SR); i < Math.min(b.n, Math.floor(c * SR)); i++) { s += (b.L[i] ** 2 + b.R[i] ** 2) / 2; k++; } return 10 * Math.log10(s / Math.max(1, k) + 1e-12); };
const max100 = (b, a, c) => { let m = -200; for (let t = a; t <= c - 0.1; t += 0.01) m = Math.max(m, db(b, t, t + 0.1)); return m; };
function pruef(f) {
  const b = load(f), e = ebu(f);
  const S = e.S.filter((_, k) => k * 0.1 >= 3 && k * 0.1 <= 26); // Kurzzeit alle 100 ms, 3–26 s
  const r = { datei: path.basename(f), I: e.I, LRA: e.LRA, kurzSpanne: Math.max(...S) - Math.min(...S) };
  r.saetze = sc.vo.map((v) => ({ id: v.id, absenkung: db(b, v.at - 0.8, v.at) - db(b, v.at, v.at + v.dur) }));
  r.trommel = max100(b, 3.6, 4.2); r.donner2 = max100(b, 25.9, 26.4);
  const ev = sc.ev, effekte = [['Trommel', ev.drum, 0.5], ...ev.glints.map((t, k) => [`Glitzern ${k + 1}`, t, 0.3]), ...ev.gusts.map((t, k) => [`Banner ${k + 1}`, t + 0.2, 0.8]), ...ev.capeGusts.map((t, k) => [`Umhang ${k + 1}`, t + 0.2, 0.8]), ['Donner 1', ev.thunder[0], 1], ['Donner 2', ev.thunder[1], 1]];
  r.effekte = effekte.map(([n, t, len]) => ({ n, abstand: max100(b, t, t + len) - db(b, t - 1.0, t - 0.05) }));
  // Regelhub im Wind (E3) – Schwankung der 100-ms-Pegel im Höhenband ist hier nicht nötig: Spannweite des 100-ms-RMS in 12,6–15,6 s ohne Satz
  return r;
}
const a = pruef(process.argv[2]), v = process.argv[3] ? pruef(process.argv[3]) : null;
const f = (x) => x.toFixed(1);
console.log(`${a.datei}: ${f(a.I)} LUFS, LRA ${f(a.LRA)} LU (Ziel ≤ 4), Kurzzeit-Spanne 3–26 s ${f(a.kurzSpanne)} LU (Ziel ≤ 6)` + (v ? `   | ${v.datei}: ${f(v.I)} LUFS, LRA ${f(v.LRA)}, Spanne ${f(v.kurzSpanne)}` : ''));
console.log('Absenkung unter den Sätzen (0,8 s davor − im Satz, Ziel ≥ 6 dB): ' + a.saetze.map((s, k) => `${s.id} ${f(s.absenkung)}` + (v ? ` (${f(v.saetze[k].absenkung)})` : '')).join(' · '));
console.log(`Donner 2 über Trommel: ${f(a.donner2 - a.trommel)} dB (Ziel ≥ 3)` + (v ? ` (${f(v.donner2 - v.trommel)})` : ''));
console.log('Effekt über Bett (Max 100 ms gegen 1 s davor), Ziel ≥ 60 % von Vergleich:');
a.effekte.forEach((e, k) => console.log(`  ${e.n.padEnd(11)} ${f(e.abstand).padStart(5)} dB` + (v ? `  Vergleich ${f(v.effekte[k].abstand).padStart(5)} dB → ${(100 * e.abstand / v.effekte[k].abstand).toFixed(0)} % ${e.abstand >= 0.6 * v.effekte[k].abstand ? 'ok' : 'ZU WENIG'}` : '')));
