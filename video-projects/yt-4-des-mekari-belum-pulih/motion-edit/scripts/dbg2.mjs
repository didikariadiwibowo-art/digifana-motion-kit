import { chromium } from 'playwright';
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const pg = await b.newPage();
pg.on('pageerror', e => console.log('PAGEERROR', e.message));
await pg.goto('file://' + process.argv[2]); await pg.waitForTimeout(2500);
console.log(await pg.evaluate(() => { const tl = window.__timelines['n01']; return JSON.stringify({ d: tl.duration(), kids: tl.getChildren(false, true, true).map(c => [+(c.startTime()).toFixed(3), +(c.totalDuration()).toFixed(3)]).filter(x => x[0] + x[1] > 3.37) }); }));
await b.close();
