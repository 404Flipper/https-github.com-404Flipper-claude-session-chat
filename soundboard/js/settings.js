const KEY = 'soundboard.v1';
const DEFAULTS = { master: 0.8, fadeIn: 0.4, fadeOut: 2, volumes: {}, loops: {}, youtube: [] };

function read() {
  try { return { ...DEFAULTS, ...JSON.parse(localStorage.getItem(KEY)) }; }
  catch { return structuredClone(DEFAULTS); }
}

export const settings = structuredClone(read());

let timer = 0;
export function flush() {
  clearTimeout(timer);
  try { localStorage.setItem(KEY, JSON.stringify(settings)); } catch { /* privater Modus: läuft ohne Speichern */ }
}
export function save() { clearTimeout(timer); timer = setTimeout(flush, 200); }
addEventListener('pagehide', flush);
