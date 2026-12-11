// dumptext.mjs url nama -> analysis/pages/<nama>.txt (innerText halaman, read-only)
import { chromium } from 'playwright';
import fs from 'fs';
const jobs = JSON.parse(process.argv[2]);
const b = await chromium.launch({ channel: process.env.PW_CHANNEL === 'chromium' ? undefined : 'chrome' });
for (const [name, url] of jobs) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'en-US' });
  const p = await ctx.newPage();
  try { const r = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(5000);
    const t = await p.evaluate(() => document.body.innerText);
    fs.writeFileSync(`analysis/pages/${name}.txt`, url + '\n' + (await p.title()) + '\n\n' + t);
    console.log(name, r && r.status(), t.length);
  } catch (e) { console.log('!!', name, e.message.slice(0, 100)); }
  await ctx.close();
}
await b.close();
