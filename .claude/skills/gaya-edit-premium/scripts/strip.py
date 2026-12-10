import sys, os
from PIL import Image, ImageDraw
d, out, a, b, step, cols, x, y, w, h, sw = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:12])
ims=[]
for i in range(a, b+1, step):
    p=os.path.join(d, f"f{i:03d}.jpg")
    if not os.path.exists(p): continue
    im=Image.open(p).crop((x,y,x+w,y+h)); sh=int(h*sw/w); im=im.resize((sw,sh))
    dr=ImageDraw.Draw(im); dr.rectangle([0,0,sw,16],fill=(0,0,0)); dr.text((3,2),f"#{i} {(i-1)/30:.2f}s",fill=(255,255,0)); ims.append(im)
rows=(len(ims)+cols-1)//cols; S=Image.new("RGB",(cols*(sw+3),rows*(ims[0].height+3)),(40,40,40))
for k,im in enumerate(ims): S.paste(im,((k%cols)*(sw+3),(k//cols)*(im.height+3)))
S.save(out,quality=88); print(out,S.size)
