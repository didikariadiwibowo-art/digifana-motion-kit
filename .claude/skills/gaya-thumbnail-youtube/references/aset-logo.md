# Aset logo, ikon, dan screenshot konteks

Objek konteks bikin penonton tahu topiknya dalam setengah detik. Masalahnya, logo milik orang lain gampang
dipakai dengan cara yang salah. Aturan di bawah menjaga dua hal: thumbnail tetap jujur, dan DIGIFANA gak
kelihatan menyerang atau mewakili merek lain.

## 1. Sumber yang boleh

| Sumber | Cara ambil | Catatan |
|---|---|---|
| Logo di header situs resmi merek | `scripts/ambil-logo.mjs <url> <selector> aset/logo-x.png` | Paling aman: logonya persis yang dipakai merek itu sendiri. |
| Halaman press kit / brand assets resmi | Unduh file aslinya (SVG/PNG) | Cek dulu ada larangan pemakaian atau gak. |
| Ikon aplikasi di halaman produk resmi atau listing App Store / Play Store | `ambil-logo.mjs` dengan selector ikonnya | Ikon bulat ditaruh di `.ikon` (dipotong lingkaran). |
| Screenshot layar asli (halaman error, status, dialog) | Screenshot halaman resminya atau rekaman layar Dika sendiri | Taruh di `.shot`. |
| Plate yang sudah dipotong dari video yang sama (`motion-edit/assets/plates/`) | Salin, lalu potong bagian yang perlu | Bahan di video dan di thumbnail jadi konsisten. |

## 2. Yang gak boleh

- **Menggambar ulang, mengetik ulang, atau membuat logo dengan AI.** Logo yang mirip-mirip kelihatan palsu dan
  bisa dianggap pemalsuan merek. Mengetik **nama** merek dengan font brand DIGIFANA (misalnya kata raksasa
  "MEKARI") boleh, karena itu teks, bukan logo.
- Mengubah warna, memotong sebagian, atau memiringkan logo sampai bentuknya berubah. Yang boleh: memiringkan
  **kartu/ubin** tempat logo ditaruh.
- Menaruh logo merek lain berdampingan dengan logo DIGIFANA sehingga terkesan kerja sama atau sponsor.
- UI karangan tanpa label. Kalau layarnya kita susun sendiri, tempel label `ILUSTRASI` (`.lbl`).
- Bilah alamat berisi URL tebakan.

## 3. Merek yang lagi kena musibah (insiden, gangguan, PHK, kasus)

- Nada **empatik**: fokus ke dampak buat pengguna dan apa yang perlu mereka lakukan.
- Kata yang dihindari di thumbnail: *diretas, dibobol, lalai, hacker, bangkrut, hancur, tamat* — kecuali kata itu
  memang bahasa resmi merek atau lembaga berwenang.
- **Gak ada metafora merusak di logo mereka**: logo pecah, retak, terbakar, tengkorak, stempel "GAGAL" di atas logo.
- Merah dipakai hemat: cuma untuk status yang memang ditutup/gagal (chip `.bad`), bukan untuk mewarnai logo.
- Klaim status (tanggal, "operasi terbatas") harus sama dengan sumber resmi per tanggal video dibuat.

## 4. Cara ambil logo dari situs resmi

```bash
S=~/.claude/skills/gaya-thumbnail-youtube/scripts
node $S/ambil-logo.mjs "https://contoh.com" "header a[href='/'] img" aset/logo-contoh.png
node $S/ambil-logo.mjs "https://contoh.com/produk" ".product-card:nth-child(2) img" aset/ikon-produk.png
```

- Script membuka halaman dengan Chrome biasa (tanpa memalsukan user agent), menyembunyikan banner cookie lewat
  CSS (gak menekan "Terima"), lalu memotret elemen itu saja di skala 3×.
- Kalau selector-nya belum tahu, jalankan dengan selector `body` dulu buat lihat halaman, lalu cari selector
  logonya di DevTools.
- Hasil PNG berlatar transparan kalau logonya SVG/PNG transparan; kalau latarnya putih, taruh di `.tile`
  (ubin putih) supaya tepinya gak kelihatan.

## 5. Ukuran minimum di kanvas 1280

| Objek | Minimum | Alasan |
|---|---|---|
| Logo di `.tile` | 250×80 px | Di 168 px tinggal ±33×10 px, masih kebaca sebagai logo. |
| Ikon di `.ikon` | 84 px | Di 168 px tinggal ±11 px, warnanya masih kebaca. |
| Screenshot `.shot` | lebar 540 px | Yang kebaca di feed cuma ikon/gambar besarnya, jadi potong ketat. |
