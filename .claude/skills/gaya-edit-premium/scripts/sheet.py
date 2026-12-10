import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
# usage: sheet.py framesdir out.jpg start end step cols width
d, out, a, b, step, cols, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
idx = list(range(a, b+1, step))
ims = []
for i in idx:
    p = os.path.join(d, f"f{i:03d}.jpg")
    if not os.path.exists(p): continue
    im = Image.open(p); h = int(im.height * w / im.width); im = im.resize((w, h))
    dr = ImageDraw.Draw(im); t = (i-1)/30
    try: f = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 16)
    except: f = None
    dr.rectangle([0,0,w,22], fill=(0,0,0)); dr.text((4,2), f"#{i} {t:.2f}s", fill=(255,255,0), font=f)
    ims.append(im)
rows = (len(ims)+cols-1)//cols; h = ims[0].height
S = Image.new("RGB", (cols*w+(cols-1)*3, rows*h+(rows-1)*3), (40,40,40))
for k, im in enumerate(ims): S.paste(im, ((k%cols)*(w+3), (k//cols)*(h+3)))
S.save(out, quality=88); print(out, S.size)
