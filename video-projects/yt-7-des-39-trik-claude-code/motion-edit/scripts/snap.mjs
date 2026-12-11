// snap.mjs <compId> t1 t2 ...  -> renders/snap/<comp>-<t>.jpg (1920x1080) ; t = detik LOKAL beat. Tanpa video (frame video = poster hitam).
import { chromium } from 'playwright';
import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url';
const P = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [comp, ...ts] = process.argv.slice(2);
const out = path.join(P, 'renders/snap'); fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ channel: process.env.PW_CHANNEL === 'chromium' ? undefined : 'chrome', args: ['--allow-file-access-from-files', '--disable-web-security'] });
const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
pg.on('pageerror', e => console.log('PAGEERROR', e.message));
pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await pg.goto('file://' + path.join(P, 'comps', comp, 'index.html'));
await pg.addStyleTag({ content: 'html,body{width:1920px!important;height:1080px!important}#stage{transform:scale(1)!important}' });
for (let k = 0; k < 100; k++) { if (await pg.evaluate((c) => !!(window.__timelines && window.__timelines[c]), comp)) break; await pg.waitForTimeout(100); }
const dur = await pg.evaluate((c) => window.__timelines[c].duration(), comp);
const list = ts.length ? ts.map(Number) : [0.2, 0.5, 0.85].map(k => +(dur * k).toFixed(2));
for (const t of list) {
  await pg.evaluate(async ([c, t]) => { const tl = window.__timelines[c]; tl.time(t, false);
    for (const v of document.querySelectorAll('video')) { try { v.currentTime = (parseFloat(v.dataset.mediaStart || 0)) + t; await new Promise(r => { v.onseeked = r; setTimeout(r, 1500); }); } catch (e) {} } }, [comp, t]);
  await pg.waitForTimeout(60);
  const png = !!process.env.PNG;
  const f = path.join(out, `${comp}-${String(t).replace('.', '_')}.${png ? 'png' : 'jpg'}`);
  if (png) await pg.screenshot({ path: f, type: 'png', omitBackground: true }); else await pg.screenshot({ path: f, type: 'jpeg', quality: 88 });
  console.log(f);
}
console.log('dur', dur);
await b.close();
