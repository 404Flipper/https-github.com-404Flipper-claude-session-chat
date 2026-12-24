import { Engine } from './audio/engine.js';
import { settings, save } from './settings.js';
import { createPad, appLink } from './ui/pad.js';
import { embedded } from './audio/youtube-channel.js';
import { parseYouTubeLink } from './youtube-link.js';

const $ = id => document.getElementById(id);
const YT = 'YouTube';
const KEYS = '1234567890qwertzuiop'; // Reihenfolge der Pads
const HUES = [5, 210, 85, 300, 160, 40, 250, 120, 340];

const engine = new Engine();
const hotkeys = new Map();
const groups = new Map();
let filter = 'Alle';

function group(category) {
  if (!groups.has(category)) {
    const section = document.createElement('section');
    const h2 = document.createElement('h2');
    const grid = document.createElement('div');
    h2.textContent = category;
    grid.className = 'grid';
    section.append(h2, grid);
    $('board').append(section);
    groups.set(category, { section, grid });
  }
  return groups.get(category);
}

function addPad(sound, before) {
  const channel = engine.add(sound);
  channel.setVolume(settings.volumes[sound.id] ?? 0.8);
  channel.setLoop(settings.loops[sound.id] ?? !!sound.loop);
  const youtube = sound.type === 'youtube';
  const hotkey = youtube ? '' : KEYS[hotkeys.size] ?? '';
  if (hotkey) hotkeys.set(hotkey, channel);
  if (youtube) channel.addEventListener('rename', save);
  const pad = createPad(channel, {
    hotkey,
    onVolume: c => { settings.volumes[sound.id] = c.volume; save(); },
    onLoop: c => { settings.loops[sound.id] = c.loop; save(); },
    onRemove: youtube ? () => removeYouTube(sound, pad) : null,
  });
  group(sound.category).grid.insertBefore(pad, before ?? null);
  return channel;
}

// ---------- Kategorien ----------
function showFilter() {
  $('filters').replaceChildren(...['Alle', ...groups.keys()].map(name => {
    const b = document.createElement('button');
    b.textContent = name;
    b.setAttribute('aria-pressed', name === filter);
    b.onclick = () => { filter = name; showFilter(); };
    return b;
  }));
  for (const [name, { section }] of groups) section.hidden = filter !== 'Alle' && filter !== name;
}

// ---------- YouTube ----------
const showEmpty = () => { $('yt-empty').hidden = settings.youtube.length > 0; };

function addYouTube(sound, index = settings.youtube.length) {
  settings.youtube.splice(index, 0, sound);
  addPad(sound, group(YT).grid.children[index]);
  showEmpty();
  save();
}

let undo = null, toastTimer = 0;
function removeYouTube(sound, pad) {
  const index = settings.youtube.indexOf(sound);
  engine.remove(sound.id);
  pad.remove();
  settings.youtube.splice(index, 1);
  showEmpty();
  save();
  undo = () => addYouTube(sound, index);
  $('toast-text').textContent = `„${sound.name || 'YouTube-Video'}“ entfernt`;
  $('toast').hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { $('toast').hidden = true; }, 7000);
}
$('undo').onclick = () => { undo?.(); undo = null; $('toast').hidden = true; };

const dialog = $('yt-dialog');
function openDialog() { $('yt-form').reset(); $('yt-error').textContent = ''; dialog.showModal(); $('yt-link').focus(); }
$('yt-add').onclick = openDialog;
$('yt-cancel').onclick = () => dialog.close();
$('yt-link').oninput = () => {
  $('yt-error').textContent = '';
  const link = parseYouTubeLink($('yt-link').value);
  if (link?.start) $('yt-start').value = link.start;
};
$('yt-form').onsubmit = e => {
  e.preventDefault();
  const link = parseYouTubeLink($('yt-link').value);
  if (!link) {
    $('yt-error').textContent = 'Das ist kein Link zu einem YouTube-Video. Kopiere ihn über „Teilen“ im Video.';
    $('yt-link').focus();
    return;
  }
  const n = settings.youtube.length;
  addYouTube({
    id: `yt-${Date.now().toString(36)}`, type: 'youtube', category: YT,
    name: $('yt-name').value.trim(), videoId: link.videoId,
    start: Math.max(0, Math.floor(+$('yt-start').value || 0)),
    loop: $('yt-loop').checked, hue: HUES[n % HUES.length],
  });
  dialog.close();
  if (filter !== 'Alle') { filter = YT; showFilter(); }
  group(YT).grid.lastElementChild.scrollIntoView({ block: 'center' });
};

// ---------- Regler ----------
function slider(id, value, format, apply) {
  const input = $(id), out = $(`${id}-out`);
  const show = () => {
    const v = +input.value;
    out.textContent = format(v);
    input.setAttribute('aria-valuetext', format(v));
    input.style.setProperty('--p', 100 * (v - input.min) / (input.max - input.min) + '%');
    apply(v);
  };
  input.value = value;
  input.addEventListener('input', () => { show(); save(); });
  show();
}
const seconds = v => `${v.toLocaleString('de-DE', { minimumFractionDigits: 1 })} s`;
slider('master', settings.master * 100, v => `${v} %`, v => engine.setMaster(settings.master = v / 100));
slider('fadein', settings.fadeIn, seconds, v => { engine.fadeInTime = settings.fadeIn = v; });
slider('fadeout', settings.fadeOut, seconds, v => { engine.fadeOutTime = settings.fadeOut = v; });

$('fade-all').onclick = () => engine.fadeOutAll();
$('stop-all').onclick = () => engine.stopAll();
function showActive() {
  const n = engine.activeCount;
  $('fade-all').disabled = $('stop-all').disabled = !n;
  $('active').textContent = n ? `${n} ${n === 1 ? 'Sound läuft' : 'Sounds laufen'}` : 'Kein Sound läuft';
}
engine.addEventListener('change', showActive);

// ---------- Ton blockiert ----------
engine.addEventListener('blocked', () => { $('blocked').hidden = !engine.unlock.blocked; });
$('unblock').onclick = () => engine.unlock.force();

// ---------- Tastatur ----------
addEventListener('keydown', e => {
  if (e.repeat || e.ctrlKey || e.metaKey || e.altKey || dialog.open) return;
  if (e.key === 'Escape') return engine.stopAll();
  if (e.target.matches('input:not([type=range])')) return;
  const channel = hotkeys.get(e.key.toLowerCase());
  if (channel) { e.preventDefault(); channel.press(); }
});

// ---------- Start ----------
try {
  const res = await fetch('sounds/sounds.json');
  if (!res.ok) throw new Error(res.status);
  const channels = (await res.json()).map(s => addPad(s));
  if (embedded) $('yt-empty').replaceChildren('YouTube funktioniert in dieser Vorschau nicht. ', appLink());
  group(YT).section.append($('yt-empty'));
  group(YT).section.querySelector('h2').after($('yt-add'));
  settings.youtube.forEach(s => addPad(s));
  showEmpty(); showFilter(); showActive();
  await Promise.all(channels.map(c => c.load()));
} catch {
  $('board').textContent = 'Die Sounds konnten nicht geladen werden. Starte die App über „npm start“ statt per Doppelklick auf die Datei.';
}

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
