# Plates p8 (k35 → akhir, ±1182.8–1371.1)

Diambil pakai `scripts/cap.mjs` dari `plates/jobs-p8.json`. Semua dpr 3, tema gelap situs docs.

| Plate | URL | Ukuran CSS | Dipakai di | Mark (frasa persis di halaman) |
|---|---|---|---|---|
| p8-goal | https://code.claude.com/docs/en/goal | 672×2600 (clip `#content-area`) | g8-goal | "adds a separate evaluator that checks your condition after every turn" · "completion is decided…" |
| p8-wf-ultra | https://code.claude.com/docs/en/workflows (scroll ke kalimat ultracode) | 672×760 (clip) | g8-ultra | "ultracode" · "own words" |
| p8-wf-scale | https://code.claude.com/docs/en/workflows (scroll "Dozens to hundreds of agents per run") | 1280×900 (tanpa clip) | g8-ultra | "Dozens to hundreds of agents per run" (kolom Workflows) · "A few delegated tasks per turn" |
| p8-advisor | https://code.claude.com/docs/en/advisor | 672×2400 (clip) | w8-advisor | "The advisor tool is experimental" · "Behavior, pricing, and availability may change." · "may use more tokens" |
| p8-projects | https://code.claude.com/docs/en/claude-projects | 672×2200 (clip) | w8-projects | "Projects are in public beta on Pro, Max, Ultra, Team, and Enterprise plans." · "Projects are rolling out gradually" |

Catatan:
- Docs: widget "Ask a question" disembunyikan (`div.rounded-2xl:has(textarea.chat-assistant-input)` + induknya).
- Clip `#content-area` + clipPad 24 ikut nangkep potongan sidebar di pinggir kiri plate (kelihatan kotak "…ne"). Di jendela, pakai view x ≈ 352, zoom ≥ 1.08 biar pinggir itu gak masuk frame.
- Tabel workflows meluap ke kanan (kolom Workflows ke-clip) padahal cap.mjs bilang mark "ketemu". p8-wf-scale diambil tanpa clip + CSS `overflow:visible` di tabel + TOC disembunyikan.
- Kalimat ultracode ada di y ≈ 5222 halaman workflows, di luar maxh, jadi dibikin plate terpisah p8-wf-ultra pakai scroll.
- Docs nulis "Dozens to hundreds", bukan "tens to hundreds".
- Logo kartu akhir: `assets/img/digifana-logo.svg` = salinan apa adanya dari brand kit (`digifana-kit/digifana-logo.svg`), disalin ke `assets/media/p8/` waktu import beats_p8.
