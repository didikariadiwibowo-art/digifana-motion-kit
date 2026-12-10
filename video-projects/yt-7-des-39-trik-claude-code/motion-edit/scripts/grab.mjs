// grab.mjs <url> <regex> -> baris innerText yang cocok (+1 baris konteks)
import { chromium } from 'playwright';
const [url, re] = process.argv.slice(2);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
const r = await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await pg.waitForTimeout(3500);
console.log('status', r.status(), '|', await pg.title(), '|', pg.url());
const lines = (await pg.evaluate(() => document.body.innerText)).split('\n').map(s => s.trim()).filter(Boolean);
const R = new RegExp(re, 'i');
lines.forEach((l, i) => { if (R.test(l)) console.log(`[${i}] ${l.slice(0, 420)}`); });
await b.close();
