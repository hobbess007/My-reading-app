// Keeps My Story Shelf working offline. Bump VERSION after changing any file.
const VERSION = 'my-story-shelf-v3', BOOKS = 'my-story-shelf-books-1';
const FILES = ['./', './index.html', './style.css', './app.js', './manifest.webmanifest', './books/list.json', './audio/menu.mp3', './icon-192.png',
  './fonts/andika-latin-400-normal.woff2', './fonts/andika-latin-700-normal.woff2', './fonts/caprasimo-latin-400-normal.woff2'];
const fresh = u => new Request(u, { cache: 'reload' });
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES.map(fresh))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil((async () => {
  // other apps live on the same site, so only clear this app's own old files
  for (const k of await caches.keys()) if (k.startsWith('my-story-shelf-') && k !== VERSION && k !== BOOKS) await caches.delete(k);
  await self.clients.claim();
})()));
// app.js saves the books themselves, a little at a time (see saveBooks there), never while this worker installs or activates.
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith((async () => {
    const hit = await caches.match(e.request, { ignoreSearch: true, ignoreVary: true });
    if (!hit) return fetch(e.request);
    // sound files are asked for in pieces, so answer with just that piece
    const m = /bytes=(\d+)-(\d*)/.exec(e.request.headers.get('range') || '');
    if (!m) return hit;
    const buf = await hit.arrayBuffer(), from = +m[1], to = m[2] ? +m[2] : buf.byteLength - 1;
    return new Response(buf.slice(from, to + 1), { status: 206, headers: { 'Content-Type': hit.headers.get('Content-Type') || 'audio/mpeg', 'Content-Range': `bytes ${from}-${to}/${buf.byteLength}`, 'Accept-Ranges': 'bytes' } });
  })());
});
