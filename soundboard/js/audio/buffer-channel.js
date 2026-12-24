import { Channel } from './channel.js';
import { toGain } from './fade.js';

const DECLICK = 0.012; // kürzeste Blende, die kein Knacken hinterlässt

// Mitgelieferter Sound: liegt fertig dekodiert im Speicher und startet sofort.
// Signalweg: Quelle → fadeA → fadeB → Lautstärke → Master.
// Zwei gleich laufende lineare Rampen ergeben zusammen die quadratische Kurve.
export class BufferChannel extends Channel {
  constructor(sound, engine) {
    super(sound, engine);
    this.buffer = null;
    this.voice = null;
    this.volumeNode = engine.ctx.createGain();
    this.volumeNode.gain.value = toGain(this.volume);
    this.volumeNode.connect(engine.input);
  }

  now() { return this.engine.ctx.currentTime; }

  async load() {
    try {
      const res = await fetch(`sounds/${this.sound.file}`);
      if (!res.ok) throw new Error(res.status);
      this.buffer = await this.engine.ctx.decodeAudioData(await res.arrayBuffer());
      if (this.state === 'loading') this._start(); // wurde schon gedrückt
    } catch {
      this._fail('Datei konnte nicht geladen werden');
    }
  }

  // Einmalige Effekte behalten ihren Anschlag; der Fade-in gilt für Schleifen.
  _fadeInTime() {
    return this.loop || this.state === 'fadeout' ? this.engine.fadeInTime : DECLICK;
  }

  _start() {
    if (!this.buffer) { this._set('loading'); return; }
    this.engine.wake();
    const { ctx } = this.engine;
    const source = ctx.createBufferSource();
    const a = ctx.createGain(), b = ctx.createGain();
    source.buffer = this.buffer;
    source.loop = this.loop;
    a.gain.value = b.gain.value = 0;
    source.connect(a).connect(b).connect(this.volumeNode);
    const voice = this.voice = { source, a, b };
    source.onended = () => {
      b.disconnect();
      if (this.voice === voice) { this.voice = null; this.stop(); }
    };
    source.start();
    this._fadeIn();
  }

  _ramp(target, seconds) {
    const now = this.now(), level = this.fade.at(now);
    this.fade.rampTo(target, seconds, now);
    for (const { gain } of [this.voice.a, this.voice.b]) {
      gain.cancelScheduledValues(now);
      gain.setValueAtTime(level, now);
      gain.linearRampToValueAtTime(target, this.fade.end);
    }
  }

  _halt() {
    if (!this.voice) return;
    this._ramp(0, DECLICK / Math.max(0.01, this.level));
    this.voice.source.stop(this.fade.end + 0.005);
    this.voice = null; // der Rest klingt eigenständig aus, ein Neustart ist sofort möglich
  }

  _applyVolume() {
    this.volumeNode.gain.setTargetAtTime(toGain(this.volume), this.now(), 0.015);
  }

  _applyLoop() { if (this.voice) this.voice.source.loop = this.loop; }
}
