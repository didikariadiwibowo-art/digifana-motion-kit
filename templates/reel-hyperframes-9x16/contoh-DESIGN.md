# Desain — 5 OCT 26

## Geometri (diukur, bukan ditaksir)
- Kartu presenter sumber: tepi atas y≈850/1280 (66 %) → `SEAM 1262`, radius 60, bayangan lembut ke atas.
- Kepala Dika di file 2160²: rambut y≈560 · dagu y≈1430 · tengah x≈1015 (drawgrid 3 frame).
- Mode S: `presinner (x −69, y 654−SEAM, skala 0,60)` → rambut y≈990, nembus 270 px di atas kartu.
  Cutout `presenter-cut.webm` (remove-background --quality best dari versi 1440²) skala 0,90 di `#cutwrap` (0..SEAM).
- Mode F: skala 1,08 → 1,13 (push pelan, titik muka diam), rambut y≈205.

## Tipografi & warna caption
- Grafis penuh (G) & split gelap: Unbounded 700 UPPERCASE (pengganti serif italic sumber), putih/hitam ikut panel.
- Split terang: Inter 700 hitam, duduk tepat di atas kepala (y≈930).
- Muka penuh: Inter 700 putih + bayangan; kata kunci = blok #FF991C teks hitam (GRATIS, AI, VIDEO).

## Gerak
- Cut kering antar mode (ikut sumber) + punch 1,035→1 di tiap cut ke grafis.
- Elemen pop back.out, Monty clap rahang (svgOrigin 46 88), counter bintang 0→63.533, seleksi teks README
  emas per baris, pipeline 7 langkah + timeline klip masuk + playhead, kartu README whip naik.

## Audio
- Suara: highpass 80 → afftdn nr18 nf−52 → agate lembut → deesser → lowpass 16k; delay filter 24,75 ms
  dikompensasi (lip-sync). Noise murni turun ±10 dB. Normalisasi −16 LUFS.
- 15 SFX, jarak min 1,8 dtk, level dipatok relatif RMS suara (+1…+7 dB) + limiter per-SFX; master +0,5 dB,
  limiter −2 dBFS → mix −13,8 LUFS, TP −1,4.
