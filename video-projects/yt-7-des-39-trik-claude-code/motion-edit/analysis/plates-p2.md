# Plate agen 2 (k03 151 s → k06 295 s)

Semua plate ditangkap pakai `cap.mjs` dari `plates/jobs-p2.json`, ukuran 1100×900 CSS px @3x. Koordinat mark ada di `plates/<nama>.json`.
Docs code.claude.com: bar "Ask a question" disembunyikan pakai `hide: ["div.sticky.bottom-0.pointer-events-none"]` (opsi `kill` gak kena).

## p2-boolean-top — dipakai di `w2-boolean` fase 1
- URL: https://www.boolean.ai/blog/context-rot-quantified
- Setelan: scheme light (plate terang → `light=True` di window), tanpa scroll.
- Kalimat yang di-mark: "Context Rot Quantified", "Sep 15, 2026", "Claude Opus 5", "250k".

## p2-boolean-end — dipakai di `w2-boolean` fase 2
- URL: https://www.boolean.ai/blog/context-rot-quantified
- Setelan: scroll ke "There is a quantifiable degradation in task performance", off 200.
- Kalimat yang di-mark:
  - "There is a quantifiable degradation in task performance"
  - "Claude Opus 5 is very good at ignoring unrelated context"
  - "loses 15% of solved tasks at 250k tokens of context relevant to the task at hand"
- Catatan: badan artikel nyebut tingkat berhasil turun ±50% → ±42,5% (turun relatif 15%). Di layar dipakai angka kesimpulan "15%".

## p2-compact — dipakai di `w2-400k`
- URL: https://code.claude.com/docs/en/model-config
- Setelan: scroll ke "Compaction near 400K on a 1M model", off 140, hide sticky bar.
- Kalimat yang di-mark:
  - "Compaction near 400K on a 1M model" (dikotak)
  - "so your session compacts near 400K tokens"
  - "autocompacts near 400k tokens instead of 1m"
  - "compaction runs at about 967K tokens" (dasar angka "hampir 1 juta" versi lama)
  - "/autocompact 1M"

## p2-never — dipakai di `w2-never` fase 1
- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
- Setelan: scroll ke "Be explicit about exceptions.", off 260.
- Kalimat yang di-mark: "Be explicit about exceptions.", "The model treats an instruction that contains", "as absolute", "ask for approval before deleting files", "never delete files".

## p2-caps — dipakai di `w2-never` fase 2
- URL: https://code.claude.com/docs/en/best-practices
- Setelan: scroll ke "Add IMPORTANT or ALL CAPS to instructions Claude keeps missing", off 260, hide sticky bar.
- Kalimat yang di-mark:
  - "Add IMPORTANT or ALL CAPS to instructions Claude keeps missing"
  - "piling on emphasis mostly makes Claude over-apply the rule" (punch-in z 1,9, dx −50)
  - "turn it into a hook or a deny rule"
