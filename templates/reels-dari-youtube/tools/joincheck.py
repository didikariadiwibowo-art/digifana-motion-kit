"""Cek tiap sambungan potongan di audio hasil (work/<klip>/audio.wav): ±2 dtk di sekitar sambungan → whisper large-v3,
buat mastiin gak ada sisa suku kata / kata kepotong. Pakai: .venv/bin/python tools/joincheck.py [klip ...]"""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from snipcheck import run, R  # noqa
CUTS = json.loads((R / "analysis/cuts.json").read_text())
for cid in sys.argv[1:] or list(CUTS):
    c = CUTS[cid]
    o, joins = 0.0, []
    for a, b in c["seg"]:
        if o:
            joins.append(o)
        o += round(b * 30) / 30 - round(a * 30) / 30
    for k, t in enumerate(joins):
        w = R / f"work/snip/{cid}-j{k + 1}.wav"
        s = max(0.0, t - 2.0)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", "4", "-i", str(R / f"work/{cid}/audio.wav"),
                        "-ac", "1", "-ar", "16000", str(w)], check=True)
        print(f"{cid} sambungan {k + 1} di detik keluaran {t:.2f} (file mulai {s:.2f})")
        run(w, s)
