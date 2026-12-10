"""Caption kata-per-kata (ikut ucapan take; ejaan cuma dibenerin buat nama produk/istilah) → work/<klip>/caps.ass (1440×2560).
Kata dari analysis/words.json rig YT + koreksi FIX/PHRASES yang sama dengan subtitle YT (motion-edit/scripts/build_ass.py).
Mode K: Unbounded 700 kapital di pita antara panel & muka. Mode F: Inter 700 di dada. Kata kunci = amber #FF991C.
Pakai: .venv/bin/python tools/caps.py [klip ...]   → juga nulis work/<klip>/caps.txt buat dicek mata."""
import json, re, sys
from pathlib import Path
from PIL import ImageFont

R = Path(__file__).resolve().parents[1]
ME = R.parent / "motion-edit"
FONTS = ME / "assets/fonts"
CUTS = json.loads((R / "analysis/cuts.json").read_text())

# ambil daftar kata yang udah dikoreksi + fix()/gold() dari build_ass.py (bagian atas aja, sebelum dia nulis file)
src = (ME / "scripts/build_ass.py").read_text()
ns = {"__file__": str(ME / "scripts/build_ass.py"), "__name__": "build_ass_partial"}
exec(compile(src.split("sents, cur = [], []")[0], "build_ass.py", "exec"), ns)
WORDS, fix, GOLD, PROPER, STARTERS = ns["words"], ns["fix"], ns["GOLD"], ns["PROPER"], ns["STARTERS"]

# koreksi tambahan per kata (yang kepotong antar-baris, atau salah dengar yang belum ada di FIX)
WFIX = {"disitu": "di situ", "split": "spread", "word": "Word"}   # "split sheet" → "spreadsheet" digabung di clip_words

TFIX = {}

F_UNB = ImageFont.truetype(str(FONTS / "Unbounded-700.ttf"), 58)
F_INT = ImageFont.truetype(str(FONTS / "Inter-700-latin.ttf"), 76)
MAXW = {"K": 1240, "F": 1240}
POS = {"K": (720, 1240), "F": (720, 1905)}
LEAD = 0.10


def clip_words(c):
    """kata di tiap potongan → detik keluaran + mode tampilan."""
    out, used = [], set()
    seg_in = {round(a * 30) for a, _ in c["seg"]}
    for p in c["pieces"]:
        first = p["f0"] in seg_in                      # awal potongan ucapan = awal kalimat di reel → huruf besar
        for wi, w in enumerate(WORDS):
            if wi in used:
                continue
            # DTW kadang 50–140 ms lebih awal dari onset suara ("Tiap" 424,58 padahal bunyinya 424,72) → titik tengah kata juga dihitung
            if (p["src_in"] - 0.07 <= w["s"] or (w["s"] + w["e"]) / 2 >= p["src_in"] + 0.03) and w["s"] < p["src_out"] - 0.03:
                used.add(wi)
                t = TFIX.get(round(w["s"], 2), w["w"])
                t = WFIX.get(t, t)
                if first:
                    t, first = t[:1].upper() + t[1:], False
                out.append(dict(w=t, s=w["s"] - p["src_in"] + p["out_in"], e=min(w["e"], p["src_out"]) - p["src_in"] + p["out_in"],
                                mode=p["mode"], seg=(p["src_in"], p["out_in"])))
    # "ketik /" + "compact" → "/compact", "-nya" nempel ke kata sebelumnya
    m = []
    for w in out:
        if m and m[-1]["w"].lower().strip(",.") in ("cloud", "claude") and w["w"].lower().startswith("code"):
            m[-1] = dict(m[-1], w="Claude Code" + w["w"][4:], e=w["e"])
        elif m and m[-1]["w"] == "Google" and w["w"].lower().startswith("slide"):
            m[-1] = dict(m[-1], w="Google Slides" + w["w"][5:], e=w["e"])
        elif m and m[-1]["w"] == "Google" and w["w"].lower().startswith("doc"):
            m[-1] = dict(m[-1], w="Google Docs" + w["w"][3:].lstrip("s"), e=w["e"])
        elif m and m[-1]["w"] == "spread" and w["w"].lower().startswith("sheet"):
            m[-1] = dict(m[-1], w="spreadsheet" + w["w"][5:], e=w["e"])
        elif m and (m[-1]["w"] == "/" or w["w"] == "nya"):
            m[-1] = dict(m[-1], w=m[-1]["w"] + w["w"], e=w["e"])
        else:
            m.append(w)
    return m


def width(t, mode):
    return (F_UNB if mode == "K" else F_INT).getlength(t.upper() if mode == "K" else t)


def chunks(ws):
    res, cur = [], []
    for i, w in enumerate(ws):
        if cur:
            prev = cur[-1]
            txt = " ".join(x["w"] for x in cur + [w])
            bare = w["w"].strip('.,?!"')
            sent = w["w"][:1].isupper() and bare not in PROPER and w["w"] not in PROPER and not bare[:1].isdigit()
            starter = bare.lower() in STARTERS and (w["s"] - prev["e"] > 0.12 or w["s"] - prev["s"] > 0.5)
            brk = (prev["w"][-1] in ".?!," or sent or starter or w["s"] - prev["e"] > 0.28 or w["mode"] != prev["mode"]
                   or w["s"] - prev["s"] > 0.9 or len(cur) >= 4 or width(fix(txt), w["mode"]) > MAXW[w["mode"]]
                   or prev["seg"] != w["seg"])
            if brk:
                res.append(cur)
                cur = []
        cur.append(w)
    if cur:
        res.append(cur)
    # kata yatim: gabung ke sebelumnya kalau muat; kalau gak muat, curi kata terakhir baris sebelumnya
    m = []
    for c in res:
        p = m[-1] if m else None
        ok = p and len(c) == 1 and c[0]["mode"] == p[-1]["mode"] and c[0]["seg"] == p[-1]["seg"] \
            and c[0]["s"] - p[-1]["e"] < 0.25 and p[-1]["w"][-1] not in ".?!," \
            and (not c[0]["w"][:1].isupper() or c[0]["w"].strip('.,?!') in PROPER)
        if ok and len(p) < 5 and width(fix(" ".join(x["w"] for x in p + c)), c[0]["mode"]) <= MAXW[c[0]["mode"]]:
            m[-1] = p + c
        elif ok and len(p) >= 3:
            m[-1] = p[:-1]
            m.append(p[-1:] + c)
        else:
            m.append(c)
    return m


def ts(t):
    cs = int(round(max(0.0, t) * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}"


def gold(t):
    for g in GOLD:
        t = re.sub(f"({g})", r"{\\c&H1C99FF&}\1{\\c&HFFFFFF&}", t, flags=re.I)
    return t


HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1440
PlayResY: 2560
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: K,Unbounded,58,&H00FFFFFF,&H00FFFFFF,&H70000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,5,0,0,0,1
Style: F,Inter,76,&H00FFFFFF,&H00FFFFFF,&H60000000,&H00000000,1,0,0,0,100,100,0,0,1,6,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def build(cid):
    c = CUTS[cid]
    ws = clip_words(c)
    cs = chunks(ws)
    mg = []                                              # potongan caption < 0,25 dtk ("Nah,") gabung ke sesudahnya
    for ch in cs:
        if mg and mg[-1][-1]["e"] - mg[-1][0]["s"] < 0.25 and mg[-1][0]["mode"] == ch[0]["mode"] and len(mg[-1]) + len(ch) <= 5:
            mg[-1] = mg[-1] + ch
        else:
            mg.append(ch)
    cs = mg
    end_speech = c["speech_frames"] / 30
    lines, txt = [], []
    for i, ch in enumerate(cs):
        mode = ch[0]["mode"]
        t0 = max(0.0, ch[0]["s"] - LEAD)
        nxt = cs[i + 1][0]["s"] - LEAD if i + 1 < len(cs) else end_speech
        t1 = nxt if nxt - ch[-1]["e"] < 0.7 else ch[-1]["e"] + 0.3
        t1 = min(t1, end_speech)
        raw = fix(" ".join(x["w"] for x in ch))
        raw = re.sub(r"[,.…]+$", "", raw)
        raw = re.sub(r"\bClaude code\b", "Claude Code", raw)
        if i == 0:
            raw = raw[:1].upper() + raw[1:]
        shown = raw.upper() if mode == "K" else raw
        x, y = POS[mode]
        anim = r"\fscx94\fscy94\t(0,80,\fscx100\fscy100)"
        lines.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},{mode},,0,0,0,,{{\\an5\\pos({x},{y})\\blur4{anim}}}{gold(shown)}")
        txt.append(f"{t0:6.2f}-{t1:6.2f} {mode} {raw}")
    d = R / "work" / cid
    d.mkdir(parents=True, exist_ok=True)
    (d / "caps.ass").write_text(HEAD + "\n".join(lines) + "\n")
    (d / "caps.txt").write_text("\n".join(txt) + "\n")
    return txt


if __name__ == "__main__":
    for cid in sys.argv[1:] or list(CUTS):
        t = build(cid)
        print(f"== {cid}: {len(t)} baris")
        print("\n".join(t))
