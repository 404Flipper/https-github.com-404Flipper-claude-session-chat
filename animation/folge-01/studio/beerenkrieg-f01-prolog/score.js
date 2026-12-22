// BEERENKRIEG – Folge 1, Prolog (Einstellungen 1–5)
// Die Partitur ist die einzige Zeitquelle für Bild UND Ton: Schnitte, Off-Sätze, Trommelschlag,
// Glitzern, Böen. song.js und film.js lesen beide nur von hier.
(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const { m, makeClock } = MU;

  const FPS = 24;
  const FORMAT = U.pickFormat('16:9');
  const [W, H] = U.formatSize(FORMAT);
  const SAFE = U.safeArea(W, H);
  const WIDE = true;
  const clock = makeClock({ bpm: 60, offset: 0 }); // nur für die Werkzeuge; der Prolog ist frei getaktet
  const { T, BEAT } = clock;
  const DURATION = 27;

  // Zeichnungen der Figuren und Windschleifen laufen auf Zweiern (12 Zeichnungen/s),
  // Kamerafahrten über gemalte Bilder laufen gleichmäßig mit 24 fps.
  const DRAW_FPS = 12;

  // ---------- Einstellungen (Dauer laut Auftrag) ----------
  const shots = [
    { n: 1, t0: 0, t1: 6, name: 'Alter Baum – Totale, Ranfahrt' },
    { n: 2, t0: 6, t1: 11, name: 'Alter Baum – Beerenbüschel nah' },
    { n: 3, t0: 11, t1: 17, name: 'Niemandsland – Schwenk Mauer → Felsen' },
    { n: 4, t0: 17, t1: 22, name: 'Hain der Wacht – Cali von hinten' },
    { n: 5, t0: 22, t1: 27, name: 'Donnerfelsen – Max als Silhouette' },
  ];
  const S = { s1: [0, 6], s2: [6, 11], s3: [11, 17], s4: [17, 22], s5: [22, 27] };

  // ---------- Off-Stimmen (Längen gemessen an assets/vo/*.wav) ----------
  const vo = [
    { id: 'c1', who: 'cali', at: 1.3, dur: 1.35, text: 'Das ist der Alte Baum.' },
    { id: 'm2', who: 'max', at: 6.9, dur: 1.57, text: 'Wer ihn hält, hat Munition.' },
    { id: 'c3', who: 'cali', at: 12.4, dur: 1.45, text: 'Wer ihn verliert, hat nichts.' },
    { id: 'c4', who: 'cali', at: 18.0, dur: 1.81, text: 'Früher gab es nur eine Armee.' },
    { id: 'm5', who: 'max', at: 22.75, dur: 3.01, text: 'Meine Armee. Und mein kleiner Bruder war der Beste darin.' },
  ];
  const subtitles = vo.map((v) => ({ t: v.at - 0.1, end: Math.min(v.at + v.dur + 0.7, shots.find((s) => v.at >= s.t0 && v.at < s.t1).t1 - 0.05), text: v.text, who: v.who }));

  // ---------- Ereignisse ----------
  const ev = {
    drum: 3.75, // Trommelschlag: die Beeren flammen im Gegenlicht auf
    glints: [9.0, 9.5, 10.25], // Glitzern auf den Beeren (Einst. 2) – je ein heller Glöckchenton
    gusts: [11.6, 13.9, 15.8], // Böen ins Banner (Einst. 3)
    capeGusts: [17.2, 19.9], // Böen in Calis Umhang (Einst. 4)
    thunder: [21.75, 25.95], // Donnergrollen (Einst. 5): fern, dann näher nach Max' Satz
  };

  // Akkorde der leisen Streicherfläche (d-Moll, ruhig, ohne Schlagzeug)
  const pads = [
    { t0: 0, t1: 6, notes: ['D3', 'A3', 'F4'], bass: 'D2' },
    { t0: 6, t1: 11, notes: ['Bb2', 'F3', 'D4'], bass: 'Bb1' },
    { t0: 11, t1: 17, notes: ['F3', 'C4', 'A4'], bass: 'F2' },
    { t0: 17, t1: 22, notes: ['C3', 'G3', 'E4'], bass: 'C2' },
    { t0: 22, t1: 27, notes: ['D3', 'A3', 'F4'], bass: 'D2' },
  ].map((p) => ({ ...p, midi: p.notes.map(m), bassMidi: m(p.bass) }));

  const markers = {
    s2: { t: 6, sync: 'v' },
    s3: { t: 11, sync: 'v' },
    s4: { t: 17, sync: 'v' },
    s5: { t: 22, sync: 'v' },
    drum: { t: ev.drum, sync: 'av' },
    glint: { t: ev.glints[0], sync: 'a' },
    c1: vo[0].at, m2: vo[1].at, c3: vo[2].at, c4: vo[3].at, m5: vo[4].at,
  };

  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, S, m, DRAW_FPS, shots, vo, subtitles, ev, pads, markers, STYLE: 'paper' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
