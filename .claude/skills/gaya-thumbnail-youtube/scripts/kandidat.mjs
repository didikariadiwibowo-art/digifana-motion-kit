#!/usr/bin/env node
// Ambil kandidat wajah buat thumbnail dari take video → grid bernomor buat Dika milih.
//
// Pakai:  node kandidat.mjs <video> <folder-thumbnail> [jumlah=24] [words.json]
//   words.json (opsional) = transkrip per kata [{w, s, e}, …] (detik). Kalau ada, frame diambil di JEDA bicara
//   (mulut cenderung tertutup, ekspresi netral) — jeda terpanjang yang tersebar rata sepanjang video.
//   Tanpa words.json: frame diambil rata dari 5 % sampai 95 % durasi.
// Hasil:  <folder>/kandidat/kNN.jpg (resolusi penuh) + kNN.txt (detik) + <folder>/grid-kandidat-wajah.jpg
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const [video, dirArg, nArg, wordsArg] = process.argv.slice(2);
if (!video || !dirArg) { console.error('pakai: node kandidat.mjs <video> <folder-thumbnail> [jumlah=24] [words.json]'); process.exit(1); }
const dir = path.resolve(dirArg);
const N = Number(nArg || 24);
const dur = Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]).toString().trim());

let ts = [];
if (wordsArg && fs.existsSync(wordsArg)) {
  let W = JSON.parse(fs.readFileSync(wordsArg, 'utf8'));
  W = (Array.isArray(W) ? W : W.words || []).map(x => ({ s: x.s ?? x.start, e: x.e ?? x.end })).filter(x => x.s != null).sort((a, b) => a.s - b.s);
  const gaps = [];
  for (let k = 1; k < W.length; k++) if (W[k].s - W[k - 1].e >= 0.3) gaps.push({ t: (W[k].s + W[k - 1].e) / 2, g: W[k].s - W[k - 1].e });
  // bagi video jadi N ruas, tiap ruas ambil jeda terpanjang
  for (let k = 0; k < N; k++) {
    const a = dur * (0.03 + 0.94 * k / N), b = dur * (0.03 + 0.94 * (k + 1) / N);
    const c = gaps.filter(x => x.t >= a && x.t < b).sort((p, q) => q.g - p.g)[0];
    ts.push(c ? c.t : (a + b) / 2);
  }
} else {
  ts = Array.from({ length: N }, (_, k) => dur * (0.05 + 0.9 * (k + 0.5) / N));
}

const kd = path.join(dir, 'kandidat');
fs.mkdirSync(kd, { recursive: true });
ts.forEach((t, k) => {
  const id = `k${String(k + 1).padStart(2, '0')}`;
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', t.toFixed(3), '-i', video, '-frames:v', '1', '-q:v', '2', path.join(kd, id + '.jpg')]);
  fs.writeFileSync(path.join(kd, id + '.txt'), t.toFixed(2));
});

const KIT = path.join(os.homedir(), 'content-lab/hyperframes-student-kit');
let pw;
for (const base of [dir, process.cwd(), KIT]) { try { pw = createRequire(path.join(base, 'x.js'))('playwright'); break; } catch { /* lanjut */ } }
const br = await pw.chromium.launch({ channel: 'chrome', args: ['--allow-file-access-from-files'] });
const pg = await br.newPage({ viewport: { width: 1640, height: 900 } });
const cells = ts.map((t, k) => {
  const id = `k${String(k + 1).padStart(2, '0')}`;
  // crop tengah-atas (area muka) biar ekspresi kebaca di grid
  return `<div style="position:relative;width:320px;height:240px;overflow:hidden;border-radius:10px;background:#000">
    <img src="${pathToFileURL(path.join(kd, id + '.jpg')).href}" style="position:absolute;width:640px;left:-160px;top:-20px">
    <b style="position:absolute;left:8px;top:8px;font:700 26px sans-serif;background:#FF991C;color:#0A0A0A;padding:2px 10px;border-radius:8px">${k + 1}</b>
    <span style="position:absolute;right:8px;bottom:6px;font:12px monospace;color:#fff;background:rgba(0,0,0,.6);padding:1px 5px">${t.toFixed(1)} dtk</span></div>`;
}).join('');
const f = path.join(kd, '_grid.html');
fs.writeFileSync(f, `<body style="margin:0;background:#0F0F0F"><div style="display:grid;grid-template-columns:repeat(5,320px);gap:8px;padding:8px">${cells}</div></body>`);
await pg.goto(pathToFileURL(f).href);
await pg.waitForTimeout(400);
await pg.screenshot({ path: path.join(dir, 'grid-kandidat-wajah.jpg'), fullPage: true });
await br.close();
console.log(path.join(dir, 'grid-kandidat-wajah.jpg'), `· ${N} kandidat`);
