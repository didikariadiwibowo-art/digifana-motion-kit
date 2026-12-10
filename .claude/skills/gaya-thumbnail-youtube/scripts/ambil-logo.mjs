#!/usr/bin/env node
// Ambil logo/ikon ASLI dari situs resmi: potret satu elemen, skala 3×.
//
// Pakai:  node ambil-logo.mjs <url> <css-selector> <out.png> [pad=8]
// - Chrome biasa, tanpa memalsukan user agent.
// - Banner cookie disembunyikan lewat CSS (gak pernah menekan "Terima").
// - Selector `body` = potret satu layar penuh, buat cari selector logonya dulu.
import { createRequire } from 'node:module';
import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';

const [url, sel, out, padArg] = process.argv.slice(2);
if (!url || !sel || !out) { console.error('pakai: node ambil-logo.mjs <url> <css-selector> <out.png> [pad=8]'); process.exit(1); }
const pad = Number(padArg ?? 8);
const KIT = path.join(os.homedir(), 'content-lab/hyperframes-student-kit');
let pw;
for (const base of [process.cwd(), KIT]) { try { pw = createRequire(path.join(base, 'x.js'))('playwright'); break; } catch { /* lanjut */ } }
if (!pw) throw new Error(`playwright gak ketemu (cd ${KIT} && npm i playwright)`);

const br = await pw.chromium.launch({ channel: 'chrome' });
const pg = await br.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 3 });
await pg.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => pg.waitForTimeout(4000));
await pg.addStyleTag({ content: `[id*="cookie" i],[class*="cookie" i],[id*="consent" i],[class*="consent" i],
  [aria-label*="cookie" i],#onetrust-banner-sdk,.cc-window{display:none!important}` });
await pg.waitForTimeout(600);
fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
if (sel === 'body') {
  await pg.screenshot({ path: out });
} else {
  const el = pg.locator(sel).first();
  if (!(await el.count())) { await br.close(); console.error(`selector gak ketemu di halaman: ${sel} — coba selector \`body\` dulu buat lihat halamannya`); process.exit(1); }
  await el.scrollIntoViewIfNeeded();
  const b = await el.boundingBox();
  if (!b) throw new Error(`selector gak ketemu / gak kelihatan: ${sel}`);
  await pg.screenshot({ path: out, omitBackground: true,
    clip: { x: Math.max(0, b.x - pad), y: Math.max(0, b.y - pad), width: b.width + pad * 2, height: b.height + pad * 2 } });
}
await br.close();
console.log(out);
