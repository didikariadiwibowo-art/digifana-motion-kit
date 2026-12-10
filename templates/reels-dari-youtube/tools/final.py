"""Audio + komposit akhir tiap klip → out/<klip>.mp4.
Audio (aturan Dika 13 Nov: vokal jelas, rata, SFX di bawah suara): potongan voice-clean.wav sample-exact (fade 12 ms tiap sambungan,
40 ms di ujung ucapan) → suara −17,3 LUFS mono (= ±−14,3 pas jadi stereo) + limiter khusus suara −1,5 dBFS. SFX bus terpisah
(whoosh pas pindah mode F→K, pop pas kartu CTA) dipatok 6 dB di bawah RMS suara sekitar, dikecilin per sampel kalau jumlahnya lewat 0,89.
Video: video.mp4 (pieces.py) → frame terakhir ditahan → caption ASS → judul hook (pudar 0,2 dtk) → kartu CTA (masuk 0,2 dtk).
Pakai: .venv/bin/python tools/final.py [klip ...]"""
import os
import json, subprocess, sys
import numpy as np
from pathlib import Path

R = Path(__file__).resolve().parents[1]
CUTS = json.loads((R / "analysis/cuts.json").read_text())
VOICE = R.parent / "motion-edit/assets/voice-clean.wav"   # suara bersih rig YT (rantai 13 Nov, delay udah dikompensasi)
SFX = R.parent / "motion-edit/assets/sfx"
FONTS = R.parent / "motion-edit/assets/fonts"
FFX = os.environ.get('FFMPEG_LIBASS') or __import__('imageio_ffmpeg').get_ffmpeg_exe()   # ffmpeg yang punya libass (buat bakar subtitle .ass); default: ffmpeg bawaan paket imageio-ffmpeg
SR, FPS = 48000, 30


def load(p, a=None, d=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{a:.6f}", "-t", f"{d:.6f}"] if a is not None else []) + \
          ["-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()


def lufs(x):
    tmp = R / "work/_lufs.wav"
    write(tmp, x)
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tmp), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [float(l.split()[1]) for l in st.splitlines() if l.strip().startswith("I:")][-1]


def write(p, x, ch=1, fmt="pcm_f32le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(ch), "-i", "-", "-c:a", fmt, str(p)],
                   input=x.astype(np.float32).tobytes(), check=True)


def build_audio(cid, c):
    full = load(VOICE)
    parts = []
    segs = c["seg"]
    for i, (a, b) in enumerate(segs):
        i0, n = int(round(a * SR)), int(round(b * SR)) - int(round(a * SR))
        x = full[i0:i0 + n].copy()
        x = np.pad(x, (0, max(0, n - len(x))))[:n]
        fi, fo = int(0.012 * SR), int((0.040 if i == len(segs) - 1 else 0.012) * SR)
        if i > 0 or a > 0.05:
            x[:fi] *= np.linspace(0, 1, fi) ** 2
        x[-fo:] *= np.linspace(1, 0, fo) ** 2
        parts.append(x)
    v = np.concatenate(parts)
    total = int(round(c["frames"] / FPS * SR))
    v = np.pad(v, (0, total - len(v)))
    I0 = lufs(v[:int(c["speech_frames"] / FPS * SR)])
    v *= 10 ** ((-17.3 - I0) / 20)
    vt = R / f"work/{cid}/voice-lead.wav"
    write(R / f"work/{cid}/voice-pre.wav", v)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R / f"work/{cid}/voice-pre.wav"), "-af",
                    "alimiter=limit=0.84:attack=2:release=50:level=disabled", "-ar", str(SR), "-ac", "1", "-c:a", "pcm_f32le", str(vt)], check=True)
    vo = load(vt)[:total]
    vo = np.pad(vo, (0, total - len(vo)))

    def rms_peak(x, win=2400):
        if len(x) < win:
            return -40.0
        return max(20 * np.log10(np.sqrt(np.mean(x[i:i + win] ** 2)) + 1e-9) for i in range(0, len(x) - win, win // 2))
    fend = next((p["out_in"] for p in c["pieces"] if p["mode"] == "K"), 99.0)   # whoosh di perpindahan pertama ke panel
    speech_end = c["speech_frames"] / FPS
    events = []
    if fend < speech_end - 0.5:
        events.append((fend - 0.12, "whoosh-short.mp3", -6))
    events.append((speech_end, "pop.mp3", -4))
    bus = np.zeros(total, np.float32)
    for t, f, delta in events:
        s = load(SFX / f)
        a = int(t * SR)
        v_rms = max(rms_peak(vo[max(0, a - SR):a + SR]), -24.0)
        g = 10 ** (((v_rms + delta) - rms_peak(s)) / 20)
        seg = s[:max(0, total - a)] * g
        bus[a:a + len(seg)] += seg
    # SFX dikecilin per sampel kalau jumlah lewat 0,89 (suara gak pernah ditekan)
    mix = vo + bus
    over = np.abs(mix) > 0.89
    if over.any():
        from scipy.ndimage import minimum_filter1d, uniform_filter1d
        need = np.ones(total, np.float32)
        idx = np.where(over)[0]
        need[idx] = np.clip((0.89 - np.abs(vo[idx])) / (np.abs(bus[idx]) + 1e-9), 0, 1)
        need = minimum_filter1d(need, size=int(0.06 * SR))           # tahan ±30 ms di sekitar puncak
        need = np.minimum(need, uniform_filter1d(need, size=48))      # attack ±1 ms
        mix = vo + bus * need
    st = np.stack([mix, mix], 1).reshape(-1)
    out = R / f"work/{cid}/audio.wav"
    write(out, st, ch=2, fmt="pcm_s24le")
    return out, events


def esc(p):
    return str(p).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'").replace(" ", "\\ ")


def build_video(cid, c, audio):
    d = R / "work" / cid
    out = R / "out"
    out.mkdir(exist_ok=True)
    D = c["frames"] / FPS
    speech_end = c["speech_frames"] / FPS
    hook_out = c.get("hook_out") or (round(c["fend"] * FPS) - round(c["seg"][0][0] * FPS)) / FPS
    fc = ";".join([
        f"[0:v]tpad=stop_mode=clone:stop={c['hold_frames']},setpts=PTS-STARTPTS[b0]",
        f"[b0]ass=filename={esc(d / 'caps.ass')}:fontsdir={esc(FONTS)}[b1]",
        f"[1:v]format=yuva420p,fade=t=out:st={hook_out - 0.2:.3f}:d=0.2:alpha=1[hk]",
        f"[b1][hk]overlay=0:0:enable='lt(t,{hook_out:.3f})'[b2]",
        f"[2:v]format=yuva420p,fade=t=in:st={speech_end:.3f}:d=0.2:alpha=1[ct]",
        f"[b2][ct]overlay=0:0:enable='gte(t,{speech_end:.3f})',format=yuv420p[v]",
    ])
    o = out / f"{cid}.mp4"
    cmd = [FFX, "-nostdin", "-hide_banner", "-v", "error", "-y", "-i", str(d / "video.mp4"),
           "-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}", "-i", str(R / f"overlay/hook-{cid}.png"),
           "-loop", "1", "-framerate", str(FPS), "-t", f"{D:.3f}", "-i", str(R / "overlay/cta.png"),
           "-i", str(audio), "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-frames:v", str(c["frames"]),
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
           "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-movflags", "+faststart", "-shortest", str(o)]
    subprocess.run(cmd, check=True)
    return o


if __name__ == "__main__":
    for cid in sys.argv[1:] or list(CUTS):
        c = CUTS[cid]
        a, ev = build_audio(cid, c)
        o = build_video(cid, c, a)
        print(cid, "→", o.name, "sfx", [(round(t, 2), f) for t, f, _ in ev], flush=True)
