# Plates p3 (trik 6–10, ±295–447 s)

All plates: 1280×900 @3x, captured with `scripts/cap.mjs` from `plates/jobs-p3.json`.

| Plate | URL | Mode | Used in | Marked sentences |
|---|---|---|---|---|
| `p3-arxiv` | https://arxiv.org/abs/2610.30571 | light | g3-paper, g3-7980, g3-914 | "We built 40 Python projects", "Claude Code and Codex CLI", "in 320 runs", "Claude Code pointed out the conflict in 79 of 80 runs and still followed the file", "Without the sentence, 90.1% of the agents' choices followed the stale file", "…from 4.2% to 91.4%" |
| `p3-blog` | https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform | light | w3-hemat | "Running /claude-api prompt-audit removed the anti-patterns, decreasing costs by an additional 9%", "Accuracy rose by around 2 percentage points" |
| `p3-settings` | https://code.claude.com/docs/en/settings-reference | dark | w3-cleanup | "Set how many days Claude Code keeps session transcripts…", "Default: 30", `"cleanupPeriodDays": 20` |

## Notes
- The blog names the command `/claude-api prompt-audit`. The terminal in g3-audit types `/doctor prompt-audit` because that is what the script and KIT say. Check this before upload.
- The 90.1% figure covers both agents (Claude Code and Codex). On screen it reads "pilihan agen", not "Claude".
- The editor sentence in g3-kalimat is the Indonesian rendering of the fix sentence from the paper.
