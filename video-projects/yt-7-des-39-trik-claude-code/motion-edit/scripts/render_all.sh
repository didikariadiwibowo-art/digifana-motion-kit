#!/bin/bash
# YT 7 DES: render semua segmen (Q antrean paralel, W worker tiap antrean) sambil komposit bagian yang segmennya udah jadi,
# lalu komposit sisa + sambung video + audio. Log: analysis/render-q*.log, analysis/parts.log, analysis/chain.log
# Pakai: Q=3 W=3 scripts/render_all.sh   (jalan di background)
cd "$(dirname "$0")/.."
Q=${Q:-3}
IDS=()
while read -r x; do IDS+=("$x"); done < <(.venv/bin/python -c "
import json
b = json.load(open('analysis/beats.json'))
for x in sorted(b, key=lambda x: -x['dur'] * (2.2 if x['id'].startswith('a') else 1)):
    print(x['id'])")
N=${#IDS[@]}
echo "$(date +%T) MULAI $N segmen, $Q antrean" >> analysis/chain.log
pids=()
for ((q = 0; q < Q; q++)); do
  part=()
  for ((i = q; i < N; i += Q)); do part+=("${IDS[$i]}"); done
  W=${W:-3} nice -n 2 scripts/render_segs.sh "${part[@]}" > "analysis/render-q$q.log" 2>&1 &
  pids+=($!)
done
# komposit jalan bareng render (bagian yang segmennya udah siap)
( while kill -0 "${pids[@]}" 2>/dev/null; do
    nice -n 8 .venv/bin/python scripts/render_final.py parts=all skip ready caps=1 jobs=1 >> analysis/parts.log 2>&1
    sleep 30
  done ) &
cp=$!
wait "${pids[@]}"
echo "$(date +%T) RENDER-SELESAI; gagal: $(grep -h FAIL analysis/render-q*.log | wc -l)" >> analysis/chain.log
grep -h FAIL analysis/render-q*.log >> analysis/chain.log
wait $cp
.venv/bin/python scripts/render_final.py parts=all skip caps=1 jobs=3 >> analysis/parts.log 2>&1
echo "$(date +%T) KOMPOSIT-SELESAI $(ls renders/parts/*.mp4 2>/dev/null | wc -l) bagian; gagal: $(grep -h GAGAL analysis/parts.log | wc -l)" >> analysis/chain.log
.venv/bin/python scripts/render_final.py audio >> analysis/chain.log 2>&1
.venv/bin/python scripts/render_final.py join >> analysis/chain.log 2>&1
echo "$(date +%T) CHAIN-SELESAI" >> analysis/chain.log
