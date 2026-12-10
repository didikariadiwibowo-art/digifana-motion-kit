#!/usr/bin/env python3
"""facesnap.py <out.jpg> <beat-A> t1 t2 ...  -> overlay beat muka penuh di atas frame raw (t lokal)."""
import io, json, os, subprocess, sys
from pathlib import Path
from PIL import Image
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from timeline import T
out, comp, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
t0 = T(comp)[0]
r = subprocess.run(['node', 'scripts/snap.mjs', comp, *ts], cwd=P, capture_output=True, text=True, env={**os.environ, 'PNG': '1', 'NODE_PATH': str(P.parents[2] / 'node_modules')})
ims = []
for line in r.stdout.splitlines():
    if line.endswith('.png'):
        t = float(Path(line).stem.split('-')[-1].replace('_', '.'))
        raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t0 + t:.3f}', '-i', str(P.parent / 'RAW YT 7 DES.mp4'), '-frames:v', '1', '-vf', 'scale=1920:1080',
                              '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        bg = Image.open(io.BytesIO(raw)).convert('RGBA'); ov = Image.open(line).convert('RGBA')
        ims.append(Image.alpha_composite(bg, ov).convert('RGB').resize((960, 540)))
    elif line.strip() and not line.startswith('dur'):
        print(line)
if r.returncode: print(r.stderr[-600:])
g = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims): g.paste(im, ((i % 2) * 960, (i // 2) * 540))
g.save(out, quality=85); print(out, len(ims))
