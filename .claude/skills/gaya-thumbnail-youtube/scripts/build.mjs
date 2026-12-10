#!/usr/bin/env node
// Render varian thumbnail YouTube DIGIFANA dari potongan HTML.
//
// Pakai:  node build.mjs <folder-thumbnail> [nama-varian ...]
//   <folder>/varian/<nama>.html  = isi kanvas 1280×720 (anak-anak .st, boleh ada <style>); path gambar relatif ke <folder>
//   <folder>/judul.txt           = judul video (opsional, dipakai di pratinjau feed)
//   <folder>/durasi.txt          = durasi video, mis. 6:42 (opsional, badge pojok kanan bawah di pratinjau)
// Hasil:  <folder>/out/<nama>.png (2560×1440) + <nama>.jpg (1280×720, < 2 MB)
//         <folder>/out/_pilih.jpg  = semua varian bernomor, buat Dika milih
//         <folder>/out/_feed.jpg   = tiap varian di ukuran feed asli (360 beranda, 168 sidebar) + tes sipit (abu-abu + blur)
// Potongan wajah `potong/kNN.png` yang disebut di varian dibikin otomatis dari `kandidat/kNN.jpg` kalau belum ada.
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const SK = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const KIT = path.join(os.homedir(), 'content-lab/hyperframes-student-kit');
const dir = path.resolve(process.argv[2] || '.');
const only = process.argv.slice(3);
const vdir = path.join(dir, 'varian');
if (!fs.existsSync(vdir)) { console.error(`gak ada ${vdir}/ — tulis varian dulu (lihat references/arketipe-layout.md)`); process.exit(1); }

function playwright() {
  for (const base of [dir, process.cwd(), KIT]) {
    try { return createRequire(path.join(base, 'x.js'))('playwright'); } catch { /* coba berikutnya */ }
  }
  throw new Error(`playwright gak ketemu. Jalankan dari folder yang punya node_modules/playwright, atau: cd ${KIT} && npm i playwright`);
}
const { chromium } = playwright();

const names = fs.readdirSync(vdir).filter(f => f.endsWith('.html') && !f.startsWith('_')).map(f => f.slice(0, -5)).sort()
  .filter(n => !only.length || only.includes(n));
const out = path.join(dir, 'out');
const bld = path.join(dir, '_build');
fs.mkdirSync(out, { recursive: true });
fs.mkdirSync(bld, { recursive: true });

// potongan wajah otomatis
const cuts = new Set();
for (const n of names) for (const m of fs.readFileSync(path.join(vdir, n + '.html'), 'utf8').matchAll(/potong\/(k\d+)\.png/g)) cuts.add(m[1]);
for (const k of cuts) {
  const cut = path.join(dir, `potong/${k}.png`);
  const src = path.join(dir, `kandidat/${k}.jpg`);
  if (fs.existsSync(cut)) continue;
  if (!fs.existsSync(src)) { console.error(`gak ada ${src} buat dipotong`); process.exit(1); }
  fs.mkdirSync(path.dirname(cut), { recursive: true });
  console.log('potong latar', k, '…');
  execFileSync('npx', ['-y', 'hyperframes@0.8.159', 'remove-background', src, '-o', cut, '--device', 'coreml'], { cwd: KIT, stdio: 'ignore' });
}

const css = pathToFileURL(path.join(SK, 'assets/base.css')).href;
const wrap = (body, extraHead = '') => `<!doctype html><html><head><meta charset="utf-8"><base href="${pathToFileURL(dir).href}/">
<link rel="stylesheet" href="${css}">${extraHead}</head><body>${body}</body></html>`;

const br = await chromium.launch({ channel: 'chrome', args: ['--allow-file-access-from-files'] });
const pg = await br.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
async function shoot(html, file, full = false) {
  const f = path.join(bld, path.basename(file).replace(/\.\w+$/, '') + '.html');
  fs.writeFileSync(f, html);
  await pg.goto(pathToFileURL(f).href);
  await pg.evaluate(() => document.fonts.ready);
  await pg.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  await pg.waitForTimeout(200);
  const bad = await pg.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src')));
  if (bad.length) console.warn('  ⚠ gambar gagal dimuat:', bad.join(', '));
  await pg.screenshot({ path: file, fullPage: full });
}

for (const n of names) {
  const png = path.join(out, n + '.png');
  await shoot(wrap(`<div class="st">${fs.readFileSync(path.join(vdir, n + '.html'), 'utf8')}</div>`), png);
  const jpg = path.join(out, n + '.jpg');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', png, '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '2', jpg]);
  const kb = fs.statSync(jpg).size / 1024;
  console.log(n.padEnd(28), `${kb.toFixed(0)} KB`, kb > 2000 ? '⚠ > 2 MB, turunkan kualitas' : '');
}

// lembar pilih + pratinjau feed (semua varian di folder, bukan cuma yang barusan dibuild)
const all = fs.readdirSync(vdir).filter(f => f.endsWith('.html') && !f.startsWith('_')).map(f => f.slice(0, -5)).sort()
  .filter(n => fs.existsSync(path.join(out, n + '.jpg')));
const rd = f => (fs.existsSync(path.join(dir, f)) ? fs.readFileSync(path.join(dir, f), 'utf8').trim() : '');
const judul = rd('judul.txt') || 'Judul video';
const durasi = rd('durasi.txt');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const img = n => `out/${n}.jpg?${Date.now()}`;

await pg.setViewportSize({ width: 1320, height: 720 });
await shoot(wrap(`<div style="width:1320px;padding:20px;background:#0F0F0F;display:grid;grid-template-columns:640px 640px;gap:20px">${all.map((n, k) =>
  `<div style="position:relative"><img src="${img(n)}" style="width:640px;height:360px;display:block;border-radius:12px">
   <div style="display:flex;align-items:center;gap:12px;margin-top:10px"><span style="font:700 26px Unbounded;background:#FF991C;color:#0A0A0A;padding:2px 14px;border-radius:10px">${k + 1}</span>
   <span style="font:400 16px Mono;color:rgba(255,255,255,.6)">${esc(n)}</span></div></div>`).join('')}</div>`,
  '<style>html,body{width:auto;height:auto;overflow:visible;background:#0F0F0F}</style>'), path.join(out, '_pilih.jpg'), true);

const badge = w => durasi ? `<span style="position:absolute;right:${w > 200 ? 8 : 4}px;bottom:${w > 200 ? 8 : 4}px;background:rgba(0,0,0,.8);color:#fff;
  font:700 ${w > 200 ? 12 : 10}px Inter;padding:2px 4px;border-radius:4px">${durasi}</span>` : '';
const card = (n, w, gray) => `<div style="position:relative;width:${w}px;height:${Math.round(w * 9 / 16)}px;flex:none">
  <img src="${img(n)}" style="width:100%;height:100%;border-radius:${w > 200 ? 12 : 8}px;display:block;${gray ? 'filter:grayscale(1) blur(1.4px)' : ''}">${badge(w)}</div>`;
await pg.setViewportSize({ width: 1100, height: 720 });
await shoot(wrap(`<div style="width:1100px;padding:24px;background:#0F0F0F;font-family:Inter;color:#f1f1f1">
  <div style="font:400 14px Mono;color:rgba(255,255,255,.5);margin-bottom:18px">PRATINJAU FEED · kiri: beranda 360 px · tengah: saran samping 168 px · kanan: tes sipit (abu-abu + blur)</div>
  ${all.map((n, k) => `<div style="display:flex;gap:28px;align-items:flex-start;margin-bottom:26px">
    <div style="width:360px">${card(n, 360)}<div style="display:flex;gap:10px;margin-top:10px">
      <div style="width:36px;height:36px;border-radius:50%;background:#FF991C;flex:none"></div>
      <div><div style="font:700 15px/1.35 Inter">${esc(judul)}</div><div style="font:400 13px Inter;color:#aaa;margin-top:4px">DIGIFANA · ${k + 1} · ${esc(n)}</div></div></div></div>
    <div style="display:flex;gap:8px;width:330px">${card(n, 168)}<div style="font:700 13px/1.35 Inter">${esc(judul).slice(0, 60)}</div></div>
    ${card(n, 300, true)}</div>`).join('')}</div>`,
  '<style>html,body{width:auto;height:auto;overflow:visible;background:#0F0F0F}</style>'), path.join(out, '_feed.png'), true);
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', path.join(out, '_feed.png'), '-q:v', '2', path.join(out, '_feed.jpg')]);
fs.rmSync(path.join(out, '_feed.png'));
await br.close();
console.log('\n' + path.join(out, '_pilih.jpg') + '\n' + path.join(out, '_feed.jpg'));
