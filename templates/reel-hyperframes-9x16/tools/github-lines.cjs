// Rect per baris teks tiap blockquote README (buat efek seleksi teks) — koordinat CSS halaman.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.HOME + '/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-x64/chrome-headless-shell' });
  const ctx = await browser.newContext({ viewport: { width: 620, height: 1200 }, deviceScaleFactor: 1, colorScheme: 'dark', locale: 'en-US' });
  const page = await ctx.newPage();
  await page.goto('https://github.com/calesthio/OpenMontage', { waitUntil: 'networkidle', timeout: 90000 });
  await page.waitForTimeout(2000);
  await page.addStyleTag({ content: '.js-header-wrapper{position:static!important}' });
  const out = await page.evaluate(() => {
    const art = document.querySelector('article.markdown-body');
    return [...art.querySelectorAll('blockquote')].slice(0, 10).map(bq => {
      const r = document.createRange(); r.selectNodeContents(bq);
      const rects = [...r.getClientRects()].filter(q => q.width > 2 && q.height > 8).map(q => ({ x: q.left + scrollX, y: q.top + scrollY, w: q.width, h: q.height }));
      // gabung rect per baris
      const lines = [];
      rects.sort((a, b) => a.y - b.y || a.x - b.x).forEach(q => { const L = lines.find(l => Math.abs(l.y - q.y) < 6); if (L) { const x1 = Math.max(L.x + L.w, q.x + q.w); L.x = Math.min(L.x, q.x); L.w = x1 - L.x; L.h = Math.max(L.h, q.h); } else lines.push({ ...q }); });
      return { text: bq.innerText.slice(0, 60), lines };
    });
  });
  fs.writeFileSync('src/gh/blockquote-lines.json', JSON.stringify(out, null, 1));
  out.forEach((b, i) => console.log(i, b.text, b.lines.length, b.lines[0] && Math.round(b.lines[0].y)));
  await browser.close();
})();
