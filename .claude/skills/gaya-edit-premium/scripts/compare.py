import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw
pairs=[p.split(":") for p in sys.argv[2:]]
def spec(p, W=420, H=200, dur=None):
    sr,x=wavfile.read(p); x=x.astype(np.float32)/32768
    if x.ndim>1: x=x.mean(1)
    f,t,Z=stft(x,sr,nperseg=1024,noverlap=1024-128)
    db=20*np.log10(np.abs(Z)+1e-7); db=db[f<=16000][::-1]
    db=np.clip((db-db.max()+70)/70,0,1)
    im=Image.fromarray((db*255).astype(np.uint8)).resize((W,H)).convert("RGB")
    return im
rows=[]
for a,b,label in pairs:
    A=spec(a); B=spec(b)
    R=Image.new("RGB",(A.width*2+10,A.height+18),(30,30,30)); R.paste(A,(0,18)); R.paste(B,(A.width+10,18))
    d=ImageDraw.Draw(R); d.text((4,3),"ASLI: "+label,fill=(255,255,0)); d.text((A.width+14,3),"TIRUAN: "+b.split('/')[-1],fill=(0,255,0))
    rows.append(R)
S=Image.new("RGB",(rows[0].width,sum(r.height+6 for r in rows)),(0,0,0)); y=0
for r in rows: S.paste(r,(0,y)); y+=r.height+6
S.save(sys.argv[1]); print(S.size)
