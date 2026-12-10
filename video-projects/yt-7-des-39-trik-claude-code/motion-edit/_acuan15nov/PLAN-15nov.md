# PLAN — rencana visual per beat (YT 15 NOV 26)

Waktu beat: `.venv/bin/python scripts/timeline.py`. Detik kata: `scripts/w.py`. Rencana ini arah, bukan kurungan: kalau ada ide yang
lebih kuat dan tetap nempel ke ucapan + bukti, boleh. Tapi bukti (plate) yang disebut di sini WAJIB dipakai.
Plate tersedia (lihat `analysis/plates-catalog.md` buat ukuran + kunci kalimat): `x-anthropic x-vibe x-formats x-hackertube x-landwater`
(postingan X Karpathy, gelap) · `blog` (karpathy.bearblog.dev/hacker-tube, gelap) · `hn-short hn-cyber hn-eci hn-zip` (komentar HN Karpathy, TERANG)
· `epoch epoch-top epoch-faq` (epoch.ai/eci, TERANG) · `asd` (asd-ste100.org, terang) · `ht-home ht-about` (hackertube.org, gelap).

## Koordinator (beats_p0.py, beats_p5.py) — SUDAH / sedang dikerjain
n1..n8, n9-bonus (kartu bab) · a01-hook · g05-profil · w08-anthropic · a37 · g38 · a39 · g40 · a41 · g42

## Agen 1 — beats_p1.py (pembuka + kebiasaan 1)
- **g02-simpel** "gue pikir caranya bakal ribet banget… ternyata lebih simple dan lebih mudah": kartu kaca "Yang saya bayangin" berisi gumpalan
  kabel kusut + roda gigi (garis SVG ruwet), lalu pas "ternyata" kusutnya ketarik jadi satu garis lurus bercahaya + teks besar "Ternyata [simpel]."
- **g03-bocoran** "perintah yang dia kasih pendek-pendek… dia sopan sekali": pola 2, 2 kartu bernomor flip: 1 "Perintahnya pendek-pendek",
  2 "Sopan banget sama AI". Chip Claude / Codex / "LLM lain" muncul pas disebut (±24–26 dtk).
- **a04-kita** (muka) "beda ya dengan kita… kadang keluar kata-kata kotor… gue juga lakukan sebelumnya": kiri kata kinetik "Beda sama kita";
  kanan kartu kaca bubble chat "kita kalau lagi kesel" isinya cuma simbol sensor `#@!%&*`; chip "Saya juga pernah" pas "gue juga lakukan".
- **a06-tesla** (muka) "Tesla punya Elon Musk… ngurusin mobil Tesla supaya bisa nyetir sendiri": kartu kaca kanan ikon `car` + "Tesla ·
  mobil yang bisa nyetir sendiri"; chip "Elon Musk" pas disebut. JANGAN bikin grafis soal "mobil terbang" (belum terverifikasi).
- **w07-vibe** "pertama kali ngenalin istilah vibe coding… bikin aplikasi cuma dengan ngobrol sama AI tanpa nulis kodenya": pola 5 plate `x-vibe`
  (postingan asli Feb 2025) — stabilo 'vibe coding' pas diucap, stabilo 'forget that the code even exists' pas "tanpa… nulis kodenya";
  di samping kartu definisi: bubble chat → ikon `app` muncul, ikon `code` dicoret. `srcpill('x.com/karpathy · 2 Feb 2025')`.
- **g09-peta8** "rangkum 8 kebiasaan dia dari postingan dan komentar dia…": pola 4 `ringmap('8','KEBIASAAN', ...)` 8 pill muncul beruntun
  (1 Cuma ngobrol · 2 Bahasa sederhana · 3 Perintah pendek · 4 Minta gambar · 5 Tes sendiri · 6 Kesel? Bikin solusi · 7 Saring dulu · 8 Bagi datanya),
  + 2 chip sumber kecil "postingan X" & "komentar Hacker News" pas "postingan dan komentar".
- **w10-desktop** "pakai Claude Code versi aplikasi desktop di Mac… Opus 5.5… effort-nya di medium… jarang pakai max": plate `x-hackertube`
  fokus + stabilo kalimat 'I use Claude Code (desktop app for Mac), Opus 5.5 on Medium effort' (kutipan asli Karpathy). Chip `kit.claude` "Opus 5.5"
  pas "Opus 5.5", chip "Effort: Medium" nyala pas "medium", chip "Max" redup/coret pas "max". srcpill x.com/karpathy · 1 Nov 2026.
- **g11-effort** "effort = seberapa lama Claude mikir… banyak orang ngira makin tinggi makin bagus… ternyata Karpathy pakai medium": slider/dial 3D
  5 takik LOW · MEDIUM · HIGH · XHIGH · MAX + bar "waktu mikir" yang memanjang; kenop lari ke MAX pas "makin tinggi makin bagus" (ikon `users`
  "kebanyakan orang"), lalu balik ke MEDIUM menyala pas "ternyata enggak… medium untuk pekerjaan sehari-hari" + label "Karpathy · sehari-hari".
- **g12-aturan** "aturan yang udah lama dia pegang: gak baca kode, gak nulis kode, gak ngetik perintah di terminal… cuma ngobrol dengan Claude…
  urusan teknis di belakang layar dia serahin ke Claude": fase 1 pola 2 tiga kartu bernomor (eye / pen / term) masing-masing dicoret pas diucap,
  + plate `blog` kecil dengan stabilo 'read/write code, run commands in a terminal'. Fase 2 (±136 dtk) kartu redup, ikon chat besar nyala
  "Kerjaannya cuma ngobrol sama Claude" + stabilo 'I only talk to Claude and have it do everything'; fase 3 (±139.7) hub kecil Claude di tengah →
  server / kode / terminal / shield (pulse jalan) "semua urusan teknis → Claude".

## Agen 2 — beats_p2.py (kebiasaan 2, 3, 4)
- **w13-ste** "namanya kedengarannya ribet… ASD-STE100 itu aturan bahasa Inggris… buat nulis buku panduan perawatan pesawat": dua jendela 3D
  berlapis: `x-formats` (postingan Karpathy, stabilo 'ASD-STE100' di awal) lalu `asd` (situs resmi, hero "Simplified Technical English") masuk
  pas "aturan bahasa Inggris"; pas "perawatan pesawat" stabilo 'originally developed for aerospace maintenance documentation' di `x-formats`. srcpill.
- **g13b-pesawat** "kosakata dibatasi, kalimat pendek-pendek, kata yang gak perlu dibuang… supaya teknisi pesawat gak salah paham": buku manual
  kaca 3D + ikon `plane`; 3 baris aturan muncul satu-satu (Kosakata dibatasi · Kalimat pendek · Kata yang gak perlu dibuang) lalu ikon teknisi
  (`wrench`) + centang "gak salah paham".
- **g14-lugas** "penjelasan yang langsung ke inti dan gak bisa disalahartikan… kamu bisa niru pakai bahasa Indonesia… tambahin kalimat ini":
  dua kartu banding: "Bertele-tele" (redup, baris panjang, `.hatch`) vs "Langsung ke inti" (nyala, 3 baris pendek). Lalu kotak prompt `.prompt`
  diketik (b.type) persis: "Jelasin pakai kalimat pendek, satu ide satu kalimat, tanpa istilah teknis." pas diucap (±182.7), kursor klik tombol SALIN.
- **w15-pendek** "perintahnya makin pendek makin simpel… kalau nambahin banyak syarat hasilnya malah sering jelek": plate `hn-short` (TERANG),
  stabilo 'My prompts are getting shorter and dumber' pas "makin pendek", lalu 'constraining the model with too many requirements' pas
  "banyak syarat"; kartu samping: prompt yang ketumpukan chip syarat + meteran kualitas turun. srcpill news.ycombinator.com · komentar karpathy.
- **g16-tabrak** "syarat yang kita tulis saling bertabrakan… jelasin selengkap mungkin… jawab singkat aja… bingung mau ngikutin yang mana":
  dua kartu syarat meluncur saling tabrak (kilat amber) → tile AI dengan tanda tanya "Bingung ngikutin yang mana".
- **w17-cyber** "dia cuma ngetik check recent cyber stuff… artinya cek urusan keamanan siber terbaru… Claude langsung ngirim beberapa sub agent…
  asisten kecil kerja barengan nyari celah keamanan… project-nya diperkuat": fase 1 plate `hn-cyber` stabilo 'check recent cyber stuff' +
  chip terjemahan; fase 2 stabilo 'dispatches a few subagents and does the thing' lalu hub: Claude di tengah, 4 kartu "sub agent" (search/shield)
  meluncur dengan pulse; fase 3 tile shield nyala + "Project diperkuat".
- **g18-deploy** "ditanya cara dia deploy project, alias naikin project ke server… dia cuma kasih IP server ke Claude, terus ngetik 5 kata update,
  deploy, secure, harden, dan optimize": ikon server + globe "biar bisa dibuka orang"; lalu chat (pola 7): bubble "IP server" (tanpa angka asli,
  pakai `xxx.xxx.xxx.xxx` + label CONTOH) lalu 5 chip kata POP tepat tiap kata diucap. Bukti: jendela kecil `blog` stabilo
  'update, deploy, secure, harden and optimize the code' (urutan di blog = urutan ucapan).
- **g18b-lima** "cuma itu aja… perbarui, pasang, amankan, perketat, lalu bikin lebih cepat… Claude yang ngerjain semuanya… enteng sekali":
  5 baris update→perbarui, deploy→pasang, secure→amankan, harden→perketat, optimize→bikin lebih cepat (terjemahan muncul pas diucap),
  lalu tiap baris dicentang beruntun (progress) pas "Claude yang ngerjain semuanya"; chip "Enteng banget" di akhir.
- **g19-gambar** "gak minta penjelasan tertulis yang panjang… minta Claude bikinin diagram, halaman web, atau bahkan video penjelasan… otak
  nangkep gambar jauh lebih cepat… satu gambar mewakili ribuan kata": tembok teks redup → 3 tile (diagram/web/video) muncul tepat tiap kata;
  bukti plate `x-formats` stabilo 'Instead of writing, ask your LLM to create a diagram', 'Ask for output "in HTML"', 'Explainer videos'.
  Lalu bar kecepatan gambar vs tulisan; "1 gambar = ribuan kata".
- **a20-baca** (muka) "kalau Claude bisa bikin gambarnya lebih cepat dari waktu kamu baca ribuan kata, ngapain capek-capek baca… bukan berarti
  ngabaikan membaca": kanan kartu kaca banding waktu (Claude bikin diagram vs kamu baca ribuan kata); kiri chip "Bukan berarti gak usah baca" pas diucap.

## Agen 3 — beats_p3.py (kebiasaan 5)
- **g21-benchmark** "benchmark itu semacam ujian standar buat model AI… tiap ada model baru perusahaan pamer nilai ujian di semua platform…
  Twitter, Threads, Instagram, YouTube": papan skor 3D (bar "Model A/B/C", label ILUSTRASI, tanpa angka asli) + piala; chip platform POP tepat
  tiap nama disebut.
- **a22-hype** (muka) "banyak kreator langsung bikin uji model baru… Karpathy gak sama sekali… gak gampang termakan hype… nilai yang dipamerin
  itu dari platformnya sendiri": kartu kaca bergantian kiri/kanan: "Kreator langsung bikin uji model baru" → "Karpathy: gak gampang kemakan hype"
  (nyala) → "Nilai yang dipamerin = rilisan pembuatnya sendiri".
- **a23-produk** (muka) "sama aja kayak gue ngelirik produk… pasti pamerin yang terbaik… kejelekannya mana mau ditampilin": kartu kaca kanan
  "Yang dipamerin: sisi terbaik ★" vs "Yang disembunyiin: kekurangan" (redup/hatch).
- **g24-akalin** "nilai ujian kayak gini bisa diakalin… model dilatih khusus supaya nilainya bagus di ujian tertentu… waktu dipakai beneran
  hasilnya B aja": lembar ujian skor tinggi (ILUSTRASI) + panah "dilatih khusus buat ujian" → meteran "dipakai beneran" rendah "B aja".
  Bukti: jendela `epoch-faq` stabilo 'model developers can optimize for high performance on certain benchmarks' + srcpill epoch.ai/eci · FAQ.
- **w25-eci** "di salah satu komentar di Hacker News, forum diskusi orang teknologi, dia nyaranin lihat Epoch Capabilities Index… nilai gabungan
  dari puluhan benchmark yang dihitung ulang lembaga riset Epoch": `hn-eci` stabilo "Currently I recommend Epoch's ECI" (+ boleh 'I basically
  don't trust them'); lalu jendela `epoch-top` (grafik ECI asli) / `epoch` stabilo 'over 50 distinct benchmarks' + chip "50+ benchmark → 1 skor".
- **g26-rasa** "Karpathy lebih percaya sama apa yang dia rasain waktu ngobrol langsung sama modelnya dibanding angka di papan skor":
  timbangan 3D: "Rasa waktu ngobrol langsung" (turun, nyala) vs "Angka di papan skor" (naik, redup). Label kecil "MENURUT SAYA".
- **a27-pengalaman** (muka) pengalaman Dika: "kemarin pakai Fable 5.2 buat ngedit video, sebelumnya Opus 5.5… hasil render yang Opus 5.5 lebih
  bagus… padahal program sama, historical data & cara bikin video sama, konteks sama": kartu kaca kanan "PENGALAMAN SAYA · ngedit video":
  baris Fable 5.2 vs Opus 5.5, Opus nyala "lebih bagus" pas diucap; kiri chip beruntun "Program sama" · "Data & cara kerja sama" · "Konteks sama".
  Tulis "Fable 5.2" (Dika sempat keceplosan "5.5").
- **g28-peta** "dikasih satu titik koordinat (lintang & bujur)… ditanya darat atau laut… diulang ribuan titik… hasilnya kebentuk peta dunia":
  pin koordinat (contoh angka + label CONTOH) → chip "Darat atau laut?" → jawaban; lalu peta titik dunia terisi bertahap (grid titik
  di-generate di Python dari mask daratan asli, mis. Natural Earth 110m via `https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/land-110m.json`,
  titik darat terang, laut redup; urutan nyala deterministik). Legend "darat" / "laut" TANPA nyebut warna.
- **w29-plot** "padahal model gak pernah dikasih gambar peta… pengetahuan bentuk bumi udah kesimpen di otak model… dari tes kecil ini Karpathy
  nilai sendiri seberapa pintar model tanpa nunggu benchmark": plate `x-landwater` (postingan Karpathy + gambar peta 12 Claude), stabilo
  'Land or Water?' lalu fokus ke gambar peta, stabilo 'The models know.' pas "kesimpen di otak model"; akhir: kartu "Nilai sendiri, gak nunggu
  benchmark" + ikon papan skor dicoret. srcpill x.com/karpathy · 2 Okt 2026.

## Agen 4 — beats_p4.py (kebiasaan 6, 7, 8)
- **g30-youtube** "buka YouTube, lihat rekomendasinya, isinya video asal-asalan semua": jendela gaya YouTube berisi grid 9 thumbnail abstrak
  (blok warna + tanda "!!", "?!", tanpa orang/merek, label ILUSTRASI) → redup + coret; chip kutipan asli "“an enshittified wall of slop” —
  Karpathy" (dari plate `blog`, boleh tampil jendela kecil `blog` stabilo 'enshittified wall of slop').
- **w31-hackertube** "minta Claude bikin YouTube versi dia sendiri, namanya HackerTube… nyisir komentar Hacker News hampir 20 tahun… ngumpulin video
  yang berkali-kali direkomendasiin… hasilnya 6400 video… menurut berita situs itu jadi sekitar 2 jam": jendela `ht-home` (situs ASLI) masuk +
  kamera turun pelan (scroll); stabilo `x-hackertube` '43M comments over 20 years of HN' pas "20 tahun"; `ht-about` kotak sorot '6,454' + angka besar
  count 6.454 pas "hasilnya"; stabilo '~2 hours with Opus 5.5' pas "2 jam" + chip "±2 jam · Opus 5.5". srcpill tiap plate.
- **g32-saring** "ngolah data jumlah besar gak langsung dilempar ke AI… minta Claude bikin saringan sederhana dulu… buang link, spam, teks sampah…
  gratis dan cepat karena yang jalan program biasa, bukan AI": pola 6 tumpukan isometrik (bawah→atas: Data mentah · Saringan program biasa ·
  Sonnet (AI) · Hasil). Chip data (link / spam / sampah) jatuh lalu ditolak (coret/redup) di lapis saringan; chip "GRATIS" · "CEPAT" ·
  "program biasa, bukan AI". Bukti: jendela `ht-about` stabilo 'A video makes the cut if at least three different people linked it' (aturan
  saringan asli HackerTube) + srcpill hackertube.org/about.
- **g33-kantor** "sisa yang lolos baru dikirim ke Sonnet, model yang lebih murah dan cepat dari Opus… pola kerjanya mirip kantor… Opus jadi
  manajer… beberapa Sonnet jadi tim… model mahal cuma buat mikir… kerjaan banyak & berulang ke model lebih murah": bagan kantor: kartu Opus
  (ikon `crown`, kit.claude) di atas → 5 kartu Sonnet di bawah dengan kabel + pulse; label harga "mahal · buat mikir" vs "murah · kerjaan
  berulang". Bukti: `ht-about` stabilo 'teams of Claude Sonnet 5.5 agents that Claude Opus coordinated' pas "Opus jadi manajer".
- **g34-bagi** "kalau ada yang minta aplikasinya, Karpathy gak ngebagiin aplikasinya… yang dia bagi cuma sumber data dan perintah… tiap orang bisa
  nyuruh Claude bikin aplikasinya sendiri dari data yang sama… pas sama kebutuhan masing-masing": kotak `app` retak/pecah → tersisa kartu
  "data.zip" + "perintah". Bukti: `x-hackertube` stabilo 'point your Claude at it and ask for your own version' (dan/atau `hn-zip`).
  Lalu pola 3 hub: data di tengah → 3 aplikasi beda bentuk mengelilingi.
- **a35-bungkus** (muka) "ini pelajaran paling dalam… aplikasi itu cuma bungkus, isi yang berharga datanya": kata kinetik kiri
  "Aplikasi = bungkus" lalu "Data = [isinya]" (emas).
- **g36-data** "kalau AI bisa bikin bungkus apa aja dalam hitungan menit, yang perlu kamu jaga dan kumpulin itu datanya, bukan aplikasinya":
  pola 6: lapis atas "bungkus" (aplikasi A/B/C) gonta-ganti cepat, lapis bawah "data" nyala + ikon `lock` pas "jaga dan kumpulin".
