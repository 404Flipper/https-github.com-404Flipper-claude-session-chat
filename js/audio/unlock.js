// Browser geben Ton nur während einer Nutzergeste frei, und welche Geste zählt,
// ist verschieden (Safari z. B. erst Loslassen oder Klick). Darum wird es bei
// jeder versucht, bis der Ton nachweislich läuft.
const GESTURES = ['pointerdown', 'mousedown', 'pointerup', 'touchend', 'click', 'keydown'];

// Eine halbe Sekunde Stille als WAV.
function silence() {
  const n = 4000, view = new DataView(new ArrayBuffer(44 + n));
  const text = (at, s) => [...s].forEach((c, i) => view.setUint8(at + i, c.charCodeAt(0)));
  text(0, 'RIFF'); view.setUint32(4, 36 + n, true); text(8, 'WAVEfmt '); view.setUint32(16, 16, true);
  view.setUint16(20, 1, true); view.setUint16(22, 1, true); view.setUint32(24, 8000, true); view.setUint32(28, 8000, true);
  view.setUint16(32, 1, true); view.setUint16(34, 8, true); text(36, 'data'); view.setUint32(40, n, true);
  for (let i = 0; i < n; i++) view.setUint8(44 + i, 128);
  return URL.createObjectURL(new Blob([view], { type: 'audio/wav' }));
}

export class Unlocker {
  // onBlocked(true/false): Ton ist trotz Bedienung stumm bzw. läuft wieder.
  constructor(ctx, onBlocked) {
    this.ctx = ctx;
    this.onBlocked = onBlocked;
    this.blocked = false;
    // iPhone/iPad: Der Stummschalter dämpft Web Audio, solange kein Medienelement spielt.
    if (/iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) {
      this.keeper = new Audio(silence());
      this.keeper.loop = true;
    }
    for (const type of GESTURES) addEventListener(type, () => this.attempt(), { capture: true, passive: true });
  }

  attempt() {
    if (this.keeper?.paused) this.keeper.play().catch(() => {});
    if (this.ctx.state !== 'running') this.ctx.resume().catch(() => {});
  }

  // Läuft die Audio-Uhr wirklich? `state` allein ist nicht verlässlich.
  verify() {
    clearTimeout(this._check);
    const before = this.ctx.currentTime;
    this._check = setTimeout(() => this._report(this.ctx.currentTime === before), 900);
  }

  _report(blocked) {
    if (blocked !== this.blocked) this.onBlocked(this.blocked = blocked);
    if (blocked) this.verify(); // weiter beobachten, bis es läuft
  }

  // Hängt der Kontext, hilft oft nur Anhalten und neu Starten.
  force() {
    this.ctx.suspend().catch(() => {});
    this.ctx.resume().catch(() => {});
    this.verify();
  }

  rest() {
    clearTimeout(this._check);
    if (this.blocked) this.onBlocked(this.blocked = false);
    this.keeper?.pause();
    this.ctx.suspend().catch(() => {});
  }
}
