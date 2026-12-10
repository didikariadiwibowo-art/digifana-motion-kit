#!/usr/bin/env python3
"""Komposit akhir 4 DES VID 1 YT (insiden siber Mekari, gaya edit premium) — 3840x2160 30 fps (raw 60 fps diambil tiap frame ke-2), per beat lalu disambung tanpa encode ulang.

  A  muka penuh : raw + overlay png-sequence (renders/seg/<id>/)
  G  grafis     : renders/seg/<id>.mp4 (kartu bab, papan Nate, jendela plate)
  A ber-Lm   : raw → lapis belakang (renders/seg/<id>__m/) → Dika (raw × matte assets/matte/<id>.mkv) → lapis depan (K06 kata di belakang kepala)
  Transisi = POTONG keras (gaya premium: whoosh + K17 dari beat), fade cuma kalau beat minta (meta fade_in/fade_out).
  fx (meta beat, frame lokal): glitch (RGB split→overexpose→negatif×2→blur), sil (siluet putih 1 frame, pakai matte), punch (zoom 1,035→1 8 frame).
  Audio (aturan 13 NOV: suara DIKUNCI, SFX ngalah): voice-clean.wav → −17,3 LUFS mono (= −14,3 stereo) + limiter khusus suara;
        SFX dari analysis/sfx.json dipatok ke RMS suara + delta (−4..−9 dB), bus SFX dikecilin per sampel kalau jumlahnya lewat 0,89.
Pakai: render_final.py [parts=id1,id2|all] [audio] [join] [caps=1] [crf=20] [preset=faster] [jobs=3] [skip] [ready]
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from core import RAW, TOTAL, TOTAL_OUT  # noqa: E402

B = sorted(json.loads((P / 'analysis/beats.json').read_text()), key=lambda b: b['f0'])
R = P / 'renders'
PARTS = R / 'parts'
PARTS.mkdir(exist_ok=True)
args = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
flags = [a for a in sys.argv[1:] if '=' not in a]
crf, preset, caps = args.get('crf', '20'), args.get('preset', 'faster'), args.get('caps') == '1'
DN = args.get('dn', 'hqdn3d=1.5:1.5:5:5')      # denoise tipis di muka: noise sensor bikin bitrate bengkak
OUTNAME = 'yt-kenapa-mekari-belum-pulih-4des26.mp4'
MATTE = P / 'assets/matte'
NFR = B[-1]['f1']
END = NFR / 30
X264 = ['-c:v', 'libx264', '-preset', preset, '-crf', crf, '-profile:v', 'high', '-level', '5.2', '-g', '60', '-pix_fmt', 'yuv420p', '-r', '30',
        '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']


def part(k):
    b = B[k]
    n = b['f1'] - b['f0']
    t0, dur = b['f0'] / 30, n / 30
    prev = B[k - 1]['mode'] if k else None
    nxt = B[k + 1]['mode'] if k + 1 < len(B) else None
    md = b['mode']
    inp, fc = [], []

    def add(*a):
        inp.extend(a)
        return inp.count('-i') - 1

    def raw():
        i = add('-ss', f'{t0:.4f}', '-t', f'{dur + 0.5:.3f}', '-i', str(RAW))
        pad = ',tpad=stop_mode=clone:stop_duration=6' if t0 + dur > TOTAL - 0.2 else ''
        fc.append(f'[{i}:v]fps=30{pad},trim=end_frame={n},setpts=PTS-STARTPTS,{DN},format=yuv420p[raw]')
        return 'raw'

    fx = b.get('fx', [])
    mt = MATTE / f"{b['id']}.mkv"
    need_m = md == 'A' and mt.exists() and (b.get('lm') or any(e['kind'] == 'sil' for e in fx))
    if need_m:
        i = add('-i', str(mt))
        fc.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,scale=3840:2160:flags=bicubic,format=gray,split=2[ma][mb]')
    if md == 'A':
        cur = raw()
        if b.get('lm') and need_m:
            fc.append(f'[{cur}]split=2[ra][rb]')
            i = add('-framerate', '30', '-i', str(R / f"seg/{b['id']}__m/frame_%06d.png"))
            fc.append(f'[{i}:v]format=yuva420p[mo]')
            fc.append('[ra][mo]overlay=0:0:eof_action=pass[bk]')
            fc.append('[rb]format=yuva420p[rb2]')
            fc.append('[rb2][ma]alphamerge[dk]')
            fc.append('[bk][dk]overlay=0:0:eof_action=pass,format=yuv420p[cm]')
            cur = 'cm'
        for e in fx:
            if e['kind'] == 'punch':
                pf = e['f']  # frame punch; jangan pakai nama k (nomor bagian → nama file part)
                fc.append(f"[{cur}]scale=w='2*trunc(1920*(1+0.035*max(0,1-(n-{pf})/8)*gte(n,{pf})))':h=-2:eval=frame:flags=bicubic,"
                          f"crop=3840:2160,setsar=1[pu]")
                cur = 'pu'
        i = add('-framerate', '30', '-i', str(R / f"seg/{b['id']}/frame_%06d.png"))
        fc.append(f'[{i}:v]format=yuva420p[ov]')
        fc.append(f'[{cur}][ov]overlay=0:0:eof_action=pass[g]')
        cur = 'g'
    else:
        i = add('-i', str(R / f"seg/{b['id']}.mp4"))
        fc.append(f'[{i}:v]fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[seg]')
        cur = 'seg'
        fi = float(b.get('fade_in') or 0)
        fo = float(b.get('fade_out') or 0)
        if fi or fo:
            rw = raw()
            f2 = (f',fade=t=in:st=0:d={fi}:alpha=1' if fi else '') + (f',fade=t=out:st={dur - fo:.3f}:d={fo}:alpha=1' if fo else '')
            fc.append(f'[{cur}]format=yuva420p{f2}[gx]')
            fc.append(f'[{rw}][gx]overlay=0:0:eof_action=pass[g]')
            cur = 'g'
    sil = [e['f'] for e in fx if e['kind'] == 'sil'] if need_m else []
    if sil:
        fc.append(f'color=c=white:s=3840x2160:r=30:d={dur + 0.1:.3f},format=yuva420p[wh]')
        fc.append('[wh][mb]alphamerge[ws]')
        en = '+'.join(f'eq(n,{k})' for k in sil)
        fc.append(f"[{cur}][ws]overlay=0:0:eof_action=pass:enable='{en}'[sl]")
        cur = 'sl'
    elif need_m:
        fc.append('[mb]nullsink')
    gl = [e['f'] for e in fx if e['kind'] == 'glitch']
    if gl:
        def en(off, ln=1):
            return '+'.join(f'between(n,{k + off},{k + off + ln - 1})' for k in gl)
        fc.append(f"[{cur}]format=yuv444p,rgbashift=rh=-28:bh=28:gv=6:enable='{en(0)}',"
                  f"eq=brightness=0.42:contrast=1.35:saturation=0.6:enable='{en(1)}',negate=enable='{en(2, 2)}',"
                  f"gblur=sigma=14:enable='{en(4)}',format=yuv420p[gx2]")
        cur = 'gx2'
    if caps:
        fc.append(f'[{cur}]setpts=PTS+{t0:.4f}/TB,ass=assets/captions.ass:fontsdir=assets/fonts,setpts=PTS-STARTPTS[vo]')
        cur = 'vo'
    out = PARTS / f"{k:03d}-{b['id']}.mp4"
    ff = (P / 'analysis/ffmpeg-path.txt').read_text().strip() if caps and (P / 'analysis/ffmpeg-path.txt').exists() else 'ffmpeg'
    cmd = [ff, '-nostdin', '-hide_banner', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', f'[{cur}]', '-an', '-frames:v', str(n), *X264, str(out)]
    if args.get('dbg'):
        print(';\n'.join(fc))
    r = subprocess.run(cmd, cwd=P, capture_output=True, text=True)
    nf = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', str(out)],
                        capture_output=True, text=True).stdout.strip()
    ok = r.returncode == 0 and nf == str(n)
    print(f"{'ok ' if ok else 'GAGAL'} {k:03d} {b['id']} {md} frame {nf}/{n} {r.stderr[-300:] if not ok else ''}", flush=True)
    return ok


def load(p, sr=48000):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).copy()


def lufs(p):
    st = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(p), '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [float(l.split()[1]) for l in st.splitlines() if l.strip().startswith('I:')][-1]


def audio():
    """suara dikunci (gak pernah ditekan SFX), SFX dipatok ke RMS suara di sekitarnya, bus SFX ngalah per sampel."""
    sr = 48000
    work = P / 'work'
    work.mkdir(exist_ok=True)
    voice = P / 'assets/voice-clean.wav'
    I0 = lufs(voice)
    vtmp = work / 'voice-lead.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(voice), '-af', f'volume={-17.3 - I0:.2f}dB,alimiter=limit=0.84:attack=2:release=50:level=disabled',
                    '-ar', str(sr), '-ac', '1', '-c:a', 'pcm_f32le', str(vtmp)], check=True)
    vo = load(vtmp)
    sfx = [tuple(e[:3]) for e in json.loads((P / 'analysis/sfx.json').read_text())]
    sfx.append((TOTAL - 0.2, 'chime.mp3', -6.0))
    n = int(round(END * sr))
    bus = np.zeros(n, np.float32)
    report = []

    def rms_peak(x, win=2400):
        return max(20 * np.log10(np.sqrt(np.mean(x[i:i + win] ** 2)) + 1e-9) for i in range(0, max(1, len(x) - win), win // 2))
    cache = {}
    for (t, f, delta) in sfx:
        if f not in cache:
            cache[f] = load(P / 'assets/sfx' / f)
        x = cache[f]
        a = int(t * sr)
        v_rms = rms_peak(vo[max(0, a - 24000):a + 24000]) if a < len(vo) else -24.0
        v_rms = max(v_rms, -24.0)
        g = (v_rms + delta) - rms_peak(x)
        pk = 20 * np.log10(float(np.abs(x).max()) + 1e-9)
        vpk = 20 * np.log10(float(np.abs(vo[max(0, a - 24000):a + 24000]).max()) + 1e-9) if a < len(vo) else -6.0
        g = min(g, (vpk - 3.0) - pk)                       # puncak SFX ≤ puncak suara −3 dB
        y = x * (10 ** (g / 20))
        e = min(n, a + len(y))
        if a < n:
            bus[a:e] += y[:e - a]
        report.append(f'{t:7.2f} {f:18s} {g:+5.1f} dB (suara {v_rms:5.1f})')
    v = np.zeros(n, np.float32)
    v[:min(n, len(vo))] = vo[:n]
    # duck SFX 3 dB pas lagi ngomong (envelope suara 150 ms)
    from scipy.ndimage import uniform_filter1d, minimum_filter1d
    env = np.sqrt(uniform_filter1d(v ** 2, size=int(0.15 * sr)))
    talk = env > 10 ** (-38 / 20)
    duck = np.where(talk, 10 ** (-3 / 20), 1.0).astype(np.float32)
    duck = uniform_filter1d(duck, size=int(0.12 * sr))
    x = bus * duck
    L = 0.89
    need = np.ones(n, np.float32)
    big = np.abs(v + x) > L
    if big.any():
        room = np.clip(L - np.abs(v), 0, None) / (np.abs(x) + 1e-9)
        need[big] = np.clip(room[big], 0, 1)
    gx = minimum_filter1d(need, size=int(0.06 * sr))
    gx = np.minimum(gx, uniform_filter1d(gx, size=int(0.002 * sr)))
    m = np.clip(v + x * gx, -0.95, 0.95)
    wav = work / 'mix.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', str(wav)],
                   input=np.stack([m, m], 1).astype(np.float32).tobytes(), check=True)
    st = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(wav), '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    summ = [l.strip() for l in st.splitlines() if l.strip().startswith(('I:', 'LRA:', 'Peak:'))]
    (P / 'analysis/sfx-levels.txt').write_text('\n'.join(report) + '\n' + ' | '.join(summ) +
                                              f'\nSFX ngalah maks {20 * np.log10(gx.min() + 1e-9):.1f} dB · suara gak disentuh\n')
    out = R / 'audio-final.m4a'
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(wav), '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', str(out)],
                       capture_output=True, text=True)
    print('audio exit', r.returncode, r.stderr[-300:], len(sfx), 'sfx', summ, flush=True)


def join():
    lst = R / 'parts.txt'
    lst.write_text(''.join(f"file 'parts/{k:03d}-{b['id']}.mp4'\n" for k, b in enumerate(B)))
    out = R / OUTNAME
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-i', str(R / 'audio-final.m4a'),
                        '-map', '0:v', '-map', '1:a', '-c', 'copy', '-t', f'{END:.4f}', '-movflags', '+faststart',
                        '-metadata', 'title=DIGIFANA | Kenapa Mekari Belum Pulih Juga?', str(out)], capture_output=True, text=True)
    print('join exit', r.returncode, r.stderr[-400:], out, flush=True)


if __name__ == '__main__':
    want = args.get('parts')
    if want:
        ks = list(range(len(B))) if want == 'all' else [k for k, b in enumerate(B) if b['id'] in want.split(',')]
        if 'skip' in flags:
            ks = [k for k in ks if not (PARTS / f"{k:03d}-{B[k]['id']}.mp4").exists()]
        if 'ready' in flags:
            ks = [k for k in ks if (R / f"seg/{B[k]['id']}.mp4").exists() or (R / f"seg/{B[k]['id']}/frame_000001.png").exists()]
        with ThreadPoolExecutor(int(args.get('jobs', '3'))) as ex:
            res = list(ex.map(part, ks))
        print('bagian', len(res), 'gagal', res.count(False))
    if 'audio' in flags:
        audio()
    if 'join' in flags:
        join()
