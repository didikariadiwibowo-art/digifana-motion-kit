"""Render potongan video tiap klip → work/<klip>/video.mp4 (1440×2560 30 fps, tanpa caption/overlay; itu di final.py).
Mode F = muka penuh (crop 9:16 dari take 4K 60 fps → fps=30, ×1,184). Mode K = panel grafis dari VIDEO FINAL YouTube 2 DES
(grafis G penuh selebar layar, caption dibakar di y≈1950–2060 → crop berhenti di y1930) di atas + muka (take) di bawah. Semua diolah di YUV (tanpa konversi matriks), keluaran ditag bt709.
Pakai: .venv/bin/python tools/pieces.py r1-rewind [r2-...]   (kosong = semua)"""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
RAW = R.parent / "RAW YT 10 DES.mp4"
PANEL = R.parent / "YT 10 DES FINAL 2026-12-10_2122/yt-ai-musuh-atau-pengungkit-10des26.mp4"
W, H, FPS = 1440, 2560, 30
FF = "/opt/homebrew/bin/ffmpeg"
CUTS = json.loads((R / "analysis/cuts.json").read_text())

# geometri (px keluaran 1440×2560; crop di px take/video final 3840×2160)
PCROP = (60, 60, 3720, 1870)                      # batas maksimal: di atas pita caption yang dibakar (y≈1950–2060)
PY, PH = 130, 1060                                # kotak panel atas; isi beat di-zoom sampai pas kotak ini
MAXS = 0.75                                       # zoom maksimal (4K → keluaran), biar judul pendek gak kegedean
FACE = (892, 0, 2118, 2029)                      # take 10 DES: muka x±1875–2040, rambut y±240–520, dagu y±1410 → 1440×1380 (×0,68)
FY, FH = 1180, 1380
FULL = (1342, 0, 1216, 2160)                      # mode F: 9:16 dari take 10 DES, muka di tengah (x≈1950)
BBOX = R / "analysis/bbox.json"


def content_box(ranges):
    """Batas isi grafis (piksel terang) gabungan beberapa rentang video final → (x, y, w, h) di px 4K, rasio dibiarkan."""
    import numpy as np
    xs0, ys0, xs1, ys1 = [], [], [], []
    for a, b in ranges:
        raw = subprocess.run([FF, "-v", "error", "-ss", f"{a:.3f}", "-t", f"{max(0.05, b - a):.3f}", "-i", str(PANEL), "-vf",
                              "fps=2.5,scale=960:540,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(-1, 540, 960)
        for f in fr:
            m = f[15:483, 15:945] > 85                         # area PCROP (÷4)
            cols, rows = np.where(m.sum(0) >= 2)[0], np.where(m.sum(1) >= 2)[0]
            if len(cols) and len(rows):
                xs0.append(cols[0]); xs1.append(cols[-1]); ys0.append(rows[0]); ys1.append(rows[-1])
    if not xs0:
        return PCROP
    pad = 70
    x0 = max(PCROP[0], 60 + min(xs0) * 4 - pad); x1 = min(PCROP[0] + PCROP[2], 60 + max(xs1) * 4 + 4 + pad)
    y0 = max(PCROP[1], 60 + min(ys0) * 4 - pad); y1 = min(PCROP[1] + PCROP[3], 60 + max(ys1) * 4 + 4 + pad)
    w, h = x1 - x0, y1 - y0
    # zoom dibatasi MAXS: kalau isinya kecil, lebarin kotak crop di sekitar tengahnya
    need_w, need_h = W / MAXS, PH / MAXS
    if w < need_w and h < need_h:
        k = min(need_w / w, need_h / h)
        cx, cy = x0 + w / 2, y0 + h / 2
        w, h = w * k, h * k
        x0 = min(max(PCROP[0], cx - w / 2), PCROP[0] + PCROP[2] - w)
        y0 = min(max(PCROP[1], cy - h / 2), PCROP[1] + PCROP[3] - h)
    return tuple(int(round(v / 2) * 2) for v in (x0, y0, min(w, PCROP[2]), min(h, PCROP[3])))


def beat_boxes(cid):
    """satu kotak crop per (klip, beat): gabungan semua potongan K beat itu di klip ini, disimpan di analysis/bbox.json."""
    db = json.loads(BBOX.read_text()) if BBOX.exists() else {}
    groups = {}
    for p in CUTS[cid]["pieces"]:
        if p["mode"] == "K" and not p.get("hold"):
            groups.setdefault(p["beat"], []).append((p["src_in"], p["src_out"]))
    for b, rg in groups.items():
        key = f"{cid}/{b}"
        if key not in db:
            db[key] = content_box(rg)
            print(f"   kotak {key}: {db[key]}", flush=True)
    BBOX.write_text(json.dumps(db, indent=1))
    return {k.split("/", 1)[1]: v for k, v in db.items() if k.startswith(cid + "/")}


def fit(box):
    x, y, w, h = box
    s = min(W / w, PH / h)
    pw, ph = int(round(w * s / 2) * 2), int(round(h * s / 2) * 2)
    return pw, ph, (W - pw) // 2, PY + (PH - ph) // 2
DN = "hqdn3d=1.5:1.5:5:5"
TAG = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]


def mask(w, h, top, bot, side):
    from PIL import Image
    import numpy as np
    m = R / "work/masks"
    m.mkdir(parents=True, exist_ok=True)
    f = m / f"m{w}x{h}-{top}-{bot}-{side}.png"
    if not f.exists():
        a = np.ones((h, w), np.float32)
        if top:
            a[:top] *= (np.linspace(0, 1, top) ** 1.6)[:, None]
        if bot:
            a[h - bot:] *= (np.linspace(1, 0, bot) ** 1.6)[:, None]
        if side:
            a[:, :side] *= (np.linspace(0, 1, side) ** 1.6)[None, :]
            a[:, w - side:] *= (np.linspace(1, 0, side) ** 1.6)[None, :]
        Image.fromarray((a * 255).astype(np.uint8), "L").save(f)
    return f


def crop(c):
    x, y, w, h = c
    return f"crop={w}:{h}:{x}:{y}"


def render_piece(cid, i, p, out, boxes=None):
    n = p["n"]
    if p["mode"] == "F":
        fc = f"[0:v]fps={FPS},{crop(FULL)},{DN},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v]"
        inp = ["-ss", f"{p['src_in']:.4f}", "-i", str(RAW)]
    else:
        box = boxes.get(p["beat"], PCROP)
        pw, ph, px, py = fit(box)
        pmask = mask(pw, ph, 40, 90, 40 if pw < W else 0)
        fmask = mask(W, FH, 230, 0, 0)
        t = p["src_in"]
        if p.get("hold"):                       # potongan < 0,3 dtk di awal beat baru → tahan frame terakhir beat sebelumnya
            t = p.get("hold_t", p["beat_t0"] + p["beat_dur"] - 2 / FPS)
        inp = ["-ss", f"{p['src_in']:.4f}", "-i", str(RAW), "-ss", f"{t:.4f}", "-i", str(PANEL),
               "-loop", "1", "-i", str(pmask), "-loop", "1", "-i", str(fmask)]
        hold = ",trim=end_frame=1,tpad=stop_mode=clone:stop=-1" if p.get("hold") else ""
        fc = ";".join([
            f"color=c=0x0A0A0A:s={W}x{H}:r={FPS},format=yuv420p[bg]",
            f"[1:v]{crop(box)},scale={pw}:{ph}:flags=lanczos,setsar=1{hold},format=yuva420p[p0]",
            "[2:v]format=gray[pm]",
            "[p0][pm]alphamerge[pan]",
            f"[0:v]fps={FPS},{crop(FACE)},{DN},scale={W}:{FH}:flags=lanczos,setsar=1,format=yuva420p[f0]",
            "[3:v]format=gray[fm]",
            "[f0][fm]alphamerge[face]",
            f"[bg][pan]overlay={px}:{py}:shortest=0:eof_action=repeat[t1]",
            f"[t1][face]overlay=0:{FY}:eof_action=repeat,format=yuv420p[v]",
        ])
    cmd = [FF, "-nostdin", "-hide_banner", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n),
           "-r", str(FPS), "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv420p", *TAG, "-an", str(out)]
    subprocess.run(cmd, check=True)


def main(ids):
    for cid in ids:
        boxes = beat_boxes(cid)
        d = R / "work" / cid
        d.mkdir(parents=True, exist_ok=True)
        lst = []
        for i, p in enumerate(CUTS[cid]["pieces"]):
            o = d / f"p{i:02d}.mp4"
            render_piece(cid, i, p, o, boxes)
            got = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                      "stream=nb_read_frames", "-of", "csv=p=0", str(o)], capture_output=True, text=True).stdout.strip())
            assert got == p["n"], (cid, i, got, p["n"])
            lst.append(f"file '{o.name}'")
            print(f"{cid} p{i:02d} {p['mode']} {p['beat']:16s} {p['n']} frame ✓", flush=True)
        (d / "list.txt").write_text("\n".join(lst) + "\n")
        subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(d / "list.txt"), "-c", "copy", str(d / "video.mp4")],
                       check=True)


if __name__ == "__main__":
    main(sys.argv[1:] or list(CUTS))
