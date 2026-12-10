---
name: gaya-edit-premium
description: Gaya edit reel premium DIGIFANA hasil bedah 3 reel referensi (3 Des 2026) — showcase BEFORE/AFTER "Tunggu… CLAUDE yang ngedit ini?", jendela editor "claude studio", kinetic type raksasa di belakang badan, pita 3D, kartu orbit, transisi glitch/overexposure, plus pustaka 26 SFX tiruan (riser, tink, whoosh, ketik, boom, glitch) yang udah masuk kit HyperFrames. Pakai waktu Dika minta video/reel/TikTok/Shorts "gaya premium", "kayak referensi EDIT", "motion HD kayak 3 video itu", minta naskah prompter buat gaya ini, minta SFX yang bagus, atau minta bedah reel referensi baru lalu masukin ke skill.
---

# Gaya edit premium (bedah 3 reel referensi, 3 Des 2026)

Skill ini nyimpen **kenapa** 3 reel referensi kelihatan mahal, **komponen** yang membentuknya (font, warna, gerak, posisi),
dan **SFX**-nya, lalu nerjemahinnya ke brand DIGIFANA. Bahan mentah bedahnya gak ikut repo ini, karena isinya potongan video orang lain.

Baca sesuai kebutuhan:

| File | Isi | Baca kalau |
|---|---|---|
| `references/bedah-3-referensi.md` | 12 alasan kenapa bagus, timeline per detik tiap video, DNA gaya | Selalu, sebelum nulis naskah atau storyboard |
| `references/komponen.md` | K00–K19: spesifikasi, resep gerak GSAP, versi DIGIFANA, SFX pasangannya | Nulis peta naskah → komponen, bangun rig |
| `references/sfx.md` | Pustaka SFX, peta kejadian → SFX, level, aturan mix | Pasang SFX di `build.py` |

## Aturan yang gak boleh dilanggar

- Brand DIGIFANA tetap menang atas warna/font referensi: latar #0A0A0A, aksen kuning keemasan #FF991C (teks di atasnya hitam),
  Unbounded 600/700 + Inter 400/700 + JetBrains Mono. Lime/biru/merah referensi diganti kuning keemasan. Serif italic
  referensi belum masuk brand — pakai Inter italic sampai Dika setuju nambah font serif aksen.
- Yang ditiru gaya & gerak, **bukan** footage, muka, suara, logo, atau nama acara kreator lain (nol manusia dari sumber).
  `acuan-referensi/` di pustaka SFX = rekaman orang lain, cuma buat acuan dengar.
- UI/data di layar pakai bahan asli (rekaman Claude Code, HyperFrames Studio, dashboard). UI karangan = label ILUSTRASI.
- Klaim di naskah harus benar saat video tayang ("diedit Claude" cuma kalau memang dirender lewat rig HyperFrames + skill ini).
- Bahasa naskah: skill `copywriting-indonesia` (lisan rapi saya/kamu, kalimat utuh, tanda baca = cara ngucap).

## Alur produksi video gaya ini

1. **Naskah prompter** (Google Docs atau file teks biasa; contoh jadi ada di `video-projects/*/naskah-teleprompter.*`).
   Tulis kalimat yang *ngasih bahan* ke komponen: nama + jabatan (K06/K07), angka (K06), daftar/ikon (K11), sesuatu yang
   dicari/diketik (K10), proses kerja (K12), kata kunci tunggal per napas (K18). Tiap baris naskah dipasangin komponen + SFX.
   ≤50 dtk (±150 kata di tempo 3 kata/dtk). CTA komen kata kunci yang diucap.
2. **Take** Dika (biasanya 2160² atau 2160×3840). Untuk K05/K06/K13/K14/K15 butuh **matte Dika per frame**
   (remove-background/rotoscope) — rencanakan sejak awal; latar take yang polos bikin matte bersih.
3. **Rig HyperFrames**: fork rig project contoh di `video-projects/` (SOP
   `docs/SOP-produksi-video.md`). Susun lapis luar (K00–K04) sebagai
   layer diam, lapis isi di kartu AFTER atau layar penuh. Gerak: masuk blur→tajam + overshoot, keluar blur + zoom-out,
   transisi K17, ritme elemen baru tiap 0,3–0,7 dtk, adegan baru tiap 2–2,5 dtk.
4. **SFX**: salin dari `sfx-library/tiruan/` ke `assets/sfx/`, isi `SFX = [...]` ngikut `references/sfx.md`.
5. **QA** seperti SOP + khusus gaya ini: pasangan frame di tiap cut/transisi K17, tepi matte di frame kata-di-belakang-badan,
   teks raksasa gak nutup mata/mulut, SFX kecil gak nutup kata (ukur GR suara = 0 dB).

## Nambah referensi baru ke skill ini

Kalau Dika kirim reel baru dan minta "bedah, masukin ke skill":

```bash
W=<folder-bedah>/<topik>; S=.claude/skills/gaya-edit-premium/scripts
PY=<venv yang punya pillow numpy scipy>        # contoh: python3.13 -m venv + pip install pillow numpy scipy demucs
ffmpeg -i src/ref.mp4 -vf fps=30 -q:v 3 frames/ref/f%03d.jpg                       # tiap frame
$PY -I $S/sheet.py frames/ref sheets/ref-a.jpg 1 150 5 6 230                         # contact sheet ber-timestamp
$PY -I $S/strip.py frames/ref zoom/strip.jpg <a> <b> 1 6 <x> <y> <w> <h> 210         # frame per frame area tertentu
ffmpeg -i src/ref.mp4 -vf "select='gt(scene,0.10)',showinfo" -an -f null - 2>&1 | grep pts_time   # titik cut
whisper-cli -m ~/.cache/hyperframes/whisper/models/ggml-large-v3.bin -f audio/ref-16k.wav -l auto -ojf
$PY -I -m demucs --two-stems vocals -n htdemucs -o stems audio/ref-48k.wav          # pisah suara vs SFX/musik
$PY -I $S/events.py stems/htdemucs/ref-48k/no_vocals.wav stems/htdemucs/ref-48k/vocals.wav   # daftar kejadian SFX + level
$PY -I $S/audio.py stems/htdemucs/ref-48k/no_vocals.wav audio/ref-sfxspec.png       # spectrogram + onset
$PY -I $S/compare.py out.png asli.wav:tiruan.wav:label ...                           # bandingin SFX tiruan
```

Lalu: tambah bagian baru di `references/bedah-3-referensi.md`, komponen baru di `references/komponen.md` (kode lanjut K20…),
SFX baru di `assets/sfx/tools/bikin-sfx.py` + `katalog.json`.
