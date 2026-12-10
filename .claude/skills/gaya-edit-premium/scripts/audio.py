import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image, ImageDraw, ImageFont
wav, out = sys.argv[1], sys.argv[2]
sr, x = wavfile.read(wav); x = x.astype(np.float32)
if x.ndim > 1: x = x.mean(1)
x /= 32768.0
n = 1024; hop = 256
f, t, Z = stft(x, sr, nperseg=n, noverlap=n-hop)
S = np.abs(Z); db = 20*np.log10(S+1e-6)
# onset: spectral flux on log-mag, highlight high-frequency (>4k) flux separately
L = np.log1p(S*50)
flux = np.maximum(0, np.diff(L, axis=1)).sum(0)
hi = f > 4000
fluxhi = np.maximum(0, np.diff(L[hi], axis=1)).sum(0)
rms = np.sqrt((S**2).mean(0))
def peaks(v, thr_k=2.0, mind=6):
    m = np.median(v); s = np.median(np.abs(v-m))*1.4826+1e-9
    idx=[]; 
    for i in range(1,len(v)-1):
        if v[i]>m+thr_k*s and v[i]>=v[i-1] and v[i]>=v[i+1]:
            if idx and i-idx[-1]<mind:
                if v[i]>v[idx[-1]]: idx[-1]=i
            else: idx.append(i)
    return idx
P = peaks(fluxhi, 3.0)
print("t(s)  fluxHi  centroid(Hz)  hiRatio")
for i in P:
    seg = S[:, i+1:i+6]; e = seg.sum(1)
    cen = (f*e).sum()/(e.sum()+1e-9); hr = e[hi].sum()/(e.sum()+1e-9)
    print(f"{t[i+1]:.2f}  {fluxhi[i]:7.1f}  {cen:7.0f}  {hr:.2f}")
# image
fmax = 16000; keep = f <= fmax
img = db[keep][::-1]
img = np.clip((img+90)/90, 0, 1)
W = 1400; H = 420
im = Image.fromarray((img*255).astype(np.uint8)).resize((W, H))
im = im.convert("RGB")
d = ImageDraw.Draw(im)
dur = len(x)/sr
for s in range(int(dur)+1):
    X = s/dur*W; d.line([(X,0),(X,H)], fill=(0,255,0)); d.text((X+2,2), f"{s}s", fill=(0,255,0))
for i in P:
    X = t[i+1]/dur*W; d.line([(X,H-30),(X,H)], fill=(255,60,60), width=2)
for k in (2000,4000,8000):
    Y = H - k/fmax*H; d.text((2,Y), f"{k//1000}k", fill=(255,255,0))
im.save(out)
