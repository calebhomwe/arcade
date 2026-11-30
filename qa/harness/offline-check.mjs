// Does the arcade survive losing signal? Serves this repo over localhost (a
// secure context, so the real sw.js runs), loads the shelf in WebKit at
// iPhone 13 size, opens one game, then kills the server and reloads both.
// A cache hit never reaches the network; with the server gone, only the
// service worker can answer.
//   node qa/harness/offline-check.mjs
import { webkit, devices } from 'playwright';
import fs from 'node:fs/promises';
import fss from 'node:fs';
import path from 'node:path';
import http from 'node:http';

const root = path.resolve(import.meta.dirname, '../..');
const out = path.join(root, 'qa/offline-live');
await fs.mkdir(out, { recursive: true });

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.gif': 'image/gif', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.wasm': 'application/wasm', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json', '.txt': 'text/plain', '.webmanifest': 'application/manifest+json' };
const fileFor = url => {
  let p = decodeURIComponent(url.split('?')[0].split('#')[0]);
  p = path.normalize(path.join(root, p));
  if (!p.startsWith(root)) return null;
  if (fss.existsSync(p) && fss.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  return fss.existsSync(p) ? p : null;
};
const server = http.createServer((req, res) => {
  const p = fileFor(req.url);
  if (!p) { res.writeHead(404); res.end('not found'); return; }
  res.writeHead(200, { 'content-type': TYPES[path.extname(p).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-store' });
  fss.createReadStream(p).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}/`;

const browser = await webkit.launch();
const ctx = await browser.newContext({ ...devices['iPhone 13'] });
const page = await ctx.newPage();
const errors = [];
page.on('pageerror', e => errors.push(String(e.message || e).slice(0, 160)));

const step = async (name, fn) => {
  const t0 = Date.now();
  try { const v = await fn(); console.log(`PASS ${name} (${Date.now() - t0}ms)`, v === undefined ? '' : JSON.stringify(v)); return true; }
  catch (e) { console.log(`FAIL ${name}: ${String(e.message).split('\n')[0].slice(0, 900)}`); return false; }
};

let ok = true;
ok = await step('online: shelf loads', async () => {
  await page.goto(base, { waitUntil: 'load', timeout: 45000 });
  await page.waitForFunction(() => navigator.serviceWorker && navigator.serviceWorker.ready, null, { timeout: 30000 });
  return { cards: await page.locator('a[href$="index.html"], article, .tile, .card').count() };
}) && ok;

ok = await step('online: service worker controls the page', async () => {
  const c = await page.evaluate(() => !!navigator.serviceWorker.controller);
  if (!c) throw new Error('no controller yet');
  return { controller: c, caches: await page.evaluate(async () => (await caches.keys())) };
}) && ok;

ok = await step('online: visit a game so its files enter the cache', async () => {
  await page.goto(new URL('HighNest/index.html', base).href, { waitUntil: 'load', timeout: 45000 });
  await page.waitForTimeout(2500);
  return { title: await page.title() };
}) && ok;

ok = await step('online: the Save offline button downloads and verifies the package', async () => {
  await page.goto(new URL('play.html?g=high-nest', base).href, { waitUntil: 'load', timeout: 45000 });
  await page.waitForTimeout(1800);
  const visible = await page.locator('#saveoff').isVisible();
  if (!visible) throw new Error('#saveoff hidden for a local game');
  await page.locator('#saveoff').tap();
  await page.waitForFunction(() => {
    const b = document.getElementById('saveoff');
    return b && /Saved offline/.test(b.textContent || '');
  }, null, { timeout: 30000 });
  const saved = await page.evaluate(async () => ({
    entries: (await (await caches.open('ca-games-v1')).keys()).length,
    record: JSON.parse(localStorage.getItem('ca_saved_high-nest') || 'null'),
  }));
  await page.screenshot({ path: path.join(out, 'saved-button.jpg'), type: 'jpeg', quality: 70 });
  if (!saved.entries) throw new Error('no cache entries after save');
  // Simulate a play URL the browser never visited online, which is the case on
  // the very first session: the SW must serve play.html from the shell with
  // its search ignored rather than falling back to the shelf.
  const dropped = await page.evaluate(async () => {
    let n = 0;
    for (const k of await caches.keys()) {
      const c = await caches.open(k);
      for (const r of await c.keys()) {
        if (r.url.includes('play.html?g=high-nest')) { await c.delete(r); n++; }
      }
    }
    return n;
  });
  return { ...saved, exactPlayUrlsDropped: dropped };
}) && ok;

// The network really goes away now: close the listener, then reload.
await new Promise(r => server.close(r));
console.log('-- server stopped --');

ok = await step('offline: shelf still renders', async () => {
  await page.goto(base, { waitUntil: 'load', timeout: 30000 });
  await page.waitForTimeout(1200);
  const txt = (await page.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 70);
  if (!/arcade|game/i.test(txt)) throw new Error('shelf looks empty offline: ' + txt);
  await page.screenshot({ path: path.join(out, 'offline-shelf.jpg'), type: 'jpeg', quality: 70 });
  return { text: txt };
}) && ok;

ok = await step('offline: the saved game boots from the play page', async () => {
  await page.goto(new URL('play.html?g=high-nest', base).href, { waitUntil: 'load', timeout: 30000 });
  await page.waitForTimeout(2000);
  // The play page shows its own preview first; a player taps Play to mount the game.
  const play = page.locator('button, a').filter({ hasText: /^\s*Play\s*$/ }).first();
  if (await play.count().catch(() => 0)) {
    const box = await play.boundingBox().catch(() => null);
    if (box) await page.touchscreen.tap(box.x + box.width / 2, box.y + box.height / 2).catch(() => {});
  }
  await page.waitForTimeout(9000);
  const diag = await page.evaluate(async () => {
    const f = document.getElementById('frame');
    const keys = await (await caches.open('ca-games-v1')).keys();
    return {
      src: f ? f.getAttribute('src') : null,
      hasSrc: f && f.src ? !!(await caches.match(f.src)) : null,
      keys: keys.map(r => new URL(r.url).pathname),
    };
  }).catch(e => ({ error: String(e).slice(0, 100) }));
  const frame = page.frames().find(f => f !== page.mainFrame());
  const boot = frame ? await frame.evaluate(() => ({ canvas: !!document.querySelector('canvas'), title: document.title })).catch(e => ({ error: String(e).slice(0, 80) })) : { error: 'no iframe' };
  if (!boot.canvas) {
    const probe = await page.evaluate(async () => {
      try { const r = await fetch('HighNest/index.html'); return { status: r.status, len: (await r.text()).length }; }
      catch (e) { return { err: String(e).slice(0, 90) }; }
    }).catch(e => ({ eval: String(e).slice(0, 80) }));
    throw new Error('game frame did not boot offline: ' + JSON.stringify({ boot, diag, probe, frameUrl: frame && frame.url() }));
  }
  const state = await page.evaluate(() => ({ text: document.getElementById('saveoff').innerText.trim() }));
  await page.screenshot({ path: path.join(out, 'offline-game.jpg'), type: 'jpeg', quality: 70 });
  return { ...boot, button: state.text };
}) && ok;

console.log('\npage errors:', errors.length ? errors.slice(0, 6) : 'none');
console.log(ok ? 'OFFLINE OK' : 'OFFLINE FAILED');
await browser.close();
process.exit(ok ? 0 : 1);
