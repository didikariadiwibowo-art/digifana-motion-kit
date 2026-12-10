# Arketipe layout thumbnail (kanvas 1280×720)

Tiap varian = satu file `varian/<nomor>-<nama>.html` berisi anak-anak `.st` (kelas di `assets/base.css`).
Urutan DOM = urutan lapisan: **latar → kata raksasa → Dika → elemen depan → vignette**.
Contoh jadi (video Mekari 4 Des 2026) ada di `assets/contoh/`; salin, lalu ganti teks, aset, dan posisinya.

## 0. Aturan geometri yang berlaku untuk semua arketipe

| Hal | Nilai | Alasannya |
|---|---|---|
| Potongan Dika | `<img class="dika" src="potong/kNN.png">`, `width:1920px` (frame 3840 → 1:1 di render 2×) | Ukuran segini bikin muka ±45 % tinggi frame, sama kayak referensi. |
| Posisi muka (Dika di kanan) | `left` 12–160, `top` −62…−24 | Mata jatuh di y ≈ 220–300 (sepertiga atas), muka di x ≈ 850–1000. Cek ulang tiap take, karena posisi duduk Dika bisa beda. |
| Posisi muka (Dika di tengah, arketipe B) | `width:1700px; left:−212px; top:96px` + `.rim-kanan` | Muka turun sedikit supaya kata raksasa di atasnya kebaca dan cuma rambut yang menimpa bagian bawah huruf. |
| Zona teks | x 40–640 (setengah kiri), y 40–640 | Setengah kanan milik muka. Teks yang nabrak pipi bikin muka kelihatan tertutup. |
| Teks utama | **minimal 76 px**, idealnya 96–130 px, Unbounded 700 | Di saran samping (168 px) teks 76 px tinggal ±10 px. Lebih kecil dari itu gak kebaca. |
| Teks pendukung | 34–40 px Inter 700, boleh gak kebaca di 168 px | Teks pendukung cuma buat penonton yang udah berhenti di beranda (360 px). |
| Zona badge durasi | jangan taruh apa-apa penting di x > 1040 **dan** y > 590 | YouTube menempel badge durasi di pojok kanan bawah. Di beranda (360 px) badge cuma ±70×26 px kalau diukur di kanvas 1280, tetapi di saran samping (168 px) ukurannya relatif jauh lebih besar, ±230×130 px. Ikon Qontak di contoh varian 4 sempat tertutup gara-gara ini. |
| Titik fokus | maksimal 3: muka, teks, satu kelompok objek | Lebih dari itu, mata penonton bingung mau lihat ke mana. |
| Jumlah kata | 1–4 kata utama; daftar bernomor (arketipe E) boleh lebih | Teks thumbnail melengkapi judul, bukan mengulang judul. |

Latar: `.glow` (cahaya kuning keemasan di belakang kepala, atur `--gx/--gy` ke posisi kepala) + salah satu
`.rays` atau `.grid`. Tutup dengan `.vig`.

## A. Awan logo — "topiknya soal alat-alat ini"

Dipakai kalau videonya membahas satu merek dan produk-produknya, atau perbandingan beberapa alat.
Referensinya pola awan ikon aplikasi di sekitar kreator.

```html
<div class="glow" style="--gx:1060px;--gy:320px"></div><div class="rays"></div>
<img class="dika" src="potong/k16.png" style="left:130px;top:-30px">
<div class="vig"></div>
<div class="tile" style="left:56px;top:52px;width:290px;height:92px"><img src="aset/logo-merek.png"></div>
<div class="h" style="left:52px;top:178px;font-size:118px;line-height:1.06">Belum<br><span class="hl">pulih?</span></div>
<div style="left:60px;top:480px;display:flex;gap:22px">
  <div class="ikon" style="width:100px;height:100px;transform:rotate(-6deg)"><img src="aset/ikon-1.png"></div>
  <div class="ikon" style="width:100px;height:100px;transform:translateY(-14px)"><img src="aset/ikon-2.png"></div>
  <!-- … maksimal 5–6 ikon; kemiringan selang-seling biar kelihatan "ditaburkan", bukan baris tabel -->
</div>
```

## B. Kata raksasa di belakang kepala — kedalaman

Kata kunci (nama merek, nama alat, satu kata emosi) ditulis raksasa di belakang Dika. Kepala menimpa bagian
bawah huruf, jadi thumbnail terasa 3D. Kata itu harus tetap kebaca walau satu huruf tertutup rambut.

```html
<div class="glow" style="--gx:640px;--gy:380px"></div><div class="grid"></div>
<div class="giant chrome" style="left:0;top:34px;width:1280px;text-align:center;font-size:236px">MEKARI</div>
<img class="dika rim-kanan" src="potong/k16.png" style="left:-212px;top:96px;width:1700px">
<div class="vig"></div>
<div class="h" style="left:36px;top:356px;font-size:80px;line-height:1.1"><span class="hl">belum</span><br><span class="hl">pulih</span><br><span class="hl">juga?</span></div>
<div class="ikon" style="left:980px;top:372px;width:140px;height:140px;transform:rotate(6deg)"><img src="aset/ikon-1.png"></div>
```

- Kata 5–6 huruf: `font-size` 220–240 px. Kata lebih panjang: turunkan ukuran sampai lebar ≤ 1200 px.
- Ganti `.chrome` dengan `.emas` kalau katanya kata emosi (bukan nama merek).
- Cek di render: mata dan mulut gak boleh tertutup huruf; yang boleh menimpa cuma rambut.

## C. Bukti UI / screenshot — "ini yang kamu lihat di layar"

Layar asli yang dialami penonton (halaman error, dialog, notifikasi, angka dashboard), dimiringkan sedikit dan
diberi bayangan tebal. Rasa sakitnya langsung dikenali.

```html
<div class="glow" style="--gx:1040px;--gy:320px"></div><div class="rays"></div>
<img class="dika" src="potong/k16.png" style="left:110px;top:-40px">
<div class="vig"></div>
<div class="h" style="left:52px;top:40px;font-size:104px;line-height:1.08">Kapan<br><span class="hl">balik?</span></div>
<div class="shot" style="left:52px;top:300px;width:580px;--ry:16deg;--rz:-2deg"><img src="aset/layar-asli.png"></div>
<div class="tile nyala" style="left:400px;top:262px;width:290px;height:96px;transform:rotate(5deg)"><img src="aset/logo-merek.png"></div>
<!-- stabilo di kalimat kunci screenshot (koordinat relatif ke .shot): <div class="mk" style="left:..;top:..;width:..;height:.."></div> -->
```

- Potong screenshot sampai bagian yang dikenali (ikon, judul error) makan ≥ 40 % luas kartu.
- Jangan tambahkan bilah alamat berisi URL tebakan. Kalau mau pakai `.bar`, isi dengan URL yang memang
  terlihat di screenshot aslinya.
- UI yang kita susun sendiri (bukan screenshot) wajib diberi label `ILUSTRASI` (`.lbl`).

## D. Angka & perbandingan — "berapa?"

Angka bikin janji video terasa konkret. Polanya: kartu angka dengan tanda ✓/✗, atau grafik batang yang batang
terakhirnya berisi "?".

```html
<div class="glow" style="--gx:1060px;--gy:320px"></div><div class="grid"></div>
<img class="dika" src="potong/kNN.png" style="left:130px;top:-30px">
<div class="vig"></div>
<div style="left:60px;top:120px;display:flex;align-items:flex-end;gap:26px;height:420px">
  <div style="width:120px;height:40%;border-radius:18px 18px 6px 6px;background:rgba(255,255,255,.16)"></div>
  <div style="width:120px;height:70%;border-radius:18px 18px 6px 6px;background:rgba(255,255,255,.3)"></div>
  <div style="width:120px;height:100%;border-radius:18px 18px 6px 6px;background:#FF991C;display:flex;align-items:center;
    justify-content:center;font:700 110px Unbounded;color:#0A0A0A;box-shadow:0 0 60px rgba(255,153,28,.5)">?</div>
</div>
<div class="mono" style="left:60px;top:560px">label batang di sini</div>
<!-- versi kartu: <div class="panel" style="...">Rp99rb <span class="ok">✓</span></div> … <span class="no">✗</span> (merah cuma untuk ✗) -->
```

Angka wajib angka asli dari video (harga, persen, jumlah hari). Kalau angkanya bakal basi sebelum video tayang,
pakai tanggal, bukan hitungan hari.

## E. Sistem bernomor — "ada langkahnya"

Dipakai kalau video menjanjikan daftar (3 hal, 5 langkah). Strukturnya kebaca walau teks barisnya gak kebaca
di 168 px, jadi di sini boleh lebih dari 4 kata.

```html
<div class="glow" style="--gx:1080px;--gy:320px"></div><div class="rays"></div>
<img class="dika" src="potong/k16.png" style="left:160px;top:-24px">
<div class="vig"></div>
<div class="h" style="left:52px;top:150px;font-size:76px"><span class="hl">Lakuin 3 ini</span></div>
<div style="left:56px;top:290px;width:600px;display:flex;flex-direction:column;gap:16px">
  <div class="panel" style="position:relative;height:96px;display:flex;align-items:center;gap:22px;padding:0 24px">
    <span class="num" style="font-size:52px">1</span><span class="sub" style="font-size:38px">Langkah satu</span></div>
  <!-- … panel terakhir pakai .panel.on biar ada satu yang menyala -->
</div>
```

Isi tiap baris harus sama dengan yang diucapkan di video (cek naskah/transkrip), bukan versi karangan.

## F. Garis waktu — "sudah berapa lama?"

Untuk cerita yang berjalan (insiden, progres, tantangan 30 hari). Ujung garis = "?" (celah rasa penasaran).
Contoh lengkap: `assets/contoh/5-timeline.html`.

- Garis tebal (12 px) dengan titik 28 px; bagian yang belum terjadi = garis putus-putus.
- Label tanggal pakai `.mono` 26 px; di 168 px label ini hilang, dan itu gak apa-apa.

## G. Metafora objek — satu benda yang langsung bercerita

Benda yang maknanya langsung ditangkap: gembok terbuka, kail, kunci, timbangan, jam pasir. Benda dibuat
sebagai ilustrasi sederhana (SVG/CSS) atau foto asli milik sendiri.

**Batas:** metafora yang merusak (logo pecah, retak, terbakar, tengkorak) cuma untuk topik netral yang gak
menyudutkan satu merek. Untuk merek yang lagi kena musibah, pakai arketipe A, C, atau F.

## H. Klasik DIGIFANA — chip status + kata merek + pertanyaan

Varian aman yang selalu ikut di lembar pilih (contoh: `assets/contoh/1-awal.html`): chip status
(`.chip`, `.chip.bad` untuk status buruk) → kata merek 130 px → blok sorot pertanyaan → satu baris teks pendukung.

## Panah coretan tangan (opsional, satu per thumbnail)

```html
<svg style="left:520px;top:300px;width:200px;height:140px;overflow:visible" viewBox="0 0 200 140">
  <path d="M10 20 C 80 0, 150 40, 170 110" fill="none" stroke="#FF991C" stroke-width="9" stroke-linecap="round"/>
  <path d="M140 100 L172 116 L182 82" fill="none" stroke="#FF991C" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

Panah mengarah dari teks ke objek kunci, bukan ke muka.

## Cara memilih 4–6 varian

1. Varian **H** (klasik) selalu ikut sebagai pembanding.
2. Ambil 3–5 arketipe lain yang **bahannya memang ada**: ada logo asli → A; ada layar asli → C; ada angka → D;
   video berisi daftar → E; cerita berjalan → F; kata kuncinya kuat → B.
3. Tiap varian pakai **teks yang beda sudut**: pertanyaan penonton ("Kapan balik?"), status ("Belum pulih?"),
   janji solusi ("Lakuin 3 ini"), angka/tanggal ("24 NOV → ?"). Jangan cuma ganti tata letak dengan teks yang sama.
