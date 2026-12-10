#!/bin/bash
# Render semua segmen (2 antrean paralel) → caption → komposit per beat → audio → sambung. Log: analysis/pipeline.log
cd "$(dirname "$0")/.."
L=analysis/pipeline.log
echo "$(date +%T) MULAI" >> $L
A=$(ls comps | grep '^a'); G=$(ls comps | grep '^g')
W=4 bash scripts/render_segs.sh $A > analysis/render-a.log 2>&1 &
W=4 bash scripts/render_segs.sh $G > analysis/render-g.log 2>&1 &
wait
echo "$(date +%T) SEGMEN-SELESAI $(grep -hc ' ok$' analysis/render-a.log analysis/render-g.log | paste -sd+ - | bc) ok · FAIL: $(grep -h FAIL analysis/render-*.log | tr '\n' ' ')" >> $L
.venv/bin/python scripts/build_ass.py >> $L 2>&1
rm -f renders/parts/*.mp4
.venv/bin/python scripts/render_final.py parts=all caps=1 jobs=3 >> $L 2>&1
.venv/bin/python scripts/render_final.py audio join >> $L 2>&1
echo "$(date +%T) PIPELINE-SELESAI" >> $L
