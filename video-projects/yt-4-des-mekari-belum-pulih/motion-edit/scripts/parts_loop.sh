#!/bin/bash
# komposit bagian yang seg-nya udah jadi, ulang sampai 87 bagian lengkap
cd "$(dirname "$0")/.."
while [ "$(ls renders/parts/*.mp4 2>/dev/null | wc -l)" -lt 87 ]; do
  nice -n 5 .venv/bin/python scripts/render_final.py parts=all skip ready jobs=${J:-1} >> analysis/parts.log 2>&1
  sleep 15
done
echo PARTS-DONE >> analysis/parts.log
