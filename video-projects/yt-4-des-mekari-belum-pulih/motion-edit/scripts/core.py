#!/usr/bin/env python3
"""Inti rig 4 DES VID 1 YT (insiden siber Mekari; fork rig 2 NOV VID 1 YT + gaya edit premium 3 DES). Take dipakai UTUH: detik tayang = detik raw.
Kanvas final 3840x2160 (= raw). Desain 1920x1080, #stage scale 2.
"""
import json, os, re, shutil, unicodedata
from pathlib import Path

P = Path(__file__).resolve().parents[1]
RAW = P.parent / 'RAW YT 1.mp4'
W, H, FPS = 3840, 2160, 30
TOTAL = 402.433
TOTAL_OUT = 404.4          # raw habis 402,43 (60 fps, keluaran 30 fps); kartu penutup ditahan ±2 dtk (tanpa suara)
WORDS = json.loads((P / 'analysis/words.json').read_text()) if (P / 'analysis/words.json').exists() else []


def _norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return re.sub(r'[^a-z0-9]+', '', s)


_NW = [_norm(w['w']) for w in WORDS]


def at(phrase, after=0.0, end=False, lead=0.0):
    """Detik kemunculan pertama frasa setelah `after`. DTW whisper telat ±0,1–0,25 dtk dari onset."""
    toks = [_norm(t) for t in phrase.split() if _norm(t)]
    n = len(toks)
    for i in range(len(WORDS) - n + 1):
        if WORDS[i]['s'] < after - 1e-6:
            continue
        if all(_NW[i + k] == toks[k] or (k == n - 1 and _NW[i + k].startswith(toks[k])) for k in range(n)):
            return round((WORDS[i + n - 1]['e'] if end else WORDS[i]['s']) - lead, 3)
    raise KeyError(f'frasa tidak ketemu: {phrase!r} setelah {after}')


def fr(t):
    """detik -> nomor frame (setengah ke atas, bukan banker's)"""
    return int(t * FPS + 0.5 + 1e-9)


SHELL = '''<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>{cid}</title>
<link rel="stylesheet" href="assets/lib.css">
<script src="assets/vendor/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="{cid}" data-start="0" data-duration="{dur:.4f}" data-width="{W}" data-height="{H}">
<div id="stage">
{body}
</div></div>
<script src="assets/lib.js"></script>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
const T0 = {t0:.4f}, DUR = {dur:.4f};
async function build(){{
await Promise.all([document.fonts.load('700 40px Unbounded'),document.fonts.load('600 40px Unbounded'),document.fonts.load('700 20px Inter'),document.fonts.load('400 20px Inter'),document.fonts.load('400 20px Mono')]);
await Promise.all(Array.from(document.images).map(i => i.decode ? i.decode().catch(()=>{{}}) : 0));
{js}
tl.getChildren(false, true, true).forEach((c) => {{ const st = c.startTime(), tot = c.totalDuration(); if (st + tot - DUR <= 0.0005) return;
  const room = Math.max(0.02, DUR - Math.min(st, DUR - 0.02)); if (st > DUR - 0.02) c.startTime(DUR - 0.02);
  const rep = (c.repeat && c.repeat() > 0) ? c.repeat() : 0; c.duration(rep ? (room - rep * (c.repeatDelay ? c.repeatDelay() : 0)) / (rep + 1) : room); }});
tl._dirty = 1; tl.totalDuration();
tl.to({{}}, {{duration:{dur:.4f}}}, 0);
window.__timelines['{cid}'] = tl;
}}
build();
</script></body></html>
'''

ASSETS = ['lib.css', 'lib.js', 'vendor/gsap.min.js'] + [f'fonts/{x}' for x in
          ['Unbounded-600.woff2', 'Unbounded-700.woff2', 'Inter-400-latin.woff2', 'Inter-700-latin.woff2', 'JetBrainsMono-400.woff2', 'Outfit-500.woff2']]


def write_comp(cid, t0, dur, body, js, css='', media=()):
    d = P / 'comps' / cid
    if d.exists():
        shutil.rmtree(d)
    for sub in ['assets/fonts', 'assets/vendor', 'assets/media']:
        (d / sub).mkdir(parents=True, exist_ok=True)
    for f in ASSETS:
        os.link(P / 'assets' / f, d / 'assets' / f)
    for m in dict.fromkeys(media):          # media dobel (plate sama 2x di 1 beat) dilewati
        dst = d / 'assets/media' / m
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.link(P / 'assets/media' / m, dst)
    html = SHELL.format(cid=cid, t0=t0, dur=dur, W=W, H=H, css=css, body=body, js=js)
    (d / 'index.html').write_text(html)
    (d / 'hyperframes.json').write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    (d / 'meta.json').write_text(json.dumps({"id": cid, "name": cid, "width": W, "height": H, "fps": FPS}, indent=2))
    return d


def video_tag(vid, src, dur, media_start=0.0, track=0, style=''):
    return (f'<video id="{vid}" src="assets/media/{src}" muted playsinline data-start="0.000" data-duration="{dur:.3f}" '
            f'data-media-start="{media_start:.3f}" data-track-index="{track}" style="{style}"></video>')
