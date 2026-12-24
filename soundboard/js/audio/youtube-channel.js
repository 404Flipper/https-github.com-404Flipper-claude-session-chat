import { Channel } from './channel.js';
import { toGain } from './fade.js';

// In fremden Seiten eingebettet (z. B. als claude.ai-Artefakt) ist YouTube meist gesperrt.
export const embedded = window.self !== window.top;

function unreachable() {
  if (embedded) return 'Diese Vorschau erlaubt kein YouTube';
  if (!navigator.onLine) return 'Keine Internetverbindung';
  return 'YouTube wird blockiert. Prüfe Werbeblocker, VPN und Netzwerkfilter, dann nochmal drücken';
}

let api; // die offizielle IFrame-API, erst bei Bedarf geladen
function loadApi() {
  return api ??= new Promise((resolve, reject) => {
    if (window.YT?.Player) return resolve(window.YT);
    const fail = () => { clearTimeout(timer); script.remove(); api = null; reject(new Error(unreachable())); };
    const timer = setTimeout(() => fail(), 12000);
    window.onYouTubeIframeAPIReady = () => { clearTimeout(timer); resolve(window.YT); };
    const script = document.createElement('script');
    script.src = 'https://www.youtube.com/iframe_api';
    script.onerror = fail;
    document.head.append(script);
  });
}

const HOST = 'https://www.youtube-nocookie.com';

const ERRORS = {
  2: 'Der Link ist ungültig',
  5: 'Das Video lässt sich hier nicht abspielen',
  100: 'Das Video ist gelöscht oder privat',
  101: 'Einbetten ist für dieses Video gesperrt',
  150: 'Einbetten ist für dieses Video gesperrt',
  153: 'YouTube verlangt eine http(s)-Adresse der App',
};

// YouTube gibt keinen Zugriff auf den Ton, nur auf den Lautstärkeregler
// (0–100). Fade, Einzel- und Master-Lautstärke werden deshalb verrechnet
// und in kleinen Schritten an den Player geschickt.
export class YouTubeChannel extends Channel {
  constructor(sound, engine) {
    super(sound, engine);
    this.player = null;
    this._sent = -1;
    this._onMaster = () => this._applyVolume();
    engine.addEventListener('master', this._onMaster);
    // Zustand des optionalen Safari-Skripts (safari/README.md): '' = nicht vorhanden
    this.fader = '';
    this._onMessage = e => this._onFader(e);
    addEventListener('message', this._onMessage);
  }

  now() { return performance.now() / 1000; }

  // Erzeugt den Player in `host`. Mehrfaches Aufrufen ist unschädlich.
  mount(host) {
    this.host = host ?? this.host;
    return this._mounting ??= this._create().catch(e => {
      this._mounting = null;
      if (this.state === 'loading') this._fail(e.message);
      throw e;
    });
  }

  async _create() {
    const YT = await loadApi();
    if (this.disposed) return;
    const slot = document.createElement('div');
    this.host.replaceChildren(slot);
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error('YouTube antwortet nicht')), 15000);
      this.player = new YT.Player(slot, {
        width: '100%', height: '100%',
        videoId: this.sound.videoId,
        host: HOST,
        playerVars: { playsinline: 1, rel: 0, start: this.sound.start || 0, origin: location.origin },
        events: {
          onReady: () => { clearTimeout(timer); this.ready = true; this._readTitle(); this._sendGain(0); resolve(); },
          onStateChange: e => this._onState(e.data),
          onError: e => this._fail(ERRORS[e.data] ?? 'YouTube meldet einen Fehler'),
        },
      });
    });
  }

  async _start() {
    this._set('loading');
    try { await this.mount(); } catch { return; }
    if (this.state !== 'loading') return;
    this._sent = -1;
    this._applyVolume();
    this.player.unMute();
    this.player.seekTo(this.sound.start || 0, true);
    this.player.playVideo();
    // Manche Browser (v. a. iOS) verlangen den ersten Tipp direkt im Video.
    this._timer = setTimeout(() => this._fail('Bitte einmal direkt im Video auf Play tippen'), 8000);
  }

  _onState(s) {
    const { PLAYING, PAUSED, ENDED, BUFFERING } = window.YT.PlayerState;
    if (s === BUFFERING && this.state === 'loading') { // Start ist erlaubt, nur das Netz braucht noch
      clearTimeout(this._timer);
      this._timer = setTimeout(() => this._fail('Das Video lädt nicht, prüfe die Verbindung'), 20000);
    } else if (s === PLAYING && (this.state === 'idle' || this.state === 'loading')) {
      if (this.state === 'idle') this.fade.set(0, this.now()); // im Video selbst gestartet
      this.error = '';
      this._readTitle();
      this._fadeIn();
    } else if (s === ENDED && this.active) {
      if (this.loop && this.state !== 'fadeout') { this.player.seekTo(this.sound.start || 0, true); this.player.playVideo(); }
      else this.stop();
    } else if (s === PAUSED && this.active && this.state !== 'loading') this.stop();
  }

  get _frame() { return this.player?.getIframe?.()?.contentWindow; }

  _sendGain(value) { this._frame?.postMessage({ soundboardGain: value }, HOST); }

  _onFader({ source, origin, data }) {
    if (origin !== HOST || !source || source !== this._frame) return;
    if (!['waiting', 'active', 'silent', 'failed'].includes(data?.soundboardFader)) return;
    this.fader = data.soundboardFader;
    this._sent = -1;
    this._applyVolume();
    this.dispatchEvent(new Event('change'));
  }

  _readTitle() {
    const title = this.player.getVideoData?.()?.title;
    if (title && !this.sound.name) {
      this.sound.name = title;
      this.dispatchEvent(new Event('rename'));
    }
  }

  _ramp(target, seconds) {
    this.fade.rampTo(target, seconds, this.now());
    clearInterval(this._tick);
    this._applyVolume();
    this._tick = setInterval(() => {
      this._applyVolume();
      if (!this.remaining) clearInterval(this._tick);
    }, 40);
  }

  _halt() {
    clearInterval(this._tick);
    if (!this.ready) return;
    this._sendGain(0);
    if (this.fader !== 'active') this.player.setVolume(0);
    this._sent = -1;
    this.player.pauseVideo();
  }

  _applyVolume() {
    if (!this.ready || !this.active) return;
    const gain = toGain(this.fade.at(this.now()) * this.volume * this.engine.master);
    this._sendGain(gain);
    // Regelt das Skript, bleibt der Player selbst voll aufgedreht.
    const v = this.fader === 'active' ? 100 : Math.round(100 * gain);
    if (v !== this._sent) this.player.setVolume(this._sent = v);
  }

  dispose() {
    this.disposed = true;
    this.stop();
    this.engine.removeEventListener('master', this._onMaster);
    removeEventListener('message', this._onMessage);
    this.player?.destroy?.();
  }
}
