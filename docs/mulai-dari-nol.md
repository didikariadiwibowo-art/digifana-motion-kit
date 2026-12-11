# Mulai dari nol: install sampai bisa render

> Panduan ini khusus Mac. Pakai Windows? Ikutin [`windows-wsl2.md`](windows-wsl2.md).

Panduan ini ditulis buat Mac Apple Silicon (M1 ke atas). Ikutin urutannya. Tiap langkah ada hasil yang harus kelihatan, jadi kamu tahu langkahnya udah benar sebelum lanjut.

## 1. Pasang Homebrew

Homebrew itu tukang pasang program di Mac lewat Terminal. Kalau `brew --version` udah nampilin nomor versi, lewati langkah ini.

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Hasil yang benar: `brew --version` nampilin `Homebrew 4.x` atau lebih baru.

## 2. Pasang program pendukung

<!-- uji-ci -->
```bash
brew install node python@3.13 ffmpeg whisper-cpp git
```

- `node` dipakai HyperFrames dan Playwright.
- `python@3.13` dipakai skrip rig. Jangan pakai Python 3.14 dulu, karena beberapa paket belum bisa dipasang di versi itu.
- `ffmpeg` motong dan nyambung video.
- `whisper-cpp` nyediain perintah `whisper-cli` buat transkrip.

Hasil yang benar: `node --version` minimal `v20`, `python3.13 --version` jalan, dan `whisper-cli --help` nampilin daftar opsi.

## 3. Download repo dan pasang paketnya

<!-- uji-ci -->
```bash
cd ~
git clone https://github.com/didikariadiwibowo-art/digifana-motion-kit.git
cd digifana-motion-kit
npm install
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
npx playwright install chromium
```

`.venv` itu folder Python khusus repo ini, jadi paketnya gak nyampur sama Python bawaan Mac. Tiap rig video nanti punya `.venv` sendiri juga (lihat `CLAUDE.md`).

Hasil yang benar: `.venv/bin/python -c "import numpy, scipy, PIL, cv2; print('ok')"` nampilin `ok`.

## 4. Download model whisper

Model `large-v3` ukurannya ±3 GB. Model inilah yang bikin transkrip bahasa Indonesia cukup akurat buat nempelin teks ke kata yang diucapkan.

<!-- uji-ci -->
```bash
mkdir -p ~/.cache/hyperframes/whisper/models
cd ~/.cache/hyperframes/whisper/models
curl -fL -o ggml-large-v3.bin.part https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3.bin
mv ggml-large-v3.bin.part ggml-large-v3.bin
```

Download-nya disimpan dulu sebagai `.part`, baru diganti namanya kalau udah selesai. Jadi kalau internet putus di tengah jalan, gak ada file setengah jadi yang kelihatan kayak model beneran. Jalankan ulang aja perintahnya.

Hasil yang benar: `ls -lh ~/.cache/hyperframes/whisper/models/` nampilin file sekitar 2,9 GB.

## 5. Cek HyperFrames

<!-- uji-ci -->
```bash
cd ~/digifana-motion-kit
npx -y hyperframes@0.8.159 doctor
```

Perintah ini ngecek Chrome, FFmpeg, dan lain-lain. Kalau ada yang merah, ikutin saran yang dia tulis.

## 6. Uji instalasinya

<!-- uji-ci -->
```bash
cd ~/digifana-motion-kit
bash scripts/uji-instalasi.sh --lengkap
```

Skrip ini benar-benar ngerjain satu beat dari video Mekari: build kode beat, ambil snapshot, render jadi mp4, motong latar (matte), dan transkrip 5 detik suara pakai whisper. Hasil render dicocokkan dengan gambar acuan, jadi kalau font, elemen, atau animasinya gak muncul, skrip ini bakal bilang gagal.

Hasil yang benar: baris terakhir nampilin `0 gagal`. Kalau ada yang gagal, baca baris ❌-nya. Tiap baris nyebut apa yang salah dan cara benerinnya.

## 7. Pasang dan buka Claude Code

Ikutin cara pasang resmi di [claude.com/claude-code](https://claude.com/claude-code), lalu login. Setelah itu jalankan dari folder repo:

```bash
claude
```

Ketik `/skills` buat ngecek. Harusnya ada `gaya-edit-premium`, `gaya-thumbnail-youtube`, `hyperframes`, dan `hyperframes-*`.

## 8. Uji coba pertama

Sebelum ngerjain video beneran, coba minta Claude bikin satu klip pendek supaya kamu tahu semuanya jalan:

> Pakai skill hyperframes, bikin video 5 detik 1920×1080 di `video-projects/uji-coba`: latar dari `brand/DESIGN.md`, satu kata raksasa "HALO" masuk huruf per huruf, pakai SFX `kata-hentak.wav` dari `assets/sfx/tiruan/`. Render jadi `uji-coba.mp4`.

Kalau `uji-coba.mp4` jadi dan bisa diputar, laptop kamu udah siap buat video beneran. Lanjut ke [`SOP-produksi-video.md`](SOP-produksi-video.md).

## Kalau ada yang macet

| Gejala | Penyebab yang paling sering | Jalan keluar |
|---|---|---|
| `pip install` gagal di `cryptography`/`grpcio` | Pakai Python 3.14 | Bikin ulang `.venv` pakai `python3.13` |
| `whisper-cli: command not found` | `whisper-cpp` belum terpasang | `brew install whisper-cpp` |
| Playwright nyari browser versi lama | Cache Playwright beda versi | Set `PWEXE` ke path `chrome-headless-shell` yang ada, atau `npx playwright install chromium` |
| Render beat muka hitam/kosong | Elemen disembunyikan di detik 0 | Lihat bagian "Jebakan" di `SOP-produksi-video.md` |
| Laptop panas dan lambat waktu render | Worker kebanyakan | Render dengan worker lebih sedikit, misalnya `W=2 bash scripts/render_segs.sh <id>` |
