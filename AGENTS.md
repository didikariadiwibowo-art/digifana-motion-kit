# AGENTS.md

Aturan kerja lengkap ada di [`CLAUDE.md`](CLAUDE.md). Agen apa pun (Codex, Gemini, dll.) ikut file itu.

Skill ada di `.claude/skills/`. Kalau agen kamu gak baca folder itu otomatis, buka `SKILL.md` tiap skill secara manual:
`hyperframes` dulu, lalu `gaya-edit-premium` buat gaya edit, dan `gaya-thumbnail-youtube` buat thumbnail.

Kerja paralel di satu rig: satu agen satu file `scripts/beats_pN.py`, jangan ubah file bersama (`core.py`, `kit.py`, `nate.py`, `gaya.py`, `timeline.py`,
`build.py`, `assets/lib.css`, `assets/lib.js`). Render final cuma dikerjain satu agen koordinator.
