#!/usr/bin/env python3
"""overview.py <out.jpg> [frac=0.62] -> satu frame per beat (komposisi yang ada), tile 5 kolom, label id."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parents[1]
out = sys.argv[1]; frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.62
TL = json.loads((P / 'analysis/timeline.json').read_text())
ids = [i for i in TL if (P / 'comps' / i / 'index.html').exists()]
def one(i):
    a, b, m = TL[i]; t = round((b - a) * frac, 2)
    r = subprocess.run(['node', 'scripts/snap.mjs', i, str(t)], cwd=P, capture_output=True, text=True, env={**os.environ, 'NODE_PATH': str(P.parents[2] / 'node_modules')})
    f = [l for l in r.stdout.splitlines() if l.endswith('.jpg')]
    return i, m, (f[0] if f else None)
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(one, ids))
W, H, C = 384, 216, 5
g = Image.new('RGB', (W * C, H * ((len(res) + C - 1) // C)), (30, 30, 30))
for k, (i, m, f) in enumerate(res):
    if not f: continue
    im = Image.open(f).convert('RGB').resize((W, H)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 8 * len(i) + 30, 16), fill=0); d.text((3, 2), f'{m} {i}', fill=(255, 200, 0))
    g.paste(im, ((k % C) * W, (k // C) * H))
g.save(out, quality=82); print(out, len(res))
