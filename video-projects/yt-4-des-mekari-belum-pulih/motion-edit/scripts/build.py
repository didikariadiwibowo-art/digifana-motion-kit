#!/usr/bin/env python3
"""build.py [id ...]  -> tulis comps/<id>/ buat semua beat (atau yang disebut) + analysis/beats.json (cuma kalau build semua)"""
import importlib, sys, glob, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
import nate
import gaya  # gaya edit premium: ganti build G (tirai K00) + Face (lapis Lm)
want = set(sys.argv[1:])
if os.environ.get('NOWRITE'):          # cuma tulis registry (beats.json + sfx.json), komposisi gak disentuh
    kit.write_comp = nate.write_comp = lambda *a, **k: None
CLS = (kit.Board, kit.Screen, kit.Face, nate.G)
_orig = {c: c.build for c in CLS}
if want:
    for c, f in _orig.items():
        c.build = (lambda f: lambda self: f(self) if self.bid in want else None)(f)
mods = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beats_*.py')))
ONLY = os.environ.get('MODS')
if ONLY:
    mods = [m for m in mods if m in ONLY.split(',')]
for m in mods:
    mod = importlib.import_module(m)
    for fn in mod.ALL:
        try:
            fn()
        except KeyError as e:
            print('!!', m, fn.__name__, e)
            raise
# kartu bab (n*) dibangun di sini (chapter8 gak manggil build)
for b in kit.REG:
    if b.bid.startswith('n') and (not want or b.bid in want):
        b.build()
if not want and not ONLY:
    kit.write_registry()
    import json
    ev = sorted(nate.SFX)
    keep = []
    for e in ev:                      # buang SFX yang numpuk (< 0,35 dtk dari yang sebelumnya)
        if keep and e[0] - keep[-1][0] < 0.35:
            continue
        keep.append(e)
    (kit.P / 'analysis/sfx.json').write_text(json.dumps(keep, indent=0))
    print(len(keep), 'SFX dicatat (dari', len(ev), ')')
ids = sorted(b.bid for b in kit.REG)
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    print('!! id dobel:', dup)
print(len(kit.REG), 'beat terdaftar;', 'dibangun:', ', '.join(sorted(want)) if want else 'semua')
