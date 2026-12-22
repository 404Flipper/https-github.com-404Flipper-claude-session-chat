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

  // ---------- Filmmusik (Musikabteilung) ----------
  // Leitmotive aus animation/musik/LEITMOTIVE.md. Jede Zeit hier ist aus S (Schnitte), ev (Bildereignisse)
  // oder vo (geplante Off-Sätze) abgeleitet, damit die Musik bei jedem neuen Schnitt mitwandert.
  // Eine Phrase ist [[Note, Achtel ab Start, Länge in Achteln], …] → [[midi, Startzeit s, Dauer s], …].
  // `bis` schneidet die Phrase an dieser Zeit ab (eine Note, die darüber hinausgeht, wird gekürzt).
  const phrase = (at, eighth, notes, bis = Infinity) => notes
    .map(([n, s, d]) => [m(n), at + s * eighth, Math.min(d * eighth, bis - (at + s * eighth))])
    .filter(([, t, d]) => d > 0.05);
  const voEnd = (id) => { const v = vo.find((x) => x.id === id); return v.at + v.dur; };
  const voAt = (id) => vo.find((x) => x.id === id).at;
  const LUFT = 0.25; // Abstand der Melodie zu einem Off-Satz (vorher und nachher), s

  // 1M1 Hauptthema (12 Achtel) genau in die Lücke zwischen c1 und m2
  const baumT0 = voEnd('c1') + 0.3, baumT1 = voAt('m2') - LUFT;
  // 1M1 Antwort (8 Achtel) nach m2, bis zum Schnitt auf Einst. 3
  const antwT0 = voEnd('m2') + 0.13;
  // 1M3 Wacht-Motiv nach c4; der erste Donner bricht es ab (die Donnersippe fällt der Wacht ins Wort)
  const wachtT0 = voEnd('c4') + 0.1, wachtBis = ev.thunder[0]; // hart abgebrochen genau auf dem Donner
  const mid = (a, b) => (a + b) / 2;
  const [s3a, s3b] = S.s3, q = (s3b - s3a) / 4;

  const musik = {
    baumThema: phrase(baumT0, (baumT1 - baumT0) / 12, [['A4', 0, 1], ['D5', 1, 1], ['E5', 2, 1], ['F5', 3, 2], ['E5', 5, 1], ['D5', 6, 1], ['C5', 7, 1], ['D5', 8, 4]]),
    baumAntwort: phrase(antwT0, (S.s2[1] - antwT0) / 8, [['A5', 0, 1], ['G5', 1, 1], ['F5', 2, 1], ['E5', 3, 1], ['D5', 4, 4]]),
    wachtMotiv: phrase(wachtT0, 0.24, [['D5', 0, 1], ['F5', 1, 1], ['G5', 2, 1], ['A5', 3, 2], ['C6', 5, 1], ['A5', 6, 2]], wachtBis),
    // Akkorde je Abschnitt (D-Dorisch: D E F G A B C), Grenzen an den Schnitten
    chords: [
      { t0: S.s1[0], t1: S.s1[1], notes: ['D3', 'F3', 'A3'] },
      { t0: S.s2[0], t1: antwT0, notes: ['Bb2', 'F3', 'D4'] },
      { t0: antwT0, t1: S.s2[1], notes: ['C3', 'G3', 'E4'] },
      { t0: s3a, t1: s3a + q, notes: ['D3', 'F3', 'A3'] }, // 1M2 Niemandsland: Ostinato
      { t0: s3a + q, t1: s3a + 2 * q, notes: ['Bb2', 'D3', 'F3'] },
      { t0: s3a + 2 * q, t1: s3a + 3 * q, notes: ['C3', 'E3', 'G3'] },
      { t0: s3a + 3 * q, t1: s3b, notes: ['D3', 'F3', 'A3'] },
      { t0: S.s4[0], t1: mid(...S.s4), notes: ['F3', 'C4', 'A4'] }, // 1M3 Wacht vom Hain: hell
      { t0: mid(...S.s4), t1: ev.thunder[0], notes: ['C3', 'G3', 'E4'] },
      { t0: ev.thunder[0], t1: S.s5[1], notes: ['D2', 'A2', 'D3'] }, // 1M4 Donnersippe: leer, tief
    ].map((c) => ({ ...c, midi: c.notes.map(m) })),
    ostinato: { t0: s3a, t1: s3b, step: 0.18, verdichtung: s3a + 3 * q },
    // Taiko-Viertel unter Max' Satz: vom ersten Donner bis 0,45 s vor den zweiten (Luft vor dem Schlag)
    donnerPuls: { t0: ev.thunder[0] + 0.1, t1: ev.thunder[1] - 0.45, step: 0.5 },
    // Platz für die Off-Sätze: Fenster, in denen die Musik abtaucht (Schlüssel fürs Ducking, solange die
    // Aufnahmen fehlen). Etwas Vorlauf, damit die Absenkung schon steht, wenn das erste Wort kommt.
    voFenster: vo.map((v) => ({ id: v.id, t0: v.at - 0.08, t1: v.at + v.dur + 0.05 })),
  };
  musik.chordAt = (t) => (musik.chords.find((c) => t >= c.t0 && t < c.t1) || musik.chords[musik.chords.length - 1]).midi;

  const markers = {
    s2: { t: 6, sync: 'v' },
    s3: { t: 11, sync: 'v' },
    s4: { t: 17, sync: 'v' },
    s5: { t: 22, sync: 'v' },
    drum: { t: ev.drum, sync: 'av' },
    glint: { t: ev.glints[0], sync: 'a' },
    c1: vo[0].at, m2: vo[1].at, c3: vo[2].at, c4: vo[3].at, m5: vo[4].at,
  };

  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, DURATION, clock, T, BEAT, S, m, DRAW_FPS, shots, vo, subtitles, ev, pads, musik, markers, STYLE: 'paper' };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
