# Plates agen 6 (k23 → lv4, trik 23–29)

Diambil dengan `scripts/cap.mjs` dari `plates/jobs-p6.json`, @3x.

| Plate | URL | Ukuran (CSS px) | Dipakai di | Kalimat yang ditandai |
|---|---|---|---|---|
| p6-ship | https://code.claude.com/docs/en/ship-command (full page, clip `#content-area`, navbar + bar "Ask a question" disembunyikan) | 628×1700 | w6-ship | "Get a pull request ready with /ship and /steward" · "/ship is a Claude Code command that opens a GitHub pull request" · "/ship can commit your work, push your branch, and open the pull request as you" · "Claude reviews your change with /code-review" · "It works on failing checks, merge conflicts, reviewers’ comments…" · "once the pull request is ready, merge it yourself" |
| p6-x-state | https://x.com/kentcdodds/status/2119812466037428392 (clip `article`, `#layers` disembunyikan) | 594×900 | w6-state | "Find all of the implicit state machines in my app" · "the user experience (UX), developer experience (DX), and agent experience (AX)" · "without breaking anything" |
| p6-deny | https://code.claude.com/docs/en/permissions (scroll ke "Allow rules let Claude Code use…", clip `#content-area`) | 628×900 | w6-deny | kalimat Allow / Ask / Deny · "Rules are evaluated in order: deny, then ask, then allow." |

## Klaim di layar → sumber
- /ship baru dirilis November 2026 → catatan rilis v2.1.330 (20 Nov 2026) di script-doc.
- /ship commit + push + bikin PR, review pakai /code-review, benerin cek gagal & komentar, merge tetap kamu → docs ship-command (p6-ship).
- "Kecuali auto-merge nyala" → docs ship-command (bagian auto-merge GitHub).
- Prompt state machine (versi Indonesia) → post Kent C. Dodds 9 Nov 2026 (p6-x-state).
- Deny rules + contoh `"deny": ["Bash(git push *)"]` → docs permissions (p6-deny).
- Ucapan Dika "satu dari 10" (auto mode) → sumber 13,6%; angka sengaja TIDAK ditampilkan.
- Kartu karangan (alur PR, panel sub agent, app user A/B/admin, diagram kondisi, kartu kredit, API key email/file, SKILL.md mencurigakan, alur audit) → label ILUSTRASI / CONTOH.
