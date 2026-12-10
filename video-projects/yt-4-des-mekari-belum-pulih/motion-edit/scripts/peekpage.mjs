// peekpage.mjs <url> <out-prefix> : screenshot fullPage DPR1 + innerText
import { chromium } from 'playwright'; import fs from 'fs';
const [url, out] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: process.env.PWEXE || undefined });
const pg = await (await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'en-US' })).newPage();
const r = await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
await pg.waitForTimeout(4000);
console.log('status', r && r.status(), await pg.title());
fs.writeFileSync(out + '.txt', await pg.evaluate(() => document.body.innerText));
await pg.screenshot({ path: out + '.png', fullPage: true });
await b.close();
