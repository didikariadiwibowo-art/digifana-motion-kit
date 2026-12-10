"""Pustaka SFX DIGIFANA — tiruan hasil sintesis (aman tayang, bukan rekaman orang lain).

Karakter tiap bunyi dipatok ke SFX di 3 reel referensi (3 Des 2026), diukur lewat spectrogram stem
`no_vocals` hasil Demucs: lihat ../README.md dan ../katalog.json.

Pakai (butuh numpy + scipy, contoh venv project mana pun di video-projects/*/motion-edit/.venv):
    .venv/bin/python bikin-sfx.py            # tulis ulang semua ke ../tiruan/*.wav
Seed tetap → hasil sama tiap dijalankan.
"""
import json
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, stft, istft

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "tiruan"
OUT.mkdir(exist_ok=True)


def T(d):
    return np.arange(int(round(d * SR))) / SR


def rng(seed):
    return np.random.default_rng(seed)


def _f(x, kind, f, order=4):
    sos = butter(order, f, btype=kind, fs=SR, output="sos")
    return sosfilt(sos, x)


def bp(x, lo, hi, order=4):
    return _f(x, "band", [lo, hi], order)


def hp(x, f, order=4):
    return _f(x, "high", f, order)


def lp(x, f, order=4):
    return _f(x, "low", f, order)


def sweep(d, f0, f1, shape="exp", hold=None):
    """Sinus yang frekuensinya geser f0→f1 (exp/lin). hold=detik: berhenti geser setelah hold."""
    t = T(d)
    u = np.clip(t / (hold or d), 0, 1)
    f = f0 * (f1 / f0) ** u if shape == "exp" else f0 + (f1 - f0) * u
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def band_noise(d, fc_fn, bw_oct, seed):
    """Noise yang dilewatin pita frekuensi bergerak (fc_fn(u) u=0..1 → Hz). Buat whoosh."""
    n = rng(seed).standard_normal(int(round(d * SR)) + 2048)
    f, t, Z = stft(n, SR, nperseg=1024, noverlap=768)
    u = np.clip(t / d, 0, 1)
    fc = np.array([fc_fn(x) for x in u])
    lf = np.log2(np.maximum(f, 20))[:, None]
    mask = np.exp(-0.5 * ((lf - np.log2(fc)[None, :]) / (bw_oct / 2.355)) ** 2)
    _, y = istft(Z * mask, SR, nperseg=1024, noverlap=768)
    return y[: int(round(d * SR))]


def logi(a, b):
    return lambda u: a * (b / a) ** u


def reverb(x, wet=0.2, decay=0.35, seed=3):
    ir_t = T(decay)
    ir = rng(seed).standard_normal(len(ir_t)) * np.exp(-ir_t / (decay / 5))
    ir = lp(ir, 7000)
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    y = np.convolve(x, ir)[: len(x) + len(ir_t)]
    out = np.zeros(len(y))
    out[: len(x)] += x
    return out + wet * y


def pad(x, d):
    n = int(round(d * SR))
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def place(buf, x, at):
    i = int(round(at * SR))
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]
    return buf


def finish(name, L, R=None, peak_db=-1.0, meta=None):
    R = L if R is None else R
    n = max(len(L), len(R))
    st = np.stack([pad(L, n / SR), pad(R, n / SR)], 1)
    fi, fo = int(0.0015 * SR), int(0.012 * SR)
    st[:fi] *= np.linspace(0, 1, fi)[:, None]
    st[-fo:] *= np.linspace(1, 0, fo)[:, None]
    pk = np.abs(st).max() + 1e-12
    st *= 10 ** (peak_db / 20) / pk
    wavfile.write(OUT / f"{name}.wav", SR, (st * 32767).astype(np.int16))
    CAT[name] = {"durasi": round(n / SR, 3), **(meta or {})}


def pan(x, p):
    """p −1 (kiri) … +1 (kanan), bisa array per sampel."""
    a = (np.asarray(p) + 1) * np.pi / 4
    return x * np.cos(a), x * np.sin(a)


CAT = {}

# ── 1. TIK / KLIK UI — muncul tiap elemen kecil nongol (ref1 2,25 · 3,72 · 7,20 · 8,66) ──
def tik(seed=1, lo=5000, hi=11000, ping=7600, tau=0.005):
    t = T(0.06)
    n = rng(seed).standard_normal(len(t))
    return bp(n, lo, hi) * np.exp(-t / tau) + 0.3 * np.sin(2 * np.pi * ping * t) * np.exp(-t / 0.008)


finish("tik-ui", *pan(tik(1), -0.1), meta={"kategori": "ui", "pakai": "elemen kecil nongol: ikon, chip, centang, pil"})
finish("tik-ui-b", *pan(tik(2, 3500, 8000, 5200), 0.1), meta={"kategori": "ui", "pakai": "variasi tik biar gak monoton"})
finish("tik-lembut", lp(tik(3, 2500, 9000, 6100, 0.008), 6000), meta={"kategori": "ui", "pakai": "kursor/klik halus, teks kecil"})
b = np.zeros(int(0.2 * SR)); place(b, tik(4), 0); place(b, 0.8 * tik(5, 4000, 9000, 6800), 0.11)
finish("tik-ganda", b, meta={"kategori": "ui", "pakai": "dua elemen nongol beruntun (ref1 2,25 + 2,36)"})

# ── 2. POP — gelembung pecah, buat kartu/ikon yang muncul dengan skala memantul (ref1 3,36 · 4,08) ──
def pop(f0=380, f1=1100, seed=6, d=0.16):
    t = T(d)
    ph = sweep(d, f0, f1, hold=0.045)
    amp = (1 - np.exp(-t / 0.0015)) * np.exp(-t / 0.05)
    click = bp(rng(seed).standard_normal(len(t)), 2000, 8000) * np.exp(-t / 0.002) * 0.25
    return np.tanh(1.5 * (ph * amp + click))


finish("pop", pop(), meta={"kategori": "ui", "pakai": "kartu/ikon muncul dengan skala memantul (back.out)"})
finish("pop-tinggi", pop(700, 2000, 7, 0.12), meta={"kategori": "ui", "pakai": "ikon kecil (IG/TikTok/YouTube) muncul beruntun"})

# ── 2b. TINK KACA — bunyi ikon/kartu nongol di ref1 (3,36 · 4,08 · 8,6–9,1): klik lebar + dering ±10 kHz ──
def tink(seed=8, f=10200, d=0.09):
    t = T(d)
    n = rng(seed).standard_normal(len(t))
    ring = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.012) + 0.5 * np.sin(2 * np.pi * f * 0.62 * t) * np.exp(-t / 0.016)
    return hp(n, 1500) * np.exp(-t / 0.006) * 0.8 + 0.35 * ring


finish("tink-kaca", *pan(tink(), -0.15), meta={"kategori": "ui", "pakai": "ikon/kartu nongol — bunyi khas ref1 (lebih 'mahal' dari pop)"})
finish("tink-kaca-b", *pan(tink(9, 8600), 0.15), meta={"kategori": "ui", "pakai": "variasi tink buat ikon beruntun"})


# ── 3. KETIK — kolom search yang ngetik huruf per huruf (ref1 5,1–5,8) ──
def key(seed, g=1.0, low=190):
    t = T(0.05)
    r = rng(seed)
    n1, n2 = r.standard_normal(len(t)), r.standard_normal(len(t))
    lo = r.uniform(1600, 2200)
    x = bp(n1, lo, 12000) * np.exp(-t / 0.004) * 0.8 + np.sin(2 * np.pi * low * t) * np.exp(-t / 0.012) * 0.35 \
        + bp(n2, 300, 1200) * np.exp(-t / 0.006) * 0.3
    return x * g


finish("ketik-satu", key(10), meta={"kategori": "ui", "pakai": "satu ketukan keyboard"})
r = rng(11); b = np.zeros(int(1.3 * SR)); at = 0.0
for i in range(14):
    place(b, key(100 + i, r.uniform(0.7, 1.0), 150 if i == 7 else 190), at)
    at += r.uniform(0.055, 0.11)
finish("ketik-rentetan", b, meta={"kategori": "ui", "pakai": "teks ngetik di kolom search / terminal (±14 huruf)"})

# ── 4. RISER BERKILAU — pembuka: 2 nada sinus naik + desis naik + klik makin rapat (ref1 0–1,2 · ref2 0–0,8) ──
d = 1.2; t = T(d); u = t / d
envs = np.clip(u, 0, 1) ** 1.5
s1L, s1R = sweep(d, 3800, 6500), sweep(d, 3803, 6503)
s2L, s2R = sweep(d, 7500, 11500), sweep(d, 7504, 11506)
nz = lambda s: band_noise(d, logi(1200, 9000), 1.0, s) * np.clip(u, 0, 1) ** 2
L = 0.25 * envs * (s1L + 0.5 * s2L) + 0.5 * nz(21)
R = 0.25 * envs * (s1R + 0.5 * s2R) + 0.5 * nz(22)
at, gap, k = 0.02, 0.09, 0
jit = rng(29)
while at < d - 0.05:
    tk = 0.15 * tik(30 + k) * (0.5 + 0.5 * at / d) * jit.uniform(0.5, 1.0)
    place(L, tk, at); place(R, tk * 0.9, at + 0.002)
    at += gap * jit.uniform(0.7, 1.3); gap = max(0.022, gap * 0.9); k += 1
tr = band_noise(0.08, lambda x: 5000, 3.0, 28) * np.exp(-T(0.08) / 0.015) * 0.45
place(L, tr, 0); place(R, tr, 0)
L[-int(0.06 * SR):] *= np.linspace(1, 0, int(0.06 * SR)); R[-int(0.06 * SR):] *= np.linspace(1, 0, int(0.06 * SR))
finish("riser-kilau", L, R, meta={"kategori": "transisi", "pakai": "detik pertama video / sebelum reveal besar; ujungnya pas di cut"})

# ── 5. WHOOSH — pindah scene, kartu/strip film geser masuk (ref1 4,95 · ref3 4,90 · 8,30) ──
def whoosh(d, path, bw, seed, peak=0.55, tail=0.12, p0=-0.6, p1=0.6):
    t = T(d); u = t / d
    fc = lambda x: np.interp(x, [0, 0.55, 1], path) if len(path) == 3 else path[0] * (path[1] / path[0]) ** x
    x = band_noise(d, fc, bw, seed) + 0.3 * hp(rng(seed + 7).standard_normal(len(t)), 1500)
    env = np.where(u < peak, (u / peak) ** 2, np.exp(-(u - peak) * d / tail))
    x = x * env + 0.15 * lp(rng(seed + 1).standard_normal(len(t)), 200) * env
    return pan(x, np.linspace(p0, p1, len(t)))


finish("whoosh-udara", *whoosh(0.6, [500, 3500, 1500], 2.4, 40), meta={"kategori": "transisi", "pakai": "pindah scene / kamera geser; puncak di 55 % → taruh puncaknya di titik cut"})
finish("whoosh-naik", *whoosh(0.4, [300, 7000], 1.8, 41, peak=0.9, tail=0.03), meta={"kategori": "transisi", "pakai": "masuk ke cut keras / zoom-in; ujungnya = frame cut"})
finish("whoosh-turun", *whoosh(0.45, [7000, 250], 1.8, 42, peak=0.12, tail=0.15, p0=0.5, p1=-0.5), meta={"kategori": "transisi", "pakai": "elemen keluar / zoom-out / teks mengecil menjauh"})

# ── 6. BOOM — benda besar mendarat (ref1 7,40 strip film 'editors' · ref3 0,29 pembuka) ──
t = T(0.9)
x = sweep(0.9, 72, 36, hold=0.35) * (1 - np.exp(-t / 0.003)) * np.exp(-t / 0.28)
x += lp(rng(50).standard_normal(len(t)), 900) * np.exp(-t / 0.02) * 0.5
finish("boom", lp(np.tanh(2 * x), 4000), meta={"kategori": "impact", "pakai": "kata/strip/judul besar mendarat; maksimal 1–2 per video"})

# ── 7. KATA HENTAK — kata raksasa (Hera/CEO/Marketing) masuk dengan motion blur (ref3) ──
t = T(0.3)
x = sweep(0.3, 95, 48, hold=0.12) * np.exp(-t / 0.09) + bp(rng(51).standard_normal(len(t)), 1000, 5000) * np.exp(-t / 0.012) * 0.6
finish("kata-hentak", np.tanh(1.8 * x), meta={"kategori": "impact", "pakai": "kata kunci raksasa muncul (kinetic type); lebih ringan dari boom"})

# ── 8. GLITCH NEGATIF — kilatan negatif/RGB split antar scene (ref3 0,0 · 7,27–7,37) ──
r = rng(60); seg = int(0.02 * SR); out = []
z = sweep(0.04, 3000, 300)
out.append(z * np.linspace(1, 0.4, len(z)))
for i in range(7):
    k = i % 4
    tt = T(0.02)
    if k == 0:
        s = np.sign(np.sin(2 * np.pi * r.uniform(180, 1400) * tt)) * 0.6
    elif k == 1:
        n = r.standard_normal(seg); hold = int(r.integers(8, 20))
        s = np.round(np.repeat(n[::hold], hold)[:seg] * 4) / 4 * 0.5
    elif k == 2:
        s = np.zeros(seg)
    else:
        s = np.sign(np.sin(2 * np.pi * r.uniform(2000, 4000) * tt)) * 0.35
    out.append(s)
x = lp(np.concatenate(out), 11000)
finish("glitch-negatif", *pan(x, np.where(np.arange(len(x)) % 1920 < 960, -0.4, 0.4)), meta={"kategori": "transisi", "pakai": "flash negatif / RGB split 3–4 frame di titik cut"})

# ── 9. PIKSEL — kotak piksel merah/emas yang kedip di sekitar teks (ref3, sepanjang video) ──
def blip(f0, f1, g=1.0):
    a, b2 = T(0.025), T(0.025)
    x = np.concatenate([np.sign(np.sin(2 * np.pi * f0 * a)), np.sign(np.sin(2 * np.pi * f1 * b2))])
    return lp(x * np.exp(-np.arange(len(x)) / SR / 0.03) * g, 9000)


finish("piksel-blip", blip(1250, 1870), meta={"kategori": "aksen", "pakai": "satu kotak piksel nongol"})
finish("piksel-blip-rendah", blip(620, 930), meta={"kategori": "aksen", "pakai": "kotak piksel hilang / variasi"})
r = rng(70); b = np.zeros(int(0.6 * SR)); notes = [1046, 1175, 1318, 1568, 1760, 2093]
for i in range(7):
    f0 = notes[int(r.integers(0, len(notes)))]
    place(b, blip(f0, f0 * 1.5, 0.9 - i * 0.09), i * 0.07 + r.uniform(0, 0.02))
finish("piksel-taburan", b, meta={"kategori": "aksen", "pakai": "beberapa kotak piksel kedip beruntun (pembuka/penutup kata)"})

# ── 10. GARIS CAHAYA — light streak merah/putih nyapu lewat badan (ref3 1,23–1,40 · 4,70–4,97) ──
d = 0.32; t = T(d)
x = band_noise(d, logi(2000, 9000), 0.8, 80) * (1 - np.exp(-t / 0.02)) * np.exp(-t / 0.08)
x += 0.15 * sweep(d, 3000, 6500) * np.exp(-t / 0.1)
finish("garis-cahaya", *pan(x, np.linspace(0.7, -0.7, len(t))), meta={"kategori": "transisi", "pakai": "light streak / pita cahaya nyapu frame"})

# ── 11. LEDAKAN HALFTONE — cincin titik-titik yang mengembang dari tengah (ref3 1,40–1,53 · 5,13) ──
d = 0.45; t = T(d)
x = lp(rng(90).standard_normal(len(t)), 1500) * (1 - np.exp(-t / 0.005)) * np.exp(-t / 0.09) * 0.8
r = rng(91)
for i in range(10):
    tt = T(0.025)
    place(x, np.sin(2 * np.pi * r.uniform(5000, 9500) * tt) * np.exp(-tt / 0.008) * r.uniform(0.1, 0.3), r.uniform(0, 0.3))
x = reverb(x, 0.2, 0.3)
finish("ledakan-halftone", x, meta={"kategori": "transisi", "pakai": "ring titik halftone / burst partikel saat elemen baru masuk"})

# ── 12. BEEP UI — nada konfirmasi pendek (ref2 0,65–1,6 nada ±3,4 kHz pelan) ──
t = T(0.32)
x = (np.sin(2 * np.pi * 2350 * t) + 0.3 * np.sin(2 * np.pi * 4700 * t)) * np.minimum(t / 0.008, 1) * np.where(t < 0.22, 1, np.exp(-(t - 0.22) / 0.03))
finish("beep-ui", x, meta={"kategori": "ui", "pakai": "status 'selesai' / render siap / centang hijau"})

# ── 13. KILAT SILUET — badan orang berubah putih 1 frame (tanda 'AI nge-masking') (ref2 0,07 · 0,27) ──
t = T(0.5)
x = hp(rng(95).standard_normal(len(t)), 4000) * np.exp(-t / 0.05) * 0.6 + np.sin(2 * np.pi * 5200 * t) * np.exp(-t / 0.18) * 0.3 \
    + np.sin(2 * np.pi * 7800 * t) * np.exp(-t / 0.1) * 0.15
finish("kilat-siluet", reverb(x, 0.25, 0.35), meta={"kategori": "aksen", "pakai": "flash putih di siluet orang / layar berkedip"})

# ── 14. PING ORB — kursor bola cahaya 'Claude' naruh elemen + riak lingkaran (ref2 5,2–5,6) ──
t = T(0.7)
x = np.sin(2 * np.pi * 1760 * t) * np.exp(-t / 0.35) + 0.4 * np.sin(2 * np.pi * 3524 * t) * np.exp(-t / 0.2) \
    + 0.2 * np.sin(2 * np.pi * 5291 * t) * np.exp(-t / 0.12)
finish("ping-orb", reverb(x * np.minimum(t / 0.002, 1), 0.3, 0.4), meta={"kategori": "aksen", "pakai": "kursor/orb mengklik, riak lingkaran, notifikasi"})

# ── 15. KARTU MENDARAT — foto/kartu orbit berhenti di posisinya (ref2 0,4–0,7) ──
t = T(0.14)
x = sweep(0.14, 130, 90) * np.exp(-t / 0.04) * 0.8 + lp(rng(96).standard_normal(len(t)), 2000) * np.exp(-t / 0.01) * 0.3
x[: len(tik(97))] += 0.5 * lp(tik(97, 2500, 9000, 6100, 0.008), 6000)[: len(x)]
finish("kartu-mendarat", x, meta={"kategori": "ui", "pakai": "kartu/foto/lower-third berhenti di tempatnya"})

(OUT.parent / "preview").mkdir(exist_ok=True); (OUT.parent / "preview" / "durasi-tiruan.json").write_text(json.dumps(CAT, indent=1, ensure_ascii=False) + "\n")
print(f"{len(CAT)} SFX → {OUT}")
