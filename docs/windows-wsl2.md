# Pakai kit ini di Windows (lewat WSL2)

Kit ini jalan di Windows lewat **WSL2**. WSL2 itu fitur bawaan Windows buat menjalankan Linux (Ubuntu) di dalam Windows, jadi kamu gak perlu instal ulang laptop atau bikin dual boot. Semua perintah di kit ini kamu jalankan di jendela Ubuntu tersebut, persis kayak di Mac.

Kenapa gak langsung di Windows biasa? Skrip rig ditulis buat bash (Mac/Linux), dan alamat foldernya pakai format Linux (`.venv/bin/python`). Daripada nulis ulang semuanya, lebih aman kamu pakai Ubuntu yang udah disediain Windows sendiri.

Jalur ini dites otomatis tiap ada perubahan di repo dan tiap Senin: Windows Server 2022 + WSL2 + Ubuntu 24.04. Yang dijalankan adalah perintah di langkah 2–4 panduan ini apa adanya, mulai dari clone repo, pasang, sampai uji `--lengkap` dengan model `large-v3`. Hasilnya bisa kamu lihat di tab **Actions** repo ini (workflow "Uji instalasi").

## Yang perlu kamu siapin

| Kebutuhan | Keterangan |
|---|---|
| Windows 10 versi 22H2 atau Windows 11, prosesor Intel atau AMD (x64) | Cek di **Settings → System → About**. Laptop Windows berprosesor ARM (Snapdragon) belum pernah dites. |
| Virtualisasi aktif di BIOS | Biasanya udah aktif. Cek di **Task Manager → Performance → CPU**, tulisan "Virtualization: Enabled". |
| RAM minimal 16 GB | Render pakai Chrome di dalam Ubuntu. Dengan 8 GB masih bisa, tapi pakai `W=1` (lihat bagian "Kalau ada yang macet"). |
| Ruang kosong di drive C ±60 GB | Ubuntu, model whisper, dan file take kamu semuanya disimpan di drive C. |
| Kartu grafis NVIDIA (opsional) | Bikin proses matte (potong latar badan) jauh lebih cepat. Tanpa NVIDIA tetap jalan, cuma pakai CPU jadi lebih lambat. |

## 1. Pasang WSL2 dan Ubuntu

Klik kanan tombol Start, pilih **Terminal (Admin)** atau **Windows PowerShell (Admin)**, lalu ketik:

```powershell
wsl --install -d Ubuntu-24.04
```

Habis itu restart laptop. Setelah restart, jendela Ubuntu kebuka sendiri dan minta kamu bikin **username** dan **password**. Password ini nanti dipakai tiap kali ada perintah `sudo`. Waktu kamu ngetik password, hurufnya memang gak kelihatan di layar, itu normal.

Hasil yang benar: di PowerShell, perintah `wsl -l -v` nampilin `Ubuntu-24.04` dengan `VERSION 2`.

Mulai sekarang, semua perintah di panduan ini diketik di jendela **Ubuntu** (cari "Ubuntu" di menu Start), bukan di PowerShell.

## 2. Clone repo di folder home Ubuntu

<!-- uji-ci -->
```bash
cd ~
git clone https://github.com/didikariadiwibowo-art/digifana-motion-kit.git
cd digifana-motion-kit
```

Penting: clone repo-nya **dari dalam Ubuntu**, ke folder home (`~`). Jangan taruh repo di `C:\Users\...` lalu dibuka lewat `/mnt/c/...`. Ada dua alasannya:

- Baca-tulis file di `/mnt/c` dari dalam Ubuntu jauh lebih lambat, jadi render bisa beberapa kali lipat lebih lama.
- Kalau repo di-clone dari sisi Windows, akhir baris skrip bisa berubah jadi format Windows, dan bash jadi gagal jalan.

## 3. Pasang semuanya pakai satu perintah

<!-- uji-ci -->
```bash
cd ~/digifana-motion-kit
bash scripts/pasang-ubuntu.sh
```

Skrip ini masang ffmpeg, Python, Node.js 22, Google Chrome, whisper.cpp, model whisper `large-v3` (±3 GB), dan semua paket repo ini. Waktu pertama jalan, dia minta password Ubuntu kamu. Lamanya sekitar 15–30 menit, tergantung kecepatan internet, karena download modelnya yang paling lama.

Skrip ini aman dijalankan ulang. Kalau di tengah jalan internet putus, jalankan lagi perintah yang sama, dan yang udah terpasang bakal dilewati.

Setelah selesai, tutup jendela Ubuntu lalu buka lagi, supaya perintah `whisper-cli` kebaca. Jendela baru selalu mulai dari folder home, makanya perintah di langkah berikutnya diawali `cd ~/digifana-motion-kit`.

## 4. Uji instalasinya

<!-- uji-ci -->
```bash
cd ~/digifana-motion-kit
bash scripts/uji-instalasi.sh --lengkap
```

Skrip ini ngecek semua alat, lalu benar-benar ngerjain satu beat dari video Mekari: build kode beat, ambil snapshot, render jadi mp4, motong latar badan (matte), dan transkrip 5 detik suara pakai whisper.

Hasil yang benar: baris terakhir nampilin `0 gagal`. Video hasil uji ada di `.uji/rig/motion-edit/renders/seg/g02-gagal.mp4`. Kamu bisa buka dari Windows Explorer dengan ngetik `\\wsl$\Ubuntu-24.04\home\` di address bar, lalu masuk ke folder username kamu.

## 5. Pasang Claude Code di dalam Ubuntu

Buka [claude.com/claude-code](https://claude.com/claude-code), pilih cara pasang buat **Linux**, lalu jalankan perintahnya di jendela Ubuntu. Setelah login, buka dari folder repo:

```bash
cd ~/digifana-motion-kit
claude
```

Claude Code harus dipasang dan dijalankan **di dalam Ubuntu**, bukan versi Windows-nya, supaya dia bisa menjalankan skrip rig.

## 6. Mindahin file take dari Windows ke Ubuntu

Take hasil rekaman biasanya ada di folder Windows, misalnya `C:\Users\NamaKamu\Videos`. Dari dalam Ubuntu, drive C kebaca sebagai `/mnt/c`. Salin take-nya ke folder rig kamu:

```bash
cp "/mnt/c/Users/NamaKamu/Videos/take-video-1.mp4" ~/digifana-motion-kit/video-projects/video-1/motion-edit/RAW.mp4
```

Ganti `NamaKamu` dan nama file sesuai punya kamu. Cara lain, buka `\\wsl$\Ubuntu-24.04\home\` di Windows Explorer, terus seret file-nya ke folder rig.

Begitu juga hasil akhirnya. Video final yang jadi di Ubuntu bisa kamu salin balik ke `/mnt/c/Users/NamaKamu/Videos/` buat diunggah.

## Seberapa cepat?

Angka ini dari uji otomatis yang sama (render beat `g02-gagal`, 5,8 detik, resolusi 4K):

| Mesin | Render 1 beat | Matte 1 detik video kecil (640×360) |
|---|---|---|
| Mac M1 Pro | 28 detik | 13 detik (CoreML) |
| Windows + WSL2, 4 inti CPU, tanpa kartu grafis | 123 detik | 35 detik (CPU) |

Jadi di laptop Windows tanpa kartu grafis NVIDIA, render kira-kira 4 kali lebih lama dibanding Mac M1 Pro. Matte paling kerasa lambatnya, karena take asli kamu resolusinya jauh lebih besar dari video uji. Kalau laptop kamu gak punya kartu NVIDIA, pakai beat muka (beat A dengan kata raksasa di belakang kepala) seperlunya aja, dan render pas laptop lagi gak dipakai.

## Bedanya sama di Mac

| Bagian | Mac | Windows (WSL2) |
|---|---|---|
| Pasang alat | `brew install …` | `bash scripts/pasang-ubuntu.sh` |
| Matte (potong latar badan) | CoreML, cepat | CUDA kalau ada kartu NVIDIA, selain itu CPU (lebih lambat) |
| Buka file hasil | Finder | Windows Explorer → `\\wsl$\Ubuntu-24.04\home\…` |
| Perintah rig | sama | sama |

Matte otomatis milih mesin yang ada (`--device auto`). Kalau mau maksa pakai CPU, misalnya karena driver kartu grafis bermasalah, jalankan dengan `MATTE_DEVICE=cpu` di depan perintahnya.

## Kalau ada yang macet

| Gejala | Penyebab | Solusi |
|---|---|---|
| `wsl --install` gagal, atau muncul pesan soal virtualisasi | Virtualisasi mati di BIOS | Masuk BIOS, aktifkan Intel VT-x atau AMD-V (namanya beda-beda tiap merek laptop), lalu ulangi. |
| `pasang-ubuntu.sh` berhenti dengan pesan "Repo ada di drive Windows" | Repo ada di `/mnt/c/...` | Clone ulang dari dalam Ubuntu ke `~` (langkah 2). |
| `$'\r': command not found` | Repo di-clone dari sisi Windows | Hapus repo itu, clone ulang dari dalam Ubuntu. |
| `whisper-cli: command not found` | Jendela Ubuntu belum dibuka ulang setelah pasang | Tutup lalu buka lagi jendela Ubuntu, atau ketik `source ~/.bashrc`. |
| Render berhenti di tengah, atau laptop nge-hang | RAM gak cukup buat beberapa Chrome sekaligus | Render pakai satu worker: `W=1 bash scripts/render_segs.sh <id-beat>`. |
| Snapshot gagal dengan pesan soal Chrome | Google Chrome belum terpasang | Jalankan lagi `bash scripts/pasang-ubuntu.sh`. |
| Drive C cepat penuh | Disk virtual Ubuntu terus membesar | Hapus folder `renders/` dan `work/` di rig yang udah selesai. |
