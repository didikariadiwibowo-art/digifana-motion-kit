#!/usr/bin/env python3
"""w.py a b  -> kata + detik di rentang [a,b]"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
a, b = float(sys.argv[1]), float(sys.argv[2])
W = json.loads((P / 'analysis/words-l3.json').read_text())
print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in W if a <= w['s'] <= b))
