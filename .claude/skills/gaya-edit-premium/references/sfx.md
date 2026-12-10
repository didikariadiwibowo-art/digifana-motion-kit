# SFX gaya edit premium

Pustaka terpusat: `assets/sfx/` (root repo ini)

| Folder / file | Isi |
|---|---|
| `tiruan/*.wav` | 26 SFX hasil sintesis sendiri (48 kHz stereo, puncak −1 dBFS). **Ini yang dipakai tayang.** |
| `acuan-referensi/*.wav` | 18 potongan SFX asli dari 3 reel referensi, dipisah dari suara orang pakai Demucs. **Cuma buat acuan dengar** — rekaman orang lain, jangan ditayangkan. |
| `katalog.json` | Tiap SFX: durasi, kategori, kapan dipakai, `level_vs_vokal_db`, acuan detiknya di referensi. |
| `preview/dengar-semua-tiruan.mp3` | 26 tiruan berurutan (urut abjad nama file), jeda 0,5 dtk. |
| `preview/dengar-semua-acuan.mp3` | 16 potongan acuan berurutan. |
| `preview/banding-asli-vs-tiruan.png` | Spectrogram asli vs tiruan berdampingan. |
| `tools/bikin-sfx.py` | Generator tiruan (seed tetap). Ubah resep → jalankan ulang. Butuh numpy + scipy (venv rig mana pun). |

## Cara masuk ke rig HyperFrames

Rig DIGIFANA (`build.py`) baca `assets/sfx/<file>` dari daftar `SFX = [(detik, "file", delta)]`. Salin yang dipakai saja:

```bash
cp ../../assets/sfx/tiruan/{riser-kilau,tink-kaca,whoosh-udara,ketik-rentetan,boom}.wav assets/sfx/
```

`delta` di rig = selisih dB terhadap RMS suara di sekitarnya (rumusnya beda antar rig — cek komentar di atas `SFX = [...]`).
Terjemahkan `level_vs_vokal_db` di katalog ke delta rig yang dipakai.

## Peta kejadian visual → SFX

| Kejadian | SFX | Level vs RMS vokal | Catatan |
|---|---|---|---|
| Detik pertama / reveal besar | `riser-kilau` | 0 dB | Ujung riser = frame reveal/cut. |
| Pindah adegan (cut keras) | `whoosh-udara` | −3 dB | Puncak whoosh (55 % durasi) jatuh tepat di frame cut. |
| Masuk zoom / cut ke close-up | `whoosh-naik` | −3 dB | Berakhir di frame cut. |
| Elemen keluar / zoom-out menjauh | `whoosh-turun` | −4 dB | |
| Kata/strip raksasa mendarat | `boom` | +3 dB | Maksimal 1–2 per video. |
| Kata kunci raksasa muncul | `kata-hentak` | −2 dB | Lebih ringan dari boom, boleh tiap adegan. |
| Ikon/kartu kecil nongol | `tink-kaca`, `tink-kaca-b` (bergantian), `pop`, `pop-tinggi` | −9 … −10 dB | Rapat boleh (jarak ≥0,1 dtk). |
| Chip/centang/baris log | `tik-ui`, `tik-ui-b`, `tik-lembut`, `tik-ganda` | −12 … −16 dB | Ini yang bikin "UI kerasa"; harus pelan. |
| Teks ngetik | `ketik-rentetan` (±14 huruf) / `ketik-satu` | −8 / −12 dB | Potong panjangnya sesuai jumlah huruf. |
| Kartu/foto/lower third berhenti | `kartu-mendarat` | −10 dB | |
| Kilat siluet / layar berkedip | `kilat-siluet` | −6 dB | |
| Kursor orb klik / riak | `ping-orb` | −10 dB | |
| Glitch negatif / RGB split | `glitch-negatif` | −4 dB | Mulai 1 frame sebelum frame negatif. |
| Light streak | `garis-cahaya` | −5 dB | |
| Ring halftone / burst partikel | `ledakan-halftone` | −6 dB | |
| Kotak piksel | `piksel-blip`, `piksel-blip-rendah`, `piksel-taburan` | −12 … −14 dB | |
| Status selesai / centang hijau | `beep-ui` | −14 dB | |

## Aturan mix (gabungan referensi + aturan Dika 13 Nov)

1. **Dua kelas SFX.** Kelas kecil (tik, tink, pop, ketik, piksel) boleh rapat — tiap elemen nongol dapat bunyi — asal
   −8 … −16 dB di bawah RMS suara. Kelas besar (riser, whoosh, boom, glitch) renggang: ±1 per adegan (2–2,5 dtk).
   Aturan SOP lama "jarak min ±1,8 dtk" berlaku untuk kelas besar saja.
2. **SFX nempel ke gerakan elemen**, bukan ke kata. Frame bunyi = frame elemen mulai kelihatan (tink/pop) atau frame cut (whoosh).
3. **Suara Dika tetap paling jelas** (memory `vokal-jelas-sfx-di-bawah-suara`): suara dikunci sendiri (limiter khusus suara),
   SFX di bus terpisah, puncak SFX ≤ puncak vokal −3 dB kecuali boom; kalau Dika lagi ngomong, kelas besar di-duck 3 dB lagi.
4. **Musik latar** opsional: ref2 pakai bed ketukan 90 BPM (kick tiap 0,667 dtk) dan motong di ketukan; ref1 tanpa musik.
   Musik harus berlisensi (YouTube Audio Library/Artlist/dll.) — jangan ambil dari `acuan-referensi`.
