#!/usr/bin/env python3
"""Timeline YT 7 DES 26 (39 trik Claude Code). Gabungan semua tabel beat: tl_p0.py (koordinator: kartu level lvN + kartu trik kNN)
+ tl_p1.py .. tl_p8.py (tiap agen, rentang waktunya sendiri). Tiap entri: (id, mode, frasa_pembuka, after) ATAU (id, mode, detik_absolut).
Batas beat = at(frasa, after) - LEAD (atau detik itu). Beat berakhir di awal beat berikutnya (urut waktu global).
mode: A = muka penuh + overlay (id WAJIB diawali 'a'), G = grafis penuh (id JANGAN diawali 'a').
Jalanin: .venv/bin/python scripts/timeline.py  -> cetak tabel + analysis/timeline.json"""
import importlib, json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import at, TOTAL_OUT, P

LEAD = 0.18
STRICT = os.environ.get('STRICT') == '1'          # koordinator: STRICT=1 → semua error fatal
OWN = os.environ.get('MODS', '').replace('beats_', 'tl_') + '.py' if os.environ.get('MODS') else ''


def entries():
    out = []
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tl_p*.py'))):
        name = os.path.basename(f)
        try:
            m = importlib.import_module(name[:-3])
            rows = []
            for e in m.S:
                if len(e) == 3:
                    i, md, t = e
                else:
                    i, md, ph, after = e
                    t = 0.0 if ph is None else max(0.0, at(ph, after) - LEAD)
                assert (md == 'A') == i.startswith('a'), f'id/mode gak cocok: {i} {md} (A wajib diawali a, G jangan)'
                rows.append([i, md, round(float(t), 3), name])
            out += rows
        except Exception as ex:
            if STRICT or name == OWN:
                raise
            print(f'!! {name} dilewati (masih error): {ex}', file=sys.stderr)
    out.sort(key=lambda r: r[2])
    return out


def table():
    out = entries()
    ids = [r[0] for r in out]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        if STRICT:
            raise AssertionError(f'id dobel: {dup}')
        print(f'!! id dobel: {dup}', file=sys.stderr)
    res = {}
    for k, (i, m, t, src) in enumerate(out):
        t1 = out[k + 1][2] if k + 1 < len(out) else TOTAL_OUT
        if t1 - t < 1.2:
            msg = f'beat kependekan / tabrakan: {i} {t:.2f} -> {t1:.2f} ({src}, berikutnya {out[k + 1][0] if k + 1 < len(out) else "-"})'
            if STRICT:
                raise AssertionError(msg)
            print('!! ' + msg, file=sys.stderr)
            t1 = t + 1.2
        res[i] = (t, t1, m)
    return res


TL = table()


def T(i):
    """(t0, t1) beat"""
    return TL[i][0], TL[i][1]


if __name__ == '__main__':
    tot = {'A': 0, 'G': 0}
    for i, (a, b, m) in TL.items():
        print(f'{i:20s} {m} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} dtk)')
        tot[m] += b - a
    print({k: f'{v:.0f} dtk ({v / sum(tot.values()):.0%})' for k, v in tot.items()}, len(TL), 'beat')
    (P / 'analysis/timeline.json').write_text(json.dumps(TL, indent=1))
