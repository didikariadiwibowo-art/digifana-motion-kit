# Plates p7 (lv4 → k35, ±1000.8–1182.8)

Diambil pakai `scripts/cap.mjs` dari `plates/jobs-p7.json`. Semua dpr 3, tema terang/gelap ikut situsnya.

| Plate | URL | Ukuran CSS | Dipakai di | Mark (frasa persis di halaman) |
|---|---|---|---|---|
| p7-pragmatic | https://newsletter.pragmaticengineer.com/p/the-pulse-anthropic-builds-its-own | 1100×1180 | w7-gabung | "2,500 code changes merged per day" · "In May 2026" · "over 30,000 per day" |
| p7-cache-top | https://code.claude.com/docs/en/prompt-caching | 1280×860 | g7-ulang | "Without caching, the API would reprocess your full history on every turn." · "With caching, it reuses what it already processed" |
| p7-cache-ttl | https://code.claude.com/docs/en/prompt-caching (scroll "Unless you choose a TTL yourself") | 1280×860 | w7-ttl | "requests the one-hour TTL only on a Claude subscription within your plan" · "One hour" · "Five minutes" |
| p7-mods | https://code.claude.com/docs/en/plugins/mods/overview | 1280×860 | w7-mod | "changes how Claude Code looks and behaves" |
| p7-agentview | https://code.claude.com/docs/en/agent-view | 1280×860 | w7-agentview | "Agent view, opened with" · "is one screen for all your background sessions" · "needs your input" |

Catatan:
- Newsletter: modal & overlay langganan disembunyikan (`[class*='background-' i]`, dialog/modal/popup). Grafik "Changes merged per day" itu gambar, jadi gak bisa di-mark.
- Docs: kotak "Ask a question" disembunyikan (`.sticky.bottom-0.pointer-events-none`).
- Mark gak boleh pakai apostrof melengkung (’) — cap.mjs gagal nemu teksnya.
- Koordinat kamera agent view (CSS px plate): chip `claude agents` ≈ (549,426,132×24); mock terminal x363..892 y639..830 (Needs input y670–692, Working y702–724, Completed y735–767).
