#!/usr/bin/env python3
"""facesnap.py <out.jpg> <beat-A> t1 t2 ...  -> komposit beat muka di atas frame raw (t lokal).
Kalau ada comps/<id>__m + assets/matte/<id>.mkv: raw -> lapis belakang (__m) -> Dika (raw x matte) -> lapis depan."""
import io, os, subprocess, sys
from pathlib import Path
from PIL import Image
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from timeline import T
from core import FPS
out, comp, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
t0 = T(comp)[0]
ENV = {**os.environ, 'PNG': '1', 'NODE_PATH': str(P.parents[2] / 'node_modules')}


def snap(c):
    r = subprocess.run(['node', 'scripts/snap.mjs', c, *ts], cwd=P, capture_output=True, text=True, env=ENV)
    for line in r.stdout.splitlines():
        if line.strip() and not line.endswith('.png') and not line.startswith('dur'):
            print(c, line)
    if r.returncode:
        print(r.stderr[-600:])
    return {float(Path(l).stem.split('-')[-1].replace('_', '.')): l for l in r.stdout.splitlines() if l.endswith('.png')}


front = snap(comp)
mdir = P / 'comps' / (comp + '__m')
matte = P / 'assets/matte' / (comp + '.mkv')
back = snap(comp + '__m') if mdir.exists() else {}
if back and not matte.exists():
    print('!! matte belum ada:', matte.name, '(lapis belakang ditampilkan tanpa potongan badan)')


def grab(src, t, vf, gray=False):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t:.3f}', '-i', str(src), '-frames:v', '1', '-vf', vf,
                          '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert('L' if gray else 'RGBA')


ims = []
for t in sorted(front):
    bg = grab(P.parent / 'RAW YT 1.mp4', t0 + t, 'scale=1920:1080')
    im = bg
    if t in back:
        im = Image.alpha_composite(im, Image.open(back[t]).convert('RGBA'))
        if matte.exists():
            m = grab(matte, round(t * FPS) / FPS + 0.001, 'scale=1920:1080', gray=True)
            body = bg.copy(); body.putalpha(m)
            im = Image.alpha_composite(im, body)
    im = Image.alpha_composite(im, Image.open(front[t]).convert('RGBA'))
    ims.append(im.convert('RGB').resize((960, 540)))
g = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims): g.paste(im, ((i % 2) * 960, (i // 2) * 540))
g.save(out, quality=85); print(out, len(ims))
