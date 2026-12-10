# KIT — motion graphic YT 15 NOV 26 "8 kebiasaan Karpathy pakai Claude"

Video YouTube 16:9 Dika (DIGIFANA), raw `../RAW YT 1.mp4` 11:13, 3840×2160 30 fps. Saduran Nick Saraev (kredit TIDAK dicantumkan).
Gaya = **7 pola Nate Herk dari video "kantor AI" 15 OCT 26** (Dika konfirmasi), warna/font DIGIFANA. Mesin = rig 12 NOV.
Naskah: `../script.md`. Ucapan ASLI di take (otoritas, Dika banyak improvisasi): `analysis/transcript-l3.txt`.
Whisper salah dengar: "cloud" = Claude, "Karpati/Carpati" = Karpathy, "antropik" = Anthropic, "TGPT" = ChatGPT, "kodek" = Codex,
"AST-STE100/ASDST-100" = ASD-STE100, "cyberstaff" = cyber stuff, "brand mark/Ben Max" = benchmark, "popan skor" = papan skor,
"Hacker 2" = HackerTube, "EA" = AI, "trade" = Threads, "Kau sakatnya" = Kosakatanya, "pubcoding/file coding" = vibe coding.

## Wajib baca dulu
1. File ini. 2. `PLAN.md` (rencana visual tiap beat + bukti yang dipakai). 3. `scripts/beats_p0.py` = ACUAN gaya (a01, g05, w08, kartu bab).
4. `scripts/nate.py` (semua helper pola Nate, docstring lengkap). 5. `analysis/plates-catalog.md` + `analysis/sources.md` (bukti & kutipan asli).

## Cara kerja rig
- `scripts/timeline.py` → `T('id')` = (t0, t1) tiap beat. JANGAN diubah. Lihat daftar: `.venv/bin/python scripts/timeline.py`.
- Cari detik kata: `.venv/bin/python scripts/w.py 430 445` → `kata@detik`. Di kode: `at('frasa persis whisper', after)` (detik ABSOLUT).
- Satu file per agen: `scripts/beats_pN.py` (N = nomor bagianmu), ekspor `ALL = [fungsi, ...]`; tiap fungsi bikin 1 beat lalu `b.build()`.
- Build modul sendiri SAJA: `MODS=beats_pN .venv/bin/python scripts/build.py` (jalan dari folder `motion-edit/`).
- Preview grafis (G): `.venv/bin/python scripts/sheetsnap.py renders/snap/_namaku.jpg <beat-id> t1 t2 ...` (t = detik LOKAL beat).
- Preview muka (A): `.venv/bin/python scripts/facesnap.py renders/snap/_namaku.jpg <beat-id> t1 t2 ...` (overlay di atas frame raw).
- BUKA gambarnya (Read) dan periksa. Frame tunggal ukuran penuh ada di `renders/snap/<beat-id>-<t>.jpg`.
- JANGAN ubah file bersama: `core.py kit.py nate.py timeline.py build.py lib.css lib.js icons.py`. Butuh CSS baru → `b.css.append('...')`
  (awali selector dengan prefix unik beat-mu, mis. `.g16-…`). Butuh helper baru → bikin di file beats-mu sendiri.
- JANGAN render video (`render_segs.sh`) — itu tugas koordinator.

## Jenis beat
- **G (grafis penuh)**: `b = G('id', t0, t1)` dari `nate`. Latar Nate otomatis (busur amber, lantai grid jalan, haze, grain, napas 3D).
  Area grafis x 80..1840, y 56..930. **Pita y 940..1080 = caption → KOSONG.** Kalau beat sebelumnya muka (A): `b.fade_in = 0.5`;
  kalau beat sesudahnya muka: `b.fade_out = 0.5` (lihat timeline mana yang A).
- **A (muka penuh + overlay)**: `f = Face('id', t0, t1)` dari `kit`. Muka Dika di TENGAH (kira-kira x 600..1320) → JANGAN tutup muka.
  Sisi kosong: kiri x 40..560 (gorden hitam), kanan x 1360..1880 (rak). y 120..930. Boleh `f.shade('linear-gradient(...)')` tipis di sisi.
  Muka yang bersih lebih bagus daripada penuh tempelan: maks 2–3 elemen sekaligus.

## Helper (semua waktu = detik ABSOLUT dari at())
Dasar (kit): `b.el(html, x, y, w, h, cls=, t=, a='IN'|'IN3'|'POP'|'FADE'|'FLIP', o={..}, out=, i='id')`, `b.out('#a,#b', t)`,
`b.to(sel, t, {css}, d, ease)`, `b.count('#id', t, a, b, durasi, 'id'|'int'|'pct')`, `b.type('#id', t, 'teks', cps)`, `b.anim('IN3', '#a', t, {..})`,
`b.js('gsap mentah; waktu lokal = b.L(t_abs)')`, `b.wire('M.. path', t, cls=''|'dim'|'dim dash')` (G), `f.kw([...])` & `f.shade(...)` (Face).
Pola Nate (nate.py, method beat):
1. muka + kartu kaca samping → `b.glass(x, y, w, h, inner, t=, cls='dark pad'|'solid pad'|'on')`, `b.chip(teks, x, y, t=, ic='nama', cls='on'|'sm'|'bad')`, `b.tile(ic, x, y, size, t=, cls='on')`
2. kartu kaca bernomor (flip) → `b.numcards([dict(icon, label, sub, t, on, dim)], cy, w, h, gap, flip=True)`
3. hub orbit → `b.hub(center, sats, cx, cy, rx, ry)` (center dict(html|icon,label,t); sats dict(icon,label,sub,t,on,pulse,ang,cls))
4. lingkaran + garis ke pill → `b.ringmap('8', 'KEBIASAAN', [dict(text, t, on)], t)`
5. jendela browser 3D + plate ASLI → `w = b.window('nama-plate', x, y, w, h, t, url=, ry=, rx=)`; `w.focus(t, 'kalimat', z=1.6)`,
   `w.mark(t, 'kalimat')` (stabilo nyapu), `w.box(t, 'kalimat')`, `w.cam(t, cx, cy, z)`, `w.top(t)`, `w.out(t)`; `b.srcpill('situs · tanggal', x, y, t)`.
   Kalimat = kunci di `analysis/plates-catalog.md` (persis). Koordinat cam = px CSS plate.
   z=1 = plate pas selebar jendela (plate X lebarnya 600 CSS, teks x 15..585 → z>1 MOTONG pinggir teks; punch-in z 1,4–2 cuma buat nyorot
   satu kalimat sebentar, lalu balik `w.top(t)` / z 1). Jendela miring (ry ±8–12) bikin tepi bawah turun ±20 px: pil sumber taruh ≥30 px di bawah jendela, tetap < y 940.
6. tumpukan lapis isometrik → `sid = b.iso([dict(name, icon, t, sub)], cx, cy, size, gapz, lx)`; `b.iso_on(sid, k, t, n=len)`, `b.iso_back(sid, k, t, n)`
7. kursor klik + chat → `b.chat([dict(who='me'|'ai', text, t, type=True)], x, y, w, h, title, sub)`;
   `c = b.cursor(x, y, t)`, `b.move(c, t, x, y)`, `b.click(c, t, '#target')`
Lain: `b.head('teks [stabilo]', t, eyebrow='LABEL', t_title=)` judul chrome tengah; `b.bigt('teks [emas]', x, y, t, size)` teks besar kinetik;
`b.strike(x, y, w, t, rot)` coret; `b.lit('#id', t)` / `b.unlit('#id', t)` nyalain kelas on (kartu .gl / .tile / .chip); `b.pulse('#id', t)`;
`b.ilus('ILUSTRASI')` label kecil kiri bawah (wajib kalau UI/contoh karangan). Ikon: lihat `scripts/icons.py` (IC).
Kelas CSS siap: `.gl .gl.solid .gl.dark .gl.on .gl.dim .gl.pad .k .h .p .tile .tile.on .chip .chip.on .chrome .goldtxt .eyebrow .pill .lab
.am .hatch .bar>i .chk .xk .prompt .row .mono .hl .claude (kit.claude(size)) .srcp`.

## Aturan waktu & gerak
- Tiap elemen muncul PAS (atau 0,1–0,3 dtk sebelum) kata yang bersangkutan diucapkan. Jangan muncul semua di awal.
- Perubahan visual tiap ±3–5 detik (elemen baru, sorotan, hitungan, kamera jendela, ganti fase). Beat panjang = beberapa fase:
  `b.out('#id1,#id2', t)` dulu, baru fase berikut masuk.
- 0,34 dtk terakhir beat semua elemen `.x` keluar otomatis → jangan taruh animasi penting di 0,5 dtk terakhir. Frame lokal 0,05 dan (dur−0,05) bersih.
- Seek-safe: semua lewat timeline `tl`. DILARANG `tl.call`, `Math.random`, `Date.now`, CSS animation/transition, `tl.set` textContent angka.
  Kalau perlu "acak" pakai hash: `abs(sin(i*12.9898)*43758.5453) % 1`.
- Elemen 3D: kartu masuk miring (IN3), kedalaman (translateZ), objek melayang, garis tergambar, titik cahaya jalan (pulse/TRAVEL), angka menghitung.

## Gaya (wajib)
- Brand: latar Ink #0A0A0A, kaca gelap, teks putih / sekunder rgba(255,255,255,.62), aksen amber #FF991C dengan teks HITAM di atasnya.
  Amber hemat (satu fokus per layar). Unbounded (judul/angka), Inter (isi), Mono (label kecil). Merah (`.bad`, `b.strike`) cuma buat coret/salah.
- Nate: gelap, kaca, cahaya, 3D, satu ide per layar, objek besar & berani. Teks minimal 22 px (label mono 15–17 boleh), judul 46–66 px.
- Sudut frame bersih: tanpa HUD kamera (siku pojok, timecode, REC, penggaris).
- Jangan gambar orang / foto manusia. Logo Claude asli: `kit.claude(size)`.

## Bahasa & fakta
- Teks layar Bahasa Indonesia lisan rapi (kamu, gak, udah, aja) dan pakai "saya", bukan "gue". Frasa utuh yang maknanya SAMA dengan ucapan Dika.
- Angka/klaim di layar = yang ada di plate/`sources.md`. Jangan ngarang angka, tanggal, kutipan. Kalau ucapan beda sama sumber, layar ikut sumber
  (contoh: Dika bilang "6400 video", layar 6.454; Dika bilang laut "merah", sumber peta hitam-putih → jangan sebut warna di layar).
- Bukti asli > ilustrasi. Klaim soal Karpathy → tunjukin plate postingannya (pola 5) dengan stabilo PAS diucapkan + `srcpill`.
- UI/contoh karangan (isi chat, angka contoh, thumbnail palsu) WAJIB label `ILUSTRASI` / `CONTOH`. Jangan pakai IP/email/nama asli.
- Contoh bisnis: jangan klinik/kecantikan, jangan nama klien asli.

## Cek sebelum lapor selesai (tiap beat)
1. Build modulmu tanpa error. 2. Snapshot minimal 3–5 frame per beat (tiap fase) → BUKA dan periksa.
3. Gak ada teks kepotong / numpuk / keluar area; gak ada elemen di pita caption y>940; muka (A) gak ketutup.
4. Tiap elemen nempel ke kata yang benar (cek `w.py`). 5. Frame lokal 0,05 dan dur−0,05 bersih.
