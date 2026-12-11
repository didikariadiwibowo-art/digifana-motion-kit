#!/bin/bash
# Render comps/<id> -> renders/seg/<id>.mp4 (grafis, opak) atau renders/seg/<id>/ (png-sequence, beat muka a*).
# Lewati yang tanda tangannya (md5 index.html + klip video) sama dengan render terakhir. W=worker (default 6).
cd "$(dirname "$0")/.."
mkdir -p renders/seg analysis/rlog
hash() { if command -v md5 >/dev/null 2>&1; then md5; else md5sum | cut -d" " -f1; fi; }   # Mac: md5 · Linux/WSL: md5sum
for id in "$@"; do
  d=comps/$id
  [ -f "$d/index.html" ] || { echo "tidak ada: $id"; continue; }
  if [[ $id == a* ]]; then o=renders/seg/$id/frame_000001.png; else o=renders/seg/$id.mp4; fi
  sig=$(cat "$d/index.html" "$d"/assets/media/clips/*.mp4 2>/dev/null | hash)
  if [ -f "$o" ] && [ "$(cat renders/seg/$id.sig 2>/dev/null)" == "$sig" ]; then echo "skip $id"; continue; fi
  t0=$(date +%s)
  if [[ $id == a* ]]; then
    rm -rf "renders/seg/$id" "renders/seg/$id.tmp"
    (cd "$d" && npx -y hyperframes@0.8.159 render --format png-sequence --workers ${W:-6} --output "../../renders/seg/$id.tmp" > "../../analysis/rlog/$id.log" 2>&1) && mv "renders/seg/$id.tmp" "renders/seg/$id"
  else
    (cd "$d" && npx -y hyperframes@0.8.159 render --quality high --workers ${W:-6} --output "../../renders/seg/$id.tmp.mp4" > "../../analysis/rlog/$id.log" 2>&1) && mv "renders/seg/$id.tmp.mp4" "renders/seg/$id.mp4"
  fi
  [ -e "$o" ] && echo "$sig" > "renders/seg/$id.sig"
  echo "$(date +%T) $id $(( $(date +%s) - t0 ))s $( [ -e "$o" ] && echo ok || echo FAIL)"
done
echo QUEUE-DONE
