# YT 7 Des 2026 — 39 Trik Claude Code dari Setup sampai Kerja Kayak Tim Anthropic

Tonton: [youtu.be/WYe6kZSuF4Q](https://youtu.be/WYe6kZSuF4Q) · YouTube 16:9, 22 menit 51 detik, 3840×2160, 30 fps. File mp4-nya ada di halaman Releases repo ini.

Video ini saduran dari video Nate Herk "39 Essential Claude Code Tricks". Kreditnya ada di deskripsi YouTube. Yang disadur isinya; take, naskah bahasa Indonesia, grafis, dan suaranya bikinan sendiri. Gaya grafisnya ngikutin tujuh pola yang sering dipakai Nate (kartu kaca, hub orbit, jendela browser 3D, tumpukan lapis, kursor + chat), dengan warna dan font DIGIFANA.

## Kenapa rig ini layak dipelajari

- **Video panjang bertipe daftar.** 39 trik dibagi ke 4 level. Tiap trik dibuka kartu nomor (`kNN`) dan tiap level dibuka kartu level (`lvN`). Kartu itu dibikin koordinator (`scripts/trik.py`, `scripts/tl_p0.py`), sedangkan isi tiap bagian dikerjain 8 sub-agen paralel (`scripts/beats_p1.py` … `beats_p8.py`, `scripts/tl_p1.py` … `tl_p8.py`).
- **169 beat**: 40 beat muka (A) dan 129 beat grafis (G), dengan 142 SFX.
- **Bukti asli di layar.** Dokumentasi Claude Code, blog Anthropic, dan postingan sumber ditangkap sebagai plate, lalu kalimat pentingnya disorot stabilo. Daftar halamannya di `motion-edit/plates/*.json` dan `motion-edit/analysis/plates-p*.md`.

## Urutan baca

1. `naskah-teleprompter.txt` — naskah yang saya baca, bagian cek fakta, dan daftar sumber.
2. `motion-edit/KIT.md` — aturan rig, daftar salah dengar whisper, semua helper.
3. `motion-edit/PLAN.md` — pembagian bagian ke 8 agen dan rencana tiap beat.
4. `motion-edit/scripts/beats_p0.py` + `trik.py` — kartu koordinator, acuan gaya.
5. Salah satu `motion-edit/scripts/beats_pN.py` sambil nonton bagian yang sama di YouTube. Detiknya bisa dicocokin dengan `motion-edit/analysis/transcript-l3.txt`.
6. `final/` — judul, deskripsi dengan 42 chapter, subtitle, dua varian thumbnail, dan catatan rilis.

## Yang gak ikut

Take mentah (±3 GB), matte, hasil render, screenshot plate (`plates/*.png`), dan 5 SFX mp3 berlisensi Pixabay. Rig ini buat dipelajari dan di-fork, bukan buat dirender ulang persis.
