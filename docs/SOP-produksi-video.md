# SOP produksi video — YouTube 16:9 dan Reels 9:16

Ini urutan kerja yang saya pakai buat tiap video di channel DIGIFANA. Bagian yang khusus brand saya udah diganti jadi "brand kamu". Ikutin dari atas ke bawah.

## 0. Bahan yang harus ada sebelum mulai

| Bahan | Isinya |
|---|---|
| `naskah-teleprompter` | Kalimat yang kamu baca ke kamera + catatan visual tiap bagian + daftar fakta yang udah dicek beserta link sumbernya. |
| `RAW.mp4` | Take kamu. Ini **otoritas** buat durasi dan ucapan, bukan naskahnya. Orang hampir selalu improvisasi waktu rekam. |
| `brand/DESIGN.md` | Warna, font, logo, dan aturan aksen brand kamu. |
| Link sumber | Halaman resmi, repo, berita, atau dokumentasi yang mau kamu tampilkan sebagai bukti di layar. |

## 1. Naskah yang gampang diedit

Naskah yang bagus buat gaya ini adalah naskah yang **ngasih bahan ke grafis**. Tiap kalimat sebaiknya punya salah satu dari ini: angka, nama orang + jabatan, daftar, sesuatu yang diketik atau dicari, proses kerja, atau satu kata kunci yang bisa jadi teks raksasa. Kalimat yang isinya cuma perasaan susah dibikinin grafis, jadi biarin itu jadi beat muka (A).

Contoh pasangan baris naskah → komponen ada di skill `gaya-edit-premium` (`references/komponen.md`). Tempo ngobrol rata-rata ±3 kata per detik, jadi 1.000 kata ≈ 5,5 menit.

## 2. Rekam take

- Kamera diam di tripod. Zoom yang beda-beda antar bagian bikin posisi kepala geser, dan kamu harus ngukur ulang tiap beat.
- Latar polos atau rapi. Matte (potongan badan kamu buat efek kata di belakang kepala) jauh lebih bersih kalau latarnya gak ramai.
- Rekam 4K kalau bisa. Muka tetap tajam walau di-zoom.
- Kasih jeda satu detik di antara bagian. Jeda itu jadi titik potong yang enak.

## 3. Transkrip kata per kata

Whisper `large-v3` dengan daftar kosakata (`--prompt`) berisi nama produk dan istilah di video kamu. Hasilnya `analysis/words-l3.json` (tiap kata + detik mulai dan selesai) dan `analysis/transcript-l3.txt` (per kalimat). Catat kata yang salah dengar di `KIT.md`. Di kode, frasa pencari waktu pakai ejaan whisper, sedangkan teks di layar pakai ejaan yang benar.

## 4. Rencana visual (PLAN.md)

- Tentukan **benang merah**: satu elemen yang balik lagi beberapa kali (misalnya rel kronologi tanggal, papan skor, atau tangga level).
- Pecah video jadi beat. Dua mode: **A** muka penuh + elemen di sisi kosong, **G** grafis penuh. Muka kelihatan ±20–40% durasi YouTube, lebih banyak di Reels.
- Tiap beat dapat: id, mode, frasa pembuka, isi visual, komponen, dan SFX.
- Tunjukin PLAN ke pemilik video sebelum lanjut. Ngubah rencana jauh lebih murah daripada ngubah 50 beat yang udah jadi.

## 5. Bikin beat

- Satu file `scripts/beats_pN.py` per bagian. Kalau videonya panjang, tiap bagian bisa dikerjain sub-agen Claude yang berbeda secara paralel.
- Elemen muncul pas katanya diucap. Momen padat: elemen baru tiap 0,3–0,7 detik. Adegan baru tiap 2–4 detik.
- Masuk: blur → tajam + sedikit memantul. Keluar: zoom-out + blur. Transisi antar beat = **potong keras** dengan kilat, pita cahaya, atau glitch. Jangan crossfade.
- Satu aksen warna per layar. Kata paling penting aja yang pakai aksen.
- UI karangan (chat, notifikasi, dashboard contoh) wajib label `ILUSTRASI`. Screenshot halaman asli wajib pil sumber + tanggal.

## 6. Cek per beat, sebelum render

Snapshot tiap beat di beberapa detik (`sheetsnap.py` buat G, `facesnap.py` buat A). Buka gambarnya dan periksa:

- Teks gak ada yang kepotong atau keluar kanvas.
- Kata raksasa gak ketutup kepala di tengah kata ("PENG▮▮KIT" = gagal).
- Muka dan mulut gak ketutup elemen.
- Pita subtitle bawah kosong.

## 7. Audio

- Suara dibersihin dulu (`tools/voice_clean.py`): buang dengung rendah, kurangi noise, ratakan volume tanpa bikin napas ikut naik.
- Suara **dikunci**, SFX yang ngalah. Level SFX dipatok ke level suara di sekitarnya, bukan ke puncaknya.
- SFX renggang. SFX besar (boom, riser) maksimal sekali per ±20 detik.
- Master akhir ±−14 LUFS, puncak di bawah −1 dB. Musik latar cuma kalau berlisensi.

## 8. Render dan QA

1. Render semua segmen (`scripts/pipeline_final.sh`).
2. Lembar QA dua frame per beat (`scripts/qa_final.py`).
3. Cek **pasangan frame di tiap titik potong**. Glitch satu frame (slot video hitam, elemen telat muncul) paling sering ada di situ.
4. Cek file akhir: `ffprobe` (ukuran, fps, durasi), decode penuh tanpa error, gak ada frame hitam, loudness sesuai target.

## 9. Paket upload

| File | Isi |
|---|---|
| video final | 16:9 ukuran take (biasanya 3840×2160 atau 1920×1080), 30 fps |
| `subtitle.srt` | Subtitle bahasa kamu, buat diupload terpisah ke YouTube |
| judul + deskripsi | Judul utama + 3 alternatif, deskripsi dengan chapter per bagian, link sumber, kredit kalau videonya saduran |
| thumbnail | 1280×720, skill `gaya-thumbnail-youtube`, di bawah 2 MB |
| catatan rilis | Mana yang asli dan mana yang ilustrasi, angka yang perlu dicek, perbaikan saat QA |

Contoh lengkapnya ada di `video-projects/*/final/`.

## 10. Reels dari video YouTube

Video YouTube yang udah jadi bisa dipotong jadi 4–6 reel 9:16 pakai `templates/reels-dari-youtube`:

- Pilih potongan yang berdiri sendiri: ada hook di 3 detik pertama, ada satu ide utuh, ada penutup.
- Titik potong di celah sunyi, bukan di tengah kata.
- Tiap reel dapat judul hook di atas, caption kata per kata, kartu CTA di akhir, dan cover 9:16.
- Caption 4 platform (Instagram, TikTok, YouTube Shorts, Facebook) dalam satu file.

Reel yang dibikin dari nol (take vertikal sendiri) pakai `templates/reel-hyperframes-9x16`. Tiga mode layarnya: **S** panel grafis atas + kartu presenter bawah, **F** muka penuh, **G** grafis penuh.

## 11. Jebakan yang udah pernah kena

- Elemen yang tampil sejak detik 0 jangan dikasih `tl.set(autoAlpha:0, 0)` lalu `tl.set(autoAlpha:1, 0)`. Snapshot kelihatan normal, tapi renderer nyembunyiin elemennya sepanjang video. Selalu bandingin satu frame hasil render asli dengan snapshot.
- `<video data-start>` jangan ditaruh di dalam elemen yang juga punya `data-start`.
- SVG yang pakai animasi SMIL gak ikut kerender. Animasi pakai GSAP.
- Klip demo yang diawali fade dari hitam: potong ulang dari frame yang udah kebuka, jangan geser `data-media-start` ke area fade.
- `at('frasa')` tanpa `after` ngambil kemunculan pertama di seluruh video. Label bisa nongol di detik pertama.
- Nama kelas CSS generik (`.bar`, `.card`, `.row`) bentrok sama `lib.css`. Pakai awalan id beat.
- Python 3.14 belum bisa masang semua paket. Pakai 3.13.
