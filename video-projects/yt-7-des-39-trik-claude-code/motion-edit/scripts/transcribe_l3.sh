#!/bin/bash
# large-v3 per potongan -> analysis/chunks-l3/NNN.json (kata + DTW)
cd "$(dirname "$0")/.."
mkdir -p analysis/chunks-l3
P="Tiga puluh sembilan trik Claude Code. Teman-teman, Claude, Claude Code, Anthropic, auto mode, Shift Tab, Allow, effort, medium, high, context rot, context, token, Opus, slash clear, slash rewind, skill, auto compact, slash autocompact, NEVER, IMPORTANT, CLAUDE.md, prompt, audit, slash doctor, konektor, MCP, cleanupPeriodDays, dokumentasi, plugin, Grill Me, artifact, WhatsApp, Codex, slash code-review, pull request, GitHub, slash ship, sub agent, state machine, bug, API key, deny, cache, prompt cache, mod, terminal, sesi, handoff, slash background, slash fork, slash goal, ultracode, workflow, slash advisor, Fable, Claude Code Projects, thread, subscribe, komentar."
for f in analysis/chunks/*.wav; do
  b=$(basename "$f" .wav); o=analysis/chunks-l3/$b; [ -s "$o.json" ] && continue
  whisper-cli -m ~/.cache/hyperframes/whisper/models/ggml-large-v3.bin -l id -bs 1 -bo 1 -mc 0 -t 8 -nfa -dtw large.v3 -ojf -of "$o" --prompt "$P" -f "$f" >/dev/null 2>&1
  echo "$(date +%T) $o"
done
echo DONE
