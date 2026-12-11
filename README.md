# DIGIFANA Motion Kit

Kit ini berisi cara saya, Dika dari DIGIFANA, ngedit video YouTube dan Reels pakai **Claude Code** sampai hasilnya kelihatan kayak motion graphic buatan editor profesional. Saya gak buka Premiere atau After Effects. Saya rekam take ngomong ke kamera, lalu Claude Code yang nyusun grafis, teks raksasa, efek suara, dan subtitle-nya. Semua grafis itu ditulis sebagai halaman HTML, terus dirender jadi video lewat [HyperFrames](https://github.com/heygen-com/hyperframes).

Repo ini gak berisi aplikasi jadi. Isinya bahan yang saya pakai tiap hari:

- **Skill Claude Code** yang ngajarin Claude gaya edit saya: `gaya-edit-premium`, `gaya-thumbnail-youtube`, dan rangkaian skill `hyperframes`.
- **Dua rig video asli** yang udah tayang di YouTube. Rig itu folder kerja satu video: naskah, rencana visual tiap beat, kode tiap adegan, dan skrip render.
- **Dua template Reels**: satu buat motong video YouTube jadi beberapa reel 9:16, satu lagi buat reel yang dibikin dari nol.
- **Pustaka 26 efek suara (SFX)** yang saya sintesis sendiri, jadi aman dipakai di video kamu.
- **SOP produksi** dari naskah sampai video siap upload.

Tujuannya sederhana: kamu download repo ini, install, lalu minta Claude Code ngedit video kamu dengan pola yang sama. Warna, font, dan logo pakai brand kamu sendiri. Polanya yang ditiru.

## Lihat dulu hasilnya

| Video | Format | Tonton | Rig-nya |
|---|---|---|---|
| 39 Trik Claude Code dari Setup sampai Kerja Kayak Tim Anthropic | YouTube 16:9, 22 menit | [youtu.be/WYe6kZSuF4Q](https://youtu.be/WYe6kZSuF4Q) | [`video-projects/yt-7-des-39-trik-claude-code`](video-projects/yt-7-des-39-trik-claude-code) |
| Satu Aplikasi Mati, Gaji Gagal Cair: Pelajaran dari Insiden Mekari | YouTube 16:9, 7 menit | [youtu.be/8AQNv4CYZ4s](https://youtu.be/8AQNv4CYZ4s) | [`video-projects/yt-4-des-mekari-belum-pulih`](video-projects/yt-4-des-mekari-belum-pulih) |

File mp4 hasil akhirnya bisa kamu unduh di halaman **[Releases](../../releases)**. Tonton dulu sampai habis, terus buka rig-nya. Kamu bakal lihat tiap adegan di video itu datang dari satu fungsi Python di `scripts/beats_pN.py`.

## Cara kerjanya, singkatnya

1. Kamu rekam take ngomong ke kamera. Take inilah yang jadi tulang punggung video.
2. Whisper (program transkrip yang jalan di laptop kamu) nyatet tiap kata beserta detiknya.
3. Claude Code baca transkrip itu, lalu bikin **rencana visual per beat**. Beat itu potongan pendek video, biasanya 3–10 detik, yang isinya satu ide.
4. Tiap beat ditulis jadi halaman HTML + animasi GSAP. Ada dua jenis beat: **A** (muka kamu kelihatan penuh, teks dan kartu muncul di sekitarnya) dan **G** (grafis penuh tanpa muka).
5. HyperFrames ngerender halaman itu frame per frame jadi video, lalu skrip rig nempelin take asli, subtitle, dan SFX-nya.

Karena semuanya kode, hasilnya bisa diulang persis. Kalau ada satu kata yang telat muncul, kamu cukup bilang ke Claude, dia ganti angkanya, lalu render ulang beat itu aja.

## Yang perlu kamu siapin

| Kebutuhan | Kenapa | Cek |
|---|---|---|
| Mac Apple Silicon (M1 ke atas), **atau** Windows 10/11 lewat WSL2 | Rig ini saya kerjain di Mac. Di Windows, kit ini jalan di Ubuntu bawaan Windows (WSL2), panduannya di [`docs/windows-wsl2.md`](docs/windows-wsl2.md). Jalur Mac dan Windows dites otomatis tiap ada perubahan dan tiap Senin (tab **Actions**). Yang dites adalah perintah di panduan ini apa adanya, mulai dari clone sampai uji. | `bash scripts/uji-instalasi.sh --lengkap` |
| [Claude Code](https://claude.com/claude-code) dengan paket berbayar | Claude Code yang nulis kode tiap beat. Video 7 menit butuh ±50 beat, jadi kuotanya kepakai lumayan. | `claude --version` |
| Node.js 20 ke atas | Buat HyperFrames dan Playwright. | `node --version` |
| Python 3.13 | Buat skrip rig (`numpy`, `scipy`, `pillow`). | `python3.13 --version` |
| FFmpeg | Buat motong, nyambung, dan ngekspor video. | `ffmpeg -version` |
| whisper-cpp + model `large-v3` | Buat transkrip kata per kata. | `whisper-cli --help` |
| Google Chrome | HyperFrames ngerender lewat Chrome. | — |
| Ruang disk ±50 GB | Take 4K satu video aja bisa 2–5 GB, belum hasil render sementara. | — |

## Install dari nol

**Pakai Windows?** Ikutin [`docs/windows-wsl2.md`](docs/windows-wsl2.md). Di sana semuanya dipasang pakai satu perintah (`bash scripts/pasang-ubuntu.sh`). Bagian di bawah ini khusus Mac.

Langkah lengkap dengan penjelasan tiap perintah ada di [`docs/mulai-dari-nol.md`](docs/mulai-dari-nol.md). Versi singkatnya di bawah ini, dengan syarat [Homebrew](https://brew.sh) udah terpasang:

<!-- uji-ci -->
```bash
brew install node python@3.13 ffmpeg whisper-cpp git
cd ~
git clone https://github.com/didikariadiwibowo-art/digifana-motion-kit.git
cd digifana-motion-kit
npm install
python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt
mkdir -p ~/.cache/hyperframes/whisper/models
cd ~/.cache/hyperframes/whisper/models
curl -fL -o ggml-large-v3.bin.part https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3.bin
mv ggml-large-v3.bin.part ggml-large-v3.bin
```

Setelah itu, uji instalasinya:

<!-- uji-ci -->
```bash
cd ~/digifana-motion-kit
bash scripts/uji-instalasi.sh --lengkap
```

Skrip ini benar-benar ngerjain satu beat dari video Mekari, mulai dari build, snapshot, render, matte, sampai transkrip. Kalau baris terakhirnya nampilin `0 gagal`, kamu siap. Buka Claude Code di folder repo ini (`claude`). Skill di `.claude/skills/` langsung kebaca sendiri, kamu gak perlu install apa-apa lagi.

## Alur bikin video pertama kamu

Urutannya sama dengan yang saya kerjain tiap bikin video. Detailnya ada di [`docs/SOP-produksi-video.md`](docs/SOP-produksi-video.md).

1. **Isi brand kamu.** Salin `brand/DESIGN.template.md` jadi `brand/DESIGN.md`, lalu isi warna, font, dan logo kamu. Contoh yang udah jadi ada di `brand/DESIGN.digifana-contoh.md`.
2. **Tulis naskah teleprompter.** Contohnya ada di `video-projects/*/naskah-teleprompter.*`. Tiap kalimat sebaiknya ngasih "bahan" buat grafis: angka, nama, daftar, atau satu kata kunci.
3. **Rekam take.** Kamera diam, latar polos lebih bagus (matte-nya jadi bersih). Taruh file-nya di `video-projects/<nama-video>/RAW.mp4`.
4. **Minta Claude fork rig contoh.** Contoh perintah ke Claude:

   > Fork rig `video-projects/yt-4-des-mekari-belum-pulih/motion-edit` ke `video-projects/<nama-video>/motion-edit` buat take `RAW.mp4`. Pakai brand dari `brand/DESIGN.md` dan gaya dari skill `gaya-edit-premium`. Kerjain sampai transkrip dan `PLAN.md` jadi, terus tunjukin rencananya ke saya dulu sebelum bikin beat.

5. **Review rencananya**, lalu suruh Claude bikin beat, cek snapshot tiap beat, dan render.
6. **Bikin Reels** dari video YouTube itu pakai `templates/reels-dari-youtube`, atau reel mandiri pakai `templates/reel-hyperframes-9x16`.
7. **Paket upload**: judul, deskripsi dengan chapter, subtitle `.srt`, dan thumbnail (skill `gaya-thumbnail-youtube`).

## Isi repo

```
digifana-motion-kit/
├── README.md                  ← kamu lagi baca ini
├── CLAUDE.md                  ← aturan kerja buat Claude Code di repo ini
├── AGENTS.md                  ← versi singkat buat Codex/agen lain
├── brand/                     ← contoh brand DIGIFANA + template brand kamu
├── docs/                      ← install dari nol, SOP produksi, cara ganti brand
├── .claude/skills/            ← skill yang otomatis kebaca Claude Code
├── assets/sfx/                ← 26 SFX sintesis sendiri + generatornya
├── templates/
│   ├── reels-dari-youtube/    ← potong video YouTube jadi reel 9:16
│   └── reel-hyperframes-9x16/ ← reel mandiri dari nol
└── video-projects/
    ├── yt-7-des-39-trik-claude-code/
    └── yt-4-des-mekari-belum-pulih/
        ├── naskah-teleprompter.*   ← naskah yang saya baca waktu rekam
        ├── final/                  ← thumbnail, subtitle, paket YouTube
        └── motion-edit/            ← rig: KIT.md, PLAN.md, scripts/, assets/, analysis/
```

## Yang perlu kamu tahu sebelum mulai

- **Rig contoh gak bisa dirender ulang persis.** Take mentahnya (2–5 GB per video) gak ikut repo. Rig itu buat dipelajari dan di-fork ke take kamu sendiri. Transkrip kata per kata dan rencana tiap beat tetap ikut, jadi kamu bisa nyocokin kode dengan videonya di YouTube.
- **Screenshot halaman sumber (plate) juga gak ikut.** Yang ikut cuma daftar halaman dan kalimat yang disorot (`plates/*.json`). Kalau mau, ambil ulang pakai `scripts/cap.mjs`.
- **Lima SFX lama (`chime`, `click-soft`, `impact-bass`, `pop`, `whoosh-short` .mp3) gak ikut** karena lisensinya dari Pixabay. File yang sama ada di skill HyperFrames resmi. SFX di `assets/sfx/tiruan/` bebas kamu pakai.
- **Jangan tiru muka, suara, atau logo orang lain.** Skill `gaya-edit-premium` dibikin dari bedah reel kreator lain, tapi yang ditiru cuma gaya dan geraknya.
- **Klaim di video harus benar.** Tiap angka di video saya dicek ke sumber resminya, dan sumbernya ditulis di layar. Lakuin hal yang sama.

## Lisensi

Kode, dokumen, dan SFX buatan saya di repo ini pakai lisensi [MIT](LICENSE). Skill `hyperframes*` dan `gsap` berasal dari [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) dengan lisensi Apache-2.0 (lihat `licenses/`). Nama dan logo DIGIFANA, muka saya di thumbnail, dan isi video saya di YouTube gak termasuk lisensi MIT, jadi jangan dipakai sebagai brand kamu.

Ada pertanyaan atau hasil video kamu mau saya lihat? Tag saya di Instagram **@dikawbo**.
