# Pustaka SFX

26 efek suara di `tiruan/` saya sintesis sendiri pakai numpy (seed tetap), jadi **bebas dipakai di video kamu** termasuk video komersial. Dengar semuanya sekaligus di `dengar-semua-tiruan.mp3` (urut abjad).

| File | Isi |
|---|---|
| `tiruan/*.wav` | 26 SFX: beep-ui, boom, garis-cahaya, glitch-negatif, kartu-mendarat, kata-hentak, ketik-rentetan, ketik-satu, kilat-siluet, ledakan-halftone, piksel-blip(-rendah), piksel-taburan, ping-orb, pop(-tinggi), riser-kilau, tik-ganda, tik-lembut, tik-ui(-b), tink-kaca(-b), whoosh-naik/turun/udara |
| `katalog.json` | Durasi, kategori, kapan dipakai, dan level relatif terhadap suara |
| `tools/bikin-sfx.py` | Generator. Ubah resepnya, jalankan `.venv/bin/python -I assets/sfx/tools/bikin-sfx.py` (butuh numpy + scipy) |

Peta kejadian → SFX dan aturan mix ada di skill `gaya-edit-premium` (`references/sfx.md`). Waktu bikin rig baru, salin file yang dibutuhkan ke `motion-edit/assets/sfx/`.
