#!/usr/bin/env python3
"""sheetsnap.py <out.jpg> <comp> [t...]  atau  sheetsnap.py <out.jpg> comp1 comp2 ... (3 frame default per comp)
Jalanin snap.mjs lalu tempel jadi lembar (lebar 960 per frame, 2 kolom)."""
import subprocess, sys, re
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parents[1]
out, args = sys.argv[1], sys.argv[2:]
jobs = []
if len(args) > 1 and all(re.fullmatch(r'[\d.]+', a) for a in args[1:]):
    jobs.append((args[0], args[1:]))
else:
    jobs = [(a, []) for a in args]
ims = []
for comp, ts in jobs:
    r = subprocess.run(['node', 'scripts/snap.mjs', comp, *ts], cwd=P, capture_output=True, text=True,
                       env={**__import__('os').environ, 'NODE_PATH': str(P.parents[2] / 'node_modules')})
    for line in r.stdout.splitlines():
        if line.endswith('.jpg'):
            im = Image.open(line).convert('RGB').resize((960, 540)); d = ImageDraw.Draw(im)
            lab = Path(line).stem
            d.rectangle((0, 0, 8 * len(lab) + 10, 18), fill=0); d.text((4, 3), lab, fill=(255, 200, 0)); ims.append(im)
        elif line.strip() and not line.startswith('dur'):
            print(comp, line)
    if r.returncode: print(comp, 'ERR', r.stderr[-800:])
cols = 2
g = Image.new('RGB', (960 * cols, 540 * ((len(ims) + cols - 1) // cols)), (40, 40, 40))
for i, im in enumerate(ims):
    g.paste(im, ((i % cols) * 960, (i // cols) * 540))
g.save(out, quality=85); print(out, len(ims), 'frame')
