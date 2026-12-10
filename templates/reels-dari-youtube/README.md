# Template: potong video YouTube jadi Reels 9:16

Template ini motong video YouTube 16:9 yang udah jadi (dari rig `motion-edit/`) menjadi 4–6 reel 9:16 buat Instagram Reels, TikTok, dan YouTube Shorts. Isinya masih contoh dari video YouTube saya tanggal 10 Desember 2026 ("AI Itu Musuh atau Pengungkit?", 5 reel). Ganti isinya dengan potongan video kamu.

## Hasilnya kayak apa

Tiap reel 1440×2560 (atau 1080×1920), maksimal ±60 detik, dengan susunan:

- **Mode F** (muka penuh) di detik awal, dengan judul hook di atas.
- **Mode K** (kombinasi): panel grafis dari video YouTube di atas, muka kamu di bawah. Kalau panel grafisnya lagi kosong, potongan itu otomatis balik ke mode F.
- Caption kata per kata, kata kunci pakai warna aksen.
- Kartu CTA di akhir, frame terakhir ditahan 2,5 detik.
- Cover 1080×1920 buat tiap reel, plus satu file caption buat 4 platform.

## Struktur

| File | Tugas |
|---|---|
| `tools/clips.py` | **Yang kamu isi.** Daftar klip: judul hook, sub judul, potongan detik (`seg`), dan detik pindah dari F ke K (`fend`). Semua detik = detik video YouTube final. |
| `tools/gap.py` | Nyari celah sunyi di suara, supaya titik potong gak jatuh di tengah kata. |
| `tools/blank.py` | Ngecek panel grafis yang masih kosong lalu mengubahnya jadi mode F. |
| `tools/pieces.py` | Ngerakit video tiap klip dari take dan render grafis rig YouTube. |
| `tools/caps.py` | Caption kata per kata (`.ass`) dari transkrip rig YouTube. |
| `tools/final.py` | Audio (suara + SFX) dan komposit akhir → `out/<klip>.mp4`. |
| `tools/run_all.sh` | `pieces → caps → final` sekaligus. |
| `tools/deliver.sh` | Ngumpulin mp4, cover, dan caption ke satu folder serahan. |
| `overlay/overlay.html` + `render.mjs` | Judul hook, kartu CTA, dan cover sebagai PNG transparan. Isi teks cover ada di `render.mjs`. |
| `contoh-caption.txt` | Contoh caption 4 platform. |

## Cara pakai

1. Salin folder ini ke `video-projects/<nama-video>/reels/`. Folder `reels/` harus bersebelahan dengan `motion-edit/` rig YouTube-nya, karena skripnya ngambil suara, font, transkrip, dan render dari situ.
2. Bikin `.venv` di `reels/` (atau symlink ke `.venv` rig).
3. Minta Claude milih potongan: "Baca `motion-edit/analysis/transcript-l3.txt`, pilih 5 potongan 30–60 detik yang berdiri sendiri, ada hook di 3 detik pertama, dan satu ide utuh. Isi `tools/clips.py`."
4. Jalankan `tools/clips.py` → `tools/blank.py` → `tools/tiny.py` → `node overlay/render.mjs` → `bash tools/run_all.sh`.
5. Tonton tiap reel sampai habis, cek titik potong dan caption, lalu `bash tools/deliver.sh`.

Skrip ini nempel ke struktur rig YouTube contoh (`analysis/words.json`, `assets/voice-clean.wav`, `scripts/build_ass.py`). Kalau rig kamu beda, minta Claude nyesuaiin path-nya dulu.
