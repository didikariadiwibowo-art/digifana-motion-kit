# Template: reel 9:16 dari nol (HyperFrames)

Template buat reel yang direkam vertikal dari awal, bukan potongan video YouTube. Format ini saya pakai sejak 5 Oktober 2026: panel grafis di atas, kartu presenter di bawah, dan kepala presenter "nembus" ke atas kartu.

## Tiga mode layar

- **S** — panel grafis atas + kartu presenter bawah. Kepala presenter nembus di atas tepi kartu (pakai potongan badan dari `remove-background`).
- **F** — muka penuh, zoom pelan 1,08 → 1,13.
- **G** — grafis penuh.

Presenter kelihatan ±60–70% durasi. Pindah mode = potong kering + zoom kecil 1,035 → 1 di tiap potongan ke grafis.

## Cara pakai

1. Salin isi template ke `video-projects/<nama-reel>/motion-edit/` (`thumbnail/` → `thumbnail-project/`).
2. Bikin `.venv`: `python3.13 -m venv .venv && .venv/bin/pip install numpy pillow scipy`.
3. Siapkan `assets/`: `presenter.mp4` (take 4K → H.264 30 fps CRF 14), `presenter-cut.webm` (hasil `npx hyperframes remove-background`), `voice-clean.wav`, `fonts/`, `vendor/gsap.min.js`, `sfx/` (dari `assets/sfx/tiruan/`), `clips/`, `img/`.
4. Ganti di `build.py`: `SEAM` dan geometri muka (hasil ukur, jangan ditaksir), `SEGS`, `CAPS`, `SFX`, isi `scenes[...]`, dan timeline JS.
5. `.venv/bin/python build.py` → `index.html` + `assets/mix.wav`, lalu `npx hyperframes lint` → `check` → snapshot → render draft → QA → render final.
6. Thumbnail: atur foto dan teks di `thumbnail-project/build_thumb.py`.

`contoh-BRIEF.md`, `contoh-DESIGN.md`, `contoh-STORYBOARD.md`, dan `contoh-caption.md` adalah dokumen asli dari reel 5 Oktober 2026 sebagai contoh cara ngisi. Isi `scenes`, caption, dan SFX di `build.py` juga masih punya reel itu, jadi wajib diganti per video.

`tools/capture-github.cjs` dan `tools/github-lines.cjs` nangkep halaman GitHub dalam resolusi tinggi (plate @3x) sekaligus posisi slot video dan baris teksnya.
