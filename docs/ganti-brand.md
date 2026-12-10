# Ganti brand DIGIFANA jadi brand kamu

Rig contoh masih pakai brand saya. Waktu kamu fork rig ke video kamu, ganti empat hal ini. Paling gampang, minta Claude ngerjain semuanya sekaligus:

> Baca `brand/DESIGN.md`. Di rig `video-projects/<nama>/motion-edit`, ganti semua warna, font, dan logo DIGIFANA dengan brand saya. Cari `#FF991C`, `255,153,28`, `#0A0A0A`, `Unbounded`, `Inter`, `JetBrains Mono`, dan `digifana-logo.svg` di `assets/lib.css`, `scripts/*.py`, dan `assets/img/`. Setelah itu build satu beat G dan satu beat A, terus tunjukin snapshot-nya.

## Yang diganti

| Apa | Di mana | Catatan |
|---|---|---|
| Warna latar, aksen, teks | `assets/lib.css` (variabel CSS di atas), `scripts/kit.py`, `scripts/nate.py`, `scripts/gaya.py` | Warna kadang ditulis sebagai `#FF991C`, kadang sebagai `255,153,28` di dalam `rgba()`. Cari dua-duanya. |
| Font | `assets/fonts/` + `@font-face` di `assets/lib.css`, nama font di `scripts/*.py` | Ganti file font-nya juga, jangan cuma namanya. |
| Logo | `assets/img/` + beat penutup di `scripts/beats_p0.py` | Pakai SVG kalau ada, supaya tajam di 4K. |
| Latar grafis penuh | `scripts/gaya.py` (tirai krom K00) atau `scripts/nate.py` (busur + lantai grid) | Warnanya ikut aksen kamu. Bentuknya boleh dipertahankan. |

## Cara ngecek hasilnya

- Snapshot satu beat G dan satu beat A. Aksen kamu harus kelihatan di kata terpenting, dan teks di atas aksen tetap kebaca.
- Cari sisa warna lama: `grep -rniE "ff991c|255, ?153, ?28" assets scripts`. Hasilnya harus kosong.
- Cek kontras teks sekunder di latar kamu. Kalau latar kamu terang, teks sekunder putih transparan gak bakal kebaca.
