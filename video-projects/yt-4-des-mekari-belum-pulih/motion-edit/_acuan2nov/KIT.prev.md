# KIT — motion graphic YT "6 Project AI yang Ngebosenin, tapi Dibayar Mahal" (take 2 NOV VID 1 YT)

Video YouTube 16:9 Dika (DIGIFANA), raw `../RAW YT 1.mp4` 14:40 (879,9 dtk), 3840×2160 **60 fps** (keluaran 30 fps).
Saduran video Dave Ebbelaar "6 Boring But In Demand AI Projects". Gaya = pola Nate Herk (7 pola, rig YT 15 NOV / 2 DES) warna & font DIGIFANA.
Naskah: `../script.md` (teleprompter; tanda `(Gnn …)` = ide adegan awal). Ucapan ASLI di take (otoritas, Dika improvisasi): `analysis/transcript-l3.txt`.
Dika ngomong "gue/gua" → teks layar pakai "saya". Bahasa layar = lisan rapi (kamu, gak, udah, aja).

Whisper salah dengar (frasa `at()` tetap pakai ejaan WHISPER): "cloud" = Claude, "kodek" = Codex, "N8n" = n8n, "AIOS" = AI OS,
"agent" = agen, "akutansi" = akuntansi, "nyalain datanya" = nyalin datanya, "pelangganannya status" = pelanggan nanya status, "sinkronis" = sinkron,
"dibahami" = dipahami, "cat" (bales cat) = chat, "charlote pembeli" = calon pembeli, "presentasi calon pembeli" = persentase calon pembeli,
"akannya" = angkanya, "ditanda tengani" = ditandatangani, "kebebasan janjiin" = kebablasan janjiin, "AE" = AI, "suma" = cuma,
"jika banyakkan bisnis" = di kebanyakan bisnis, "otomatis dia putus" = otomasinya putus, "Spreadsheet" (memang diucap, di antara Accurate & Jurnal).

## Wajib baca dulu
1. File ini. 2. `PLAN.md` (rencana visual tiap beat). 3. `scripts/beats_p0.py` = ACUAN gaya koordinator (kartu bab, hook).
   Acuan rig lengkap (semua pola Nate dipakai, kualitas yang Dika terima): `_acuan15nov/beats_p0.py`, `_acuan15nov/beats_p1.py`.
4. `scripts/nate.py` (semua helper, docstring). 5. `assets/lib.css` (kelas siap pakai).

## Cara kerja rig
- `scripts/timeline.py` → `T('id')` = (t0, t1) tiap beat. JANGAN diubah. Lihat daftar: `.venv/bin/python scripts/timeline.py`.
- Cari detik kata: `.venv/bin/python scripts/w.py 430 445` → `kata@detik`. Di kode: `at('frasa persis whisper', after)` (detik ABSOLUT).
- Satu file per agen: `scripts/beats_pN.py`, ekspor `ALL = [fungsi, ...]`; tiap fungsi bikin 1 beat lalu `b.build()`.
- Build modul sendiri SAJA: `MODS=beats_pN .venv/bin/python scripts/build.py` (jalan dari folder `motion-edit/`).
  Build beat tertentu: `MODS=beats_pN .venv/bin/python scripts/build.py g26-lambat`.
- Preview grafis (G): `.venv/bin/python scripts/sheetsnap.py renders/snap/_namaku.jpg <beat-id> t1 t2 ...` (t = detik LOKAL beat).
- Preview muka (A): `.venv/bin/python scripts/facesnap.py renders/snap/_namaku.jpg <beat-id> t1 t2 ...` (overlay di atas frame raw).
- BUKA gambarnya (Read) dan periksa. Frame tunggal ukuran penuh ada di `renders/snap/<beat-id>-<t>.jpg`.
- JANGAN ubah file bersama: `core.py kit.py nate.py timeline.py build.py lib.css lib.js icons.py beats_p0.py`. Butuh CSS baru →
  `b.css.append('...')` (awali selector dengan prefix unik beat-mu, mis. `.g26-…`). Butuh helper baru → bikin di file beats-mu sendiri.
  Id elemen manual (`i='...'`) WAJIB berawalan id beat-mu yang unik (mis. `g26x1`), jangan bentrok sama id caption/beat lain.
- JANGAN render video (`render_segs.sh`) — itu tugas koordinator. Jangan sentuh `assets/media/clips`, `rec/`, `plates/`.

## Jenis beat
- **G (grafis penuh)**: `b = G('id', t0, t1)` dari `nate`. Latar Nate otomatis (busur amber, lantai grid, haze, grain, napas 3D).
  Area grafis x 80..1840, y 40..930. **Pita y 940..1080 = caption → KOSONG.** Kalau beat sebelumnya muka (A): `b.fade_in = 0.5`;
  kalau beat sesudahnya muka: `b.fade_out = 0.5` (lihat timeline mana yang A).
- **A (muka penuh + overlay)**: `f = Face('id', t0, t1)` dari `kit`. Kamera diam sepanjang take. Muka Dika di TENGAH (muka x ±750..1190, bahu x ±450..1440,
  mic hitam di dada x ±820..1040) → JANGAN tutup. Sisi kosong: **kiri x 40..440** (gorden hitam + gitar, pakai kartu kaca `solid`/`dark`),
  **kanan x 1460..1880** (tembok bata hitam + gantungan baju; y 110..600 paling bersih). y 110..930.
  Boleh `f.shade('linear-gradient(90deg,rgba(6,6,6,.75) 0%,rgba(6,6,6,0) 26%)')` tipis di sisi. Maks 2–3 elemen sekaligus; muka bersih > penuh tempelan.

## Helper (semua waktu = detik ABSOLUT dari at())
Dasar (kit): `b.el(html, x, y, w, h, cls=, t=, a='IN'|'IN3'|'POP'|'FADE', o={..}, out=, i='id')`, `b.out('#a,#b', t)`, `b.to(sel, t, {css}, d, ease)`,
`b.count('#id', t, a, b, durasi, 'id'|'int'|'pct')` (format 'id' = titik ribuan Indonesia), `b.type('#id', t, 'teks', cps)`,
`b.js('gsap mentah; waktu lokal = b.L(t_abs)')`, `b.wire('M.. path', t, cls=''|'dim'|'dim dash')` (G), `f.kw([...])` & `f.shade(...)` (Face).
Pola Nate (nate.py): `b.glass` · `b.chip(teks, x, y, t=, ic=, cls='on'|'sm'|'bad')` · `b.tile` · `b.numcards` · `b.hub` · `b.ringmap` · `b.window` ·
`b.iso`/`iso_on`/`iso_back` · `b.chat` · `b.cursor`/`move`/`click` · `b.head('teks [stabilo]', t, eyebrow=)` · `b.bigt('teks [emas]', x, y, t, size)` ·
`b.strike(x, y, w, t, rot)` · `b.lit('#id', t)`/`b.unlit` · `b.pulse` · `b.ilus('ILUSTRASI')` · `b.srcpill` · `sfx(b, t, file, delta)`.
SFX: `assets/sfx/` (whoosh-short, pop, click-soft, impact-bass, chime) — dipanggil otomatis oleh helper; tambahan manual hemat.
Ikon (`scripts/icons.py`): alert app ban bell book bot box brain calendar car chat check clock cloud code coin comment compass crown cursor dash db
design download eye file filter flag folder gauge gift github globe graph hand heart help image insta kbd key laptop layers link list lock mail map meet
mic pdf pen phone pin plane play plug pulse question refresh rocket rule scale search send server shield sliders slides smile spark sparkles speed star
sun tag target term thumb trash trophy type undo user users video wa web wrench x zap. Kelas CSS siap: lihat `assets/lib.css`.

## Aturan waktu & gerak
- Tiap elemen muncul PAS (atau 0,1–0,3 dtk sebelum) kata yang bersangkutan diucapkan. Jangan muncul semua di awal.
- Perubahan visual tiap ±3–5 detik (elemen baru, sorotan, hitungan, kamera, ganti fase). Beat panjang = beberapa fase:
  `b.out('#id1,#id2', t)` dulu, baru fase berikut masuk.
- 0,34 dtk terakhir beat semua elemen `.x` keluar otomatis → jangan taruh animasi penting di 0,5 dtk terakhir. Frame lokal 0,05 dan (dur−0,05) bersih.
- Seek-safe: semua lewat timeline `tl`. DILARANG `tl.call`, `Math.random`, `Date.now`, CSS animation/transition, `tl.set` textContent angka,
  `tl.set` di detik 0 buat state awal (pakai `gsap.set` atau `immediateRender`). Kalau perlu "acak" pakai hash.
- Elemen 3D: kartu masuk miring (IN3), kedalaman (translateZ), objek melayang, garis tergambar, titik cahaya jalan (pulse/TRAVEL), angka menghitung.

## Gaya (wajib)
- Brand: latar Ink #0A0A0A, kaca gelap, teks putih / sekunder rgba(255,255,255,.62), aksen kuning keemasan #FF991C dengan teks HITAM di atasnya.
  Aksen hemat (satu fokus per layar). Unbounded (judul/angka), Inter (isi), Mono (label kecil). Merah (`.bad`, `b.strike`) cuma buat coret/salah/masalah.
- Nate: gelap, kaca, cahaya, 3D, satu ide per layar, objek besar & berani. Teks minimal 22 px (label mono 15–17 boleh), judul 44–66 px.
- Sudut frame bersih: tanpa HUD kamera (siku pojok, timecode, REC, penggaris).
- Jangan gambar orang / foto manusia. Orang = ikon `user`/`users` atau inisial (A, B, C, "Admin 1").
- Logo merek (WhatsApp, Excel, Instagram, Shopee, Tokopedia, Accurate, Jurnal, Zapier, Make, n8n, Telegram, Google, Microsoft): JANGAN digambar ulang —
  tulis namanya (teks) + ikon generik (`wa`/`chat`, `graph`, `insta`, `box`, `book`, `zap`, `send`, `globe`, `key`). Logo Claude asli boleh: `kit.claude(size)`.

## Bahasa & fakta
- Teks layar Bahasa Indonesia lisan rapi, pakai "saya". Frasa utuh yang maknanya SAMA dengan ucapan Dika (bukan slogan padat yang beda arti).
  Istilah dijelasin pas pertama muncul (agen CS, knowledge base, backend, CRM, database, webhook, lead magnet, conversion rate, XML, API, full stack).
- Video ini hampir semuanya ILUSTRASI cara kerja (bukan data riset). UI/contoh karangan (chat pesanan, dashboard, kalender, CRM, email, alur)
  WAJIB label `ILUSTRASI` / `DATA CONTOH` (`b.ilus(...)`). Jangan pakai nama/email/nomor asli. Contoh bisnis: toko online, kelas online, distributor,
  kedai kopi, toko bangunan — JANGAN klinik/kecantikan/kesehatan sebagai contoh bisnis (kecuali kata "kesehatan" yang memang diucap di bagian regulasi).
- Angka di layar = angka yang diucap/di naskah (1.000 pendaftar, 20 → 25, Rp5 juta, Rp25 juta/bulan, Rp300 juta/tahun, 7–8 langkah, 2 jam, 5 fitur).
  Jangan ngarang statistik, tanggal, kutipan, nama perusahaan.
- Mata uang Rupiah ditulis `Rp5 juta`, `Rp25 juta`. Pemisah ribuan titik (1.000).

## Cek sebelum lapor selesai (tiap beat)
1. Build modulmu tanpa error. 2. Snapshot minimal 3–5 frame per beat (tiap fase) → BUKA dan periksa.
3. Gak ada teks kepotong / numpuk / keluar area; gak ada elemen di pita caption y>940; muka (A) gak ketutup.
4. Tiap elemen nempel ke kata yang benar (cek `w.py`). 5. Frame lokal 0,05 dan dur−0,05 bersih. 6. Label ILUSTRASI ada di adegan karangan.
