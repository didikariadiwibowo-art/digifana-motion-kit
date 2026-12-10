# YT 4 Des 2026 — Satu Aplikasi Mati, Gaji Gagal Cair: Pelajaran dari Insiden Mekari

Tonton: [youtu.be/8AQNv4CYZ4s](https://youtu.be/8AQNv4CYZ4s) · YouTube 16:9, 6 menit 44 detik, 3840×2160, 30 fps. File mp4-nya ada di halaman Releases repo ini.

Video berita/kronologi: gangguan layanan Mekari akhir November 2026, dirangkum hari per hari dari sumber resmi dan media. Isinya bersumber dari informasi publik per 3 Desember 2026 pukul 16.30 WIB.

## Kenapa rig ini layak dipelajari

Ini video pertama yang pakai **gaya edit premium penuh** (skill `gaya-edit-premium`), dan jadi acuan gaya buat video-video sesudahnya.

- **Kata raksasa di belakang kepala.** Di beat muka (A), kata kunci Unbounded raksasa masuk huruf per huruf, lalu badan saya dipotong pakai matte dan ditaruh di depannya. Kodenya `b.giant(...)` di `scripts/gaya.py`, matte dari `tools/matte.py`, posisi kepala diukur `scripts/headbox.py`.
- **Benang merah rel kronologi.** `b.daytrack(...)` nampilin rel tanggal 24 November → 3 Desember yang balik lagi tiap babak, dengan playhead yang geser.
- **Transisi potong keras**: kilat, pita cahaya (`b.streak`), dan glitch negatif (`b.glitch`), bukan crossfade.
- **53 beat** (17 A, 36 G) dengan 242 SFX dari pustaka `assets/sfx/tiruan/`.
- **Plate sumber asli** dari halaman pengumuman resmi dan berita, masing-masing dengan pil sumber + tanggal. Halaman yang nolak browser otomatis gak diakalin, cukup ditulis sebagai pil sumber teks.

## Urutan baca

1. `naskah-teleprompter.md` — naskah dengan arahan visual per bagian (G01, G02, …).
2. `motion-edit/KIT.md` — aturan rig, pelajaran dari kesalahan yang udah kejadian, daftar komponen gaya premium beserta cara pakainya.
3. `motion-edit/PLAN.md` — benang merah dan rencana tiap beat.
4. `motion-edit/scripts/timeline.py` — daftar 53 beat: id, mode, frasa pembuka.
5. `motion-edit/scripts/beats_p0.py` — beat acuan yang paling lengkap.
6. `motion-edit/_acuan2nov/` — beat dari video sebelumnya yang dijadikan contoh pola.
7. `final/paket-youtube.md` — judul, deskripsi, chapter, komentar yang di-pin, dan tag.

## Yang gak ikut

Take mentah (±2 GB), matte per beat, hasil render, screenshot plate (`plates/*.png`), dan 5 SFX mp3 berlisensi Pixabay.
