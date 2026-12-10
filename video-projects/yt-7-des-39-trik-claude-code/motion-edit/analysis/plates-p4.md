# Plates agen 4 (lv2 → k16, trik 11–15)

Semua plate 1280×900 CSS px @3x, diambil dengan `scripts/cap.mjs` dari `plates/jobs-p4.json`.

| Plate | URL | Dipakai di | Kalimat yang ditandai |
|---|---|---|---|
| p4-docs | https://code.claude.com/docs/en/overview (mode gelap) | g4-docs | judul "Overview" (rbox manual 363,186,166×38, karena mark "Overview##2" nyangkut di sidebar) |
| p4-grill | https://github.com/mattpocock/skills (scroll ke "The Fix is to use:") | w4-grill | "getting the agent to ask you detailed questions about what you're building" · "/grill-me - for non-code uses" · "/grill-with-docs - same as /grill-me, but adds more goodies (see below)" |
| p4-grill2 | https://github.com/mattpocock/skills (scroll ke "This is built into /grill-with-docs.") | w4-grill | "document hard-to-explain decisions in ADR's" · "This is built into /grill-with-docs." |
| p4-fable | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (scroll ke "pays close attention to who owns the code it works on") | w4-owner, w4-75 | "Say who owns the code" · kalimat owner ("You are the owner and long-term maintainer of this codebase, and its design is up to you.") · "in under 10 percent of runs without the sentence" · "in about 75 percent of runs with it" · "output tokens rose by about 70 to 80 percent" · "the model made changes nobody had asked for" |

## Klaim di layar → sumber
- "Tanya saya terus sampai kamu 95% yakin…" → ucapan Dika (naskah), bukan dari dokumen.
- Grill Me nanya satu per satu / Grill With Docs nyimpen keputusan ke file catatan → github mattpocock/skills (ADR).
- Gabungin kode dobel <10% → ±75%, token output naik ±70–80%, bisa ngubah hal yang gak diminta → panduan prompting Fable 5.2 (pengujian Anthropic di tugas coding kecil).
- Halaman pengaturan (g4-lengkap) → ILUSTRASI.
