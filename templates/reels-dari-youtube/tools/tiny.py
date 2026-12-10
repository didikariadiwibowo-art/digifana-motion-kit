"""Potongan < 0,3 dtk (sisa batas beat/seg) bikin kedip 1–8 frame. Ikut mode potongan sebelumnya:
F → F; K → K dengan panel ditahan di frame terakhir potongan sebelumnya (hold_t). Potongan pertama ikut potongan sesudahnya.
Jalanin sesudah blank.py: .venv/bin/python tools/tiny.py"""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
F = R / "analysis/cuts.json"
db = json.loads(F.read_text())
for cid, c in db.items():
    ps = c["pieces"]
    for i, p in enumerate(ps):
        if p["n"] >= 9:
            continue
        ref = ps[i - 1] if i else ps[i + 1]
        old = p["mode"]
        if ref["mode"] == "F":
            p["mode"] = "F"; p.pop("hold", None)
        else:
            p.update(mode="K", beat=ref["beat"], bmode=ref["bmode"], beat_t0=ref["beat_t0"], beat_dur=ref["beat_dur"], hold=True,
                     hold_t=(ref["src_out"] - 1 / 30) if i else ref["src_in"])
        print(f"{cid} #{i} {p['n']} frame {old}→{p['mode']}{' (tahan)' if p.get('hold') else ''}")
    print(cid, " ".join(f"{p['mode']}{p['n'] / 30:.1f}" for p in ps))
F.write_text(json.dumps(db, indent=1, ensure_ascii=False))
