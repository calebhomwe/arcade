// Claire's Little Meadow: offline play. Written by tools/web_postexport.py; do not edit by hand.
const PREFIX = 'little-meadow-', CACHE = PREFIX + 'v2-67face05be75';
const FILES = ["index.144x144.png", "index.180x180.png", "index.512x512.png", "index.apple-touch-icon.png", "index.audio.position.worklet.js", "index.audio.worklet.js", "index.html", "index.icon.png", "index.js", "index.manifest.json", "index.pck", "index.wasm", "loading.webp"];
self.addEventListener('install', (e) => {
	// 'reload' skips the browser's own cache, so the files saved together always belong together
	e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => fetch(new Request(f, { cache: 'reload' })).then((r) => {
		if (!r.ok) throw new Error(f + ' ' + r.status);
		return c.put(f, r);
	})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
	e.waitUntil((async () => {
		const old = (await caches.keys()).filter((k) => k.startsWith(PREFIX) && k !== CACHE);
		const firstGeneration = old.some((k) => !k.startsWith(PREFIX + 'v2-'));
		await Promise.all(old.map((k) => caches.delete(k)));
		if (self.registration.navigationPreload) await self.registration.navigationPreload.disable().catch(() => {});
		await self.clients.claim();
		if (firstGeneration) for (const c of await self.clients.matchAll({ type: 'window' })) if (c.navigate) c.navigate(c.url).catch(() => {});
	})());
});
self.addEventListener('fetch', (e) => {
	const url = new URL(e.request.url), root = new URL('./', self.location).pathname;
	if (e.request.method !== 'GET' || url.origin !== self.location.origin || !url.pathname.startsWith(root)) return;
	const name = url.pathname.slice(root.length) || 'index.html';
	if (!FILES.includes(name)) return;
	e.respondWith(caches.open(CACHE).then((c) => c.match(name)).then((r) => r || fetch(e.request)));
});
self.addEventListener('message', (e) => {
	if (e.data === 'claim' || e.data === 'update') self.skipWaiting().then(() => self.clients.claim());
	else if (e.data === 'clear') caches.delete(CACHE);
});
