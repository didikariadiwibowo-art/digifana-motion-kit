// durcheck.mjs -> cek tl.duration() tiap comp = data-duration (tween lewat akhir beat manjangin durasi) + error halaman
import { chromium } from 'playwright'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const P = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const B = JSON.parse(fs.readFileSync(path.join(P, 'analysis/beats.json')));
const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--disable-web-security'] });
let bad = 0;
for (const beat of B) {
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } }); const errs = [];
  pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await pg.goto('file://' + path.join(P, 'comps', beat.id, 'index.html'));
  let d = null;
  for (let k = 0; k < 80; k++) { d = await pg.evaluate((c) => window.__timelines && window.__timelines[c] ? window.__timelines[c].duration() : null, beat.id); if (d !== null) break; await pg.waitForTimeout(100); }
  const e2 = errs.filter(e => !/ERR_FILE_NOT_FOUND|Failed to load resource/.test(e));
  if (d === null || Math.abs(d - beat.dur) > 0.011 || e2.length) { bad++; console.log('!!', beat.id, 'tl', d, 'beat', beat.dur, e2.slice(0, 2).join(' | ')); }
  await pg.close();
}
console.log('cek', B.length, 'comp; bermasalah', bad);
await b.close();
