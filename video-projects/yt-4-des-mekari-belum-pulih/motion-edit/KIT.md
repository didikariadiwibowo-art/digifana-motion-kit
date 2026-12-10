# KIT — motion graphic YT "Kenapa Mekari Belum Pulih Juga?" (take 4 DES VID 1)

Video YouTube 16:9 Dika (DIGIFANA), raw `../RAW YT 1.mp4` 6:42 (402,4 dtk), 3840×2160 (keluaran 30 fps). Kronologi insiden siber Mekari
24 Nov → 3 Des 2026 + langkah buat pengguna + 2 pelajaran bisnis. Naskah: `../script.md` (tanda `(Gnn …)` = ide adegan awal).
Ucapan ASLI di take (otoritas, Dika improvisasi): `analysis/beat-words.md` (kata@detik per beat) dan `analysis/transcript-l3.txt`.
Dika ngomong "gue/gua" → teks layar pakai "saya". Bahasa layar = lisan rapi (kamu, gak, udah, aja).

**GAYA = skill gaya-edit-premium (3 reel referensi, 3 Des 2026)** diterjemahin ke 16:9: kata kunci RAKSASA yang masuk huruf per huruf,
dua ukuran teks (raksasa + kata penghubung kecil), di beat muka kata raksasa DI BELAKANG kepala Dika (matte), masuk blur→tajam + overshoot,
transisi potong keras + kilat/glitch (BUKAN crossfade), latar tirai krom gelap, satu aksen kuning keemasan. Baca dulu:
`~/.claude/skills/gaya-edit-premium/references/komponen.md` (K00–K19) — cukup bagian K01, K02, K06, K11, K12, K16–K19.

Whisper salah dengar (frasa `at()` WAJIB pakai ejaan WHISPER, teks layar pakai ejaan benar):
"cat" = chat · "kontak" = Qontak · "Sain" = Sign · "flag" = Flex · "Makari/Macari/Mekarim" = Mekari · "Swadiswa" = Suwandi Soh ·
"pencarian gaji" = pencairan gaji · "jadwal sayatnya" = jadwal cairnya · "penelayan" = layanan · "change browser"/"chancel"/"Browseware" = cache browser ·
"Direktural General Pajak" = Direktorat Jenderal Pajak · "marketing place" = marketplace · "pembukaan" (g45) = pembukuan ·
"Badan Cyber" = Badan Siber · "X dan T" = X dan Threads · "cyber" = siber (teks layar pakai "siber") · "independent" = independen.

## Wajib baca dulu
1. File ini. 2. `PLAN.md` (rencana visual tiap beat + benang merah). 3. `scripts/gaya.py` (komponen gaya premium, docstring tiap fungsi).
4. `scripts/beats_p0.py` = ACUAN koordinator (pola pakai komponen). 5. `scripts/nate.py` (helper lama: window/plate, chip, glass, tile, head, bigt,
srcpill, cursor). 6. `assets/lib.css` (kelas siap pakai; bagian akhir = kelas gaya: `.gnt .t3 .cmt .l3 .aptile .dtr .orb .pxg .htn .stk .blk .stp`).

## Cara kerja rig
- `scripts/timeline.py` → `T('id')` = (t0, t1). JANGAN diubah. Daftar beat: `.venv/bin/python scripts/timeline.py`.
- Detik kata: `analysis/beat-words.md` atau `.venv/bin/python scripts/w.py 430 445`. Di kode: `at('frasa persis whisper', after)` (detik ABSOLUT,
  `after` = detik sebelum frasa biar gak nyangkut kemunculan lebih awal). `at(..., end=True)` = detik akhir frasa.
- Satu file per agen: `scripts/beats_pN.py`, ekspor `ALL = [fungsi, ...]`; tiap fungsi bikin 1 beat lalu `b.build()`. Baris pertama import:
  `from core import at` · `from kit import Face, esc` · `from nate import G, sfx` · `from timeline import T` · `from icons import icon` · `import gaya  # noqa`.
- Build modul sendiri: `MODS=beats_pN .venv/bin/python scripts/build.py` (dari folder `motion-edit/`). Beat tertentu: `... build.py g21-malware`.
- Preview G: `.venv/bin/python scripts/sheetsnap.py renders/snap/_pN-xxx.jpg <beat-id> t1 t2 ...` (t = detik LOKAL beat).
- Preview A: `.venv/bin/python scripts/facesnap.py renders/snap/_pN-xxx.jpg <beat-id> t1 t2 ...` → sudah komposit LENGKAP:
  raw → lapis belakang (kelas `Lm`) → badan Dika (matte) → lapis depan. Jadi kata di belakang kepala kelihatan persis kayak hasil akhir.
- BUKA gambarnya (Read) dan periksa. Frame tunggal ukuran penuh: `renders/snap/<beat-id>-<t>.jpg/png`.
- JANGAN ubah file bersama: `core.py kit.py nate.py gaya.py timeline.py build.py render_*.py lib.css lib.js icons.py beats_p0.py`. CSS baru →
  `b.css.append('...')` dengan prefix unik beat-mu (mis. `.g21-…`). Helper baru → di file beats-mu. Id manual (`i='...'`) WAJIB berawalan id beat
  (mis. `g21x1`). JANGAN render video (`render_segs.sh` / `render_final.py`) — tugas koordinator. Jangan sentuh `plates/`, `assets/matte/`.

## Jenis beat
- **G (grafis penuh)**: `b = G('id', t0, t1)`. Latar tirai krom K00 otomatis (lipatan gelap + kilau jalan + glow lantai kuning keemasan + vignette + grain).
  Area grafis x 80..1840, y 40..920. **Pita y 930..1080 = caption → KOSONG.**
- **A (muka penuh + overlay)**: `f = Face('id', t0, t1)`. Kamera diam. Siluet Dika (matte, termasuk kursi): badan x 510..1480, kepala+sandaran kursi
  x 730..1200 di y 80..560, rambut paling atas y≈80, muka x≈800..1120 y 110..470, mic hitam di dada x 820..1040 y 560..930. Sisi kosong: kiri x 40..500
  (gorden hitam + lampu kuning), kanan x 1500..1880 (tembok bata + rak). Kamar terang & ramai → pakai `f.lm_shade(...)` biar teks kebaca.
  **Kata raksasa di beat A otomatis DI BELAKANG Dika** (kelas `Lm`). Taruh di pita atas y 40..340 dan atur supaya kepala cuma nutup CELAH antar kata
  atau ujung 1 huruf (contoh lolos: "ADMIN" x 80..760 + "HR" mulai x 1180). Jangan sampai kepala nutup tengah kata ("ADM▮▮HR" = gagal).
  Elemen lain (blok, pil, kartu kecil) = lapis DEPAN, taruh di sisi kosong, jangan tutup muka/mulut. Maks 2–3 elemen sekaligus.
  Panggil `f.punch()` di awal tiap beat A (zoom kecil 1,035→1 = efek potong kamera).

## Pelajaran dari beats_p0 (4 Des) — WAJIB, ini kesalahan yang udah kejadian
1. **`at('frasa', t0)` SELALU pakai `after=t0`.** Tanpa `after`, `at()` ngambil kemunculan PERTAMA di seluruh video (contoh: "gaji karyawan"
   nyangkut ke g02 detik 8,6 padahal g06 mulai 26,6 → label nongol di detik pertama). Build sekarang nulis `⚠ <beat>: waktu … di luar beat`
   ke stderr — peringatan itu = BUG, harus 0 sebelum lapor.
2. **Kata raksasa di beat A: ukur kepala dulu**: `.venv/bin/python scripts/headbox.py <A-id> [t_lokal…]` → puncak kepala (y±80–90) dan rentang x
   badan per baris y (umumnya x±740–1190). Dua kata: `split_giant()` dengan `gap=(735, 1205)`, size ≤170 (ADMIN 5 huruf muat di 690 px pada 168).
   Satu kata panjang (≥8 huruf): taruh DI ATAS kepala `y≈-6, size≤126, w=1800, align='center'` → kepala cuma nyentuh kaki huruf. Unbounded 700
   lebar ±0,8 em/huruf → hitung dulu: lebar ≈ jumlah_huruf × 0,8 × size; harus muat di area kosongnya.
3. **Kata kunci yang diucap di ujung beat**: masuknya `letters=False` (utuh, tajam ±0,3 dtk) dan mulai dari kata sebelumnya (mis. "yaitu"),
   lalu `b.auto_out = False` / `f.auto_out = False` → potong keras pas kata masih penuh. Auto-out (dur−0,34) motong momen puncak.
4. **Momen puncak di 0,6 dtk terakhir beat** (stamp GAGAL, angka final): matikan auto-out beat itu; kalau sesudahnya beat A, `flash_out()` yang nutup.
5. **Nama kelas CSS jangan generik** (`.bar`, `.card`, `.row`, `.box`, `.tag`, `.chip`, `.pill`, `.lbl` dll. udah ada di lib.css dan bisa bentrok).
   Pakai prefix beat (`.g21-bar`). Selektor anak pakai `>` kalau ada span bersarang.
6. **Jangan ada jeda kosong >1,5 dtk** di beat G: kalau narasi masih "pengantar", munculin kerangka dulu (slot kosong putus-putus, kartu mini,
   garis penyambung) lalu isi pas katanya diucap. Contoh di beats_p0: `proses()` (bar proses macet→gagal), `admin_mini()` (kartu callback),
   slot `.slt` di g06, garis `DRAW` di g05.
7. **Badge/angka hitung** jangan tampil "0" sebelum momennya: sembunyikan (`gsap.set opacity 0`) lalu munculin pas hitungan mulai.
8. Orb (`b.orb`) sekarang hilang sendiri 0,3 dtk setelah klik; target orb = TENGAH tombol (hitung dari tinggi header 96 + padding + baris).
9. Cap (`stamp`) jangan nutup header/badge kartu; taruh di atas isi kartu (daftar pesan/baris) atau di sudut kanan atas kartu.

## Komponen gaya premium (gaya.py) — semua waktu = detik ABSOLUT
- `b.giant('TEKS', x, y, t, size=230, cls='goldtxt'|'chrome', letters=True, small='kata kecil', small_t=, out=t_keluar, behind=None, w=, align=)`
  K06/K18. Unbounded 700 raksasa, masuk huruf-per-huruf (letters=True) atau utuh blur→tajam (letters=False). Ukuran wajar: G 160–260, A 150–220.
  Kapital buat kata kunci pendek (1–2 kata, ≤ 12 huruf per baris). `small` = penghubung kecil Inter 700 di atasnya (huruf kecil, mis. "ternyata").
  Satu kata raksasa per adegan, aksen `goldtxt` cuma buat kata paling penting; lainnya `chrome`.
- `f.lm_shade(t, out=None, kind='top'|'full'|'left'|'right', strength=.62)` peredup kamar di BELAKANG Dika (Dika tetap terang). Pakai bareng giant di A.
- `b.title3('kecil', 'BESAR', 'miring?', t, t2=, t3=, y=250, size=210, cls='chrome')` K02 judul 3 font (kecil → raksasa → Inter italic).
- `b.comment('Nama', 'teks komentar', x, y, t, meta='baru saja', ic='user', w=, out=, light=False)` K01 pil notif/komentar (karangan → `b.ilus()`).
- `b.lower3('Nama', 'Jabatan', x, y, t, w=560, arrow='left'|'up', out=)` K07 kaca + panah tangan.
- `b.apptile('Nama', x, y, t, size=150, ic='app', sub='', cls='on'|'bad'|'dim', out=, a='POP')` K11 ubin aplikasi: ikon GENERIK + NAMA teks.
  Ubin bisa di-`b.lit('#id', t, 'bad'|'on'|'dim')`.
- `b.daytrack(t, cur='25', prev='24', x=160, y=700, w=1600, label=True, out=)` K12 rel kronologi 24 Nov → 3 Des (10 hari), playhead geser
  dari prev ke cur, label kejadian muncul. **BENANG MERAH** — tanggal pakai string: '24','25','26','27','28','29','30','1','2','3'.
- `b.blok('teks', x, y, t, size=34, out=)` K19 blok kuning keemasan geser dari kiri, teks HITAM. Buat frasa pendek penting.
- `b.stamp('DITUTUP', x, y, t, rot=-8, cls='bad'|'on', size=40, out=)` cap stempel jatuh.
- `b.orb(x0, y0, x1, y1, t, d=.6, click=True)` K14 titik cahaya terbang + riak klik (ganti kursor tangan).
- `b.pixels(x, y, t, d=1.2, n=4, spread=150)` / `b.halftone(x, y, t, r=420)` K16 — buat "malware", "data", "serangan".
- `b.glitch(t)` K17c glitch negatif 5 frame (RGB split → overexpose → negatif → blur, dikerjain FFmpeg) — buat momen siber/kaget. HEMAT (maks ±8 se-video).
- `b.streak(t)` K17a pita cahaya nyapu diagonal 0,3 dtk. `b.flash_out()` (G) layar memutih/kuning di 0,22 dtk terakhir → potong ke beat berikut.
- `f.silhouette(t, times=2)` K13 (A) badan Dika jadi siluet putih 1 frame. HEMAT (maks 3 se-video, momen paling dramatis).
- `f.punch()` (A) zoom potong kamera di awal beat.

Helper lama (nate.py/kit.py) tetap boleh: `b.el(html, x, y, w, h, cls=, t=, a='IN'|'IN3'|'POP'|'FADE', o={..}, out=, i=)`, `b.out('#a,#b', t)`,
`b.to(sel, t, {css}, d, ease)`, `b.count('#id', t, a, b, d, 'id'|'int')`, `b.type('#id', t, 'teks', cps)`, `b.glass(...)`, `b.chip(teks, x, y, t=, ic=, cls=)`,
`b.tile(...)`, `b.head('teks [stabilo]', t, eyebrow=)`, `b.bigt('teks [emas]', x, y, t, size)`, `b.strike(x, y, w, t)`, `b.lit/unlit/pulse`,
`b.ilus('ILUSTRASI')`, `b.srcpill('teks sumber', x, y, t)`, `b.cursor/move/click`, `sfx(b, t, 'file', delta)`, `b.js('gsap mentah; F(b.L(t))')`.

**Plate sumber (screenshot asli)**: `w = b.window('pl-…', x, y, w, h, t, view=(cx, cy, zoom), ry=-8, rx=3)` → jendela browser 3D.
`w.focus(t, 'teks mark', z=1.8)` kamera ke teks · `w.mark(t, 'teks mark')` stabilo kuning keemasan di teks · `w.box(t, 'teks mark')` kotak ·
`w.rbox(t, x, y, w, h)` kotak bebas (px CSS plate) · `w.out(t)`. Mark tersedia = kunci `marks` di `plates/<nama>.json`. Plate 1920×1080 CSS
(isi halaman cuma kolom tengah x≈600..1300 → pakai `view=(950, 540, 1.7)` atau `focus`). Tiap plate WAJIB + `b.srcpill('mekari.com/announcement · 3 Des 2026', x, y, t)`.

| plate | isi | mark |
|---|---|---|
| pl-st-head | header status "Pemulihan sedang berlangsung · Terakhir diperbarui 3 Desember 2026, 16.30 WIB" | `Pemulihan sedang berlangsung`, `3 Desember 2026, 16.30 WIB` |
| pl-st-talenta | kartu status Talenta (Beroperasi Terbatas, payroll 08.00–16.00) | `Mekari Talenta sudah dapat diakses kembali`, `Beroperasi Terbatas##2`, `Payroll Disbursement aktif setiap hari pukul 08.00–16.00 WIB` |
| pl-st-qontak | kartu Qontak | `Mekari Qontak sudah dapat digunakan kembali secara bertahap`, `Chatbot & AI Agent, CRM, dan broadcast`, `sementara beberapa fitur masih dalam proses pemulihan##2` |
| pl-st-klikpajak | kartu Klikpajak (Dalam Proses Pemulihan, integrasi DJP) | `Mekari Klikpajak kembali dalam proses pemulihan`, `Dalam Proses Pemulihan##2`, `Direktorat Jenderal Pajak (DJP)` |
| pl-st-reset | "silakan clear cache browser dan lakukan reset password" | `clear cache browser dan lakukan reset password` |
| pl-st-cek | imbauan: periksa data & transaksi, hindari pengulangan transaksi | `Periksa kembali data dan transaksi Anda.`, `Hindari pengulangan transaksi atau pembayaran tanpa konfirmasi.` |
| pl-st-otp | "Waspada penipuan! … Jangan bagikan kode OTP kepada siapapun." | `Waspada penipuan!`, `Jangan bagikan kode OTP kepada siapapun.` |
| pl-pk-penipuan | tab Panduan Keamanan: Mekari gak pernah minta data; jangan bagikan kata sandi, OTP, data payroll, rekening | `Pihak Mekari tidak pernah memberikan atau meminta data Anda`, `kata sandi, kode OTP, data payroll, dan informasi rekening` |
| pl-ceo-30 | surat CEO 30 Nov: tahap pemulihan bertahap (Talenta, Qontak, Sign, Jurnal, POS) | `Kami telah memasuki tahap pemulihan layanan secara bertahap`, `Mekari Talenta, Mekari Qontak, Mekari Sign, Mekari Jurnal, dan Mekari POS`, `25 November 2026` |
| pl-ceo-infra | surat CEO: infrastruktur baru, pakar keamanan siber independen, ahli forensik digital | `infrastruktur baru`, `pakar keamanan siber independen`, `ahli forensik digital` |
| pl-ceo-maaf | surat CEO: "saya kembali menyampaikan permohonan maaf" | `permohonan maaf atas gangguan dan kendala yang Anda alami` |
| pl-antara | ANTARA 29 Nov: BSSN terima laporan lewat email Jumat 27 Nov | `yang disampaikan melalui email pada Jumat, 27 November 2026`, `BSSN telah menerima surat pemberitahuan dan pelaporan insiden keamanan siber` |
| pl-cnbc3 | CNBC 3 Des: laporan lanjutan setelah investigasi forensik selesai | `setelah proses pemulihan layanan dan investigasi forensik selesai dilaksanakan` |
| pl-cnbc28 | CNBC 28 Nov: kerja sama ahli keamanan siber independen | `bekerja sama dengan ahli keamanan siber independen untuk memvalidasi penguatan keamanan sistem`, `pemulihan akan berlangsung secara bertahap dengan mengutamakan keamanan sistem` |
| pl-mt | halaman "We'll be right back" mekari account (900×1800 CSS, tanpa mark) | — (pakai `rbox`) |
| app-talenta/-qontak/-jurnal/-sign/-flex | kartu produk asli dari situs Mekari (231×271 CSS, logo produk ASLI) | — tampilkan pakai `<img src="assets/media/plates/app-xxx.png">` di `b.el(...)` (+ `b.media.append('plates/app-xxx.png')`) |

Sumber yang GAK bisa di-screenshot (situs nolak browser otomatis, JANGAN diakalin): email 24 Nov, surat CEO 25 Nov, unggahan Instagram 25 Nov,
update malware 26 Nov. Klaim itu pakai `b.srcpill(...)` teks saja: "Inilah.com · 26 Nov 2026" (email 24 Nov, malware, sistem dimatiin),
"Inilah.com & Katadata · 26 Nov 2026" (surat CEO 25 Nov, pihak ketiga, Instagram, lima aplikasi). UI tiruan (email, notifikasi, komentar) = `b.ilus()`.

## Aturan waktu & gerak
- Tiap elemen muncul PAS (atau 0,1–0,25 dtk sebelum) katanya diucap. Elemen baru tiap 0,3–0,7 dtk di momen padat; adegan/fase baru tiap ±2–4 dtk.
  Beat panjang = beberapa fase: `b.out(...)` / `out=` dulu, baru fase berikut masuk.
- Masuk: blur→tajam + overshoot (helper gaya udah). Keluar: `out=` (zoom-out + blur) — jangan biarin semua numpuk sampai akhir.
- 0,34 dtk terakhir semua `.x` keluar otomatis → jangan taruh animasi penting di 0,5 dtk terakhir. Frame lokal 0,05 dan (dur−0,05) bersih.
- **Transisi = potong keras.** Tiap beat G yang SESUDAHNYA beat A: `b.flash_out()` (atau `b.glitch(t1-0.17)` kalau momen siber).
  Beat A otomatis `f.punch()`. Antar G→G: boleh `b.streak(t0+0.05)` atau langsung isi. Jangan bikin fade/crossfade.
- Seek-safe: DILARANG `tl.call`, `Math.random`, `Date.now`, CSS animation/transition, `tl.set` di detik 0 buat state awal (pakai `gsap.set` /
  immediateRender). "Acak" pakai hash/seed.
- SFX: helper gaya udah pasang SFX sendiri (kata-hentak, tik-ui, tink-kaca, glitch-negatif, dst.). Tambahan manual hemat lewat `sfx(b, t, 'file', delta)`;
  file di `assets/sfx/`: whoosh-udara/naik/turun, boom, riser-kilau, pop-tinggi, tik-lembut, tik-ganda, ketik-rentetan, ketik-satu, beep-ui, piksel-blip.
  SFX besar (boom, riser) maks 1 per ±20 dtk. Delta: UI kecil −12..−15, kata −4..−7, besar −6.

## Gaya (wajib)
- Brand: latar #0A0A0A, kaca gelap, teks putih / sekunder rgba(255,255,255,.62), aksen kuning keemasan #FF991C (teks di atasnya HITAM). Satu aksen
  per layar. Unbounded (judul/angka), Inter (isi; Inter italic buat kalimat miring K02), JetBrains Mono (label kecil). Merah (`bad`) cuma buat
  gagal/ditutup/bahaya. Teks minimal 24 px (label mono 15–18 boleh).
- Sudut frame bersih (tanpa HUD kamera, timecode, REC, siku pojok). Jangan gambar orang / foto manusia (orang = ikon `user`/`users` atau "Admin HR").
- Logo merek JANGAN digambar ulang (Mekari, WhatsApp, Instagram, X, Threads, DJP, BSSN): tulis namanya + ikon generik. Logo produk Mekari HANYA
  lewat screenshot asli (`app-*.png`, plate).

## Bahasa, nada & fakta
- Nada EMPATI: Mekari = korban serangan, bukan pelaku. DILARANG teks layar "diretas", "dibobol", "lalai", "hacker", "bocor!" (sebagai klaim),
  "parah", ejekan. Pakai: "serangan siber", "insiden", "pemulihan", "belum diumumkan", "belum dijawab". Data bocor = PERTANYAAN yang belum dijawab.
- Teks layar Bahasa Indonesia lisan rapi, pakai "saya". Frasa utuh yang maknanya SAMA dengan ucapan Dika. Istilah dijelasin pas pertama muncul
  (malware, pihak ketiga, infrastruktur baru, BSSN, forensik digital, cache, OTP).
- Angka & tanggal persis yang diucap/di sumber: 24, 25, 26, 27, 30 Nov; 3 Des 16.30 WIB; jam 9 pagi; lima aplikasi; 3 alasan; 3 pertanyaan; 3 langkah;
  2 pelajaran; 3 hari. Jangan ngarang statistik, jumlah korban, nama pihak ketiga, jenis malware, kutipan.
- Nama produk: Talenta, Qontak, Jurnal, Sign, Flex, Klikpajak (boleh "Mekari Talenta" dst.). CEO: Suwandi Soh. BSSN = Badan Siber dan Sandi Negara.

## Cek sebelum lapor selesai (tiap beat)
1. Build modulmu tanpa error. 2. Snapshot 3–6 frame per beat (tiap fase) → BUKA dan periksa.
3. Gak ada teks kepotong/numpuk/keluar area; gak ada elemen di pita caption y>930; muka (A) gak ketutup; kata raksasa A kebaca walau di belakang kepala.
4. Tiap elemen nempel ke kata yang benar. 5. Frame lokal 0,05 dan dur−0,05 bersih. 6. Label ILUSTRASI di adegan karangan, SUMBER di klaim fakta.
