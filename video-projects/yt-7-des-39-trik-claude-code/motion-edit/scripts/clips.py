#!/usr/bin/env python3
"""Potong rekaman ASLI (rec/takes/*.mp4, 25 fps) jadi klip per beat: assets/media/<beat>.mp4 (1920x1080, 30 fps, jumlah frame = beat).
PIECES[beat] = [(take, a, b, durasi_keluar), ...]  — durasi_keluar beda dari (b-a) = dipercepat/dilambatkan (diam = aman).
COVER: tutup baris pemberitahuan kuota ("You've used 9x% of your 5-hour limit") yang nongol di take compact & rewind."""
import subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from core import fr
from timeline import T

OBS = P.parents[1] / 'YT OBSIDIAN 26 OKT/motion-edit/assets/media'
PIECES = {
    'c14-ketik': [('ambisius', 6.4, 8.9, 2.5), ('ambisius', 8.9, 14.2, 5.3), ('ambisius', 14.2, 24.5, 8.46)],
    'c24-wawancara': [('wawancara', 0.6, 1.15, 4.5), ('wawancara', 1.15, 9.9, 8.7), ('wawancara', 9.9, 10.6, 13.4), ('wawancara', 10.6, 16.0, 3.8),
                      ('wawancara', 17.6, 18.3, 0.4), ('wawancara', 27.0, 29.5, 2.2)],
    'c40-rewind': [('rewind', 0.3, 1.2, 1.4), ('rewind', 1.2, 2.2, 1.0), ('rewind', 2.2, 3.3, 3.0), ('rewind', 3.3, 5.6, 2.0), ('rewind', 5.7, 7.9, 1.8),
                   ('rewind', 9.7, 10.6, 0.6), ('rewind', 12.9, 13.4, 0.4), ('rewind', 15.3, 20.2, 3.2), ('rewind', 21.9, 22.4, 0.5), ('rewind', 26.0, 30.3, 4.56)],
    'c42-menu-effort': [('effort', 2.2, 3.3, 1.1), ('effort', 3.3, 4.3, 3.4), ('effort', 4.3, 4.8, 0.35), ('effort', 6.5, 6.9, 0.35), ('effort', 7.3, 7.7, 0.35),
                        ('effort', 8.0, 8.5, 0.4), ('effort', 8.8, 9.4, 0.61)],
    'c52-jadiin': [('jadiin', 0.4, 1.15, 8.9), ('jadiin', 1.15, 6.3, 3.0), ('jadiin', 6.3, 10.5, 3.38)],
    'c54-copywriting': [('skillup', 0.5, 1.15, 1.0), ('skillup', 1.15, 2.3, 1.1), ('skillup', 2.3, 6.5, 4.8), ('skillup', 6.9, 7.7, 1.5), ('skillup', 7.7, 13.8, 4.8),
                        ('skillup', 13.8, 14.5, 0.7), ('copywriting', 18.2, 19.2, 0.5), ('copywriting', 19.2, 23.2, 2.2), ('copywriting', 23.2, 26.6, 4.0),
                        ('copywriting', 26.6, 31.0, 2.4), ('copywriting', 31.0, 33.5, 1.58)],
    'c58-asli': [('asli', 0.6, 1.4, 2.0), ('asli', 1.4, 4.6, 2.9), ('asli', 4.6, 8.4, 1.6), ('asli', 8.4, 10.3, 1.0), ('asli', 11.8, 14.2, 1.7),
                 ('asli', 17.0, 20.3, 2.0), ('asli', 20.3, 24.8, 9.4), ('asli', 24.8, 27.6, 2.0), ('asli', 27.6, 30.0, 1.9)],
    'c65-compact': [('compact', 0.5, 1.2, 2.9), ('compact', 1.2, 1.95, 0.75), ('compact', 1.95, 2.0, 6.65), ('compact', 2.0, 6.7, 2.7), ('compact', 6.7, 7.0, 0.2),
                    ('compact', 8.4, 9.2, 0.4), ('compact', 9.6, 11.6, 1.0), ('compact', 23.2, 27.9, 4.6), ('compact', 28.0, 30.0, 1.3), ('compact', 30.0, 31.4, 0.3),
                    ('compact', 31.4, 33.0, 1.2), ('compact', 33.0, 35.5, 8.98)],
    'c72-haiku': [('haiku', 8.2, 9.4, 2.3), ('haiku', 9.4, 12.2, 1.7), ('haiku', 12.2, 12.6, 0.28)],
    'c83-handoff': [('handoff', 0.4, 1.2, 2.9), ('handoff', 1.2, 2.1, 0.8), ('handoff', 2.1, 4.5, 1.3), ('handoff', 4.5, 6.2, 0.7), ('handoff', 6.2, 10.0, 1.0),
                    ('handoff', 22.0, 27.0, 2.8), ('handoff', 27.0, 33.5, 3.5), ('handoff', 33.5, 35.5, 6.92)],
    'c86-sidechat': [('sidechat', 9.0, 11.7, 5.6), ('sidechat', 11.7, 14.9, 1.9), ('sidechat', 14.9, 16.3, 0.5), ('sidechat', 16.3, 18.0, 2.0), ('sidechat', 20.5, 26.0, 7.4)],
    'c94-graph': [(OBS / 'b01-graph.mp4', 1.0, 21.4, 20.38)],
}
COVER = {'compact': (19.0, 30.2), 'rewind': (28.4, 99)}
BOX = 'drawbox=x=560:y=884:w=1330:h=42:color=0x0c0c0d:t=fill'


def cut(bid):
    t0, t1 = T(bid)
    total = fr(t1) - fr(t0)
    ps = PIECES[bid]
    scale = (total / 30) / sum(p[3] for p in ps)
    assert abs(scale - 1) < 0.03, (bid, total / 30, sum(p[3] for p in ps))
    inp, fc, acc, used = [], [], 0.0, 0
    for k, (take, a, b, d) in enumerate(ps):
        src = take if isinstance(take, Path) else P / f'rec/takes/{take}.mp4'
        inp += ['-i', str(src)]
        acc += d * scale
        n = (total - used) if k == len(ps) - 1 else max(1, round(acc * 30) - used)
        used += n
        cov = ''
        if not isinstance(take, Path) and take in COVER and b > COVER[take][0] and a < COVER[take][1]:
            cov = BOX + ','
        fc.append(f'[{k}:v]trim=start={a}:end={b},setpts={(n / 30) / (b - a):.6f}*(PTS-STARTPTS),{cov}scale=1920:1080:flags=lanczos,fps=30,'
                  f'tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n},setpts=PTS-STARTPTS[p{k}]')
    fc.append(''.join(f'[p{k}]' for k in range(len(ps))) + f'concat=n={len(ps)}:v=1:a=0,format=yuv420p[v]')
    out = P / f'assets/media/{bid}.mp4'
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-frames:v', str(total), '-an',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-g', '15', '-pix_fmt', 'yuv420p', '-r', '30', '-color_primaries', 'bt709',
                        '-color_trc', 'bt709', '-colorspace', 'bt709', str(out)], capture_output=True, text=True)
    nf = subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(out)]).decode().strip()
    print(bid, 'frame', nf, '/', total, 'exit', r.returncode, r.stderr[-300:])


if __name__ == '__main__':
    for b in (sys.argv[1:] or PIECES):
        cut(b)
