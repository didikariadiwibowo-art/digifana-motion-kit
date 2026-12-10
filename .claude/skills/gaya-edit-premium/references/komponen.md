# Katalog komponen gaya edit premium (K00–K19)

Kode komponen ini dipakai di naskah (peta naskah → komponen) dan di rig HyperFrames. Frame acuan tiap komponen:
folder bahan bedah milik Dika (gak ikut repo ini, karena isinya potongan video orang lain).

Ukuran ditulis untuk kanvas **1080×1920**; kalau render 2160×3840 kalikan 2. Waktu dalam detik. Easing pakai nama GSAP.
Kolom "DIGIFANA" = versi brand Dika (latar #0A0A0A, aksen kuning keemasan #FF991C dengan teks hitam di atasnya,
Unbounded 600/700, Inter 400/700, JetBrains Mono). SFX merujuk ke pustaka `assets/sfx/tiruan/`.

## Lapis luar (bingkai showcase)

| Kode | Nama | Asal | Spesifikasi & gerak | DIGIFANA | SFX |
|---|---|---|---|---|---|
| K00 | Panggung tirai krom | ref1, ref2 | Latar lipatan vertikal (gradasi linear berulang hitam→abu kebiruan→hitam, lebar lipatan 40–90 px acak, seeded), pantulan cahaya lebar 300 px yang geser pelan 20–40 px/dtk. Satu-satunya gerak di lapis luar. | Lipatan #0A0A0A→#1c1c1c, pantulan tipis kuning keemasan 6 % opacity. | — |
| K01 | Pil komentar skeptis | ref1 (putih), ref2 (gelap kaca) | Pil radius penuh, avatar bulat, "nama · 2m" kecil abu, kalimat skeptis tebal. Masuk 0,0: skala 0,9→1 + blur 8→0 dalam 0,3, lalu diam. | Pil gelap kaca (rgba(255,255,255,.05), border .09), teks putih Inter 700; nama akun fiktif generik ("editor_lama · 2m"). | `tik-ui` |
| K02 | Judul tiga font | ref1 | 3 baris: kata kecil sans tebal ("Wait…") → nama raksasa condensed krom ("CLAUDE", tinggi ±180 px) → pertanyaan serif italic ("edited this?"). Diam. | "Tunggu…" Inter 700 → "CLAUDE" Unbounded 700 isi gradasi krom perak (#f5f5f5→#9a9a9a→#ffffff→#6b6b6b) → "yang ngedit ini?" Inter 400 italic (atau serif italic kalau Dika setuju). | — |
| K03 | Kartu BEFORE/AFTER + badge skill | ref1 (+ ref2 SOURCE/PROGRAM) | BEFORE kecil miring −5°, AFTER besar tegak; tag pil gelap caps; badge "✱ Claude Skill" miring +3° di sudut AFTER. BEFORE boleh hitam-putih (ref2) biar beda jelas. | Kartu radius 28, border rgba(255,255,255,.09); tag Inter 700 caps; badge putih + logo Claude asli (`claude-color.svg`). | `kartu-mendarat` saat muncul |
| K04 | Kartu terminal izin | ref1 | Jendela gelap 3 titik macOS, bingkai oranye tipis, prompt izin "Render reel.mp4? / raw.mp4 → reel.mp4 · 10 s / ❯ 1. Yes / 2. … / 3. No", z paling atas. | JetBrains Mono; **pakai tangkapan layar sesi Claude Code asli**; kalau dibikin ulang wajib label kecil ILUSTRASI. | `tik-lembut` tiap baris, `ketik-rentetan` kalau ngetik |

## Lapis isi (di dalam AFTER atau layar penuh)

| Kode | Nama | Asal | Spesifikasi & gerak | DIGIFANA | SFX |
|---|---|---|---|---|---|
| K05 | Pita 3D melingkar + teks di lintasan | ref1 0,0–0,7 | SVG path tebal 40–60 px, gradasi aksen→putih + bayangan; `stroke-dashoffset` draw-on 0,6 dtk power2.out dari kanan atas; dua salinan path: bagian atas di belakang badan (z di bawah matte), bagian bawah di depan kaki. Teks kecil jalan di `<textPath>` (startOffset 100 %→20 %). | Pita kuning keemasan→krem; teks Inter 700. | `riser-kilau` (mulai 0,0, ujung di akhir draw) |
| K06 | Kata raksasa di belakang badan | ref2 "38/estate", ref3 "Hera/CEO" | Kata kunci 220–420 px, ditaruh DI BAWAH layer matte orang. Masuk: blur 20→0 + skala 1,15→1 (0,35, power3.out) atau huruf per huruf stagger 0,04 dengan geser-x 60 px + blur. Kata penghubung 0,25× ukurannya di atas. | Unbounded 700 kuning keemasan (atau krom); kata penghubung Inter 400. Butuh matte Dika (remove-background per frame / rotoscope). | `kata-hentak` |
| K07 | Lower third kaca + panah tangan | ref1 0,67 | Kartu kaca buram (backdrop-filter blur 16, putih 70 %), nama tebal + jabatan kecil; panah putih tulisan tangan melengkung (draw-on 0,4). Masuk blur→tajam + y 20→0. | Kartu gelap kaca + border tipis; nama Unbounded 600, jabatan Inter 400; panah kuning keemasan. | `kartu-mendarat` |
| K08 | Strip B-roll / strip film | ref1 0,3 & 6,87 | 3 thumbnail radius 16 sejajar, masuk dari samping dengan rotateY 35°→0 + motion blur; versi strip film = sprocket hitam atas-bawah, geser masuk x −120 % → 0 dalam 0,35 expo.out. Kata aksen raksasa menindih strip. | Isi thumbnail = rekaman layar/aset Dika sendiri; sprocket #0A0A0A. | `whoosh-naik` + `boom` saat kata mendarat |
| K09 | Adegan lingkaran + teks busur + cincin | ref1 5,0–6,8 | Cut keras ke muka di-crop lingkaran (diameter ±55 % lebar), glow radial aksen; teks di busur atas (`<textPath>` lingkaran) muncul per kata; 2–3 busur cincin `stroke-dasharray` berputar 20–40°/dtk berlawanan. | Glow kuning keemasan 25 % di atas #0A0A0A; teks busur Inter 700. | `whoosh-udara` di cut |
| K10 | Kolom search ngetik + kartu centang | ref1 5,1–6,8 | Pil putih dengan tombol bulat aksen + ikon kaca pembesar; naik dari blur (y 30→0); ketik huruf per huruf 45–90 ms + kursor kedip; 3 kartu profil stagger 0,08; kartu terpilih dapat centang + skala 1,06. | Pil gelap kaca, teks putih Inter 700, tombol kuning keemasan ikon hitam. | `ketik-rentetan`, `beep-ui` di centang |
| K11 | Ikon platform pop | ref1 3,8 & 8,5, ref3 | Ikon app (IG/FB/LinkedIn/TikTok/YouTube/WA) radius 22 %, skala 0→1 back.out(1.7) + rotasi ±12°→±6°, stagger 0,12, tersebar di sekitar badan. | Ikon resmi (SVG). | `tink-kaca` / `tink-kaca-b` bergantian, `pop-tinggi` |
| K12 | Jendela editor "claude studio" | ref2 | Bar menu, panel log agen (baris bertambah + chip warna), monitor SOURCE (B&W) dan PROGRAM, timeline 9 track dengan playhead, klip muncul saat playhead lewat, kursor berlabel "Claude · …". | Sebisa mungkin pakai rekaman/tangkapan layar asli (Claude Code + HyperFrames Studio). Kalau mockup → label ILUSTRASI. Chip warna: kuning keemasan untuk TEXT, sisanya netral. | `tik-ui` tiap baris log, `tik-lembut` tiap klip |
| K13 | Kilat siluet (matte flash) | ref2 0,07 & 0,27 | Matte orang diisi putih 100 % selama 1 frame, 2× dengan jeda 6 frame, di awal adegan. | Isi putih atau kuning keemasan. | `kilat-siluet` |
| K14 | Kursor orb + chart garis di belakang badan | ref2 5,2–5,6 | Titik cahaya putih 14 px + riak lingkaran (skala 0→3, opacity 1→0, 0,5 dtk) terbang dengan kurva (motionPath) ke titik target lalu "klik"; garis chart putih draw-on kiri→kanan di belakang badan + bulatan centang. | Orb putih, riak kuning keemasan; chart = data asli (dashboard/report), bukan karangan. | `ping-orb` saat klik |
| K15 | Kartu foto orbit / bertumpuk + pil | ref2 0,4–1,8, ref3 8,5 | Orbit: 3–5 kartu di elips 3D (rotateY via sin/cos, z-index ganti saat lewat belakang badan). Tumpuk: kartu terbang masuk miring dari atas (rotate 12°→4°, y −200→0) dengan pil label + ikon kecil. | Bingkai kartu kuning keemasan 3 px atau border netral; pil kuning keemasan teks hitam. | `kartu-mendarat` per kartu, `whoosh-turun` sebelum tumpukan |
| K16 | Kotak piksel + ring halftone | ref3 | Gugus 2–5 kotak (14–22 px) warna aksen opacity 40–100 %, pindah posisi tiap 2 frame tanpa easing (stepped), dekat teks. Ring halftone: pola titik radial skala 0,3→1,6 + opacity 1→0 dalam 0,4 dari tengah badan. | Kotak & titik kuning keemasan. | `piksel-blip` / `piksel-taburan`, `ledakan-halftone` |
| K17 | Transisi kilat | ref3 | (a) Light streak: 2 pita cahaya (aksen + putih) berpilin naik melewati badan 0,2 dtk. (b) Overexposure: brightness 1→3 + blur 0→24 selama 6 frame lalu cut. (c) Glitch negatif: RGB split 1 frame → frame overexposed 1 frame → `invert(1)` 1 frame → invert memudar 1 frame → normal blur 1 frame. | Pita kuning keemasan + putih. | (a) `garis-cahaya`, (b) `whoosh-udara`, (c) `glitch-negatif` |
| K18 | Kinetic type huruf per huruf + zoom-out keluar | ref3 | Huruf masuk stagger 1–2 frame, geser-x 80 px + motion blur horizontal 12 px → 0; tracking rapat (−0,04 em); kata kecil penghubung muncul dulu dari posisi acak lalu nyatu. Keluar: skala 1→0,35 menuju kepala + blur, 0,2 dtk. | Unbounded 700, isi gradasi kuning keemasan (#FF991C→#FFB24D), emboss tipis via text-shadow. | `kata-hentak` saat huruf pertama, `whoosh-turun` saat keluar |
| K19 | Blok highlight di belakang kata kecil | ref3 7,4 | Blok persegi radius 6 di belakang kata penghubung, geser masuk dari kiri 0,15 dtk; ref3 pakai dua warna offset (merah + cyan = sisa RGB split). | Blok kuning keemasan teks hitam (aturan brand), boleh bayangan blok putih 6 % offset 4 px. | `tik-ui` |

## Aturan pakai

- Satu adegan = maksimal 3 komponen isi yang aktif barengan, plus lapis luar.
- K06/K18 (kata raksasa) cuma untuk kata yang memang diucap pada detik itu; jangan nulis kalimat.
- Tiap komponen yang menampilkan data/UI wajib pakai bahan asli (rekaman layar, dashboard, file nyata). UI karangan = label ILUSTRASI.
- Nol manusia dari reel sumber di motion graphic: footage, muka, suara, logo, nama acara kreator lain gak boleh tampil.
  Kalau perlu nunjukin reel referensi, tampilkan sebagai kartu yang diblur penuh + label.
