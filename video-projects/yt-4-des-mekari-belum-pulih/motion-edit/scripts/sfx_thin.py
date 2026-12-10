#!/usr/bin/env python3
"""Tipiskan analysis/sfx.json (dari build penuh): prioritas whoosh > impact > chime > click > pop, jarak min GAP dtk antar SFX.
Aturan Dika 13 Nov: SFX jangan nutup suara. Asli disimpan ke analysis/sfx-all.json."""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
GAP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.6
src = P / 'analysis/sfx.json'
allf = P / 'analysis/sfx-all.json'
ev = json.loads(src.read_text())
allf.write_text(json.dumps(ev, indent=0))
PR = {'whoosh-short.mp3': 0, 'impact-bass.mp3': 1, 'chime.mp3': 2, 'click-soft.mp3': 3, 'pop.mp3': 4}
keep = []
for e in sorted(ev, key=lambda e: (PR.get(e[1], 9), e[0])):
    if all(abs(e[0] - k[0]) >= GAP for k in keep):
        keep.append(e)
keep.sort()
src.write_text(json.dumps(keep, indent=0))
import collections
print(len(ev), '->', len(keep), dict(collections.Counter(k[1] for k in keep)))
