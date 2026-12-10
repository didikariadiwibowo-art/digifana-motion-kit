import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import stft
def load(p):
    sr,x=wavfile.read(p); x=x.astype(np.float32)
    if x.dtype!=np.float32 or np.abs(x).max()>2: x/=32768.0
    if x.ndim>1: x=x.mean(1)
    return sr,x
sr,s=load(sys.argv[1]); _,v=load(sys.argv[2])
hop=int(sr*0.01); win=int(sr*0.03)
def rmsdb(x):
    n=(len(x)-win)//hop
    r=np.array([np.sqrt(np.mean(x[i*hop:i*hop+win]**2)+1e-12) for i in range(n)])
    return 20*np.log10(r)
S=rmsdb(s); V=rmsdb(v)
vs=V[V>-45]; print(f"vocal active RMS median {np.median(vs):.1f} dBFS ; sfx/music stem median {np.median(S):.1f} ; sfx stem p95 {np.percentile(S,95):.1f}")
f,t,Z=stft(s,sr,nperseg=2048,noverlap=2048-hop*1)
M=np.abs(Z)
thr=max(np.percentile(S,40)+8, -48)
on=S>thr
# segments
segs=[];i=0
while i<len(on):
    if on[i]:
        j=i
        while j<len(on) and (on[j] or (j+5<len(on) and on[j:j+5].any())): j+=1
        segs.append((i,j)); i=j
    else: i+=1
print(f"threshold {thr:.1f} dB")
print("start  end   dur   peakdB  vsVocal  cen0->cen1 Hz   lowE  type")
for a,b in segs:
    if b-a<3: continue
    t0,t1=a*hop/sr,b*hop/sr
    seg=M[:,a:b]; e=seg.sum(0)+1e-9
    cen=(f[:,None]*seg).sum(0)/e
    k=max(1,(b-a)//3)
    c0,c1=np.median(cen[:k]),np.median(cen[-k:])
    low=seg[f<250].sum()/seg.sum()
    pk=S[a:b].max(); vv=np.median(V[a:b]) if (V[a:b]>-45).any() else np.nan
    dur=t1-t0
    if low>0.35 and dur<1.2: typ="impact/boom"
    elif dur<0.12: typ="click/tick"
    elif dur<0.35 and c1>c0*1.3: typ="pop-up/blip"
    elif c1>c0*1.4: typ="riser/whoosh-up"
    elif c0>c1*1.4: typ="downer/whoosh-down"
    elif dur>=0.35: typ="whoosh/noise or music"
    else: typ="pop/blip"
    print(f"{t0:5.2f} {t1:5.2f} {dur:5.2f}  {pk:6.1f}  {pk-np.median(vs):6.1f}   {c0:6.0f}->{c1:6.0f}   {low:.2f}  {typ}")
