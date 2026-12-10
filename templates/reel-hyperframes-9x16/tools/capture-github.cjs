// Tangkap halaman repo OpenMontage (GitHub, tema gelap) buat bahan "screen record" HD.
// Output: plate PNG per potongan + JSON posisi slot <video> README (koordinat CSS).
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2];
const W = +(process.argv[3] || 620), DSF = +(process.argv[4] || 3);
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.HOME + '/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-x64/chrome-headless-shell' });
  const ctx = await browser.newContext({ viewport: { width: W, height: 1200 }, deviceScaleFactor: DSF, colorScheme: 'dark', locale: 'en-US' });
  const page = await ctx.newPage();
  await page.goto('https://github.com/calesthio/OpenMontage', { waitUntil: 'networkidle', timeout: 90000 });
  await page.waitForTimeout(2500);
  // buang banner cookie/sign-in yang nempel
  await page.addStyleTag({ content: '.js-header-wrapper{position:static!important} [data-testid="cookie-consent-banner"],.cookie-consent,.signup-prompt-bg,.flash-full{display:none!important} video{background:#000}' });
  const info = await page.evaluate(() => {
    const art = document.querySelector('article.markdown-body');
    const r = art.getBoundingClientRect();
    const vids = [...art.querySelectorAll('video')].map((v, i) => { const b = v.getBoundingClientRect(); return { i, src: v.getAttribute('src'), x: b.left + scrollX, y: b.top + scrollY, w: b.width, h: b.height }; });
    const h1 = [...art.querySelectorAll('h1,h2,blockquote')].slice(0, 30).map(e => { const b = e.getBoundingClientRect(); return { tag: e.tagName, text: e.innerText.slice(0, 80), y: b.top + scrollY, h: b.height }; });
    return { article: { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }, vids, heads: h1, pageH: document.documentElement.scrollHeight };
  });
  fs.writeFileSync(OUT + '/github-layout.json', JSON.stringify(info, null, 2));
  // potongan halaman: atas repo (header + about) dan README sampai video terakhir + 900px
  const lastV = info.vids.length ? info.vids[info.vids.length - 1] : { y: 4000, h: 0 };
  const end = Math.min(info.pageH, lastV.y + lastV.h + 900);
  const step = Math.floor(16000 / DSF) - 100;
  let n = 0;
  for (let y = 0; y < end; y += step) {
    const h = Math.min(step, end - y);
    await page.screenshot({ path: `${OUT}/gh-${String(n).padStart(2, '0')}.png`, clip: { x: 0, y, width: W, height: h }, fullPage: true });
    n++;
  }
  console.log(JSON.stringify({ slices: n, step, end, vids: info.vids.length, article: info.article }));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
