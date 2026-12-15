// Quick single-game iPhone probe: serve the repo, load one page in WebKit at
// iPhone 13 size, optionally tap a start button, screenshot before/after.
// usage: node qa/harness/probe.mjs <relative-path> <out-dir> [seconds] [--tap=selector]
import { webkit, devices } from 'playwright';
import fs from 'node:fs/promises';
import fss from 'node:fs';
import path from 'node:path';
import http from 'node:http';

const root = path.resolve(process.env.PROBE_ROOT || path.join(import.meta.dirname, '../..'));
const rel = process.argv[2];
const out = path.resolve(process.argv[3] || 'qa/probe-out');
const secs = +(process.argv[4] || 8);
const tapArg = process.argv.find(a => a.startsWith('--tap='));
const tapSel = tapArg ? tapArg.slice(6) : null;

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.wasm': 'application/wasm', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json', '.bin': 'application/octet-stream' };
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

await fs.mkdir(out, { recursive: true });
const browser = await webkit.launch();
const ctx = await browser.newContext({ ...devices['iPhone 13'] });
await ctx.addInitScript(() => {
  class Silent extends EventTarget {
    constructor(s) { super(); this.src = s || ''; this.volume = 1; this.muted = false; this.paused = true; this.ended = false; this.currentTime = 0; this.duration = 1; this.readyState = 4; this.loop = false; }
    play() { this.paused = false; return Promise.resolve(); } pause() { this.paused = true; } load() {} canPlayType() { return 'maybe'; }
    setAttribute(k, v) { this[k] = v; } getAttribute(k) { return this[k]; } removeAttribute() {}
  }
  window.Audio = Silent;
  HTMLMediaElement.prototype.play = function () { return Promise.resolve(); };
});
const page = await ctx.newPage();
const errs = [], failed = [];
page.on('pageerror', e => errs.push(String(e.message || e).slice(0, 240)));
page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text().slice(0, 200)); });
page.on('response', r => { if (r.status() >= 400) failed.push(r.status() + ' ' + r.url().slice(-70)); });

const t0 = Date.now();
try { await page.goto(base + rel, { waitUntil: 'load', timeout: 45000 }); } catch (e) { errs.push('load: ' + e.message.slice(0, 120)); }
const loadMs = Date.now() - t0;
await fs.writeFile(path.join(out, 'shot-1-title.jpg'), await page.screenshot({ type: 'jpeg', quality: 72 }).catch(() => Buffer.alloc(0)));

if (tapSel) {
  const loc = page.locator(tapSel).first();
  const box = await loc.boundingBox().catch(() => null);
  if (box) { await page.touchscreen.tap(box.x + box.width / 2, box.y + box.height / 2).catch(() => {}); }
} else {
  // A finger on the middle of the screen, as a player would.
  const vp = page.viewportSize();
  await page.touchscreen.tap(vp.width / 2, vp.height / 2).catch(() => {});
}
await page.waitForTimeout(secs * 1000);
await fs.writeFile(path.join(out, 'shot-2-after.jpg'), await page.screenshot({ type: 'jpeg', quality: 72 }).catch(() => Buffer.alloc(0)));

const info = await page.evaluate(() => ({
  overflow: Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0) - innerWidth,
  canvas: (() => { const c = document.querySelector('canvas'); return c ? { w: c.width, h: c.height, css: c.getBoundingClientRect().width + 'x' + Math.round(c.getBoundingClientRect().height) } : null; })(),
  buttons: [...document.querySelectorAll('button,[role=button],.btn,a.btn')].slice(0, 14).map(b => (b.id ? '#' + b.id : b.className ? '.' + String(b.className).split(' ')[0] : b.tagName) + ' :: ' + (b.textContent || '').trim().slice(0, 24)),
  clipped: [...document.querySelectorAll('#ui *, .hud *')].filter(el => {
    const r = el.getBoundingClientRect();
    return r.width > 0 && (r.right > innerWidth + 1.5 || r.bottom > innerHeight + 1.5 || r.left < -1.5 || r.top < -1.5);
  }).slice(0, 12).map(el => {
    const r = el.getBoundingClientRect();
    return (el.id ? '#' + el.id : String(el.className || el.tagName).split(' ')[0]) + ` ${Math.round(r.left)},${Math.round(r.top)} ${Math.round(r.width)}x${Math.round(r.height)}`;
  }),
  text: (document.body.innerText || '').replace(/\s+/g, ' ').slice(0, 260),
  sdk: window.ArcadeSDK && window.ArcadeSDK.debug ? (window.ArcadeSDK.debug().events || []).slice(-4) : null,
})).catch(e => ({ evalError: String(e) }));

console.log(JSON.stringify({ rel, loadMs, ...info, errors: errs.slice(0, 8), failed: failed.slice(0, 8) }, null, 1));
await browser.close();
server.close();
