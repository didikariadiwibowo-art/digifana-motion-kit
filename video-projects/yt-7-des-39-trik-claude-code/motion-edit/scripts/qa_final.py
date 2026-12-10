#!/usr/bin/env python3
"""QA: 2 frame per beat (35% & 80%) dari renders/parts/*.mp4 -> renders/qa/qa-NN.jpg (lembar 4 kolom x 6 baris). qa_final.py [awal] [akhir]"""
import io, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parents[1]
B = sorted(json.loads((P / 'analysis/beats.json').read_text()), key=lambda b: b['f0'])
a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
z = int(sys.argv[2]) if len(sys.argv) > 2 else len(B)
(P / 'renders/qa').mkdir(exist_ok=True)
items = []
for k, b in list(enumerate(B))[a:z]:
    f = P / f"renders/parts/{k:03d}-{b['id']}.mp4"
    if not f.exists():
        continue
    for fracn in (0.35, 0.8):
        t = b['dur'] * fracn
        x = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{t:.2f}', '-i', str(f), '-frames:v', '1', '-vf', 'scale=640:-2', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        im = Image.open(io.BytesIO(x)).convert('RGB'); d = ImageDraw.Draw(im)
        lab = f"{k:03d} {b['id']} +{t:.1f} ({(b['t0'] + t) // 60:.0f}:{(b['t0'] + t) % 60:04.1f})"
        d.rectangle((0, 0, 7 * len(lab) + 8, 16), fill=0); d.text((4, 2), lab, fill=(255, 200, 0)); items.append(im)
per = 24
for i in range(0, len(items), per):
    ch = items[i:i + per]; w, h = ch[0].size
    g = Image.new('RGB', (w * 4, h * ((len(ch) + 3) // 4)))
    for j, im in enumerate(ch):
        g.paste(im, ((j % 4) * w, (j // 4) * h))
    out = P / f'renders/qa/qa-{a:03d}-{i // per + 1:02d}.jpg'
    g.save(out, quality=80); print(out)
