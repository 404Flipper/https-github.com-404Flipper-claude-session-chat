// Legt App und Sounds beim ersten Besuch lokal ab. Danach antwortet immer der
// Speicher; neue Fassungen werden im Hintergrund geholt und gelten ab dem nächsten Start.
const CACHE = 'soundboard';
const SHELL = ['./', 'style.css', 'manifest.webmanifest', 'fonts/familjen-grotesk.woff2', 'icons/icon.svg', 'icons/icon-192.png', 'icons/icon-512.png',
  'js/app.js', 'js/settings.js', 'js/youtube-link.js', 'js/ui/pad.js', 'js/audio/engine.js', 'js/audio/channel.js',
  'js/audio/buffer-channel.js', 'js/audio/youtube-channel.js', 'js/audio/fade.js', 'js/audio/unlock.js', 'sounds/sounds.json'];

self.addEventListener('install', e => e.waitUntil((async () => {
  const cache = await caches.open(CACHE);
  await cache.addAll(SHELL);
  const sounds = await (await cache.match('sounds/sounds.json')).json();
  await cache.addAll(sounds.map(s => `sounds/${s.file}`));
  await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  const { request } = e;
  if (request.method !== 'GET' || !request.url.startsWith(self.registration.scope)) return; // YouTube nie abfangen
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const hit = await cache.match(request, { ignoreSearch: true });
    const fresh = fetch(request).then(r => { if (r.status === 200) cache.put(request, r.clone()); return r; });
    if (!hit) return fresh;
    e.waitUntil(fresh.catch(() => {}));
    return hit;
  })());
});
