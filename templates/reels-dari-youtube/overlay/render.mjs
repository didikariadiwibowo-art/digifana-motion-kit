// overlay.html → PNG transparan (hook per klip + CTA) + cover 1080×1920. Pakai Playwright dari kit.
// node overlay/render.mjs   (dijalanin dari folder reels/, NODE_PATH = node_modules kit)
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
const here = path.resolve('overlay');
const cuts = JSON.parse(fs.readFileSync('analysis/cuts.json', 'utf8'));
const COVER = {
  'r1-enam-agen': '6 agen AI, [0 karyawan]',
  'r2-phk-80-ribu': '80 ribu kena PHK, [AI disalahin]',
  'r3-empat-kotak': 'Sebelum bikin sistem AI, [isi 4 kotak]',
  'r4-bahasa-inggris': 'Ngoding cukup [pakai bahasa biasa]',
  'r5-bukan-cv': 'Bawa solusi, [bukan CV]',
};
const b = await chromium.launch({ channel: process.env.PW_CHANNEL === 'chromium' ? undefined : 'chrome', headless: true });   // headless shell playwright gak kepasang → Chrome sistem
async function shot(params, w, h, out, transparent = true) {
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(here, 'overlay.html') + '?' + new URLSearchParams(params));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(250);
  const fit = await p.evaluate(() => { const e = document.querySelector('h1,h2'); const r = e.getBoundingClientRect(); return { top: Math.round(r.top), h: Math.round(r.height), sw: e.scrollWidth, cw: e.clientWidth }; });
  await p.screenshot({ path: out, omitBackground: transparent });
  console.log(path.basename(out), JSON.stringify(fit));
  await p.close();
}
for (const [cid, c] of Object.entries(cuts)) {
  await shot({ type: 'hook', eb: c.eb, t: c.hook, sub: c.sub }, 1440, 2560, path.join(here, `hook-${cid}.png`));
  await shot({ type: 'cover', eb: c.eb, t: COVER[cid], fs: 92 }, 1080, 1920, path.join(here, `cover-${cid}.png`), false);
}
await shot({ type: 'cta' }, 1440, 2560, path.join(here, 'cta.png'));
await b.close();
