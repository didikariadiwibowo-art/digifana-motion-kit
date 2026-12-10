"""Cari celah sunyi terdekat (RMS 10 ms < -48 dB) di sekitar titik target → titik potong (dikunci grid 30 fps).
Pakai: .venv/bin/python tools/gap.py 505.94 539.02 ..."""
import sys, subprocess, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sr = 48000
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R.parent / "motion-edit/assets/voice-clean.wav"), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
hop = 480
for arg in sys.argv[1:]:
    t = float(arg)
    a0 = int((t - 0.45) * sr)
    seg = x[a0:a0 + int(0.9 * sr)]
    n = len(seg) // hop
    db = 20 * np.log10(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    q = db < -48
    runs, k = [], 0
    while k < n:
        if q[k]:
            j = k
            while j < n and q[j]:
                j += 1
            runs.append((k, j)); k = j
        else:
            k += 1
    runs = [r for r in runs if r[1] - r[0] >= 3]
    if not runs:
        print(f"{t:8.2f}: GAK ADA celah ≥30 ms (min {db.min():.0f} dB)"); continue
    best = min(runs, key=lambda r: abs((t - 0.45 + (r[0] + r[1]) / 2 * 0.01) - t))
    s0, s1 = t - 0.45 + best[0] * 0.01, t - 0.45 + best[1] * 0.01
    mid = round(((s0 + s1) / 2) * 30) / 30
    print(f"{t:8.2f}: celah {s0:.2f}–{s1:.2f} ({(s1 - s0) * 1000:.0f} ms) → potong {mid:.4f}")
