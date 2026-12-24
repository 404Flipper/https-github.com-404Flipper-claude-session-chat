import { toGain } from './fade.js';
import { Unlocker } from './unlock.js';
import { BufferChannel } from './buffer-channel.js';
import { YouTubeChannel } from './youtube-channel.js';

const IDLE_SUSPEND_MS = 30000;
const TYPES = { file: BufferChannel, youtube: YouTubeChannel };

// Hält den AudioContext, den Master-Weg und alle Kanäle.
// Ereignisse: 'change' (ein Kanal wechselt den Zustand), 'master',
// 'blocked' (der Browser hält den Ton zurück, siehe unlock.blocked).
export class Engine extends EventTarget {
  constructor() {
    super();
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { /* eingebettet evtl. verboten */ }
    this.ctx = new AudioContext({ latencyHint: 'interactive' });
    this.unlock = new Unlocker(this.ctx, () => this.dispatchEvent(new Event('blocked')));
    this.channels = new Map();
    this.master = 0.8;
    this.fadeInTime = 0.4;
    this.fadeOutTime = 2;

    this.input = this.ctx.createGain();
    // Begrenzer: viele Sounds zugleich sollen nicht übersteuern.
    const limiter = this.ctx.createDynamicsCompressor();
    limiter.threshold.value = -6;
    limiter.knee.value = 4;
    limiter.ratio.value = 16;
    limiter.attack.value = 0.003;
    limiter.release.value = 0.2;
    this.input.gain.value = toGain(this.master);
    this.input.connect(limiter).connect(this.ctx.destination);

    this.addEventListener('change', () => this._idleCheck());
  }

  add(sound) {
    const channel = new TYPES[sound.type ?? 'file'](sound, this);
    this.channels.set(sound.id, channel);
    return channel;
  }

  remove(id) {
    this.channels.get(id)?.dispose();
    this.channels.delete(id);
  }

  setMaster(v) {
    this.master = v;
    this.input.gain.setTargetAtTime(toGain(v), this.ctx.currentTime, 0.015);
    this.dispatchEvent(new Event('master'));
  }

  wake() {
    clearTimeout(this._idle);
    this.unlock.attempt();
    this.unlock.verify();
  }

  get activeCount() { return [...this.channels.values()].filter(c => c.active).length; }
  fadeOutAll() { for (const c of this.channels.values()) c.fadeOut(); }
  stopAll() { for (const c of this.channels.values()) c.stop(); }

  // Ohne laufenden Sound braucht die Audio-Hardware keinen Strom.
  _idleCheck() {
    clearTimeout(this._idle);
    if (!this.activeCount) this._idle = setTimeout(() => { if (!this.activeCount) this.unlock.rest(); }, IDLE_SUSPEND_MS);
  }
}
