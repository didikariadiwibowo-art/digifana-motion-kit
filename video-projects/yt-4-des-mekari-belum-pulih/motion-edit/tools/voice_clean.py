"""Take → assets/voice-clean.wav (mono 48k f32). Permintaan Dika 13 Nov: artikulasi vokal jelas, volume JANGAN naik-turun.

Raw 13 NOV mentok 0 dBFS (udah di-limit CapCut) → rantai:
  1. HP 70 Hz + adeclip (puncak yang kepotong dibangun ulang) + afftdn ringan
  2. delay filter diukur & dikompensasi (sample-exact ke video)
  3. leveler halus: loudness tiap 50 ms (cuma frame bersuara) → target konstan, gain dibatasi ±4 dB, dihaluskan 0,35 dtk
     (pelan, jadi gak pumping; jeda antar kata gak ikut dinaikin)
  4. presence EQ +2 dB @3,2 kHz (konsonan), low-mid −1,5 dB @300 Hz (lumpur), de-esser, kompresor 2:1 lembut
Normalisasi akhir (−15 LUFS) dikerjain rig.build_voice.
"""
import subprocess
import numpy as np
from pathlib import Path
from scipy.ndimage import gaussian_filter1d

R = Path(__file__).resolve().parents[1]
RAW = R.parent / "RAW YT 1.mp4"
SR = 48000


def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32).copy()


def save(x, p):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", str(p)],
                   input=x.astype(np.float32).tobytes(), check=True)


W = R / "work"
W.mkdir(exist_ok=True)
ref, dn = W / "voice-ref.wav", W / "voice-dn.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(RAW), "-vn", "-ac", "1", "-ar", str(SR), "-af", "highpass=f=70,volume=-3dB,adeclip",
                "-c:a", "pcm_f32le", str(ref)], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-af", f"arnndn=m={R}/assets/rnnoise/cb.rnnn:mix=0.85", "-c:a", "pcm_f32le", str(dn)], check=True)
a, b = load(ref), load(dn)
seg_a, seg_b = a[SR * 14:SR * 19], b[SR * 14:SR * 19]
lag = max(range(0, 4800), key=lambda k: float(np.dot(seg_a[:len(seg_a) - 4800], seg_b[k:k + len(seg_a) - 4800])))
x = np.pad(b[lag:], (0, lag))[:len(a)]

# ── leveler halus ──
hop = SR // 20                                       # 50 ms
n = len(x) // hop
fr = x[:n * hop].reshape(n, hop)
lv = 10 * np.log10(np.mean(fr ** 2, axis=1) + 1e-10)
voiced = lv > (np.percentile(lv, 90) - 18)           # frame bersuara (jeda & napas gak dihitung)
tgt = float(np.median(lv[voiced]))
g = np.zeros(n)
g[voiced] = np.clip(tgt - lv[voiced], -4.0, 4.0)
# isi jeda pakai gain terdekat (biar gak lompat), lalu haluskan
idx = np.where(voiced)[0]
g = np.interp(np.arange(n), idx, g[idx])
g = gaussian_filter1d(g, 0.35 * 20)
gs = np.interp(np.arange(len(x)), np.arange(n) * hop + hop / 2, g)
x = x * 10 ** (gs / 20)
lev = W / "voice-lev.wav"
save(x, lev)

out = R / "assets/voice-clean.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(lev), "-af",
                "equalizer=f=300:t=q:w=1.0:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2,deesser=i=0.35:m=0.5:f=0.5,"
                "acompressor=threshold=-22dB:ratio=2:attack=8:release=140:knee=6:makeup=1",
                "-c:a", "pcm_f32le", str(out)], check=True)
st = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = [l.strip() for l in st.splitlines() if l.strip().startswith(("I:", "LRA:"))][-2:]
print("delay denoise", lag, "sampel =", round(lag / 48, 2), "ms · leveler gain", f"{g.min():+.1f}..{g.max():+.1f} dB", "·", summ)
