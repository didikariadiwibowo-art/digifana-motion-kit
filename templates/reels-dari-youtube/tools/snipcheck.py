"""Transkrip ulang potongan pendek voice-clean.wav pakai whisper-cli large-v3 (DTW) → kata + waktu absolut.
Pakai: python3 tools/snipcheck.py 142.8:2.4 149.6:1.8   (atau file wav hasil potongan: tools/snipcheck.py --wav x.wav)"""
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
V = R.parent / "motion-edit/assets/voice-clean.wav"
M = Path.home() / ".cache/hyperframes/whisper/models/ggml-large-v3.bin"
(R / "work/snip").mkdir(parents=True, exist_ok=True)


def run(wav, off):
    o = wav.with_suffix("")
    subprocess.run(["whisper-cli", "-m", str(M), "-l", "id", "-bs", "1", "-bo", "1", "-mc", "0", "-t", "8", "-nfa", "-dtw", "large.v3",
                    "-ojf", "-of", str(o), "--prompt", "Claude, Anthropic, artifact, WhatsApp, startup, Excel, CRM, Copilot Pages, Gemini, ChatGPT, Obsidian, teman-teman", "-f", str(wav)], capture_output=True)
    d = json.loads(Path(str(o) + ".json").read_text())
    out = []
    for s in d["transcription"]:
        for t in s["tokens"]:
            if t["text"].startswith("["):
                continue
            out.append(f"{t['text']}[{off + t['offsets']['from'] / 1000:.2f}-{off + t['offsets']['to'] / 1000:.2f}|{off + t.get('t_dtw', -100) / 100:.2f}]")
    print(f"== {wav.name}\n" + "".join(out))


args = sys.argv[1:] if __name__ == "__main__" else []
if args and args[0] == "--wav":
    for f in args[1:]:
        run(Path(f).resolve(), 0.0)
else:
    for a in args:
        s, d = map(float, a.split(":"))
        w = R / f"work/snip/s{s:.2f}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s}", "-t", f"{d}", "-i", str(V), "-ac", "1", "-ar", "16000", str(w)], check=True)
        run(w, s)
