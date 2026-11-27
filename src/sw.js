/* Salgo de Deudas: funciona sin internet.
   La versión la escribe build.py; cambia cada vez que cambia la página. */
const CACHE = 'salgo-__VERSION__';
const CORE = ['./', './index.html', './manifest.webmanifest', './privacidad.html',
  './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png'];
// Servicios que siempre deben ir a internet (tipo de cambio y buzón).
const LIVE = ['open.er-api.com', 'api.web3forms.com'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || LIVE.includes(url.hostname)) return;
  if (req.mode === 'navigate') {
    // Primero internet (para tener siempre la última versión); sin conexión, la copia guardada.
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(CACHE).then(k => k.put(req, c)); return r; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('./index.html'))));
    return;
  }
  // Íconos, fuentes y demás: la copia guardada al instante y se actualiza por detrás.
  e.respondWith(caches.match(req).then(hit => {
    const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') { const c = r.clone(); caches.open(CACHE).then(k => k.put(req, c)); } return r; })
      .catch(() => hit);
    return hit || net;
  }));
});
