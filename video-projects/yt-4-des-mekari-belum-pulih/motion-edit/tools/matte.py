#!/usr/bin/env python3
"""Matte Dika per beat muka (A) -> assets/matte/<id>.mkv (ffv1 gray 1920x1080 30 fps, frame 0 = frame pertama beat).
Sumber diekstrak PERSIS kayak render_final (ss t0, fps=30, trim n) biar sejajar frame. Model: hyperframes remove-background (--device auto: CoreML di Mac, CUDA di NVIDIA, CPU kalau gak ada; paksa pakai MATTE_DEVICE=cpu|coreml|cuda).
Pakai: tools/matte.py [id ...]   (tanpa argumen = semua beat A; yang udah ada dilewati)"""
import os, subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from core import RAW, fr, FPS, TOTAL  # noqa
from timeline import TL  # noqa
want = sys.argv[1:]
KIT = P.parents[2]
for bid, (t0, t1, m) in TL.items():
    if m != 'A' or (want and bid not in want):
        continue
    out = P / f'assets/matte/{bid}.mkv'
    if out.exists() and not want:
        continue
    f0, f1 = fr(t0), fr(t1)
    n = f1 - f0
    src = P / f'work/matte/{bid}-src.mp4'
    pad = ',tpad=stop_mode=clone:stop_duration=6' if f1 / FPS > TOTAL - 0.2 else ''
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{f0 / FPS:.4f}', '-t', f'{n / FPS + 0.5:.3f}', '-i', str(RAW), '-an',
                    '-vf', f'fps=30{pad},trim=end_frame={n},setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-crf', '12',
                    '-preset', 'fast', '-pix_fmt', 'yuv420p', str(src)], check=True)
    mov = P / f'work/matte/{bid}.mov'
    subprocess.run(['npx', '-y', 'hyperframes@0.8.159', 'remove-background', str(src), '-o', str(mov), '--device', os.environ.get('MATTE_DEVICE', 'auto')],
                   cwd=KIT, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mov), '-vf', 'alphaextract,format=gray', '-c:v', 'ffv1', str(out)], check=True)
    mov.unlink()
    k = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames',
                            '-of', 'csv=p=0', str(out)], capture_output=True, text=True).stdout.strip() or 0)
    print(f'{bid}: {n} frame target, matte {k} frame', flush=True)
print('MATTE-DONE')
