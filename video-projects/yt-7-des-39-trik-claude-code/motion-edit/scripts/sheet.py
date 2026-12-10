#!/usr/bin/env python3
"""Lembar kontak QA: sheet.py <mp4> <out.jpg> t1 t2 ... (frame di detik lokal, label waktu)."""
import subprocess, sys, io
from PIL import Image, ImageDraw
src, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
ims = []
for t in ts:
    b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t}', '-i', src, '-frames:v', '1', '-vf', 'scale=960:-1',
                        '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    ims.append(Image.open(io.BytesIO(b)).convert('RGB'))
w, h = ims[0].size
cols = 2 if len(ims) <= 4 else 3
rows = (len(ims) + cols - 1) // cols
g = Image.new('RGB', (w * cols, (h + 22) * rows), 'white')
d = ImageDraw.Draw(g)
for i, (t, im) in enumerate(zip(ts, ims)):
    x, y = (i % cols) * w, (i // cols) * (h + 22)
    g.paste(im, (x, y + 22)); d.text((x + 6, y + 4), f't={t}', fill='black')
g.save(out, quality=82)
