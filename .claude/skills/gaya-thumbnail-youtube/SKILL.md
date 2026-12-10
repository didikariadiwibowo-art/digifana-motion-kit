---
name: gaya-thumbnail-youtube
description: Bikin thumbnail YouTube DIGIFANA / @dikawbo yang bikin orang klik — muka Dika dipotong dari take, teks 1–4 kata, logo/ikon/screenshot asli sesuai konteks, 4–6 varian dari arketipe berbeda (awan logo, kata raksasa di belakang kepala, bukti UI, angka, daftar bernomor, garis waktu), dirender ke JPG 1280×720 plus pratinjau ukuran feed. Hasil bedah thumbnail dua channel referensi (AI automation + personal branding), sudah diterjemahkan ke brand DIGIFANA. Pakai skill ini setiap kali Dika minta thumbnail, cover, sampul, atau "variasi thumbnail" untuk video YouTube, long-form, atau tutorial — termasuk kalau dia cuma bilang "bikinin thumbnailnya juga" di akhir permintaan edit video, minta "ganti muka thumbnail", "kasih logo di thumbnail", atau kirim screenshot channel orang sebagai acuan gaya thumbnail.
---

# Gaya thumbnail YouTube DIGIFANA

Thumbnail punya satu tugas: bikin orang berhenti scroll dan klik. Judul menjelaskan isi video; thumbnail
memancing rasa. Skill ini berisi hasil bedah dua channel referensi, kelas CSS siap pakai yang sudah ikut brand,
dan script yang merender varian sekaligus menunjukkan tampilannya di ukuran feed asli.

| File | Isi | Baca kalau |
|---|---|---|
| `references/bedah-referensi.md` | 8 pola bersama, tabel per thumbnail referensi, terjemahan ke brand, daftar penyebab gagal | Selalu, sebelum mendesain |
| `references/arketipe-layout.md` | Aturan geometri + arketipe A–H dengan potongan HTML, cara memilih 4–6 varian | Saat menulis varian |
| `references/aset-logo.md` | Sumber logo yang boleh, cara ambil, aturan merek yang lagi kena musibah | Kalau varian butuh logo/ikon/screenshot |
| `assets/base.css` | Kelas kanvas: `.dika`, `.h`, `.hl`, `.giant`, `.chrome`, `.tile`, `.ikon`, `.shot`, `.panel`, `.chip`, `.num` … | Dimuat otomatis oleh `build.mjs` |
| `assets/contoh/` | 6 varian jadi (video Mekari, 4 Des 2026) | Titik awal tiap arketipe |

## Aturan yang gak boleh dilanggar

- **Brand DIGIFANA**: latar #0A0A0A, aksen kuning keemasan #FF991C dengan teks hitam di atasnya, Unbounded 700
  untuk teks utama, Inter 700 untuk pendukung, JetBrains Mono untuk label. Merah cuma untuk gagal/ditutup/✗.
  Serif miring dari referensi diganti Inter miring (`.it`) atau blok sorot (`.hl`).
- **Muka dipilih Dika.** Ambil kandidat, kirim grid bernomor, tunggu Dika pilih nomornya. Jangan pilih sendiri.
  Ekspresi yang dicari: netral serius, mulut tertutup, mata ke kamera.
- **Logo dan screenshot harus asli** (lihat `references/aset-logo.md`). Gak boleh digambar ulang, diketik ulang,
  atau dibuat AI. UI karangan diberi label `ILUSTRASI`.
- **Teks thumbnail = bahasa lisan rapi** (saya/kamu, gak/udah/lakuin), 1–4 kata utama, gak mengulang judul.
- Yang ditiru dari referensi cuma cara kerjanya. Muka, nama, logo channel, dan desain persis kreator lain gak dipakai.
- Klaim di thumbnail (angka, status) harus benar saat video tayang.
- **Teks thumbnail dan judul harus awet (timeless).** Hindari tanggal dan status sementara ("belum pulih", "update 3 Des"),
  karena video YouTube ditonton berbulan-bulan. Tanggal dan status cukup ditulis di deskripsi/chapter. Koreksi Dika 4 Des 2026:
  "Belum pulih?" + chip tanggal diganti jadi "Bisnis kamu aman?".

## Alur kerja

Folder kerja: `<project video>/thumbnail/` (sejajar `motion-edit/`, `youtube/`).

1. **Kumpulkan bahan.** Judul final, durasi, dan janji utama video (dari paket YouTube atau naskah). Tulis judul
   ke `judul.txt` dan durasi ke `durasi.txt`; dua file ini dipakai di pratinjau feed.
2. **Kandidat muka.**
   ```bash
   S=~/.claude/skills/gaya-thumbnail-youtube/scripts
   node $S/kandidat.mjs <take.mp4> . 24 <words.json>   # words.json opsional: ambil frame di jeda bicara
   ```
   Kirim `grid-kandidat-wajah.jpg` ke Dika (SendUserFile), lalu tunggu nomornya. Kalau take-nya resolusi lain
   (bukan 3840×2160), sesuaikan `width` di `.dika` supaya muka tetap ±45 % tinggi frame.
3. **Aset konteks.** Simpan di `aset/`: logo merek, ikon produk, screenshot layar asli. Sumber tercepat biasanya
   plate yang sudah dipotong untuk motion graphic video yang sama; kalau belum ada, pakai `ambil-logo.mjs`.
4. **Tulis 4–6 varian** di `varian/<n>-<nama>.html`, tiap varian dari arketipe berbeda dan dengan sudut teks
   berbeda (`references/arketipe-layout.md` § "Cara memilih"). Salin dari `assets/contoh/` lalu sesuaikan.
5. **Render dan periksa.**
   ```bash
   node $S/build.mjs .            # semua varian; tambahkan nama varian untuk render sebagian
   ```
   Hasilnya `out/<nama>.jpg` (1280×720, < 2 MB), `out/_pilih.jpg` (lembar pilih bernomor), dan `out/_feed.jpg`
   (beranda 360 px, saran samping 168 px, tes sipit abu-abu + blur). **Baca `_feed.jpg` dulu.** Perbaiki varian
   yang teks utamanya gak kebaca di 168 px, yang mukanya tertutup, atau yang objek kuncinya kena badge durasi.
   Render ulang sampai semua lolos, lalu cek daftar gagal di `references/bedah-referensi.md` § 5.
6. **Kirim ke Dika.** `_pilih.jpg` + `_feed.jpg`, minta nomor varian. Sarankan fitur **Test & compare** di YouTube
   Studio untuk 3 varian teratas, karena YouTube sendiri yang ngukur mana yang paling banyak diklik.
7. **Final.** Varian terpilih disalin jadi `thumbnail-<slug>.jpg` di folder final project. Revisi menimpa file yang
   sama, jangan bikin `-v2`.

## Tips buat take berikutnya

Muka terbaik buat thumbnail jarang muncul di tengah bicara. Sarankan Dika merekam 5 detik pose khusus setelah
take selesai: netral serius menatap kamera, senyum tipis, dan pose mikir (tangan di dagu), dengan lampu dan
latar yang sama. Pose itu jadi kandidat pertama di langkah 2.

## Kalau Dika kirim referensi baru

Bedah dengan cara yang sama: catat isi, pola, dan alasannya per thumbnail di tabel baru
`references/bedah-referensi.md`, lalu tambahkan arketipe baru ke `references/arketipe-layout.md` kalau polanya
belum ada. Jangan simpan gambar referensinya di skill.
