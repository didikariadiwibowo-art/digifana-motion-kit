#!/usr/bin/env python3
"""Potong audio 16k jadi ±18-28 dtk di titik energi paling rendah (raw ini nyaris gak ada jeda sunyi) -> analysis/chunks/NNN.wav + chunks.json"""
import json, subprocess, os, wave
import numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = f"{H}/analysis"
w = wave.open(f"{A}/a16.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
dur = len(x) / sr
hop = sr // 50  # 20 ms
rms = np.sqrt(np.convolve(x[: len(x) // hop * hop].reshape(-1, hop).__pow__(2).mean(1), np.ones(15) / 15, mode="same"))  # rata 300 ms
cuts, last = [0.0], 0.0
while dur - last > 30:
    a, b = int((last + 16) * 50), int((last + 28) * 50)
    i = a + int(np.argmin(rms[a:b]))
    last = i / 50; cuts.append(round(last, 3))
cuts.append(dur)
os.makedirs(f"{A}/chunks", exist_ok=True)
out = []
for i in range(len(cuts) - 1):
    a, b = cuts[i], cuts[i + 1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", f"{A}/a16.wav", f"{A}/chunks/{i:03d}.wav"], check=True)
    out.append({"i": i, "start": a, "end": b, "cut_db": round(float(20 * np.log10(rms[int(a * 50)] + 1e-9)), 1)})
json.dump(out, open(f"{A}/chunks.json", "w"), indent=1)
print(len(out), "chunks; cut dB:", [c["cut_db"] for c in out])
