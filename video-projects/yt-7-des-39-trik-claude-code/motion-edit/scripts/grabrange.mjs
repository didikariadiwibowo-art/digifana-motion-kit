import { chromium } from 'playwright';
const [url, a, b_] = process.argv.slice(2);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await pg.waitForTimeout(3500);
const lines = (await pg.evaluate(() => document.body.innerText)).split('\n').map(s => s.trim()).filter(Boolean);
lines.slice(+a, +b_).forEach((l, i) => console.log(`[${+a + i}] ${l.slice(0, 300)}`));
await b.close();
