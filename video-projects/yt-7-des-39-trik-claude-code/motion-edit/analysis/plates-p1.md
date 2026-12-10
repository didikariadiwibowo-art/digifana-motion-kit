# Plate agen 1 (0 → 151 s)

Semua plate ditangkap pakai `cap.mjs` dari `plates/jobs-p1.json`, ukuran 1280×900 CSS px @3x. Koordinat mark ada di `plates/<nama>.json`.

## p1-auto89 — dipakai di `w1-89`
- URL: https://claude.com/blog/auto-mode-default-in-claude-code
- Setelan: scheme light, scroll ke "Auto mode outperforms manual permissions on safety", off 250 (biar judul gak ketutup nav).
- Kalimat yang di-mark:
  - "1,053 paid professional testers"
  - "human review caught just 13.6% of dangerous commands"
  - "auto mode caught 89%"
  - "The testers caught the dangerous command just 13.6% of the time"
  - "auto mode blocked 89% of the same commands"
- Label grafik dikotak manual (`rbox`): 89% ≈ (732,452,66,34), 13.6% ≈ (505,576,70,34).

## p1-effort — dipakai di `w1-effort`
- URL: https://code.claude.com/docs/en/model-config
- Setelan: scheme dark, wait 5000, css `scroll-behavior:auto`, scroll ke "Each level trades token spend against capability." (anchor "Choose an effort level" kena link TOC duluan), off 200, tanpa clip.
- Kalimat yang di-mark:
  - "Each level trades token spend against capability."
  - "The default on the Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 models" (baris medium)
  - "max may show diminishing returns and is prone to overthinking"
  - "Hard problems you want Claude to work through without you"
  - "Work where verification matters or edge cases are likely"
