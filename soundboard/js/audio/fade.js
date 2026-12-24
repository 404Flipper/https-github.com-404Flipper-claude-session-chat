// Eine Überblendung als reine Rechnung: Pegel 0..1 über der Zeit (Sekunden).
// Beide Kanaltypen nutzen sie, damit ein Richtungswechsel mitten im Fade
// immer genau beim aktuellen Pegel ansetzt.
export class Fade {
  constructor() { this.set(0, 0); }

  set(level, now) { this.from = this.to = level; this.start = this.end = now; }

  at(now) {
    if (now >= this.end) return this.to;
    if (now <= this.start) return this.from;
    return this.from + (this.to - this.from) * (now - this.start) / (this.end - this.start);
  }

  // `full` ist die Dauer für den ganzen Weg 0↔1; Teilwege dauern anteilig kürzer.
  rampTo(target, full, now) {
    const level = this.at(now);
    this.from = level;
    this.to = target;
    this.start = now;
    this.end = now + Math.max(0.01, full * Math.abs(target - level));
    return this;
  }

  remaining(now) { return Math.max(0, this.end - now); }
}

// Das Ohr hört logarithmisch: Quadrieren macht Regler und Fades gleichmäßig.
export const toGain = level => level * level;
