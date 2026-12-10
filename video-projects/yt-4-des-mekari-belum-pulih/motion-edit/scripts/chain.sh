#!/bin/bash
# tunggu antrian render selesai → komposit sisa bagian → tunggu komposit tahap 1 → lengkapi → sambung video + audio
cd "$(dirname "$0")/.."
T="tmux -L rend15"
while $T has-session -t q1 2>/dev/null || $T has-session -t q3 2>/dev/null || $T has-session -t q4 2>/dev/null; do sleep 15; done
echo "$(date +%T) RENDER-SELESAI $(ls renders/seg | grep -v work | wc -l) segmen" >> analysis/chain.log
grep -h "FAIL" analysis/render-*.log >> analysis/chain.log
.venv/bin/python scripts/render_final.py parts=all ready skip caps=1 jobs=2 >> analysis/comp2.log 2>&1
while $T has-session -t comp 2>/dev/null; do sleep 15; done
.venv/bin/python scripts/render_final.py parts=all skip caps=1 jobs=3 >> analysis/comp3.log 2>&1
n=$(ls renders/parts/*.mp4 | wc -l)
echo "$(date +%T) KOMPOSIT-SELESAI $n bagian; gagal: $(grep -h GAGAL analysis/comp*.log | wc -l)" >> analysis/chain.log
.venv/bin/python scripts/render_final.py join >> analysis/chain.log 2>&1
echo "$(date +%T) CHAIN-SELESAI" >> analysis/chain.log
