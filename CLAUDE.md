# CLAUDE.md — aturan kerja di DIGIFANA Motion Kit

Repo ini dipakai buat ngedit video talking head (YouTube 16:9 dan Reels 9:16) jadi motion graphic lewat HyperFrames (HTML + GSAP → video).
Pemilik repo ini (murid) yang rekam take; kamu yang nyusun rencana visual, nulis kode tiap beat, render, dan QA.

## Baca dulu, sesuai tugas

| Tugas | Baca |
|---|---|
| Apa pun soal video | `docs/SOP-produksi-video.md`, lalu skill `hyperframes` |
| Gaya edit (kata raksasa, transisi, SFX) | skill `gaya-edit-premium` → `references/komponen.md` (K00–K19) dan `references/sfx.md` |
| Rig YouTube baru | `KIT.md` + `PLAN.md` rig contoh yang paling mirip (lihat tabel di bawah), lalu `scripts/core.py`, `kit.py`, `nate.py`, `gaya.py` |
| Reels dari video YouTube | `templates/reels-dari-youtube/README.md` |
| Reel mandiri 9:16 | `templates/reel-hyperframes-9x16/README.md` |
| Thumbnail | skill `gaya-thumbnail-youtube` |
| Warna, font, logo | `brand/DESIGN.md` (kalau belum ada, minta pemilik isi dari `brand/DESIGN.template.md`) |

Rig contoh:

| Rig | Pakai kalau | Ciri |
|---|---|---|
| `video-projects/yt-4-des-mekari-belum-pulih/motion-edit` | video ±5–10 menit, cerita/berita, butuh kata raksasa di belakang kepala | gaya edit premium penuh (`gaya.py`), matte per beat A, tirai krom, potong keras + glitch |
| `video-projects/yt-7-des-39-trik-claude-code/motion-edit` | video panjang bertipe daftar (trik, langkah, level) | kartu trik koordinator (`trik.py`, `tl_p0.py`), 8 agen paralel per bagian, plate halaman sumber |

## Brand

Jangan pakai warna, font, atau logo DIGIFANA di video pemilik repo kecuali dia minta. Rig contoh masih bermerek DIGIFANA (#0A0A0A, kuning keemasan #FF991C,
Unbounded/Inter/JetBrains Mono, `assets/img/digifana-logo.svg`). Waktu fork rig, ganti nilai itu di `assets/lib.css`, `scripts/kit.py`, `scripts/nate.py`, `scripts/gaya.py`, `scripts/core.py`, dan logo
di `assets/img/` dengan isi `brand/DESIGN.md`. Panduannya di `docs/ganti-brand.md`. Satu aksen per layar, teks di atas aksen pakai warna yang kontras.

## Alur fork rig ke take baru

1. Take ada di `video-projects/<nama>/RAW.mp4`. Salin `motion-edit/` rig contoh **tanpa** `analysis/`, `comps/`, `renders/`, `work/`, `plates/*.png`,
   lalu bikin `.venv` (`python3.13 -m venv .venv && .venv/bin/pip install -r ../../../requirements.txt`).
2. Ubah `scripts/core.py`: `RAW`, `W`, `H`, `FPS`, `TOTAL`, `TOTAL_OUT` sesuai `ffprobe` take. Ubah juga `RAW` di `tools/voice_clean.py`.
3. Audio transkrip: `ffmpeg -i ../RAW.mp4 -vn -ac 1 -ar 16000 analysis/a16.wav` → `.venv/bin/python scripts/chunks.py` →
   ganti kosakata `P=` di `scripts/transcribe_l3.sh` (nama produk, istilah, nama orang di video) → `bash scripts/transcribe_l3.sh` → `.venv/bin/python scripts/words_l3.py`.
   Catat salah dengar whisper di `KIT.md` (teks layar pakai ejaan benar, frasa `at()` pakai ejaan whisper).
4. Suara bersih: `.venv/bin/python tools/voice_clean.py` → `assets/voice-clean.wav`.
5. Tulis `PLAN.md` (benang merah + rencana tiap beat) dan `scripts/timeline.py` (`S = [(id, mode, 'frasa pembuka persis whisper', after), ...]`).
   **Tunjukin PLAN ke pemilik sebelum bikin beat.**
6. Bikin beat di `scripts/beats_pN.py` (boleh dibagi ke beberapa sub-agen, satu file per agen), build `MODS=beats_pN .venv/bin/python scripts/build.py`.
7. Beat A yang pakai kata di belakang badan butuh matte: `.venv/bin/python tools/matte.py <id>` lalu ukur kepala `scripts/headbox.py <id>`.
8. Cek tiap beat pakai `scripts/sheetsnap.py` (G) / `scripts/facesnap.py` (A), **buka gambarnya dan lihat sendiri**.
9. Render: `bash scripts/pipeline_final.sh`, lalu `scripts/qa_final.py` dan cek frame di tiap titik potong.

## Mesin murid: Mac atau Windows (WSL2)

- Cek dulu: `grep -qi microsoft /proc/version && echo WSL`. Di WSL2 semua perintah rig sama persis kayak di Mac.
- Repo wajib di home Linux (`~/...`), bukan `/mnt/c/...`. File take murid biasanya di `/mnt/c/Users/<nama>/Videos/`, salin ke rig dulu.
- Matte pakai `--device auto` (CoreML di Mac, CUDA di NVIDIA, CPU kalau gak ada). Kalau matte gagal di WSL, ulangi dengan `MATTE_DEVICE=cpu`.
- RAM kecil atau render macet: `W=1 bash scripts/render_segs.sh <id>`.
- Linux ARM tanpa Google Chrome: `export PW_CHANNEL=chromium`.
- Kalau murid ragu instalasinya beres: `bash scripts/uji-instalasi.sh --lengkap` (harus `0 gagal`).

## Aturan yang gak boleh dilanggar

- **Ucapan di take = otoritas**, bukan naskah. Elemen muncul pas (atau 0,1–0,3 dtk sebelum) katanya diucap. `at('frasa', after)` selalu pakai `after`.
- **Seek-safe**: jangan pakai `tl.call`, `Math.random`, `Date.now`, CSS animation/transition. State awal pakai `gsap.set`. Elemen yang tampil sejak detik 0
  jangan disembunyikan lalu dimunculkan di detik 0 yang sama (renderer nyembunyiin sepanjang video).
- **Pita caption kosong**: 16:9 → y 930..1080 (kanvas desain 1920×1080). 9:16 → jangan tutup area subtitle dan muka.
- **Jangan tutup muka/mulut**. Maksimal 2–3 elemen sekaligus di beat A.
- **Bahan asli dulu**: screenshot halaman sumber asli (plate) + pil sumber. UI karangan wajib label `ILUSTRASI` (`b.ilus()`). Situs yang nolak browser otomatis
  jangan diakalin — pakai pil sumber teks aja.
- **Nol manusia dari sumber orang lain**: jangan pakai muka, suara, atau footage kreator lain. Gaya boleh ditiru, isinya jangan.
- **SFX** dari `assets/sfx/tiruan/` (bebas pakai). Renggang, dipatok ke level suara (lihat `gaya-edit-premium/references/sfx.md`). Musik latar harus berlisensi.
- **Angka dan klaim dicek ke sumber resmi hari itu**, tanggal cek ditulis di catatan rilis. Yang belum pasti ditandai buat pemilik, jangan dikarang.
- **Bahasa layar** ikut bahasa pemilik. Kalau bahasa Indonesia: bahasa lisan rapi (saya/kamu, gak/udah), kalimat utuh, istilah asing dijelasin pertama kali muncul.
- Jangan commit take mentah, hasil render, matte, atau `.env`. `.gitignore` udah ngatur, jangan dilonggarin.
