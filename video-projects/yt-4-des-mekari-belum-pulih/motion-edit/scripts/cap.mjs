// cap.mjs <jobs.json> [nama ...]  -> plates/<nama>.png + plates/<nama>.json
// Plate bukti buat jendela 3D: viewport kecil (mis. 1280x900) @3x biar tajam pas di-zoom di kanvas 4K.
// job: {name, url, w=1280, h=900, dpr=3, scheme='dark', wait=4000, zoom, clicks:[teks tombol], hide:[css], css, scroll:'kalimat', off=260,
//       full:false (tangkap tinggi halaman sampai maxh), maxh=6000, marks:[kalimat##n ...], fixed:false}
// marks -> rect di koordinat CSS screenshot (x,y,w,h). Kalimat boleh lintas node (toleransi spasi).
import { chromium } from 'playwright';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const P = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [jf, ...only] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jf, 'utf8')).filter((j) => !only.length || only.includes(j.name));
const b = await chromium.launch({ channel: process.env.PWCH || 'chrome', args: ['--disable-blink-features=AutomationControlled'] });
const COMMON_HIDE = ['[data-testid="BottomBar"]', '#credential_picker_container', '#onetrust-banner-sdk', '.fc-consent-root', '#CybotCookiebotDialog',
  '[id*="cookie" i][class*="banner" i]', '[class*="cookie-banner" i]', '[class*="CookiePopup" i]', '[class*="cookie-popup" i]', '.pencraft.pc-display-flex.pc-position-fixed'];
for (const j of jobs) {
  const ctx = await b.newContext({ viewport: { width: j.w || 1280, height: j.h || 900 }, deviceScaleFactor: j.dpr || 3, colorScheme: j.scheme || 'dark',
    locale: 'en-US', userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const pg = await ctx.newPage();
  try {
    const r = await pg.goto(j.url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    console.log('·', j.name, 'status', r && r.status());
  } catch (e) { console.log('!!', j.name, 'goto', e.message.slice(0, 120)); }
  await pg.waitForTimeout(j.wait || 4000);
  for (const t of j.clicks || []) {
    try {
      const loc = pg.getByText(t, { exact: true }).first();
      if (await loc.count()) { await loc.click({ timeout: 3000 }); await pg.waitForTimeout(900); console.log('  klik', t); }
      else {
        const bt = pg.getByRole('button', { name: t }).first();
        if (await bt.count()) { await bt.click({ timeout: 3000 }); await pg.waitForTimeout(900); console.log('  klik(btn)', t); }
      }
    } catch (e) { console.log('  gagal klik', t); }
  }
  await pg.addStyleTag({ content: [...COMMON_HIDE, ...(j.hide || [])].map((s) => `${s}{display:none !important}`).join('\n') + (j.css || '') }).catch(() => {});
  if (j.zoom) await pg.evaluate((z) => { document.body.style.zoom = z; }, j.zoom);
  // buang elemen nempel (fixed/sticky) yang memuat teks tertentu, mis. "See all the replies" di X
  for (const t of j.kill || []) {
    const k = await pg.evaluate((t) => { let hit = 0;
      document.querySelectorAll('body *').forEach((el) => { if (el.childElementCount > 40) return;
        if ((el.innerText || '').trim() !== t) return;
        let p = el; for (let i = 0; i < 12 && p && p !== document.body; i++, p = p.parentElement) {
          const s = getComputedStyle(p); if (s.position === 'fixed' || s.position === 'sticky') { p.style.setProperty('display', 'none', 'important'); hit++; return; } } });
      return hit; }, t);
    console.log('  kill', t, k);
  }
  await pg.waitForTimeout(600);
  const find = async (t0) => pg.evaluate((t0) => {
    let [t, nth] = t0.split('##'); nth = Number(nth || 1); let seen = 0;
    const norm = (s) => s.replace(/\s+/g, ' ');
    const inview = (r) => { const q = r.getClientRects()[0]; return q && q.width > 1 && q.x >= -2 && q.x < window.innerWidth && (q.y + window.scrollY) > 24; };
    const vis = (el) => { const s = getComputedStyle(el); return s.display !== 'none' && s.visibility !== 'hidden' && el.getClientRects().length; };
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n; const nodes = [];
    while ((n = w.nextNode())) { if (n.nodeValue.trim() && n.parentElement && vis(n.parentElement)) nodes.push(n); }
    for (const n of nodes) { const i = n.nodeValue.indexOf(t); if (i < 0) continue; const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + t.length);
      if (!inview(r)) continue; if (++seen === nth)
      return { rects: [...r.getClientRects()].map((q) => [q.x, q.y + window.scrollY, q.width, q.height]) }; }
    seen = 0;
    const tried = new Set();
    for (const n of nodes) { let el = n.parentElement; for (let k = 0; k < 6 && el; k++, el = el.parentElement) { if (tried.has(el)) continue; tried.add(el);
      if (!norm(el.innerText || '').includes(norm(t))) continue;
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let m, acc = '', map = [];
      while ((m = tw.nextNode())) { for (let c = 0; c < m.nodeValue.length; c++) map.push([m, c]); acc += m.nodeValue; }
      const re = new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+')); const mm = re.exec(acc); if (!mm) continue;
      const r = document.createRange(); r.setStart(map[mm.index][0], map[mm.index][1]); const e = map[mm.index + mm[0].length - 1]; r.setEnd(e[0], e[1] + 1);
      if (!inview(r)) continue;
      if (++seen !== nth) break;
      return { rects: [...r.getClientRects()].map((q) => [q.x, q.y + window.scrollY, q.width, q.height]) }; } }
    return null;
  }, t0);
  let sy = 0;
  if (j.scroll && !j.full) {
    const f = await find(j.scroll);
    if (f) { sy = Math.max(0, f.rects[0][1] - (j.off ?? 260)); await pg.evaluate((y) => window.scrollTo(0, y), sy); await pg.waitForTimeout(900);
      sy = await pg.evaluate(() => window.scrollY); }
    else console.log('  TIDAK KETEMU scroll:', j.scroll);
  }
  const out = { url: j.url, title: await pg.title(), w: j.w || 1280, h: j.h || 900, dpr: j.dpr || 3, full: !!j.full, marks: {} };
  for (const t of j.marks || []) {
    const f = await find(t);
    out.marks[t] = f ? f.rects.filter((q) => q[2] > 2).map((q) => [q[0], q[1] - (j.full ? 0 : sy), q[2], q[3]].map((v) => Math.round(v * 10) / 10)) : null;
    if (!f) console.log('  TIDAK KETEMU mark:', t);
  }
  const file = path.join(P, 'plates', j.name + '.png');
  let cx = 0, cw = j.w || 1280;
  if (j.clipSel) {
    const r = await pg.evaluate((s) => { const e = document.querySelector(s); if (!e) return null; const q = e.getBoundingClientRect(); return [q.x, q.width]; }, j.clipSel);
    if (r) { cx = Math.max(0, Math.floor(r[0]) - (j.clipPad ?? 0)); cw = Math.min((j.w || 1280) - cx, Math.ceil(r[1]) + 2 * (j.clipPad ?? 0)); }
    else console.log('  clipSel gak ketemu', j.clipSel);
    for (const k in out.marks) if (out.marks[k]) out.marks[k] = out.marks[k].map((q) => [Math.round((q[0] - cx) * 10) / 10, q[1], q[2], q[3]]);
    out.w = cw; out.clipx = cx;
  }
  if (j.full) {
    const H = await pg.evaluate(() => document.documentElement.scrollHeight);
    out.h = Math.min(H, j.maxh || 6000);
    await pg.screenshot({ path: file, clip: { x: cx, y: 0, width: cw, height: out.h }, fullPage: true });
  } else {
    await pg.screenshot({ path: file, clip: { x: cx, y: 0, width: cw, height: j.h || 900 } });
  }
  fs.writeFileSync(path.join(P, 'plates', j.name + '.json'), JSON.stringify(out, null, 1));
  console.log('  ok', j.name, Object.entries(out.marks).map(([k, v]) => `${k.slice(0, 28)}:${v ? v.length : 'X'}`).join(' | '));
  await ctx.close();
}
await b.close();
