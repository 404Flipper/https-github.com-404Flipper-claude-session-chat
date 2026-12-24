import { embedded } from '../audio/youtube-channel.js';

const APP_URL = 'https://404flipper.github.io/https-github.com-404Flipper-claude-session-chat/';

// Verweis auf die vollständige App, für Umgebungen ohne YouTube.
export function appLink() {
  const a = document.createElement('a');
  a.href = APP_URL;
  a.target = '_blank';
  a.rel = 'noopener';
  a.textContent = 'Vollständige App öffnen';
  return a;
}

const sec = n => n.toLocaleString('de-DE', { minimumFractionDigits: 1, maximumFractionDigits: 1 });

// Baut ein Pad und hält es mit seinem Kanal in Einklang.
export function createPad(channel, { hotkey, onVolume, onLoop, onRemove }) {
  const { sound } = channel;
  const youtube = sound.type === 'youtube';
  const el = document.getElementById('pad').content.firstElementChild.cloneNode(true);
  const $ = s => el.querySelector(s);
  const [hit, name, status, volume, loop, stop, remove, video] =
    ['.hit', '.name', '.status', '.volume', '.loop', '.stop', '.remove', '.video'].map($);

  el.style.setProperty('--h', sound.hue);
  el.classList.toggle('yt', youtube);
  if (!youtube) video.remove();
  if (!onRemove) remove.remove();
  if (hotkey) { $('kbd').textContent = hotkey.toUpperCase(); hit.setAttribute('aria-keyshortcuts', hotkey); }
  else $('kbd').remove();

  function label() {
    const n = sound.name || 'YouTube-Video';
    name.textContent = n;
    volume.setAttribute('aria-label', `Lautstärke ${n}`);
    loop.setAttribute('aria-label', `${n} wiederholen`);
    stop.setAttribute('aria-label', `${n} sofort stoppen`);
    remove.setAttribute('aria-label', `${n} entfernen`);
  }

  const FADER = {
    active: 'Läuft, Safari-Skript regelt',
    waiting: 'Läuft. Für den Fade einmal ins Video tippen',
    silent: 'Skript bekommt keinen Ton. Schalte es aus und lade neu',
    failed: 'Skript kann das Video nicht regeln',
  };

  function text() {
    if (channel.error) return channel.error;
    switch (channel.state) {
      case 'loading': return 'Lädt';
      case 'fadein': return 'Blendet ein';
      case 'playing': return FADER[channel.fader] ?? 'Läuft';
      case 'fadeout': return `Blendet aus, noch ${sec(channel.remaining)} s`;
      default: return channel.loop ? 'Schleife' : 'Einmal';
    }
  }

  // Der Füllstand des Pads ist der echte Fade-Pegel.
  let frame = 0;
  function draw() {
    cancelAnimationFrame(frame);
    hit.style.setProperty('--level', channel.level.toFixed(3));
    const t = text();
    if (status.textContent !== t) status.textContent = t;
    if (channel.state === 'fadein' || channel.state === 'fadeout') frame = requestAnimationFrame(draw);
  }

  function sync() {
    el.dataset.state = channel.error ? 'error' : channel.state;
    hit.setAttribute('aria-pressed', channel.active && channel.state !== 'fadeout');
    stop.disabled = !channel.active;
    draw();
  }

  function showVolume() { volume.style.setProperty('--p', volume.value + '%'); }

  // Maus: schon beim Drücken auslösen. Touch: beim Antippen, damit Scrollen nichts startet.
  let handled = false;
  hit.addEventListener('pointerdown', e => {
    handled = e.pointerType === 'mouse' && e.button === 0;
    if (handled) channel.press();
  });
  hit.addEventListener('click', e => {
    if (handled && e.detail) { handled = false; return; }
    channel.press();
  });
  stop.addEventListener('click', () => channel.stop());
  volume.value = Math.round(channel.volume * 100);
  volume.addEventListener('input', () => { showVolume(); channel.setVolume(volume.value / 100); onVolume(channel); });
  loop.setAttribute('aria-pressed', channel.loop);
  loop.addEventListener('click', () => {
    channel.setLoop(!channel.loop);
    loop.setAttribute('aria-pressed', channel.loop);
    draw();
    onLoop(channel);
  });
  remove.addEventListener('click', () => onRemove?.(channel));
  channel.addEventListener('change', sync);
  channel.addEventListener('rename', label);

  if (youtube) {
    // Player erst laden, wenn das Pad in Sicht kommt; dann startet er ohne Wartezeit.
    const seen = new IntersectionObserver(entries => {
      if (!entries.some(e => e.isIntersecting)) return;
      seen.disconnect();
      channel.mount(video).catch(e => { video.replaceChildren(e.message, ...(embedded ? [appLink()] : [])); });
    });
    channel.host = video;
    seen.observe(el);
  }

  label(); showVolume(); sync();
  return el;
}
