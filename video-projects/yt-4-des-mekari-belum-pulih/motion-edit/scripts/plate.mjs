// plate.mjs <nama> <url> "<teks dicari>" ["teks2" ...]  -> plates/<nama>.png (3840x2160, viewport 1920x1080 @2x) + plates/<nama>.json (rect tiap teks, koordinat 1920x1080)
// Teks pertama digulung ke tengah layar. Tema gelap kalau situsnya dukung.
import { chromium } from 'playwright';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const P = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [name, url, ...texts] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: process.env.PWEXE || undefined });
const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2, colorScheme: process.env.SCHEME || 'dark', locale: 'en-US' });
const pg = await ctx.newPage();
const r = await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
console.log('status', r && r.status(), await pg.title());
await pg.waitForTimeout(Number(process.env.WAIT || 3500));
// sembunyikan banner cookie (gak klik setuju apa pun) — cuma buat bersihin screenshot
await pg.evaluate(() => { for (const e of document.querySelectorAll('body *')) { const cs = getComputedStyle(e); if ((cs.position === 'fixed' || cs.position === 'sticky') && /cookie/i.test(e.innerText || '') && (e.innerText || '').length < 600) e.style.display = 'none'; } });
if (process.env.TAB) { await pg.getByRole('tab', { name: new RegExp(process.env.TAB, 'i') }).first().click(); await pg.waitForTimeout(2500); console.log('tab', process.env.TAB); }
if (process.env.ZOOM) await pg.evaluate((z) => { document.body.style.zoom = z; }, process.env.ZOOM);
const find = async (t0) => pg.evaluate((t0) => {
  let [t, nth] = t0.split('##'); nth = Number(nth || 1); let seen = 0;
  const norm = (s) => s.replace(/\s+/g, ' ');
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; const nodes = [];
  while ((n = w.nextNode())) { if (n.nodeValue.trim() && n.parentElement && n.parentElement.offsetParent !== null) nodes.push(n); }
  // cari di satu text node dulu
  for (const n of nodes) { const i = n.nodeValue.indexOf(t); if (i >= 0 && ++seen === nth) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + t.length); return { one: true, rects: [...r.getClientRects()].map(q => [q.x, q.y, q.width, q.height]), sy: window.scrollY }; } }
  // lintas node: gabung teks blok terdekat
  for (const n of nodes) { let el = n.parentElement; for (let k = 0; k < 4 && el; k++, el = el.parentElement) { if (norm(el.innerText || '').includes(t)) {
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let m, acc = '', map = [];
      while ((m = tw.nextNode())) { for (let c = 0; c < m.nodeValue.length; c++) { map.push([m, c]); } acc += m.nodeValue; }
      const flat = acc; let idx = flat.indexOf(t);
      if (idx < 0) { // toleransi spasi
        const re = new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+')); const mm = re.exec(flat); if (!mm) continue; idx = mm.index; t = mm[0]; }
      const r = document.createRange(); r.setStart(map[idx][0], map[idx][1]); const e = map[idx + t.length - 1]; r.setEnd(e[0], e[1] + 1);
      return { one: false, rects: [...r.getClientRects()].map(q => [q.x, q.y, q.width, q.height]), sy: window.scrollY }; } } }
  return null;
}, t0);
const out = { url, title: await pg.title(), marks: {} };
if (texts.length) {
  const f = await find(texts[0]);
  if (!f) { console.log('TIDAK KETEMU:', texts[0]); }
  else { const y = f.rects[0][1] + f.sy; await pg.evaluate((y) => window.scrollTo(0, Math.max(0, y - (Number(window.__off) || 430))), y); await pg.waitForTimeout(900); }
}
for (const t of texts) { const f = await find(t); out.marks[t] = f ? f.rects.filter(q => q[2] > 2) : null; if (!f) console.log('TIDAK KETEMU:', t); }
await pg.screenshot({ path: path.join(P, 'plates', name + '.png') });
fs.writeFileSync(path.join(P, 'plates', name + '.json'), JSON.stringify(out, null, 1));
console.log(name, JSON.stringify(out.marks).slice(0, 400));
await b.close();
