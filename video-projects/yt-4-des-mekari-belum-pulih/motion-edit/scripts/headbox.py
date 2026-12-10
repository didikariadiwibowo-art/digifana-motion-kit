#!/usr/bin/env python3
"""Ukur posisi kepala/badan Dika dari matte beat A (koordinat desain 1920×1080).

Pakai:  .venv/bin/python scripts/headbox.py a07-serangan [t_lokal ...]
Cetak: puncak kepala (y) + rentang x badan di beberapa baris y. Dipakai buat naruh kata raksasa (K06)
supaya kepala cuma nutup CELAH antarkata atau kaki huruf, bukan tengah kata.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

P = Path(__file__).resolve().parent.parent
bid = sys.argv[1]
mt = P / 'assets/matte' / f'{bid}.mkv'
if not mt.exists():
    sys.exit(f'matte gak ada: {mt}')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mt)],
                           capture_output=True, text=True).stdout.strip() or 0)
ts = [float(x) for x in sys.argv[2:]] or [round(dur * k, 2) for k in (0.15, 0.5, 0.85)]
ROWS = [100, 150, 200, 250, 300, 400, 500]
for t in ts:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', str(mt), '-frames:v', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    if len(raw) != 1920 * 1080:
        print(f't={t}: frame gak kebaca (di luar durasi {dur:.2f}?)')
        continue
    m = np.frombuffer(raw, np.uint8).reshape(1080, 1920) > 128
    ys = np.where(m.any(1))[0]
    out = [f't={t:<5} puncak y={ys[0] if len(ys) else "-"}']
    for y in ROWS:
        xs = np.where(m[y])[0]
        out.append(f'y{y}:{xs[0]}–{xs[-1]}' if len(xs) else f'y{y}:-')
    print('  '.join(out))
