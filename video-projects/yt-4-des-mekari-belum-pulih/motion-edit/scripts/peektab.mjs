// peektab.mjs <url> <out> [tabtext] : daftar elemen yang bisa diklik berisi kata kunci tab, klik tab (kalau ada), lalu fullPage + innerText
import { chromium } from 'playwright'; import fs from 'fs';
const [url, out, tab] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: process.env.PWEXE || undefined });
const pg = await (await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'id-ID' })).newPage();
const r = await pg.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); console.log('status', r && r.status());
await pg.waitForTimeout(4000);
const cands = await pg.evaluate(() => [...document.querySelectorAll('button,[role=tab],a,li,div')].filter(e => /Status|Panduan|Pemulihan|Recovery|Security|Keamanan|Update/i.test(e.innerText || '') && (e.innerText || '').length < 60)
  .map(e => `${e.tagName}.${(e.className || '').toString().slice(0, 40)} role=${e.getAttribute('role')} :: ${(e.innerText || '').replace(/\s+/g, ' ')}`).slice(0, 40));
console.log(cands.join('\n'));
if (tab) { const el = pg.getByRole('tab', { name: new RegExp(tab, 'i') }).first(); if (await el.count()) { await el.click(); console.log('klik role=tab'); } else { await pg.locator(`button:has-text("${tab}")`).first().click(); console.log('klik button'); } await pg.waitForTimeout(2000); }
fs.writeFileSync(out + '.txt', await pg.evaluate(() => document.body.innerText));
await pg.screenshot({ path: out + '.png', fullPage: true }); await b.close();
