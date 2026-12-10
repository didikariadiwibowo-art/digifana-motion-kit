# PLAN — rencana visual per beat (2 NOV VID 1 YT · 6 project AI)

Waktu beat: `.venv/bin/python scripts/timeline.py`. Detik kata: `scripts/w.py a b`. Rencana ini ARAH, bukan kurungan: kalau ada ide yang lebih kuat dan
tetap nempel ke ucapan, boleh. Muka (A) = jeda napas: maks 2–3 elemen di sisi kosong.

**BENANG MERAH visual (wajib konsisten antar agen):**
- Adegan "copy-paste" = 3 jendela/kartu aplikasi berjajar kiri→kanan: **Chat pesanan** (ikon `wa`, label teks "WhatsApp") → **Excel** (ikon `graph`,
  label "Excel") → **Pembukuan** (ikon `book`, label "Aplikasi pembukuan"), disambung panah putus-putus merah berlabel "copy-paste". Dipakai g07 (Agen 1),
  dipanggil ulang g52 (Agen 6) dengan panah merah diganti garis emas "otomatis".
- Enam jenis project (urutan & nama TETAP): 1 Agen CS (ikon `bot`) · 2 Portal data (`dash`) · 3 Pusat otomasi (`zap`) · 4 Marketing & sales (`target`) ·
  5 Pengolahan dokumen (`file`) · 6 Ganti satu aplikasi (`app`).
- Istilah definisi = kartu kaca "kamus" kecil: label mono `ARTINYA` + kalimat definisi pendek yang maknanya sama dengan ucapan.

Koordinator (beats_p0.py) yang ngerjain: n1..n6 (kartu bab), g01-hook, w19-claude, w20-gabung, w23-nocode, w27-aios, w38-xml, g51-enam, g54-end.

---
## Agen 1 — beats_p1.py (0–111 dtk): g02-boring, a03-viral, g04-posisi, g05-peta6, g06-integrasi, g07-copas, a08-masalah
- **g02-boring** (G, 10,6–16,7) "Misalkan seperti ini, nyambungin satu aplikasi ke aplikasi lain, atau bikin halaman sederhana buat lihat data bisnis":
  dua kartu kaca besar masuk 3D tepat kata: kiri "Nyambungin aplikasi" (dua ubin app disambung garis cahaya yang tergambar) pas "nyambungin";
  kanan "Halaman data bisnis" (mini dashboard: 3 angka + grafik batang kecil, DATA CONTOH) pas "halaman sederhana". Label eyebrow "KEDENGARANNYA
  NGEBOSENIN". Sebelumnya g01 (G) → tanpa fade_in. Sesudahnya a03 (A) → `fade_out=0.5`.
- **a03-viral** (A, 16,7–20,5) "Project seperti ini memang jarang banget viral, tapi bisnis itu mau bayar mahal untuk itu": kiri kartu kaca kecil
  "Jarang viral" (ikon `heart` redup, angka like kecil "12") pas "jarang banget viral"; lalu kanan chip besar emas "Dibayar mahal" (ikon `coin`) pas "bayar mahal".
- **g04-posisi** (G, 20,5–42,2) "video ini penting buat kamu kalau kamu ada di salah satu dari tiga posisi ini. Pertama bingung belajar AI dari mana…
  fokus ke kemampuan yang beneran dicari. Kedua jual jasa AI sebagai freelancer… jasa apa yang paling gampang laku. Ketiga pemilik bisnis… bagian mana
  di bisnis kamu yang bisa dibantu AI": `head('Video ini buat kamu yang ada di [3 posisi] ini')` lalu `numcards` 3 (flip) nyala tepat "pertama/kedua/
  ketiga": 1 "Bingung mulai belajar AI" (ikon `compass`, sub "fokus ke kemampuan yang dicari") · 2 "Mau jual jasa AI" (ikon `rocket`, sub "jasa yang
  paling gampang laku") · 3 "Pemilik bisnis" (ikon `box`, sub "bagian mana yang bisa dibantu AI"). Kartu sebelumnya redup pas kartu berikut nyala.
  `fade_in=0.5`.
- **g05-peta6** (G, 42,2–57,9) "saya bahas 6 jenis project AI yang lagi banyak dicari bisnis. Di bagian akhir… ke mana arah project kayak gini dalam
  1 tahun ke depan. Ada satu jenis project yang sekarang belum banyak diminta klien, tapi sebentar lagi bakal banyak dicari": grid 6 ubin kaca bernomor
  (nama & ikon TETAP, lihat benang merah) masuk beruntun cepat pas "6 jenis proyek"; lalu kartu ke-7 terpisah di kanan bertanda tanya + label
  "1 tahun ke depan" (ikon `compass`) pas "kemana arah"; kartu itu nyala emas pas "sebentar lagi bakal banyak dicari" dengan teks "Belum banyak
  diminta… [sebentar lagi dicari]". (Jangan sebut "full stack" — rahasia sampai akhir.)
- **g06-integrasi** (G, 57,9–75,5) "satu benang merah… yaitu integrasi. Integrasi itu nyambungin aplikasi yang selama ini jalan sendiri-sendiri, supaya
  datanya bisa ngalir otomatis… hampir semua project di video ini ujung-ujungnya soal integrasi": kata besar chrome "INTEGRASI" (bigt) pas
  "integrasi"; 3–4 ubin aplikasi terpisah berjauhan (chat, sheet, book, mail) pas "jalan sendiri-sendiri", lalu garis cahaya tergambar
  nyambungin semuanya + titik data jalan (TRAVEL/pulse) pas "ngalir otomatis"; kartu kamus "ARTINYA: nyambungin aplikasi supaya data ngalir sendiri";
  akhir: 6 ubin kecil project di bawah semuanya ketarik ke satu garis pas "ujung-ujungnya soal integrasi".
- **g07-copas** (G, 75,5–101,0) "Pesanan masuk lewat WhatsApp, terus admin nyalin datanya ke Excel… data yang sama diketik ulang ke aplikasi pembukuan.
  Waktu ada pelanggan nanya status pesanannya, admin harus buka 3 aplikasi dulu… itu yang terjadi kalau aplikasinya gak saling nyambung. Prosesnya
  berantakan, ada data yang hilang atau salah ketik, dan waktu orang habis buat kerjaan yang sebenarnya bisa jalan sendiri": ADEGAN BENANG MERAH
  (3 jendela: chat pesanan berisi gelembung "Kak, pesan 2 kemeja ukuran L, kirim ke Bandung ya" → Excel baris tabel ngetik sendiri → pembukuan baris
  baru) muncul tepat kata, panah merah "copy-paste" tergambar; ikon `user` "Admin" + kursor loncat 3 jendela pas "buka tiga aplikasi"; gelembung
  pelanggan "Pesanan saya udah dikirim belum?" pas "nanya status"; fase akhir chip merah `bad` beruntun: "Data hilang" · "Salah ketik" · jam "Waktu
  habis" pas tiap frasa; satu sel Excel berubah merah (salah ketik). Label ILUSTRASI. `fade_out=0.5`.
- **a08-masalah** (A, 101,0–111,0) "Menurut saya ini masalah paling besar di urusan teknologi bisnis sekarang. Makanya sambil nonton, coba perhatiin
  bagian mana dari tiap project yang ngilangin kerjaan copy-paste": kiri kata kinetik "Masalah paling besar" pas "masalah yang paling besar"; kanan
  kartu kaca kecil "Perhatiin: bagian mana yang ngilangin [copy-paste]" pas "coba perhatiin" (ikon `eye`).

## Agen 2 — beats_p2.py (114,8–272,0 dtk): g09-agen, g10-arah, g11-pintu, g12-tahap, g13-kb, g15-portal, a16-umkm, g17-kalender, g18-backend
- **g09-agen** (G) "agen ini maksudnya AI yang bisa baca pertanyaan, kemudian nyari jawaban, terus bales sendiri. Ini jenis project yang paling gampang
  dipahami, dan hampir semua bisnis butuh": kartu kamus "AGEN CS = AI yang baca pertanyaan, nyari jawaban, terus bales sendiri"; 3 langkah besar
  sebaris (ikon `eye` Baca · `search` Cari jawaban · `send` Bales sendiri) nyala tepat tiap kata + titik cahaya jalan; akhir chip "Paling gampang dipahami"
  + chip emas "Hampir semua bisnis butuh". Sebelumnya n1 (G).
- **g10-arah** (G) "agen CS gak harus buat pelanggan aja. Ada agen yang ngadep ke luar, misalnya bales pertanyaan pelanggan soal harga atau pengiriman.
  Ada juga yang ngadep ke dalam, jawab pertanyaan karyawan soal SOP, aturan cuti, atau cara pakai aplikasi kantor": ubin bot di tengah; panah ke kiri
  "KE LUAR · pelanggan" (ikon `users`) dengan 2 gelembung "Harganya berapa?" · "Ongkir ke Medan berapa hari?" pas "harga atau pengiriman"; panah ke
  kanan "KE DALAM · karyawan" (ikon `user`) dengan 3 gelembung "SOP retur gimana?" · "Sisa cuti saya berapa?" · "Cara pakai aplikasi kasir?" tepat kata.
  ILUSTRASI.
- **g11-pintu** (G) "Langkah pertama nyari tahu dulu pelanggan nanya lewat mana. Bisa jadi email CS udah rapi, bahkan udah dibantu AI. Tapi pelanggan
  juga nanya lewat WhatsApp, DM Instagram, chat di Shopee ataupun Tokopedia, dan kadang masih ada yang nelfon. Sekarang pelanggan gak nanya lewat satu
  pintu aja. Bisnis pengen ada di semua platform, tapi pertanyaan datang dari semua arah. Admin CS harus pindah-pindah aplikasi seharian": fase 1
  `head('Langkah 1: pelanggan nanya [lewat mana?]')`; "pintu" = ubin kaca berdiri: Email (mail, centang "udah rapi + AI") pas "email CS", lalu
  WhatsApp (wa) · DM Instagram (insta) · Shopee (box) · Tokopedia (box) · Telepon (phone) POP tepat tiap nama (nama = teks, bukan logo). Fase 2 pas
  "dari semua arah": gelembung chat kecil terbang dari semua pintu ke satu ubin "Admin CS" di tengah (numpuk, angka notifikasi naik 3 → 47);
  pas "pindah-pindah aplikasi" sorotan loncat antar pintu cepat + chip merah "Pindah-pindah aplikasi seharian". ILUSTRASI.
- **g12-tahap** (G) "proyek agen CS biasanya mulai dari yang kecil. Misalnya mulai dari email CS, karena paling jelas. Setelah jalan, tambahin chat
  marketplace. Kalau CS kewalahan ngangkat telepon, bagian telepon bisa dipegang AI suara": 3 anak tangga / kartu bertingkat naik 3D: 1 Email CS (mail)
  · 2 Chat marketplace (box) · 3 Telepon → AI suara (phone + mic) nyala tepat kata; chip "Mulai dari yang kecil" di awal.
- **g13-kb** (G) "kuncinya semua agen pakai knowledge base yang sama. Knowledge base itu kumpulan informasi yang jadi pegangan AI buat jawab, misalnya
  daftar harga, SOP, kebijakan retur, dan pertanyaan yang paling sering ditanya. Jadi AI yang bales chat dan AI yang ngangkat telepon ngasih jawaban
  yang sama. Kalau harganya berubah, cukup ganti di satu tempat. Itu contoh integrasi yang saya maksud": kotak besar "KNOWLEDGE BASE" (ikon `db`) di
  tengah + kartu kamus; 4 lembar isi muncul tepat kata (Daftar harga · SOP · Kebijakan retur · Pertanyaan yang sering muncul); kiri ubin "AI chat"
  (chat), kanan "AI telepon" (phone), garis ke KB; gelembung jawaban SAMA di keduanya "Kemeja L: Rp149.000" pas "jawaban yang sama"; pas "harganya
  berubah" angka di KB berubah Rp149.000 → Rp159.000 (count/ganti) dan kedua gelembung ikut berubah serentak (pulse); akhir label emas "= integrasi".
  ILUSTRASI / DATA CONTOH.
- **g15-portal** (G) "halaman web sederhana, tempat pemilik bisnis atau karyawan bisa login, terus lihat data bisnisnya di satu tempat": jendela browser 3D
  karangan: kotak login (email •••, tombol "Masuk") pas "bisa login" → berubah jadi dashboard satu halaman (4 angka: Penjualan hari ini, Pesanan,
  Stok menipis, Piutang + grafik) pas "di satu tempat". Kartu kamus "PORTAL DATA = halaman web buat lihat data bisnis di satu tempat". DATA CONTOH.
  `fade_out=0.5`.
- **a16-umkm** (A) "Kalau kamu kerja di perusahaan besar, mungkin kamu mikir ini hal yang udah biasa. Tapi buat pemilik bisnis kecil dan menengah, ini
  salah satu permintaan yang paling sering muncul. Alasannya sama: data kepisah-pisah dan aplikasinya gak saling nyambung": kiri kartu "Perusahaan
  besar → udah biasa" (ikon `server`, redup) pas "perusahaan besar"; kanan kartu emas "Bisnis kecil & menengah → paling sering diminta" (ikon `box`)
  pas "paling sering muncul"; chip kecil "data kepisah-pisah" pas "kepisah-pisah".
- **g17-kalender** (G) "di kebanyakan bisnis kecil, pemiliknya gak tahu persis kondisi bisnisnya dari hari ke hari. Dia baru tahu angka lengkapnya waktu
  laporan bulanan atau laporan tahunan keluar, atau waktu ngobrol sama orang keuangan beberapa bulan sekali. Minggu ini lagi naik, turun, atau jalan di
  tempat, dia gak tahu": kalender 3D satu bulan (grid 30 hari); tanggal 30 menyala emas "Laporan bulanan" pas "laporan bulanan" + kartu kecil
  "Laporan tahunan" pas "tahunan"; hari-hari lain berubah jadi "?" berurutan pas "dari hari ke hari"/"gak tahu"; fase akhir 3 chip panah ↑ "naik"
  · ↓ "turun" · → "jalan di tempat" semuanya bertanda tanya. `fade_in=0.5`. ILUSTRASI.
- **g18-backend** (G) "cara bikinnya: kamu bikin satu sistem pusat di belakang layar yang biasa disebut backend. Tiap beberapa jam sistem ini ngambil
  data dari aplikasi yang dipakai bisnis itu. Misalnya data dari aplikasi akuntansi kayak Accurate, Spreadsheet, ataupun Jurnal, data penjualan dari
  marketplace, atau data dari CRM. Semua data dikumpulin di satu database, terus di atasnya kamu bikin halaman admin yang sederhana": pola tumpukan
  isometrik / alur kiri→kanan: kolom sumber (Accurate · Spreadsheet · Jurnal = teks + ikon `book`/`graph`; Marketplace `box`; CRM `users`) muncul
  tepat nama → garis ke ubin "BACKEND · sistem pusat" (server) dengan jam kecil "tiap beberapa jam" (ikon `clock`, refresh berputar) pas "tiap
  beberapa jam" → "DATABASE" (db) pas "satu database" → "Halaman admin" (dash, mini) pas "halaman admin". Kartu kamus kecil: "BACKEND = sistem pusat
  di belakang layar" pas "backend"; "CRM = aplikasi buat nyatet data pelanggan & penjualan" pas "CRM". ILUSTRASI.

## Agen 3 — beats_p3.py (309,7–489,1 dtk): a21-sepele, g24-webhook, g25-langkah, g26-lambat, g28-sederhana, a29-janji, g30-tanya
- **a21-sepele** (A, 26 dtk — muka, jeda napas) "Buat kita yang tiap hari ngulik AI, ini mungkin kelihatannya sepele. Tapi lingkungan kita beda sama
  kebanyakan orang. Kalau kamu nonton sampai sini, kemungkinan besar kamu udah ngerti AI dan otomasi lebih banyak dari kebanyakan pemilik bisnis. Buat
  pemilik bisnis yang udah 20 tahun jalan dan selama ini cuma ngandelin laporan bulanan, halaman sederhana yang nunjukin angka hari ini itu nilainya
  gede banget. Jadi portal data itu gampang dibikin, seru dikerjain, dan nilainya tinggi buat klien": fase 1 kiri kata kinetik "Kelihatannya sepele"
  pas "sepele"; fase 2 kanan kartu "Kamu udah ngerti AI lebih banyak dari kebanyakan pemilik bisnis" pas "kemungkinan besar"; fase 3 kiri kartu
  "20 tahun · cuma ngandelin laporan bulanan" (ikon calendar) → kanan kartu emas "Angka hari ini = nilainya gede banget" (ikon dash) pas "angka hari
  ini"; fase 4 tiga chip berurutan tepat kata: "Gampang dibikin" · "Seru dikerjain" · "Nilainya tinggi" (yang terakhir emas). Ganti fase = keluarkan
  yang lama dulu. Sebelumnya w20 (G), sesudahnya n3 (G).
- **g24-webhook** (G) "contoh alurnya: ada orang beli kelas online di website kamu. Begitu pembayarannya masuk, aplikasi pembayaran ngirim webhook ke
  sistem pusat. Webhook itu kabar otomatis yang dikirim satu aplikasi ke aplikasi lain — hampir sama cara kerjanya dengan API — waktu ada kejadian
  tertentu": kartu halaman checkout karangan "Kelas Online · Rp499.000 · Bayar" + kursor klik pas "beli kelas online"; status "Pembayaran masuk ✓"
  pas "pembayarannya masuk"; amplop/paket data terbang dari ubin "Aplikasi pembayaran" (coin) ke ubin "Sistem pusat" (server) dengan label
  "webhook" pas "ngirim webhook"; kartu kamus "WEBHOOK = kabar otomatis dari satu aplikasi ke aplikasi lain waktu ada kejadian tertentu" pas
  definisi; chip kecil "mirip API" pas "hampir sama… API". ILUSTRASI / DATA CONTOH.
- **g25-langkah** (G) "kabar itu jadi pemicu satu alur kerja, dan di belakang layar ada 7 atau 8 langkah yang jalan berurutan: pembayaran dicek dan
  dicatat, pembeli langsung dapat akses ke kelas, status pelanggan di CRM diperbarui, email selamat datang dikirim, terus tim kamu dapat notifikasi
  WhatsApp atau Telegram. Semuanya jalan sendiri tanpa ada yang ngetik sama sekali": daftar langkah vertikal/diagonal 3D (pola Nate kartu nyala satu-satu)
  dengan nomor: 1 Pembayaran dicek & dicatat (check) · 2 Akses kelas dibuka (key) · 3 Status di CRM diperbarui (users) · 4 Email selamat datang (mail) ·
  5 Notifikasi tim · WhatsApp / Telegram (bell) — tiap langkah nyala TEPAT kata + titik cahaya turun lewat garis; label "7–8 langkah berurutan" pas
  angka; akhir bigt "Jalan sendiri" + chip "tanpa ada yang ngetik" (ikon `kbd` dicoret). ILUSTRASI.
- **g26-lambat** (G) "Di kebanyakan bisnis alur kayak gini belum ada, jadi prosesnya masih berantakan. Satu kerjaan harus nunggu orang di bagian A
  selesai, baru bisa dilanjutin sama bagian B. Itu sebabnya kerjaan di banyak bisnis jalannya jadi lambat": dua meja/kartu "Bagian A" & "Bagian B"
  (ikon user); dokumen di A, ikon jam berputar "nunggu…" lama; B redup "nunggu A"; baru setelah A centang dokumen pindah ke B (gerak pelan) pas
  "baru bisa dilanjutin"; akhir indikator kecepatan (gauge) jarum turun ke merah + chip `bad` "Lambat" pas "lambat". ILUSTRASI.
- **g28-sederhana** (G) "Cakupannya luas banget, tapi yang paling ampuh biasanya justru yang paling sederhana. Kamu lihat apa yang udah dikerjain bisnis
  itu sekarang, terus otomasi bagian itu. Lagi-lagi soal integrasi": fase 1 banyak ubin kecil marketing (iklan, konten, email, CRM, sales, telepon…)
  mengembang luas pas "luas banget"; semuanya redup kecuali satu yang nyala emas "Yang sederhana" pas "paling sederhana"; fase 2 dua langkah besar
  "1 Lihat yang udah dikerjain" (eye) → "2 Otomasi bagian itu" (zap) tepat kata; akhir chip "= integrasi lagi". Sebelumnya n4 (G).
  `fade_out=0.5`.
- **a29-janji** (A) "Jadi gak usah nawarin janji yang muluk-muluk, misalnya saya bakal bikin sistem yang ngedatangin calon pembeli tanpa batas. Itu terlalu
  over-claim. Sistem yang rumit kayak gitu biasanya malah gak jalan": kanan kartu kaca kutipan "“Saya bikinin sistem yang ngedatangin calon pembeli
  tanpa batas”" pas "Misalnya"; dicoret merah (strike) pas "over claimed"; kiri chip `bad` "Sistem rumit biasanya gak jalan" pas "gak jalan".
- **g30-tanya** (G) "Mending kamu tanya ke klien: proses jualan kamu sekarang seperti apa? Waktu ada orang daftar di website, apa yang terjadi setelah
  itu? Seberapa cepat dia dapat informasi yang dia butuhin? Terus siapa yang nge-follow-up? Jawabannya biasanya nunjukin bagian mana yang paling
  bocor — bottleneck-nya kelihatan": `head('Tanya [4 hal] ini ke klien')`; 4 kartu pertanyaan muncul satu-satu TEPAT tiap pertanyaan (ikon
  `question`/`globe`/`clock`/`user`); fase 2 pas "paling bocor": corong (funnel) 4 tahap (Daftar → Dapat info → Di-follow-up → Beli) dengan tetesan
  bocor merah di satu tahap + label "di sini bocornya" pas "bottlenecknya". `fade_in=0.5`.

## Agen 4 — beats_p4.py (489,1–666,1 dtk): g31-lead, g32-meeting, g33-konten, g34-konversi, a35-besar, g36-dokumen, g37-jebakan, a39-kebablasan, g40-tips
- **g31-lead** (G) "Ada orang download e-book gratis di website. E-book gratis kayak gini disebut lead magnet, yaitu barang gratis yang ditukar sama data
  kontak calon pembeli. Begitu dia download, datanya masuk ke CRM. Terus AI bikin ringkasan: orang ini datang dari iklan mana, dia klik apa aja, dan
  dia download apa. Ringkasan itu langsung dikirim ke sales, jadi waktu sales nge-follow-up dia udah tahu harus ngomong apa, tahu sumber datanya dari
  mana": alur kiri→kanan: kartu e-book "Panduan Jualan Online (gratis)" + form email pas "download e-book"; kartu kamus "LEAD MAGNET = barang gratis
  yang ditukar sama data kontak" pas definisi; kontak masuk ubin CRM (users) pas "masuk ke CRM"; kartu "Ringkasan AI" (sparkles) dengan 3 baris
  muncul tepat kata: "Dari iklan: Instagram · promo Desember" · "Diklik: halaman harga, testimoni" · "Download: Panduan Jualan Online"; kartu itu
  terbang ke ponsel sales (notifikasi "WhatsApp · Calon pembeli baru") pas "dikirim ke sales"; chip "Sales udah tahu harus ngomong apa". DATA CONTOH.
- **g32-meeting** (G) "Banyak juga bisnis yang jualannya lewat meeting ataupun telepon, misalnya buat negosiasi harga atau presentasi penawaran. Di
  sekitar proses itu ada banyak langkah yang bisa diotomasi, mulai dari ngatur jadwal, nyiapin bahan, sampai ngerangkum hasil obrolannya": ubin
  tengah "Meeting / telepon" (meet + phone), label "negosiasi · presentasi penawaran"; tiga satelit (hub) nyala tepat kata: Ngatur jadwal (calendar) ·
  Nyiapin bahan (slides) · Rangkum obrolan (list) dengan centang "otomatis".
- **g33-konten** (G) "yang paling sering kepikiran orang itu pakai AI buat posting di sosmed atau bikin konten. AI memang bisa, tapi justru bagian itu
  yang paling susah dibikin bagus, karena hasilnya sering kelihatan banget AI. Sebaliknya otomasi di belakang layar bikin calon pembeli dapat balasan
  dan informasi lebih cepat, dan proses jualannya lebih singkat": dua kolom kaca: KIRI "Bikin konten pakai AI" (ikon image) dengan 3 kartu postingan
  generik bertanda "kelihatan AI" + chip `bad` "Paling susah dibikin bagus"; KANAN "Otomasi di belakang layar" (zap) dengan stopwatch "balasan lebih
  cepat" + garis proses jualan memendek (5 langkah → 3) pas "lebih singkat"; kolom kanan nyala emas pas "Sebaliknya".
- **g34-konversi** (G) "Ujungnya conversion rate-nya naik. Conversion rate itu persentase calon pembeli yang akhirnya beneran beli. Tiap bulan ada 1.000
  orang yang daftar, dan yang beli naik dari 20 orang jadi 25 orang. Kelihatannya kecil karena cuma nambah 5 orang. Tapi kalau harga produknya 5 juta
  rupiah, itu tambahan 25 juta tiap bulan, atau 300 juta dalam setahun. Padahal yang dibenerin cuma 1 tahap penjualannya aja": kartu kamus
  "CONVERSION RATE = persentase calon pembeli yang akhirnya beneran beli"; hitungan bertahap (count) tepat kata: "1.000 pendaftar / bulan" →
  "20 → 25 pembeli" (2% → 2,5%) → "+5 orang" (kecil, abu) → "× Rp5 juta" → "= +Rp25 juta / bulan" (emas, besar) → "+Rp300 juta / tahun" (bigt emas);
  chip akhir "cuma 1 tahap yang dibenerin". Label ILUSTRASI. `fade_out=0.5`.
- **a35-besar** (A, 3 dtk) "Di bisnis yang lebih besar, angkanya bisa jauh lebih gede lagi": kanan chip emas "Bisnis lebih besar → angka lebih gede" (ikon graph).
- **g36-dokumen** (G, 28 dtk) "isinya semua yang berhubungan dengan bikin, ngecek, dan ngolah dokumen, biasanya file Word ataupun PDF. Bisnis pasti ngurus
  banyak dokumen: ada kontrak yang harus dikirim dan ditandatangani, ada pengajuan yang harus disetujui atasan, ada juga dokumen yang wajib ngikutin
  standar tertentu. Dokumen jenis terakhir sering banget ada di bisnis yang diawasi aturan ketat, misalnya keuangan, kesehatan, ataupun farmasi. Di bisnis
  kayak gitu, semua dokumen harus dicatat dengan format dan cara yang udah ditentukan": fase 1 3 kata kerja besar "Bikin · Ngecek · Ngolah" tepat
  kata + dua ubin file "Word" (file) & "PDF" (pdf); fase 2 tiga tumpukan kertas 3D: Kontrak (pen, "dikirim & ditandatangani") · Pengajuan (check,
  "disetujui atasan") · Dokumen standar (rule, "wajib ikut standar") tepat kata; fase 3 tumpukan ke-3 maju, 3 chip bidang (Keuangan coin · Kesehatan
  shield · Farmasi box) pas tiap kata + stempel "format & cara udah ditentukan". `fade_in=0.5`.
- **g37-jebakan** (G) "ada satu jebakan di project jenis ini. Waktu mulai dari beberapa contoh dokumen, biasanya lancar. Masalahnya baru muncul waktu
  dokumennya makin banyak, karena ukuran, format, dan panjangnya beda-beda": `head('Ada satu [jebakan]')`; grafik garis: sumbu X "jumlah dokumen", 2 garis:
  "lancar" (hijau→datar) lalu garis merah "masalah" melonjak pas "makin banyak"; titik awal "3 contoh: lancar ✓"; 3 chip beda-beda: Ukuran · Format ·
  Panjang pas tiap kata. ILUSTRASI.
- **a39-kebablasan** (A) "Jadi ini area yang gampang dimulai, tapi juga gampang bikin kamu kebablasan janji ke klien. Di depan klien kamu tes pakai beberapa
  dokumen dulu, semuanya jalan, terus kamu bilang bisa. Begitu dipakai buat ratusan dokumen, masalah kecil mulai bermunculan": kiri kata kinetik "Gampang
  dimulai" lalu "Gampang kebablasan janji" (emas→merah); kanan kartu kecil "3 dokumen ✓ → bilang BISA" pas "bilang bisa", lalu tumpukan "ratusan
  dokumen" dengan 3–4 tanda seru merah kecil pas "bermunculan". `fade` diatur koordinator.
- **g40-tips** (G) "saran saya, sebelum kamu pasang harga, minta contoh dokumen yang paling panjang dan paling ribet dari klien, terus tes pakai dokumen
  itu duluan": kartu tips besar (ikon `star`, eyebrow "SARAN") "Sebelum pasang harga: minta dokumen [paling panjang & paling ribet], tes itu duluan";
  2 langkah kecil "1 Minta dokumen paling ribet" (download) → "2 Tes duluan" (check) → baru "3 Pasang harga" (tag) nyala tepat kata. `fade_in=0.5`.

## Agen 5 — beats_p5.py (670,0–779,1 dtk): g41-ganti, g42-tanya3, g43-5fitur, g43b-gratis, a44-cerita, g45-esign, g45b-api, g45c-2jam
- **g41-ganti** (G) "isinya bikin ulang satu aplikasi yang selama ini dipakai bisnis. Aplikasinya bisa dashboard, alat kerja buat admin, bahkan CRM yang
  lengkap. Sekarang bikin ulang aplikasi udah lebih gampang dari sebelumnya": 3 ubin besar nyala tepat kata: Dashboard (dash) · Alat kerja admin
  (wrench) · CRM lengkap (users); ikon panah putar "bikin ulang" (refresh) di atas; chip "lebih gampang dari sebelumnya" pas itu. Sebelumnya n6 (G).
- **g42-tanya3** (G) "pertanyaannya bukan bisa bikin atau gak. Pertanyaannya: apa yang sebenarnya dibutuhin bisnis itu, gimana supaya aplikasinya aman dan
  datanya gak bocor, dan gimana ngasih akses cuma ke orang yang berhak. Kalau ketiga hal itu udah jelas, bagian bikin aplikasinya sekarang bisa dibantu AI":
  fase 1 chip "Bisa dibikin atau gak?" dicoret pas "bukan bisa bikin"; numcards 3: 1 Apa yang dibutuhin? (target) · 2 Aman, data gak bocor? (shield) ·
  3 Akses cuma ke yang berhak? (key) tepat kata; akhir ketiganya centang + ubin Claude kecil "bagian bikin → dibantu AI" pas "dibantu AI".
- **g43-5fitur** (G) "Banyak bisnis bayar aplikasi yang fiturnya banyak banget, ada ratusan kemungkinan, padahal yang dipakai cuma 5. Daripada bayar langganan
  semua fitur, kamu bikin ulang 5 fitur yang benar-benar dipakai, terus sesuaikan dengan cara kerja bisnis itu. Aplikasinya jauh lebih sederhana dan pas
  sama proses bisnisnya": jendela aplikasi langganan "Aplikasi langganan" berisi grid ±100 ubin fitur kecil (redup) pas "fiturnya banyak banget";
  cuma 5 yang nyala emas pas "yang dipakai cuma 5"; 5 ubin itu terbang keluar ke jendela kecil baru "Aplikasi kamu sendiri" pas "bikin ulang 5 fitur";
  jendela lama redup mundur; chip "pas sama cara kerja bisnis". ILUSTRASI.
- **g43b-gratis** (G) "Biayanya seringkali hampir gratis karena gak ada langganan bulanan, apalagi langganan yang ditagih pakai dolar. Memang aplikasinya tetap
  harus dipasang di server, tapi kalau kamu udah punya sistem pusat tadi, aplikasinya tinggal dipasang di situ": tagihan bulanan "$ / bulan" berulang
  (3 kartu tagihan) dicoret pas "gak ada langganan bulanan" + chip "ditagih pakai dolar" pas "dolar"; lalu ubin "Server" (server) pas "dipasang di server";
  ubin "Sistem pusat" (zap, sama gaya g24) dan aplikasi kecil dari g43 nyolok ke situ pas "tinggal dipasang di situ". `fade_out=0.5`.
- **a44-cerita** (A, 7 dtk) "Ada satu cerita yang bikin saya yakin soal ini. Seorang AI engineer yang punya perusahaan jasa AI pernah bercerita":
  kanan kartu kaca kecil "CERITA · seorang AI engineer, punya perusahaan jasa AI" (ikon `book`) pas "seorang AI Engineer". (JANGAN nama orang.)
- **g45-esign** (G) "Dia langganan aplikasi tanda tangan elektronik, yaitu aplikasi buat ngirim kontrak dan minta tanda tangan secara online. Aplikasi itu udah
  dia sambungin ke sistem otomasinya, jadi kontraknya bisa kekirim otomatis": kartu aplikasi "Aplikasi tanda tangan elektronik" (pen) + kontrak dengan
  garis tanda tangan tergambar pas "minta tanda tangan"; kartu kamus kecil; garis nyambung ke ubin "Sistem otomasi" (zap) + kontrak terbang otomatis
  (pulse) pas "kekirim otomatis". `fade_in=0.5`. ILUSTRASI.
- **g45b-api** (G) "Suatu hari aplikasi itu ganti paket langganan. Di paket yang dia pakai, akses API-nya dihapus, dan dia disuruh pindah ke paket yang lebih
  mahal. API itu pintu yang dipakai satu aplikasi buat ngobrol dengan aplikasi lain. Tanpa API, otomasinya putus": kartu email "Perubahan paket langganan"
  (mail) pas "ganti paket"; baris "Akses API: dihapus dari paket kamu" merah pas "dihapus"; tombol "Upgrade ke paket lebih mahal" pas "lebih mahal"; kartu
  kamus "API = pintu buat satu aplikasi ngobrol sama aplikasi lain" (ikon plug) pas definisi; garis ke "Sistem otomasi" PUTUS (garis merah patah + ikon
  plug lepas) pas "putus". ILUSTRASI.
- **g45c-2jam** (G) "Karena kesal, dia akhirnya bikin ulang aplikasinya sendiri, dan dalam 2 jam aplikasinya udah jalan. 2 jam itu bisa karena dia udah punya
  sistem pusat. Dia cuma perlu bikin halaman web sederhana yang nyambung ke situ. Setelah aplikasinya jalan, langganan lamanya dia berhentiin": jam besar
  bigt "2 jam" (jarum muter 0→2) pas "2 jam"; ubin "Sistem pusat" + halaman web kecil "Tanda tangan · buatan sendiri" nyolok pas "halaman web sederhana";
  akhir kartu langganan lama di-stempel "Berhenti langganan" (merah) pas "berhentiin". `fade_out=0.5`.

## Agen 6 — beats_p6.py (779,1–876,5 dtk): a46-software, g47-bidang, g48-fullstack, g49-macet, a50-siap, g52-mulai, a53-komen
- **a46-software** (A) "Cerita tadi nunjukin ke mana arahnya. Judul video ini memang project AI, tapi ke depannya menurut saya semua bakal jadi urusan
  software secara umum": kiri kata kinetik "Project AI" (redup) → "Semua jadi urusan [software]" pas "urusan software".
- **g47-bidang** (G) "Sekarang orang masih misah-misahin bidangnya. Ada yang ngurus data, ada yang ngurus keamanan, ada yang bikin tampilan aplikasi, dan ada
  yang ngurus AI. Ke depannya semua bidang itu bakal nyatu": 4 kartu terpisah berjauhan: Data (db) · Keamanan (shield) · Tampilan aplikasi (design) · AI
  (sparkles) nyala tepat kata; pas "bakalan menyatu" keempatnya meluncur ke tengah jadi satu kartu besar emas. `fade_in=0.5`.
- **g48-fullstack** (G) "jalan karier yang paling masuk akal buat orang di bidang teknologi itu jadi full stack. Full stack itu artinya kamu bisa ngerjain
  satu project dari ujung ke ujung, mulai dari ngobrol sama klien, ngerancang alurnya, bikin tampilannya, bikin sistem di belakangnya, sampai aplikasinya
  jalan dan dipakai orang": bigt "Full stack" + kartu kamus "FULL STACK = bisa ngerjain satu project dari ujung ke ujung"; satu garis panjang horizontal
  dengan 5 titik/ubin nyala tepat kata: Ngobrol sama klien (chat) → Rancang alur (map) → Tampilan (design) → Sistem belakang (server) → Jalan & dipakai
  (rocket); titik cahaya jalan sepanjang garis.
- **g49-macet** (G) "Kalau kamu cuma pegang satu bagian, kamu bakal jadi titik macet. Semua kerjaan nunggu kamu, padahal bagian lainnya udah bisa jalan pakai
  otomasi. Di perusahaan besar posisi yang fokus di satu bidang mungkin masih ada. Tapi makin lama makin banyak bagian dari kerjaan itu yang diambil alih
  otomasi": ubin "Kamu" (user) di tengah garis; kartu-kartu kerjaan numpuk antre di depannya (count antrean naik) + label merah "titik macet" pas
  "titik macet"; ubin lain di garis jalan otomatis (zap, hijau/emas) pas "jalan pakai otomasi"; fase 2 ubin "Perusahaan besar · spesialis" (server)
  muncul pas "perusahaan besar", lalu bagian-bagiannya satu per satu berubah jadi ikon zap pas "diambil alih otomasi". `fade_out=0.5`.
- **a50-siap** (A) "makin cepat kamu biasa megang project dari awal sampai akhir, makin siap kamu ngadepin perubahan di dunia teknologi beberapa tahun ke depan.
  Kabar baiknya, dengan bantuan AI, belajar jadi full stack sekarang jauh lebih gampang dari sebelumnya": kiri kata kinetik "Dari awal sampai akhir" pas
  "awal sampai akhir"; kanan kartu emas "Belajar full stack sekarang jauh lebih gampang" + logo Claude kecil (kit.claude) pas "kabar baiknya".
- **g52-mulai** (G) "Kalau kamu ingin memulai, caranya sederhana. Cari satu bisnis: bisnis kamu sendiri, kantor tempat kamu kerja, atau bisnis teman kamu. Terus
  tanya satu pertanyaan ini ke pemiliknya: data apa aja yang setiap hari kamu salin dari satu aplikasi ke aplikasi lain? Dari pertanyaan itu nanti bisa
  jadi project AI pertama kamu": fase 1 3 chip tepat kata: Bisnis sendiri (box) · Kantor tempat kerja (server) · Bisnis teman (users); fase 2 kartu
  pertanyaan BESAR (kaca, kutip emas) "“Data apa aja yang tiap hari kamu salin dari satu aplikasi ke aplikasi lain?”" pas "tanya satu pertanyaan";
  fase 3 ADEGAN BENANG MERAH kecil (3 jendela chat → Excel → pembukuan) dengan panah merah "copy-paste" berubah jadi garis emas "otomatis" pas
  "project AI pertama kamu" + label "Project AI pertama kamu". Sebelumnya g51 (G). `fade_out=0.5`.
- **a53-komen** (A, 5 dtk) "tulis di kolom komentar dari 6 jenis project tadi, mana yang paling pengen kamu pelajari duluan": kanan kartu kolom komentar
  (ikon comment) berisi daftar 6 nama project kecil; satu baris tersorot emas bergantian (2–3 kali) + kursor ketik "Saya pilih nomor …" (tanpa nama orang).
