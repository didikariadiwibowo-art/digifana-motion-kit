# PLAN — rencana visual per beat (4 DES VID 1 YT · insiden siber Mekari)

Waktu beat: `.venv/bin/python scripts/timeline.py`. Ucapan + detik: `analysis/beat-words.md`. Rencana ini ARAH, bukan kurungan: ide yang lebih kuat
boleh asal nempel ke ucapan, ikut KIT.md, dan benang merah di bawah tetap konsisten. Muka (A) = jeda napas: 1 kata raksasa di belakang kepala
+ maks 1–2 elemen depan. Grafis (G) = satu ide per adegan, besar, berani.

## BENANG MERAH (wajib konsisten antar agen)
1. **Dua admin** (pembuka, dipanggil ulang g50): kartu kaca kiri **Admin HR** (ikon `user`, isi: tombol "Cairkan gaji" → status merah "GAGAL")
   dan kartu kaca kanan **Admin CS** (ikon `chat`, isi: tumpukan gelembung chat pelanggan + badge merah angka + teks "maintenance"). ILUSTRASI.
2. **Kata "maintenance"**: muncul di a04 (raksasa di belakang kepala), dibalik di a20 ("pemeliharaan" dicoret → "serangan siber"), dipanggil ulang g48
   (jendela plate `pl-mt` "We'll be right back").
3. **Rel kronologi K12** `b.daytrack(t, cur, prev)` di bawah layar tiap pindah hari: g09 (cur '24'), g14 ('25', prev '24'), g21 ('26', prev '25'),
   g27 ('27', prev '26'), g28 ('30', prev '27'), g30 ('3', prev '30'). Posisi default (x 160, y 700, w 1600) — kalau adegan butuh ruang, boleh
   y 760 atau dikecilin w 1400 x 260, tapi tetap rel yang sama.
4. **Produk Mekari** = kartu produk ASLI `app-talenta/-qontak/-jurnal/-sign/-flex.png` (screenshot situs Mekari). Urutan tetap: Talenta, Qontak,
   Jurnal, Sign, Flex. Klikpajak (gak ada gambar) = `b.apptile('Klikpajak', ..., ic='file')`. Status: ditutup = stempel merah `DITUTUP`,
   terbatas = pil kuning keemasan `OPERASI TERBATAS`, pemulihan = pil merah `MASIH DIPULIHKAN`.
5. **Hitungan 3**: tiga alasan (g33–g35) = kartu kaca bernomor 1/3, 2/3, 3/3 (Unbounded besar `goldtxt` + judul); tiga pertanyaan (g36) = 3 kartu
   + stempel `BELUM DIJAWAB`; tiga langkah (g38–g42) = checklist 3 baris yang centangnya nyala satu-satu (rel checklist sama dipakai g38, g39, g40,
   g42 — tiap beat nampilin checklist kecil di kiri atas dengan langkah aktif nyala). Dua pelajaran (g43–g49) = label `PELAJARAN 1/2`, `2/2`.

---
## Koordinator — beats_p0.py: a01-hr, g02-gagal, g03-cs, a04-maint, g05-judul, g06-mekari, g09-babak1, g14-babak2, g53-end

## Agen 1 — beats_p1.py (37,2–124,8 dtk): a07-serangan, g08-status, g10-email, a11-tgl25, g12-jadwal, a13-biasa, g15-keluhan, g16-surat, g17-pihak3, a18-ig, g19-lima
- **a07-serangan** (A) "Ternyata, tulisan maintenance tadi bukan perawatan sistem biasa. Itu adalah awal dari serangan cyber": `lm_shade` full;
  small "ternyata" + giant chrome "BUKAN" ... lalu out → giant goldtxt "SERANGAN SIBER" (2 baris kiri-kanan kepala: "SERANGAN" kiri, "SIBER" kanan)
  pas "serangan cyber"; `glitch` pas "serangan" + `silhouette` (1 dari 3 jatah). Sebelumnya g06 (G) cut.
- **g08-status** (G) "sampai tanggal 3 Desember sore ini belum ada satu layanan Mekari yang statusnya kembali normal": plate `pl-st-head` masuk,
  `focus` + `mark` "3 Desember 2026, 16.30 WIB" pas "3 Desember sore"; giant/blok "belum ada yang kembali NORMAL" (kata NORMAL dicoret `strike`
  merah pas "kembali normal"). srcpill. `flash_out` (sesudahnya g09 G, boleh streak).
- **g10-email** (G) "Hari itu, Mekari mengirim email ke pengguna Talenta dan Flex. Isinya pemeliharaan darurat di fitur pencairan gaji, mulai malam
  itu sampai jam 9 pagi besok harinya": daytrack kecil masih '24' di bawah (tanpa geser); kartu email kaca (ILUSTRASI) masuk 3D: pengirim "Mekari",
  kepada "Pengguna Talenta & Flex" (2 kartu produk asli kecil), subjek "Pemeliharaan darurat · fitur pencairan gaji" (blok K19 pas "pemeliharaan
  darurat"), baris jam "malam ini → 09.00 WIB besok" dengan jam analog/hitung pas "jam 9 pagi". srcpill "Inilah.com · 26 Nov 2026".
  Sesudahnya a11 (A) → `flash_out`.
- **a11-tgl25** (A) "Tapi masalahnya kemudian muncul. Besoknya tanggal 25, dan itu adalah tanggal gajian buat banyak perusahaan": giant goldtxt "25"
  sangat besar (size 260) di kiri kepala pas "tanggal 25", small "besoknya tanggal"; blok kanan "tanggal gajian" pas "tanggal gajian".
- **g12-jadwal** (G) "Gaji yang jadwal cairnya jatuh di jam pemeliharaan bisa berstatus gagal. Mekari bilang gaji yang gagal bakal diproses ulang
  otomatis": linimasa jam horizontal (malam 24 → 09.00 25) dengan blok abu "JAM PEMELIHARAAN"; 3 baris jadwal gaji (DATA CONTOH: "PT A · 07.00",
  "PT B · 08.30", "PT C · 10.00") — yang jatuh di jendela pemeliharaan berubah merah "GAGAL" pas "berstatus gagal"; lalu ikon `refresh` muter +
  chip "diproses ulang otomatis" pas "diproses ulang otomatis". ILUSTRASI. Sesudahnya a13 → `flash_out`.
- **a13-biasa** (A) "Jadi waktu itu banyak orang yang mikir ini cuma gangguan teknis biasa": giant chrome "BIASA" (kanan kepala) + small "cuma gangguan
  teknis"; pil kecil kiri "waktu itu banyak yang mikir…" (K01 style).
- **g15-keluhan** (G) "Keluhan mulai rame di X dan Threads. Karyawan nanya gajinya ke HR, terus HR nanya ke Mekari": 4–6 pil komentar K01 jatuh
  beruntun (nama disamarkan "Pengguna X", "Pengguna Threads", isi wajar: "Gaji belum masuk, aplikasinya maintenance terus", "HR kantor juga
  belum dapat kabar") pas "keluhan mulai rame"; lalu rantai 3 ubin besar `Karyawan → HR → Mekari` (ikon users/user/app) dengan panah tergambar +
  gelembung "Gaji saya kok belum masuk?" pas "karyawan nanya". ILUSTRASI.
- **g16-surat** (G) "Rabu siang, CEO Mekari Suwandi Soh mengirim surat ke pengguna. Di surat itu, dia bilang timnya nemu aktivitas yang gak biasa di
  dalam sistem, termasuk di sistem pihak ketiga yang terhubung ke layanan Mekari": `lower3('Suwandi Soh', 'CEO Mekari')` (tanpa foto) pas nama;
  kartu kutipan besar (Inter italic, tanda kutip kuning keemasan): "…aktivitas tidak biasa … termasuk pada sistem pihak ketiga yang terhubung"
  — frasa "pihak ketiga" jadi blok K19 pas "pihak ketiga". srcpill "Surat CEO 25 Nov · dikutip Inilah.com & Katadata".
- **g17-pihak3** (G) "pihak ketiga itu maksudnya sistem milik perusahaan lain yang nyambung ke Mekari. Dan sampai sekarang nama perusahaannya belum
  diumumkan": diagram: ubin besar "Mekari" kiri ↔ garis cahaya ↔ ubin "Perusahaan lain" kanan (ikon `server`, nama = "???" blur) pas "perusahaan lain";
  kartu kamus "PIHAK KETIGA = sistem milik perusahaan lain yang nyambung ke Mekari"; stempel `BELUM DIUMUMKAN` pas "belum diumumkan".
  Sesudahnya a18 → `flash_out`.
- **a18-ig** (A) "Dan hari itu juga lewat Instagram, Mekari mengaku aktivitas tadi ternyata serangan cyber dari pihak luar": blok kiri "lewat Instagram"
  (ikon `insta` generik, BUKAN logo) pas "Instagram"; giant "PIHAK LUAR" (atau "SERANGAN SIBER" kalau beda dari a07 — pilih "DARI LUAR") di belakang
  kepala pas "dari pihak luar". srcpill kecil "Inilah.com & Katadata · 26 Nov".
- **g19-lima** (G) "Lima aplikasi langsung ditutup sementara, yaitu Qontak, Talenta, Jurnal, Sign, dan Flex. CEO-nya juga udah minta maaf karena
  keputusan ini langsung ganggu operasional bisnis pelanggannya": giant "5" goldtxt + small "aplikasi ditutup sementara"; lima kartu produk asli
  berjajar muncul PAS tiap nama diucap (urutan ucapan: Qontak, Talenta, Jurnal, Sign, Flex), tiap kartu langsung dicap `DITUTUP` merah kecil;
  fase 2 pas "minta maaf": kartu-kartu meredup, plate `pl-ceo-maaf` masuk + mark "permohonan maaf…" + srcpill "Update CEO Mekari · 30 Nov 2026"
  (di surat ini CEO "kembali" minta maaf). Sesudahnya a20 → `glitch(t1-0.17)`.

## Agen 2 — beats_p2.py (124,8–206,8 dtk): a20-berubah, g21-malware, g22-matikan, a23-keputusan, g24-infra, g25-rumah, a26-lambat, g27-bssn, g28-senin, a29-hariini, g30-status, g31-qontak
- **a20-berubah** (A) "Di titik ini, ceritanya berubah total. Yang awalnya disebut pemeliharaan ternyata adalah serangan cyber": small "awalnya disebut";
  giant chrome "PEMELIHARAAN" (kiri, size kecil 130 biar muat x 60..760? — atau 2 baris) → dicoret merah `strike` pas "ternyata" → out → giant
  goldtxt "SERANGAN SIBER" pas "serangan cyber" + `silhouette` (jatah ke-2). Atur huruf biar kebaca (lihat aturan kepala di KIT).
- **g21-malware** (G) "Terus di Kamis pagi, Mekari ngasih kabar baru. Sumber serangannya itu adalah malware, yaitu program jahat yang disusupkan ke dalam
  sistem": daytrack '26' prev '25' pas "Kamis pagi"; giant goldtxt "MALWARE" pas "malware" + `halftone` + `pixels` + `glitch` di kata itu;
  kartu kamus "MALWARE = program jahat yang disusupkan ke dalam sistem" (penghubung kecil Inter italic) pas "program jahat". srcpill
  "Update Mekari 26 Nov · dikutip Inilah.com".
- **g22-matikan** (G) "Mekari juga bilang, sejak insidennya ketahuan, sistemnya dimatiin buat mencegah adanya pergerakan data": ubin server besar
  (ikon `server`) menyala → tombol power ditekan (orb klik) → server meredup `dim` + stempel `DIMATIIN` pas "dimatiin"; titik-titik data yang tadinya
  jalan di garis berhenti/hilang pas "mencegah adanya pergerakan data"; blok "mencegah pergerakan data". srcpill sama g21. Sesudahnya a23 → `flash_out`.
- **a23-keputusan** (A) "Terus Mekari mengambil keputusan yang menurut saya paling penting. Mereka gak nyalain lagi server yang lama": small "keputusan
  paling penting"; giant chrome "SERVER LAMA" (SERVER kiri, LAMA kanan) pas "server yang lama" + stempel kecil depan `GAK DINYALAIN` (merah) pas
  "nggak nyalain". (Ucapan "menurutnya" = "menurut saya" di naskah; teks layar hindari atribusi, cukup "keputusan paling penting".)
- **g24-infra** (G) "Mereka bangun infrastruktur baru yang terpisah total dari sistem yang kena": dua blok isometrik/kaca: kiri "Sistem lama" merah redup
  (retak / stempel `KENA`), kanan "Infrastruktur baru" nyala kuning keemasan, ada celah lebar + garis putus "terpisah total" di antaranya pas "terpisah
  total"; lalu plate `pl-ceo-infra` kecil `mark` "infrastruktur baru" + srcpill "Surat CEO Mekari · 30 Nov 2026". Kartu kamus kecil
  "INFRASTRUKTUR = server & jaringan tempat aplikasi jalan".
- **g25-rumah** (G) analogi rumah (15,7 dtk, 4 fase, ILUSTRASI): (1) rumah (SVG garis sederhana, BUKAN ikon orang) + ikon topeng/`eye` merah
  "maling" masuk pas "kemasukan maling"; tanda tanya di dalam rumah pas "masih ngumpet di dalam atau udah pergi"; (2) gembok diganti (ikon `lock`
  ganti) + panah balik merah "bisa balik lagi" pas "ganti gembok"; (3) rumah baru nyala kuning keemasan di kanan, barang-barang (ikon `box`)
  jalan satu-satu dari rumah lama ke rumah baru, tiap barang berhenti di "pintu cek" (ikon `search` + centang) pas "tiap barang dicek dulu".
  Label kecil: rumah lama = "sistem lama", rumah baru = "infrastruktur baru", barang = "data & layanan". Sesudahnya a26 → `flash_out`.
- **a26-lambat** (A, 2 dtk) "Cara ini aman, tapi memang lambat": giant chrome "AMAN" kiri pas "aman", giant goldtxt "LAMBAT" kanan pas "lambat".
- **g27-bssn** (G) "Jumat tanggal 27, Mekari lapor resmi lewat email ke BSSN, yaitu Badan Siber dan Sandi Negara": daytrack '27' prev '26' pas "Jumat";
  plate `pl-antara` `focus`+`mark` "yang disampaikan melalui email pada Jumat, 27 November 2026" pas "lewat email"; kartu kamus "BSSN = Badan Siber
  dan Sandi Negara" pas "Badan Cyber". srcpill "ANTARA · 29 Nov 2026".
- **g28-senin** (G) "Senin tanggal 30, Talenta, Jurnal, Qontak, dan Sign mulai bisa dibuka lagi, tapi masih terbatas": daytrack '30' prev '27';
  4 kartu produk asli muncul pas nama diucap (Talenta, Jurnal, Qontak, Sign) dengan pil `OPERASI TERBATAS` kuning keemasan pas "masih terbatas";
  plate kecil `pl-ceo-30` mark "Kami telah memasuki tahap pemulihan…" + srcpill "Surat CEO Mekari · 30 Nov 2026". Sesudahnya a29 → `flash_out`.
- **a29-hariini** (A, 2 dtk) "Sekarang kita lompat ke hari ini": giant goldtxt "HARI INI" (HARI kiri, INI kanan) + `streak`.
- **g30-status** (G) "Per tanggal 3 Desember jam setengah 5 sore, status Talenta, Jurnal, Qontak, Sign sampai Flex masih operasi terbatas. Klikpajak,
  aplikasi buat ngurus pajak, malah masih dalam tahap pemulihan": daytrack '3' prev '30'; plate `pl-st-head` mark "3 Desember 2026, 16.30 WIB";
  lalu papan status: 5 kartu produk asli + pil `OPERASI TERBATAS` nyala beruntun pas nama; apptile Klikpajak + pil merah `MASIH DIPULIHKAN` pas
  "Klikpajak"; kartu kamus kecil "Klikpajak = aplikasi buat ngurus pajak". srcpill "mekari.com/announcement · 3 Des 2026, 16.30 WIB".
- **g31-qontak** (G) "Kalau kamu pakai Qontak, fitur utamanya udah bisa dipakai lagi, yaitu chat pelanggan, chatbot, dan broadcast. Tapi sebagian fitur
  lain masih dipulihkan": plate `pl-st-qontak` focus + mark "Chatbot & AI Agent, CRM, dan broadcast"; 3 chip hijau-centang (pakai kelas `on`)
  "Chat pelanggan" · "Chatbot" · "Broadcast" pas tiap kata; chip redup "Fitur lain · masih dipulihkan" pas "sebagian fitur lain" + mark
  "sementara beberapa fitur…". srcpill. Sesudahnya a32 → `flash_out`.

## Agen 3 — beats_p3.py (206,8–308,2 dtk): a32-lama, g33-alasan1, g34-alasan2, g35-alasan3, g36-tanya, a37-hoaks, g38-3hal, g39-langkah1, g40-langkah2, a41-penipuan, g42-panduan
- **a32-lama** (A) "Terus kenapa kok ini lama banget? Dari semua data yang saya kumpulin ada 3 alasannya": giant chrome "KENAPA LAMA?" (KENAPA kiri,
  LAMA? kanan) pas "kenapa"; blok depan "3 alasan" pas "3 alasannya".
- **g33-alasan1** (G) "Pertama, Mekari gak benerin sistem lama tapi bangun ulang dari nol. Gila kan? Tapi layanan baru dinyalain setelah lolos evaluasi
  keamanan bareng ahli keamanan siber independen": kartu besar nomor "1/3" goldtxt + judul "Bangun ulang dari nol" pas "bangun ulang dari nol"
  (ikon `wrench` dicoret "benerin sistem lama" → ikon `layers` "bangun ulang"); fase 2: 3–4 ubin layanan antre lewat "gerbang evaluasi keamanan"
  (ikon `shield`) dan nyala satu-satu pas "lolos evaluasi keamanan"; plate `pl-ceo-infra` mark "pakar keamanan siber independen" pas "ahli keamanan
  cyber independent" + srcpill "Surat CEO Mekari · 30 Nov 2026".
- **g34-alasan2** (G) "Kedua, produk Mekari saling nyambung dan nyambung juga ke sistem di luar Mekari, misalnya Direktorat Jenderal Pajak, WhatsApp sampai ke
  marketplace. Setiap sambungan itu harus dipasang ulang dan dicek satu per satu": kartu "2/3" + judul "Semua saling nyambung"; jaringan: 6 ubin produk
  di tengah saling disambung garis cahaya pas "saling nyambung"; 3 ubin luar (DJP ikon `file` + label "DJP (pajak)", WhatsApp ikon `wa`, Marketplace
  ikon `box`) masuk pas tiap nama, disambung garis; fase akhir: garis-garis putus semua, lalu nyambung lagi satu per satu dengan centang kecil pas
  "dicek satu per satu" (stagger jelas). Mini plate `pl-st-klikpajak` mark "Direktorat Jenderal Pajak (DJP)" boleh sebagai bukti + srcpill.
- **g35-alasan3** (G, 18 dtk) "Ketiga, investigasi forensiknya belum selesai. Forensik digital itu kerjanya seperti detektif tapi di dunia digital.
  Tujuannya nyari tahu penyerang masuk dari mana, ngapain aja, dan data apa aja yang sempat disentuh. Kalau selama itu belum jelas, membuka semua
  layanan sekaligus akan berisiko": kartu "3/3" + judul "Forensik belum selesai" + progress bar yang macet (mis. "investigasi berjalan…") pas
  "belum selesai"; kartu kamus "FORENSIK DIGITAL = kerja detektif di dunia digital" (ikon `search` kaca pembesar besar menyapu) pas "detektif";
  tiga pertanyaan detektif muncul satu-satu pas tiap frasa: "Masuk dari mana?" · "Ngapain aja?" · "Data apa yang disentuh?"; fase akhir: semua
  layanan dinyalain sekaligus → tanda bahaya merah "berisiko" pas "berisiko". Plate `pl-cnbc3` mark "investigasi forensik selesai…" atau
  `pl-ceo-infra` mark "ahli forensik digital" + srcpill.
- **g36-tanya** (G) "Makanya ada 3 pertanyaan yang sampai sekarang masih belum dijawab. Ada data pelanggan yang bocor atau enggak? Malware jenis apa
  yang dipakai? Siapa pihak ketiga yang ikut kena?": 3 kartu kaca besar berjajar (ikon `db`, `alert`/`spark`, `server`) dengan pertanyaan, muncul
  pas tiap pertanyaan diucap, tiap kartu dicap `BELUM DIJAWAB` (kuning keemasan `on`, bukan merah) setelah pertanyaannya selesai. Judul kecil
  "3 pertanyaan yang belum dijawab". Sesudahnya a37 → `flash_out`.
- **a37-hoaks** (A) "Jadi kalau belum ada pengumuman resminya, tolong jangan ikut nyebar kabar soal data bocor": small "sebelum ada pengumuman resmi";
  giant goldtxt "JANGAN NYEBAR" (JANGAN kiri, NYEBAR kanan) pas "jangan ikut nyebar"; blok depan "kabar soal data bocor" pas "data bocor".
- **g38-3hal** (G) "Kalau kamu atau kantor kamu pakai Mekari, ada 3 hal yang perlu kamu lakukan sekarang": title3('kalau kamu pakai Mekari', '3 HAL',
  'yang perlu kamu lakuin sekarang') → lalu checklist 3 baris kosong (1 Hapus cache & ganti password · 2 Cek ulang transaksi · 3 Waspada penipuan)
  muncul cepat. Checklist ini = BENANG MERAH g39/g40/g42 (posisi & gaya sama).
- **g39-langkah1** (G) "Pertama, hapus cache browser kamu, terus ganti password. Cache itu file sementara yang disimpan di browser. Setelah itu login cuma
  lewat aplikasi atau situs resminya Mekari": checklist kecil kiri atas (langkah 1 aktif); jendela browser ILUSTRASI: tombol "Hapus cache" diklik
  orb pas "hapus cache", field password diketik titik-titik pas "ganti password"; kartu kamus "CACHE = file sementara yang disimpan browser";
  plate `pl-st-reset` mark "clear cache browser dan lakukan reset password" + srcpill; akhir chip "login cuma lewat aplikasi / situs resmi" + centang.
- **g40-langkah2** (G) "Kedua, coba kamu cek ulang semua transaksi selama gangguan. Jangan ulang bayar atau ulang cairin gaji sebelum statusnya jelas,
  biar gak kebayar dua kali": checklist (langkah 2 aktif); daftar 3 transaksi DATA CONTOH dengan kaca pembesar menyapu pas "cek ulang"; tombol
  "Bayar lagi" dan "Cairkan lagi" dicoret / stempel `TAHAN DULU` pas "jangan ulang bayar"; ilustrasi 2 struk dobel merah "kebayar dua kali" pas
  frasa itu. Plate `pl-st-cek` mark "Hindari pengulangan transaksi…" + srcpill. Sesudahnya a41 → `glitch(t1-0.17)`.
- **a41-penipuan** (A) "Kemudian yang ketiga, ini yang paling penting, hati-hati sama penipuan. Penipu itu suka numpang di momen seperti ini": small
  "yang paling penting"; giant goldtxt "PENIPUAN" pas "penipuan" + `silhouette` (jatah ke-3) atau glitch; blok depan "penipu numpang di momen kayak gini".
- **g42-panduan** (G) "Mekari udah nyatain mereka gak pernah minta password, kode OTP, data gaji, atau pembayaran lewat WhatsApp, telepon ataupun DM":
  checklist (langkah 3 aktif); kartu peringatan besar "Mekari GAK PERNAH minta:" lalu 4 pil merah muncul pas tiap kata (Password · Kode OTP · Data gaji
  · Pembayaran), baris "lewat:" 3 ubin (WhatsApp `wa`, Telepon `phone`, DM `chat`) pas tiap kata; plate `pl-pk-penipuan` mark "kata sandi, kode OTP,
  data payroll, dan informasi rekening" + srcpill "mekari.com/announcement · Panduan Keamanan". Kartu kamus kecil "OTP = kode sekali pakai buat
  masuk ke akun" (Dika gak ngucapin definisinya di take, tapi ada di naskah → boleh kecil).

## Agen 4 — beats_p4.py (308,2–399,5 dtk): g43-pelajaran, a44-satujalan, g45-numpuk, g46-cadangan, a47-kabari, g48-hari1, a49-terbuka, g50-balik, a51-tanya, g52-komen
- **g43-pelajaran** (G) "Kemudian terakhir, apa pelajaran yang dapat kita ambil bagi kita yang punya bisnis?": title3('terakhir', 'PELAJARAN',
  'apa yang bisa kita ambil buat yang punya bisnis?') + streak. Sesudahnya a44 → `flash_out`.
- **a44-satujalan** (A, 14 dtk) "Pelajaran pertama adalah jangan cuma punya satu jalan. Teman-teman harus sedia backup di saat penting. Memang cybersecurity
  ini masih belum banyak yang aware, terutama di teman-teman pengusaha atau bisnis UMKM": label depan kecil mono `PELAJARAN 1/2`; giant chrome
  "SATU JALAN" (SATU kiri, JALAN kanan) + small "jangan cuma punya" pas "jangan cuma punya satu jalan"; out → blok depan "sedia backup" pas "sedia
  backup"; fase 3 pil depan kanan "keamanan siber belum banyak diperhatiin — terutama pengusaha & UMKM" pas "belum banyak yang aware".
- **g45-numpuk** (G) "Kalau gaji, chat pelanggan, dan pembukuan kamu numpuk di satu sistem, satu gangguan aja bisa bikin bisnis kamu ikut berhenti":
  3 ubin (Gaji `coin`, Chat pelanggan `chat`, Pembukuan `book`) muncul pas tiap kata, lalu tersedot numpuk masuk ke satu kotak besar "SATU SISTEM"
  pas "numpuk di satu sistem"; kilat `glitch` pas "satu gangguan" → semua ubin merah `bad` + giant "BERHENTI" pas "ikut berhenti". ILUSTRASI.
- **g46-cadangan** (G) "Siapin rencana cadangan dari sekarang. Misalnya, pastiin bagian keuangan bisa transfer gaji manual lewat internet banking. Terus
  ekspor daftar kontak pelanggan secara rutin dan siapin nomor WhatsApp cadangan buat ngabarin mereka": title kecil "RENCANA CADANGAN" pas
  "rencana cadangan"; 3 kartu kaca bernomor muncul pas tiap frasa: (1) "Transfer gaji manual" sub "lewat internet banking" ikon `coin` ·
  (2) "Ekspor kontak pelanggan" sub "secara rutin" ikon `download` · (3) "Nomor WhatsApp cadangan" sub "buat ngabarin pelanggan" ikon `phone`.
  Tiap kartu dapat centang kuning keemasan. Sesudahnya a47 → `flash_out`.
- **a47-kabari** (A) "Nah, pelajaran kedua adalah kalau ada masalah, kabari pelanggan lebih awal": label `PELAJARAN 2/2`; giant goldtxt "KABARI" kiri +
  chrome "LEBIH AWAL" kanan (atau 2 baris) pas "kabari pelanggan lebih awal".
- **g48-hari1** (G, 16 dtk) "Di hari pertama yang dilihat pengguna cuma tulisan maintenance, dan itu bikin banyak orang bingung dan kesel, makanya mereka
  akhirnya pada speak up di Twitter, X, ataupun di Instagram. Nah, untungnya di hari yang sama Mekari terbuka soal serangannya dan CEO-nya juga minta maaf
  langsung ke pengguna": fase 1 jendela plate `pl-mt` ("We'll be right back") + giant chrome "maintenance" (callback a04) pas "tulisan maintenance";
  fase 2 pil komentar K01 (ILUSTRASI, nama disamarkan) muncul pas "bingung dan kesel" / "speak up"; fase 3 pas "untungnya": layar bersih, 2 kartu
  centang kuning keemasan "Terbuka soal serangan" · "CEO minta maaf langsung" + srcpill "Inilah.com & Katadata · 26 Nov 2026".
- **a49-terbuka** (A) "Nah, menurut saya pelanggan biasanya bisa nerima kabar buruk. Yang bikin mereka marah itu biasanya gak ada keterbukaan atau
  didiamkan": blok depan "pelanggan bisa nerima kabar buruk" pas frasa itu; giant goldtxt "DIDIAMKAN" (atau chrome "DIDIAMKAN" + small "yang bikin
  marah:") pas "didiamkan" — atur biar kebaca di belakang kepala (pertimbangkan size 150 dan dipecah "DIDIAM" / "KAN" kiri-kanan kalau perlu,
  atau letakkan utuh di kiri x 60..720 size 120).
- **g50-balik** (G) "Sekarang balik lagi ke admin HR dan admin CS di awal video tadi. Masalah terbesar mereka itu bukan cuma aplikasinya mati. Masalahnya,
  mereka gak punya rencana kalau aplikasinya mati": CALLBACK dua kartu admin dari pembuka (sama persis gaya g02/g03, lihat beats_p0 `admin_cards`)
  pas "admin HR dan admin CS"; "aplikasinya mati" dicoret pas "bukan cuma"; giant goldtxt "GAK PUNYA RENCANA" (2 baris) pas "gak punya rencana".
  Sesudahnya a51 → `flash_out`.
- **a51-tanya** (A) "Jadi minggu ini coba tanya satu hal ke tim kamu. Kalau aplikasi yang paling kita andalkan mati 3 hari, kira-kira kita bakal gimana?":
  small "minggu ini, tanya ke tim kamu"; kartu kaca depan kanan (x 1460..1880) kutipan pertanyaan Inter italic "Kalau aplikasi andalan kita mati
  3 hari, kita ngapain?" muncul pas pertanyaan; giant goldtxt "3 HARI" di belakang kepala pas "mati 3 hari".
- **g52-komen** (G) "Tulis di kolom komentar aplikasi apa yang paling bikin bisnis kamu lumpuh kalau besoknya mati": kotak kolom komentar besar
  (ILUSTRASI gaya YouTube generik, tanpa logo) dengan teks yang diketik sendiri "Aplikasi yang paling bikin bisnis saya lumpuh: …" pas "tulis di
  kolom komentar", orb klik tombol "Komentar"; giant chrome "KOMENTAR" kecil di atas. Sesudahnya g53 (G) → streak.
