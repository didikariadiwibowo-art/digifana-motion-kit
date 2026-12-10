#!/usr/bin/env python3
"""Kartu khusus YT 7 DES 26 (39 trik Claude Code, 4 level). Dipakai koordinator (beats_p0.py) — agen JANGAN ubah file ini.

  trick_card(bid, t0, t1, n, title, icon_name, t_title)  -> kartu 'TRIK n/39' (G, ±2–4 dtk): angka emas 3D, judul chrome + stabilo,
                                                            rel 39 ruas dikelompokkan per level, tumpukan kaca kanan berikon.
  level_card(bid, t0, t1, L, title, sub, t_title)        -> kartu 'LEVEL L/4' (pakai chapter8 total=4) + rentang trik.
"""
from kit import esc
from icons import icon
from nate import G, chapter8, sfx, _hl

LEVELS = [(1, 10), (11, 18), (19, 29), (30, 39)]          # rentang trik per level
LNAME = {1: 'Rapikan setup', 2: 'Cara ngomong ke Claude', 3: 'Kelola kayak karyawan baru', 4: 'Jalanin banyak sekaligus'}

CSS = '''
.tkrail{position:absolute;display:flex;gap:22px;align-items:flex-end}
.tkrail .grp{display:flex;flex-direction:column;gap:10px}
.tkrail .lb{font:400 15px Mono;letter-spacing:.18em;color:rgba(255,255,255,.42);text-transform:uppercase}
.tkrail .lb.on{color:var(--am)}
.tkrail .ticks{display:flex;gap:5px}
.tkrail .ticks i{display:block;width:34px;height:14px;border-radius:5px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.10)}
.tkrail .ticks i.done{background:rgba(255,153,28,.38);border-color:rgba(255,153,28,.45)}
.tkrail .ticks i.on{background:var(--am);border-color:#FFC27A;box-shadow:0 0 22px rgba(255,153,28,.75)}
.tkof{position:absolute;font:700 86px/1 Unbounded;letter-spacing:-.04em;color:rgba(255,255,255,.42)}
.tkt{position:absolute;font:700 82px/1.1 Unbounded;letter-spacing:-.04em;color:#fff}
'''


def level_of(n):
    for k, (a, b) in enumerate(LEVELS, 1):
        if a <= n <= b:
            return k
    return 4


def trick_card(bid, t0, t1, n, title, icon_name='spark', t_title=None, sub=None):
    """Kartu 'TRIK n/39'. title boleh pakai [stabilo] dan \\n. t_title = detik ABSOLUT judul masuk (default t0+0.55)."""
    b = G(bid, t0, t1)
    b.css.append(CSS)
    sfx(b, t0 + 0.04, 'whoosh-short.mp3', -4)
    L = level_of(n)
    tt = t_title if t_title is not None else t0 + 0.55
    tt = max(t0 + 0.35, min(tt, b.t1 - 1.0))
    nn = f'{n:02d}'
    b.raw(f'<div class="eyebrow x" id="tkeb" style="position:absolute;left:96px;top:92px"><b>TRIK {n}/39</b>LEVEL {L} · {esc(LNAME[L])}</div>')
    b.js("IN('#tkeb', 0.12, {x:-30, y:0});")
    b.raw(f'<div id="tkn" class="c8n x" style="left:84px;top:178px;font-size:330px"><span class="goldtxt">{nn}</span></div>')
    b.raw('<div id="tkof" class="tkof x" style="left:640px;top:236px">/39</div>')
    b.js("IN('#tkof', 0.32, {x:-30, y:0, blur:10});")
    b.js("tl.set('#tkn', {autoAlpha:0}, 0);"
         "tl.fromTo('#tkn', {autoAlpha:0, rotationY:-62, rotationX:14, z:-500, scale:1.25, filter:'blur(26px)', transformPerspective:1500},"
         " {autoAlpha:1, rotationY:-9, rotationX:3, z:0, scale:1, filter:'blur(0px)', duration:0.75, ease:'power3.out', immediateRender:false}, F(0.06));"
         "tl.to('#tkn', {rotationY:7, rotationX:-2, duration:DUR, ease:'sine.inOut'}, F(0.82));")
    inner, k = _hl(title, 'tkt')
    b.raw(f'<div id="tkt" class="tkt x" style="left:92px;top:520px;max-width:1160px">{inner}</div>')
    b.js(f"IN('#tkt', {b.L(tt)}, {{y:34, blur:14, d:0.5}});")
    for j in range(k):
        b.js(f"HLW('#tkth{j + 1}', {b.L(tt + 0.3 + j * 0.2)});")
    if sub:
        b.el(esc(sub), 96, 770, cls='abs', t=tt + 0.35, o={'y': 16}, style='font:400 32px/1.4 Inter;color:rgba(255,255,255,.68);max-width:1120px')
    # rel 39 ruas per level
    grp = ''
    for lv, (a, z) in enumerate(LEVELS, 1):
        ticks = ''.join(f'<i class="{"on" if m == n else ("done" if m < n else "")}"></i>' for m in range(a, z + 1))
        grp += f'<div class="grp"><div class="lb{" on" if lv == L else ""}">Level {lv}</div><div class="ticks">{ticks}</div></div>'
    b.raw(f'<div class="tkrail x" id="tkr" style="left:96px;top:868px">{grp}</div>')
    b.js("IN('#tkr .grp', 0.3, {y:14, blur:4, d:0.3, st:0.06});")
    b.js("tl.fromTo('#tkr i.on', {scale:1}, {scale:1.5, duration:0.2, yoyo:true, repeat:1, ease:'power2.out', immediateRender:false}, F(0.9));")
    # tumpukan kaca kanan + ikon trik
    b.raw('<div class="abs p3" style="left:1330px;top:150px;width:520px;height:600px;transform:rotateY(-24deg) rotateX(6deg)">'
          '<div class="gl x" id="tkg1" style="left:56px;top:56px;width:420px;height:520px;transform:translateZ(-160px)"></div>'
          '<div class="gl x" id="tkg2" style="left:28px;top:28px;width:420px;height:520px;transform:translateZ(-80px)"></div>'
          '<div class="gl solid on x" id="tkg3" style="left:0;top:0;width:420px;height:520px;display:flex;flex-direction:column;align-items:center;'
          f'justify-content:center;gap:28px"><span class="tile on" style="width:200px;height:200px;border-radius:52px">{icon(icon_name, 104)}</span>'
          f'<div style="font:700 26px Unbounded;letter-spacing:.06em;color:rgba(255,255,255,.75)">TRIK {nn}</div></div></div>')
    b.js("IN3('#tkg1', 0.2, {ry:-40, z:-400}); IN3('#tkg2', 0.28, {ry:-40, z:-400}); IN3('#tkg3', 0.36, {ry:-50, z:-500, d:0.8});")
    return b


def level_card(bid, t0, t1, L, title, sub=None, t_title=None):
    a, z = LEVELS[L - 1]
    return chapter8(bid, t0, t1, L, title, t_title=t_title, sub=sub or f'Trik {a}–{z}', label='LEVEL', total=4)
