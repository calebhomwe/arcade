// End-to-end check of "Save offline" for a local cabinet and for sibling-site games, then a real loss of
// network (the server is shut down) and a cold reopen. Serves the four sites side by side on one origin,
// the way GitHub Pages does, rewriting the catalogue's https://calebhomwe.github.io/ to this server.
// Usage: node qa/offline/saves-e2e.mjs <folder holding the four sites> <screenshots dir>   (GAMES=id,id to choose games)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const { chromium } = await import(process.env.PLAYWRIGHT_MODULE || 'playwright');
const STACK = path.resolve(process.argv[2]); const SHOTS = path.resolve(process.argv[3]); fs.mkdirSync(SHOTS, { recursive: true });
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.ogg': 'audio/ogg', '.woff2': 'font/woff2', '.woff': 'font/woff', '.wasm': 'application/wasm', '.glb': 'model/gltf-binary', '.txt': 'text/plain' };
let origin = '';
const sockets = new Set();
const server = http.createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const full = path.join(STACK, p);
  if (!full.startsWith(STACK + path.sep)) { r.writeHead(403); return r.end(); }
  fs.readFile(full, (e, b) => {
    if (e) { r.writeHead(404); return r.end('not found'); }
    if (p === '/arcade/catalog.js') b = Buffer.from(b.toString().split('https://calebhomwe.github.io/').join(origin + '/'));
    r.writeHead(200, { 'content-type': MIME[path.extname(full)] || 'application/octet-stream', 'cache-control': 'no-store' });
    r.end(b);
  });
});
server.on('connection', (s) => { sockets.add(s); s.on('close', () => sockets.delete(s)); });
await new Promise((res) => server.listen(0, '127.0.0.1', res));
origin = 'http://127.0.0.1:' + server.address().port;
const goOffline = () => new Promise((res) => { for (const s of sockets) s.destroy(); server.close(res); });

// One game from each source by default: a local cabinet, Pocket Arcade, Neon and Playables.
const GAMES = (process.env.GAMES || 'market-merge,hub-dino-dash,game-arcade-7,bridge-rush').split(',');
const OFFLINE = JSON.parse(fs.readFileSync(path.join(STACK, 'arcade', 'offline-catalog.json'), 'utf8'));
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
const errors = [];
ctx.on('weberror', (e) => errors.push(String(e.error().message).slice(0, 160)));
const page = await ctx.newPage();
const out = { saves: {}, offline: {}, shelf: null, errors };
const label = () => page.$eval('#saveoff', (b) => ({ hidden: b.hidden, text: b.querySelector('.lbl').textContent, pressed: b.getAttribute('aria-pressed'), title: b.title }));

await page.goto(origin + '/arcade/');
await page.waitForFunction(() => navigator.serviceWorker.controller || navigator.serviceWorker.ready.then(() => true), null, { timeout: 30000 });
await page.reload(); // controlled from here on
for (const id of GAMES) {
  await page.goto(origin + '/arcade/play.html?g=' + id);
  await page.waitForFunction(() => { const b = document.getElementById('saveoff'); return b && !b.hidden && /Save|Saved/.test(b.textContent); }, null, { timeout: 20000 }).catch(() => {});
  const before = await label();
  if (before.hidden) { out.saves[id] = { before }; continue; }
  if (before.text !== 'Saved offline') await page.click('#saveoff');
  await page.waitForFunction(() => /Saved offline|failed|Not enough/.test(document.querySelector('#saveoff .lbl').textContent), null, { timeout: 180000 }).catch(() => {});
  out.saves[id] = { before, after: await label() };
}
await page.screenshot({ path: path.join(SHOTS, 'saved-online.png') });

await goOffline();
for (const id of GAMES) {
  const p2 = await ctx.newPage();
  let nav = null;
  try { const resp = await p2.goto(origin + '/arcade/play.html?g=' + id, { timeout: 20000 }); nav = resp ? resp.status() : 'no response'; } catch (e) { nav = 'failed: ' + e.message.split('\n')[0]; }
  // Start the game (the play button loads the frame), then look inside the frame.
  await p2.waitForTimeout(1500);
  const btnState = await p2.$eval('#saveoff', (b) => ({ hidden: b.hidden, text: b.querySelector('.lbl').textContent })).catch(() => null);
  const start = await p2.$('#play, #start, [data-act="play"], .playbtn, button.play');
  if (start) await start.click().catch(() => {});
  await p2.waitForTimeout(4000);
  const frame = p2.frames().find((f) => f !== p2.mainFrame() && f.url() !== 'about:blank');
  let inner = null;
  if (frame) inner = await frame.evaluate(() => ({ url: location.pathname, title: document.title, nodes: document.querySelectorAll('*').length, text: document.body ? document.body.innerText.slice(0, 80) : '' })).catch((e) => ({ error: e.message.split('\n')[0] }));
  await p2.screenshot({ path: path.join(SHOTS, 'offline-' + id + '.png') });
  out.offline[id] = { nav, button: btnState, frame: inner };
  await p2.close();
}
const p3 = await ctx.newPage();
try {
  await p3.goto(origin + '/arcade/?view=offline', { timeout: 20000 });
  await p3.waitForTimeout(1500);
  out.shelf = await p3.$$eval('a[href*="play.html?g="]', (as) => [...new Set(as.map((a) => new URL(a.href).searchParams.get('g')))]);
  await p3.screenshot({ path: path.join(SHOTS, 'shelf-offline.png') });
} catch (e) { out.shelf = 'failed: ' + e.message.split('\n')[0]; }
await browser.close();
console.log(JSON.stringify(out, null, 1));

// Fail on anything a player would notice: a save that did not finish, a game that did not open
// offline or opened as another page, a missing shelf entry, or a page error.
const failures = [];
for (const id of GAMES) {
  const g = OFFLINE.find((x) => x.id === id);
  if (!g) { failures.push(`${id}: not in offline-catalog.json`); continue; }
  const save = out.saves[id] || {};
  if (!save.after || save.after.text !== 'Saved offline') failures.push(`${id}: save ended as ${JSON.stringify(save.after || save.before)}`);
  const off = out.offline[id] || {};
  if (off.nav !== 200) failures.push(`${id}: offline page load gave ${off.nav}`);
  if (!off.button || off.button.text !== 'Saved offline') failures.push(`${id}: offline button shows ${JSON.stringify(off.button)}`);
  const want = '/' + g.repo + '/' + g.entry;
  if (!off.frame || off.frame.error || !off.frame.url || !off.frame.url.endsWith(want) || !off.frame.nodes) failures.push(`${id}: offline game frame ${JSON.stringify(off.frame)}, expected ${want}`);
  if (!Array.isArray(out.shelf) || !out.shelf.includes(id)) failures.push(`${id}: missing from the Saved offline shelf`);
}
if (errors.length) failures.push('page errors: ' + errors.join(' | '));
if (failures.length) { console.error('FAIL\n' + failures.join('\n')); process.exit(1); }
console.log(`PASS ${GAMES.length} games saved, reopened offline and listed on the shelf`);
