"""Profil RMS 10 ms di sekitar titik potong: python tools/rms.py 9.85 479.75 ... → strip dB tiap 20 ms (±0,5 dtk)."""
import sys, subprocess, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sr = 48000
def load():
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(R.parent / "motion-edit/assets/voice-clean.wav"), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32)
x = load()
def db(t0, t1):
    a = x[int(t0 * sr):int(t1 * sr)]
    return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9)
for arg in sys.argv[1:]:
    t = float(arg)
    row = []
    for k in range(-25, 25):
        a = t + k * 0.02
        row.append(f"{db(a, a + 0.02):4.0f}")
    print(f"{t:8.2f} | " + " ".join(row[:25]) + " || " + " ".join(row[25:]))
