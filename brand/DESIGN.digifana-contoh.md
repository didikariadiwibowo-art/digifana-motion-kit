# Contoh brand: DIGIFANA

Ini brand yang dipakai di semua video contoh repo ini. Pakai sebagai **contoh cara ngisi**, bukan buat ditiru. Brand kamu tulis di `brand/DESIGN.md` pakai template `DESIGN.template.md`.

| Peran | Nilai | Dipakai buat |
|---|---|---|
| Latar | `#0A0A0A` | Latar grafis penuh, kartu gelap |
| Aksen | `#FF991C` (kuning keemasan) | Satu kata/angka terpenting per layar, blok highlight, tombol CTA |
| Teks di atas aksen | `#0A0A0A` | Teks di blok kuning keemasan selalu hitam, bukan putih |
| Teks utama | `#FFFFFF` | Judul, isi |
| Teks sekunder | `rgba(255,255,255,.62)` | Label, keterangan kecil |
| Panel / garis | `rgba(255,255,255,.05)` / `rgba(255,255,255,.09)` | Kartu kaca gelap, garis tipis |
| Font judul & angka | Unbounded 600/700 | Kata raksasa, angka hitung, judul bab |
| Font isi | Inter 400/700 | Caption, isi kartu, kalimat miring (Inter italic) |
| Font label | JetBrains Mono | Eyebrow, label sistem, terminal |
| Logo | `assets/img/digifana-logo.svg` di tiap rig | Kartu penutup |

Aturan pemakaian:

- Aksen dipakai hemat: satu frasa utama per layar.
- Blok highlight aksen + teks hitam, sudut membulat ±6 px.
- Kartu gelap dengan garis tipis, sudut membulat 28 px. Tombol berbentuk pil.
- Warna merah cuma buat status buruk (gagal, ditutup, error), gak buat hiasan.

Token CSS-nya ada di [`contoh-digifana/tokens.css`](contoh-digifana/tokens.css).
