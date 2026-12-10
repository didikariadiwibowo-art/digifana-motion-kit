"""5 potongan reel 9:16 dari YT 10 DES "AI itu musuh atau pengungkit?" (permintaan Dika 10 Des 2026: 5 cuplikan buat YT Shorts +
TikTok, pilih yang berpotensi viral dari data performa IG @dikawbo). Fork rig YT 9 DES/reels.
Semua detik = detik "RAW YT 10 DES.mp4" (= detik video YT final). Titik potong = celah sunyi voice-clean.wav (tools/gap.py), grid 30 fps.
- seg  = (masuk, keluar) potongan ucapan, urut tayang.  - fend = detik tempat mode F (muka penuh + judul hook) pindah ke K.
Jalanin: .venv/bin/python tools/clips.py → analysis/cuts.json (lalu blank.py + tiny.py WAJIB dijalanin lagi)
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
FPS = 30
HOLD = 2.5          # tahan frame terakhir + kartu CTA
MAXD = 59.5
CLIPS = {
    "r1-enam-agen": dict(
        eb="PASUKAN ROBOT AI", title="Perusahaan satu orang: 6 agen AI, 20 jadwal otomatis, 0 karyawan manusia",
        hook="6 agen AI, [0 karyawan manusia]", sub="Begini isi perusahaan satu orang di tahun 2026",
        seg=[(275.4667, 304.8), (309.8, 316.0667)], fend=278.8),
    "r2-phk-80-ribu": dict(
        eb="AI DAN PHK", title="80 ribu orang kena PHK dan AI yang disalahin. Musuh atau alat?",
        hook="80 ribu orang kena PHK, [AI yang disalahin]", sub="Padahal ada satu kalimat dari 2018 yang bilang sebaliknya",
        seg=[(1.0, 14.9667), (22.6, 43.3667), (49.8, 69.8)], fend=5.2),
    "r3-empat-kotak": dict(
        eb="KERANGKA SISTEM AI", title="Sebelum bikin sistem AI apa pun, isi dulu 4 kotak ini",
        hook="Sebelum bikin sistem AI, [isi 4 kotak ini]", sub="Kalau satu aja masih kosong, project-nya belum siap",
        seg=[(395.3, 444.6)], fend=399.35),
    "r4-bahasa-inggris": dict(
        eb="GAK HARUS BISA NGODING", title="Bahasa pemrograman paling ngetren sekarang: bahasa Inggris (dan Indonesia juga bisa)",
        hook="Bahasa pemrograman paling ngetren: [bahasa Inggris]", sub="Kata Andrej Karpathy, salah satu pendiri OpenAI",
        seg=[(223.9667, 259.7), (264.5, 271.5667)], fend=227.3),
    "r5-bukan-cv": dict(
        eb="LAGI CARI KERJA?", title="Kena PHK atau lagi cari kerja? Datang bawa solusi, bukan bawa CV",
        hook="Datang bawa solusi, [bukan bawa CV]", sub="Langkah paling penting kalau kamu lagi cari kerja",
        seg=[(480.8, 527.7)], fend=484.0),
}

BEATS = json.loads((R.parent / "motion-edit/analysis/beats.json").read_text())


def fr(t):
    return int(round(t * FPS))


def beat_at(t):
    return max((b for b in BEATS if b["f0"] <= fr(t)), key=lambda b: b["f0"])   # beats.json gak urut waktu


def pieces(c):
    """Potong tiap seg di batas beat + di fend → daftar potongan (src_in, src_out, beat, mode, out_in). Potongan < 0,3 dtk di ujung
    beat ikut beat sebelumnya (panel ditahan di frame terakhirnya, biar gak kedip kartu bab 2 frame)."""
    out, o = [], 0
    for si, (a, b) in enumerate(c["seg"]):
        cuts = sorted({fr(a), fr(b)} | {bt["f0"] for bt in BEATS if fr(a) < bt["f0"] < fr(b)} |
                      ({fr(c["fend"])} if si == 0 and fr(a) < fr(c["fend"]) < fr(b) else set()))
        for f0, f1 in zip(cuts, cuts[1:]):
            bt = beat_at(f0 / FPS)
            # hook (F) cuma di potongan pertama; seg lain yang sumbernya lebih awal ikut mode beat-nya
            mode = "F" if (si == 0 and f0 < fr(c["fend"])) else ("F" if bt["mode"] == "A" else "K")
            p = dict(src_in=f0 / FPS, src_out=f1 / FPS, f0=f0, n=f1 - f0, beat=bt["id"], bmode=bt["mode"], beat_t0=bt["t0"],
                     beat_dur=bt["dur"], mode=mode, out_in=o / FPS)
            if out and p["n"] < 9 and out[-1]["mode"] == mode == "K" and out[-1]["src_out"] == p["src_in"]:
                p.update(beat=out[-1]["beat"], bmode=out[-1]["bmode"], beat_t0=out[-1]["beat_t0"], beat_dur=out[-1]["beat_dur"], hold=True)
            out.append(p)
            o += f1 - f0
    return out, o


if __name__ == "__main__":
    res = {}
    for cid, c in CLIPS.items():
        ps, nf = pieces(c)
        hold = min(int(HOLD * FPS), int(MAXD * FPS) - nf)
        res[cid] = dict(c, pieces=ps, speech_frames=nf, hold_frames=hold, frames=nf + hold)
        print(f"{cid}: ucapan {nf / FPS:.2f} dtk + tahan {hold / FPS:.2f} = {(nf + hold) / FPS:.2f} dtk, {len(ps)} potongan")
        for p in ps:
            print(f"   {p['out_in']:6.2f}  {p['src_in']:8.3f}→{p['src_out']:8.3f}  {p['mode']}  {p['beat']}{' (tahan)' if p.get('hold') else ''}")
    (R / "analysis/cuts.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
