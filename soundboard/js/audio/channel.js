import { Fade } from './fade.js';

// Gemeinsames Verhalten aller Sounds. Zustände:
//   idle → (loading) → fadein → playing → fadeout → idle
// Unterklassen setzen nur um, WIE gestartet, geblendet und gestoppt wird:
//   _start(), _ramp(ziel, dauer), _halt(), _applyVolume(), _applyLoop(), now()
export class Channel extends EventTarget {
  constructor(sound, engine) {
    super();
    this.sound = sound;
    this.engine = engine;
    this.state = 'idle';
    this.error = '';
    this.volume = 0.8;
    this.loop = !!sound.loop;
    this.fade = new Fade();
    this._timer = 0;
  }

  get active() { return this.state !== 'idle'; }
  get level() { return this.active ? this.fade.at(this.now()) : 0; }
  get remaining() { return this.fade.remaining(this.now()); }

  // Die zentrale Geste: starten / ausfaden / während des Fades zurückholen.
  press() {
    if (this.state === 'idle') this.play();
    else if (this.state === 'loading') this.stop();
    else if (this.state === 'fadeout') this._fadeIn();
    else this.fadeOut();
  }

  play() {
    this.error = '';
    this.fade.set(0, this.now());
    this._start();
  }

  fadeOut() {
    if (this.state === 'loading') return this.stop();
    if (this.state !== 'playing' && this.state !== 'fadein') return;
    this._run('fadeout', 0, this.engine.fadeOutTime, () => this.stop());
  }

  stop() {
    if (!this.active) return;
    clearTimeout(this._timer);
    this._halt();
    this.fade.set(0, this.now());
    this._set('idle');
  }

  setVolume(v) { this.volume = v; this._applyVolume(); }
  setLoop(on) { this.loop = on; this._applyLoop(); }

  _fadeIn() { this._run('fadein', 1, this._fadeInTime(), () => this._set('playing')); }
  _fadeInTime() { return this.engine.fadeInTime; }

  _run(state, target, seconds, done) {
    clearTimeout(this._timer);
    this._ramp(target, seconds);
    this._timer = setTimeout(done, this.remaining * 1000 + 30);
    this._set(state);
  }

  _fail(message) {
    this.error = message;
    clearTimeout(this._timer);
    this._halt();
    this._set('idle');
  }

  _set(state) {
    this.state = state;
    this.dispatchEvent(new Event('change'));
    this.engine.dispatchEvent(new Event('change'));
  }

  _applyVolume() {}
  _applyLoop() {}
  dispose() { this.stop(); }
}
