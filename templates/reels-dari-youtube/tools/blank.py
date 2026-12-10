"""Panel kosong → muka penuh. Grafis video YouTube ini sering baru muncul pas katanya diucap, jadi di awal beat panel atas bisa kosong
1–4 dtk (cuma garis lengkung tipis). Tiap potongan K dicek 10 fps (piksel terang > 85 di area panel, skala 480×270); rentang kosong
≥ 1 dtk dipecah jadi potongan F (muka penuh). Sisa K yang < 0,5 dtk ikut jadi F biar gak kedip.
Tambahan YT 2 DES: beat grafis sesudah beat muka diawali crossfade 0,5 dtk (fade_in di beats.json) → muka YT kelihatan samar di
panel. Rentang fade itu dipaksa jadi F (berapa pun panjangnya), nyambung sama rentang kosong sesudahnya kalau ada.
Urutan: clips.py → blank.py → pieces.py → caps.py → final.py"""
import json, subprocess, sys
import numpy as np
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from pieces import PANEL, PCROP, FF  # noqa: E402
FPS, STEP = 30, 3                      # dicek tiap 3 frame (10 fps)
MINPIX, MIN_BLANK, MIN_K = 600, 1.0, 1.0   # K < 1 dtk di antara F bikin caption loncat → ikut F   # label eyebrow sendirian ±170 px = tetap dianggap kosong
CUTS = R / "analysis/cuts.json"
WORDS = json.loads((R.parent / "motion-edit/analysis/words-l3.json").read_text())
BEATS = {b["id"]: b for b in json.loads((R.parent / "motion-edit/analysis/beats.json").read_text())}


def bright_counts(a, n):
    x0, y0, w, h = (v // 8 for v in PCROP)
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{a:.4f}", "-i", str(PANEL), "-frames:v", str(n), "-vf",
                          f"fps={FPS},scale=480:270,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480)[:, y0:y0 + h, x0:x0 + w]
    return (fr > 85).sum((1, 2))


def split(p):
    if p["mode"] != "K" or p.get("hold"):
        return [p]
    cnt = bright_counts(p["src_in"], p["n"])
    blank = np.array([cnt[min(len(cnt) - 1, (k // STEP) * STEP)] < MINPIX for k in range(p["n"])])
    bt = BEATS[p["beat"]]
    forced = max(0, min(p["n"], int(np.ceil((bt["t0"] + bt["fade_in"] + 0.034 - p["src_in"]) * FPS)))) if bt["fade_in"] else 0
    if forced:                                          # batas F→K jangan motong kata: geser ke ujung kata yang nyangkut (≤ 0,4 dtk)
        tb = p["src_in"] + forced / FPS
        w = next((w for w in WORDS if w["s"] < tb < w["e"]), None)
        if w and w["e"] - tb < 0.4:
            forced = min(p["n"], int(np.ceil((w["e"] + 0.01 - p["src_in"]) * FPS)))
    blank[:forced] = True                               # crossfade muka → grafis
    fo = 0                                              # crossfade grafis → muka di ujung beat (fade_out), batasnya mundur ke awal kata
    if bt["fade_out"] and p["src_out"] > bt["t0"] + bt["dur"] - bt["fade_out"] - 0.034:
        k0 = max(0, int((bt["t0"] + bt["dur"] - bt["fade_out"] - 0.034 - p["src_in"]) * FPS))
        tb = p["src_in"] + k0 / FPS
        w = next((w for w in WORDS if w["s"] < tb < w["e"]), None)
        if w and tb - w["s"] < 0.4:
            k0 = max(0, int((w["s"] - 0.01 - p["src_in"]) * FPS))
        fo = p["n"] - k0
        blank[k0:] = True
    runs, k = [], 0
    while k < p["n"]:                                   # rentang kosong ≥ MIN_BLANK
        if blank[k]:
            j = k
            while j < p["n"] and blank[j]:
                j += 1
            if j - k >= MIN_BLANK * FPS or (k == 0 and forced and j >= forced) or (fo and j == p["n"] and k <= p["n"] - fo):
                runs.append((k, j))
            k = j
        else:
            k += 1
    if not runs:
        return [p]
    marks, last = [], 0
    for a, b in runs:
        if a - last > 0:
            marks.append((last, a, "K"))
        marks.append((a, b, "F"))
        last = b
    if last < p["n"]:
        marks.append((last, p["n"], "K"))
    for i, (a, b, m) in enumerate(marks):              # sisa K pendek → F
        if m == "K" and b - a < MIN_K * FPS:
            marks[i] = (a, b, "F")
    merged = []
    for a, b, m in marks:
        if merged and merged[-1][2] == m:
            merged[-1] = (merged[-1][0], b, m)
        else:
            merged.append((a, b, m))
    for i in range(len(merged) - 1):                   # batas F→K: kata yang baru mulai / nyangkut di batas ikut F sampai habis
        (a, b, m), (a2, b2, m2) = merged[i], merged[i + 1]
        if m == "F" and m2 == "K" and not (a == 0 and forced):   # batas crossfade udah di-snap di atas
            tb = (p["f0"] + b) / FPS
            ws = [w for w in WORDS if w["s"] < tb + 0.1 and w["e"] > tb and w["e"] - tb < 0.7]
            w = max(ws, key=lambda w: w["e"]) if ws else None
            if w:
                nb = int(np.ceil((w["e"] + 0.01) * FPS)) - p["f0"]
                if b2 - nb >= MIN_K * FPS:
                    merged[i], merged[i + 1] = (a, nb, m), (nb, b2, m2)
    out = []
    for a, b, m in merged:
        q = dict(p, f0=p["f0"] + a, n=b - a, src_in=(p["f0"] + a) / FPS, src_out=(p["f0"] + b) / FPS,
                 out_in=round(p["out_in"] + a / FPS, 4), mode=m, blank=(m == "F"))
        out.append(q)
    return out


if __name__ == "__main__":
    db = json.loads(CUTS.read_text())
    for cid, c in db.items():
        new = []
        for p in c["pieces"]:
            s = split(p)
            if len(s) > 1 or s[0]["mode"] != p["mode"]:
                print(f"{cid} {p['beat']:16s} {p['src_in']:8.3f}→{p['src_out']:8.3f}: " +
                      " | ".join(f"{q['mode']} {q['src_in']:.2f}-{q['src_out']:.2f}" for q in s))
            new.extend(s)
        c["pieces"] = new
    CUTS.write_text(json.dumps(db, indent=1, ensure_ascii=False))
