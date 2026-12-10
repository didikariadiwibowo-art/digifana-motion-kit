#!/usr/bin/env python3
"""Agen 1 — pembuka + kebiasaan 1: g02-simpel, g03-bocoran, a04-kita, a06-tesla, w07-vibe, g09-peta8, w10-desktop, g11-effort, g12-aturan.
Semua waktu absolut dari at() (detik take). Gaya ikut beats_p0 (pola Nate Herk, brand DIGIFANA)."""
import math

import kit
from core import at
from icons import icon
from kit import Face, esc
from nate import G
from timeline import T


# ═══════════════════════════ helper lokal (khusus file ini) ═══════════════════════════
def _h(i):
    """'acak' deterministik"""
    return abs(math.sin(i * 12.9898) * 43758.5453) % 1


def _cr(pts, k=1.0):
    """titik -> path cubic (Catmull-Rom). k > 1 = lebih melingkar (kusut)."""
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * k, p1[1] + (p2[1] - p0[1]) / 6 * k)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * k, p2[1] - (p3[1] - p1[1]) / 6 * k)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d


def _gear_svg(size, teeth, stroke='rgba(255,255,255,.55)', fill='rgba(255,255,255,.035)'):
    r_out, r_in, r_hole = 48, 39, 14
    pts = []
    for i in range(teeth):
        a = 2 * math.pi * i / teeth
        da = 2 * math.pi / teeth
        for fr_, r in ((0.0, r_in), (0.12, r_out), (0.45, r_out), (0.57, r_in)):
            pts.append((50 + r * math.cos(a + fr_ * da), 50 + r * math.sin(a + fr_ * da)))
    poly = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + ' Z'
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><path d="{poly}" fill="{fill}" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>'
            f'<circle cx="50" cy="50" r="{r_hole}" fill="none" stroke="{stroke}" stroke-width="2.2"/>'
            f'<circle cx="50" cy="50" r="27" fill="none" stroke="{stroke}" stroke-width="1.2" stroke-dasharray="3 4" opacity=".6"/></svg>')


def mk(w, t, x, y, wd, h, d=0.45, pad=2):
    """stabilo di koordinat plate bebas (sebagian kalimat), biar tiap potongan nyala pas kata diucap"""
    i = w.b.nid('m')
    w.ann.append(f'<div id="{i}" class="mk {"mul" if w.light else ""}" style="left:{x - pad}px;top:{y - 1}px;width:{wd + 2 * pad}px;height:{h + 2}px"></div>')
    w.b.js(f"MARK('#{i}', {w.b.L(t)}, {d});")
    return i


def flipcard(b, sid, x, y, w, h, n, ic, label, t_in, t_flip, sub=None, t_sub=None, ry=0.0, z=0, label_size=32,
             icon_size=58, xmark=False, label_top=None):
    """kartu kaca bernomor yang masuk tertutup (punggung = angka chrome) lalu dibalik pas kata diucap.
    Id: {sid} (pembungkus flip), {sid}c (muka .gl), {sid}i (tile), {sid}s (sub), {sid}k (coretan tile)."""
    tile = 124
    ty = round(h * .2)
    ly = label_top if label_top is not None else ty + tile + 30
    sub_html = (f'<div class="abs" id="{sid}s" style="left:26px;right:26px;top:{ly + 112}px;text-align:center;font:400 23px/1.38 Inter;color:rgba(255,255,255,.66)">{sub}</div>'
                if sub else '')
    L_ = tile + 28
    sx_, sy_ = w / 2 - L_ / 2 * math.cos(math.radians(38)), ty + tile / 2 + L_ / 2 * math.sin(math.radians(38))
    strike = (f'<div class="strike" id="{sid}k" style="left:{sx_:.0f}px;top:{sy_ - 3:.0f}px;width:{L_}px;transform:rotate(-38deg)"></div>'
              if xmark else '')
    front = (f'<div class="gl solid fcf" id="{sid}c" style="inset:0">'
             f'<div class="abs" style="left:28px;top:22px;font:700 60px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{n}</span></div>'
             f'<div class="tile abs" id="{sid}i" style="left:{(w - tile) / 2:.0f}px;top:{ty}px;width:{tile}px;height:{tile}px;border-radius:34px">{icon(ic, icon_size)}</div>{strike}'
             f'<div class="abs" style="left:20px;right:20px;top:{ly}px;text-align:center;font:600 {label_size}px/1.18 Unbounded;letter-spacing:-.025em">{label}</div>{sub_html}</div>')
    back = (f'<div class="gl fcf" style="inset:0;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center">'
            f'<div style="font:700 170px/1 Unbounded;transform:skewX(-9deg)"><span class="chrome" style="opacity:.6">{n}</span></div></div>')
    b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;transform:translateZ({z}px) rotateY({ry}deg)">'
          f'<div class="abs x" id="{sid}" style="inset:0"><div class="abs p3" id="{sid}f" style="inset:0">{front}{back}</div></div></div>')
    # NB: blur (filter) di elemen yang sama dengan preserve-3d bikin 3D-nya gepeng → punggung kartu gak ketutup (kebaca cermin).
    #     Makanya masuk (blur) di pembungkus luar, putaran flip di dalam.
    b.js(f"IN('#{sid}', {b.L(t_in)}, {{y:60, s:.85, blur:12, d:.55}}); tl.set('#{sid}f', {{rotationY:180, transformPerspective:1600}}, 0);"
         f"tl.to('#{sid}f', {{rotationY:0, duration:.75, ease:'back.out(1.25)'}}, F({b.L(t_flip)}));")
    if sub and t_sub is not None:
        b.js(f"IN('#{sid}s', {b.L(t_sub)}, {{y:14, blur:6}});")
    if '.fcf{' not in ''.join(b.css):
        b.css.append('.fcf{backface-visibility:hidden;-webkit-backface-visibility:hidden}')
    return sid


def kwc(b, i, parts, x, y, w, times, size=104, align='center', cls_txt='chrome'):
    """kata kinetik buat mode G: parts = [('teks', emas?)], tiap kata muncul pas detiknya (WORDS)."""
    spans = ''.join(f'<span class="{"goldtxt" if a else cls_txt}" style="display:inline-block;white-space:pre">{esc(tx)} </span>' for tx, a in parts)
    b.raw(f'<div id="{i}" class="abs x" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font:700 {size}px/1.08 Unbounded;letter-spacing:-.045em">{spans}</div>')
    b.js(f"WORDS('#{i} > span', [{', '.join(str(b.L(t)) for t in times)}], {{y:34, d:.45}});")
    return i


def claude_chip(b, text, x, y, t, sz=52, cls='', i=None, a='IN', o=None):
    """chip dengan logo Claude asli"""
    inner = f'{kit.claude(sz, round(sz * .2))}<span>{text}</span>'
    return b.el(inner, x, y, cls=f'chip {cls}', t=t, a=a, o=o or {'y': 20}, i=i or b.nid('cc'), style='padding-left:11px')


def eyb_c(b, text, y, t, i=None):
    """pil eyebrow (titik amber) di tengah layar"""
    i = i or b.nid('eb')
    b.raw(f'<div class="abs x" id="{i}" style="left:0;top:{y}px;width:1920px;display:flex;justify-content:center">'
          f'<span class="eyb" style="position:relative"><i></i>{esc(text)}</span></div>')
    b.js(f"IN('#{i}', {b.L(t)}, {{y:14}});")
    return i


# ═══════════════════════════ g02-simpel ═══════════════════════════
def g02():
    """Kabel kusut + roda gigi di kartu 'yang saya bayangin' → pas 'ternyata' kusutnya ketarik jadi satu garis lurus bercahaya."""
    t0, t1 = T('g02-simpel')
    b = G('g02-simpel', t0, t1)
    b.fade_in = 0.5
    t_pikir, t_cara, t_ribet = at('pikir', 9), at('caranya', 9), at('ribet', 10)
    t_ter = at('ternyata', 11)
    t_lebih, t_simpel = at('lebih', 13.5), at('simple', 14)
    t_mudah = at('mudah', 15.5)
    hd = b.head('Caranya bakal [ribet banget]', at('pertama', 8.5) - 0.1, eyebrow='Awalnya saya pikir', y=56, size=58,
                t_title=t_cara - 0.1, hl=t_ribet - 0.05)
    # kartu kaca 'yang saya bayangin'
    b.glass(560, 228, 800, 580, '<div class="k" style="position:absolute;left:34px;top:28px">YANG SAYA BAYANGIN</div>',
            t=t_pikir - 0.15, cls='solid', o={'ry': -22, 'rx': 10, 'z': -260, 'y': 50}, i='g02card')
    # roda gigi (muter terus) — bagian dari 'ribet'
    for gi, (gx, gy, gs, teeth, dps) in enumerate(((1205, 262, 170, 12, 22), (1124, 372, 104, 9, -34), (606, 660, 128, 10, 18))):
        b.raw(f'<div class="abs x g02gear" id="g02g{gi}" style="left:{gx}px;top:{gy}px;width:{gs}px;height:{gs}px">{_gear_svg(gs, teeth)}</div>')
        b.js(f"POP('#g02g{gi}', {b.L(t_pikir + 0.25 + gi * 0.18)}, {{from:.4}}); SPIN('#g02g{gi}', T0, DUR, {dps});")
    # kabel kusut: path utama (nanti ditarik lurus) + 2 kabel pendamping
    box = (660, 330, 1250, 760)
    n = 18
    pts = [(640, 560)] + [(box[0] + _h(7 + i * 2.31) * (box[2] - box[0]), box[1] + _h(91 + i * 3.17) * (box[3] - box[1])) for i in range(n - 1)] + [(1280, 520)]
    tang = _cr(pts, 2.3)
    ya = 440
    straight = _cr([(330 + (1590 - 330) * i / n, ya) for i in range(n + 1)], 1.0)
    side = []
    for s in (1, 2):
        sp = [(650, 600 - s * 50)] + [(box[0] + _h(300 * s + i * 1.7) * (box[2] - box[0]), box[1] + _h(511 * s + i * 2.9) * (box[3] - box[1])) for i in range(11)] + [(1270, 470 + s * 60)]
        side.append(_cr(sp, 2.0))
    b.raw(f'<svg class="abs x" id="g02svg" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;overflow:visible">'
          f'<path id="g02s1" d="{side[0]}" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="2.4" stroke-linecap="round"/>'
          f'<path id="g02s2" d="{side[1]}" fill="none" stroke="rgba(255,255,255,.16)" stroke-width="2" stroke-linecap="round"/>'
          f'<path id="g02t" d="{tang}" fill="none" stroke="rgba(255,255,255,.78)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path id="g02st" d="M330 {ya} L1590 {ya}" fill="none" stroke="none"/></svg>')
    b.js(f"DRAW('#g02s1', {b.L(t_pikir + 0.1)}, 1.3); DRAW('#g02s2', {b.L(t_pikir + 0.3)}, 1.3); DRAW('#g02t', {b.L(t_pikir)}, {max(0.8, t_ribet + 0.5 - t_pikir):.2f});")
    # pas 'ternyata': kartu & gir keluar, kabel ketarik lurus jadi garis amber
    b.js(f"OUT3('#g02card', {b.L(t_ter - 0.2)}, {{ry:20, z:-300, d:.4}}); OUT('.g02gear', {b.L(t_ter - 0.15)}, {{s:.6, d:.35}});"
         f"FOUT('#g02s1, #g02s2', {b.L(t_ter - 0.2)}, .3); OUT('#{hd}', {b.L(t_ter - 0.2)});"
         f"tl.to('#g02t', {{attr:{{d:{straight!r}}}, stroke:'#FFB347', strokeWidth:6, duration:1.0, ease:'power3.inOut'}}, F({b.L(t_ter - 0.05)}));")
    # sinar di belakang garis + ujung bercahaya + titik cahaya jalan
    b.raw(f'<div class="abs x" id="g02beam" style="left:300px;top:{ya - 30}px;width:1320px;height:60px;border-radius:30px;'
          f'background:radial-gradient(ellipse 50% 50% at 50% 50%,rgba(255,153,28,.55),rgba(255,153,28,0) 72%);filter:blur(8px)"></div>')
    b.js(f"FADE('#g02beam', {b.L(t_ter + 0.7)}, .5);")
    for k, ex in enumerate((330, 1590)):
        b.raw(f'<div class="abs x g02node" id="g02n{k}" style="left:{ex - 16}px;top:{ya - 16}px;width:32px;height:32px;border-radius:50%;'
              f'background:radial-gradient(circle,#FFE2B0,#FF991C 60%);box-shadow:0 0 0 6px rgba(255,153,28,.18),0 0 30px rgba(255,153,28,.9)"></div>')
    b.js(f"POP('#g02n0', {b.L(t_ter + 0.8)}, {{from:.2}}); POP('#g02n1', {b.L(t_ter + 0.95)}, {{from:.2}});")
    b.raw('<div class="pulse" id="g02p"></div>')
    b.js(f"TRAVEL('#g02p', '#g02st', {b.L(t_ter + 1.05)}, 1.1); TRAVEL('#g02p', '#g02st', {b.L(t_mudah)}, 1.0);")
    # teks besar: "Ternyata lebih simpel."
    kwc(b, 'g02ter', [('Ternyata', 0)], 0, 528, 1920, [t_ter - 0.05], size=58)
    kwc(b, 'g02big', [('lebih', 0), ('simpel.', 1)], 0, 604, 1920, [t_lebih - 0.1, t_simpel - 0.1], size=128)
    b.el('dan <b style="color:#fff">lebih mudah</b> dari yang saya bayangin', 0, 780, 1920, cls='abs', t=t_mudah - 0.12, o={'y': 18, 'blur': 8},
         style='text-align:center;font:400 36px/1.3 Inter;color:rgba(255,255,255,.66)')
    b.build()


# ═══════════════════════════ g03-bocoran ═══════════════════════════
def g03():
    """Pola 2: dua kartu bernomor flip. 1 'Perintahnya pendek-pendek' · 2 'Sopan banget sama AI'. Chip Claude/Codex/LLM lain pas disebut."""
    t0, t1 = T('g03-bocoran')
    b = G('g03-bocoran', t0, t1)
    b.fade_out = 0.5
    t_per, t_pend, t_ser = at('perintah', 18), at('pendek-pendek', 19), at('seribet', 21)
    t_dan, t_ngob = at('dan dia pun', 23), at('ngobrol', 24)
    t_cl, t_cx, t_llm = at('cloud', 25), at('kodek', 25), at('allm', 26)
    t_sop = at('sopan', 27.5)
    eyb_c(b, 'Cara dia pakai AI', 70, t_per - 0.2)
    w, h, gap = 520, 500, 90
    x0 = 960 - (2 * w + gap) / 2
    flipcard(b, 'g03a', x0, 200, w, h, 1, 'chat', 'Perintahnya<br>pendek-pendek', t_per - 0.1, t_pend - 0.25,
             sub='Gak seribet yang saya bayangin', t_sub=t_ser - 0.15, ry=5, label_size=36)
    b.lit('#g03ac', t_pend + 0.4)
    b.lit('#g03ai', t_pend + 0.4)
    b.js(f"PULSE('#g03ac', {b.L(t_pend + 0.4)}, 1.04);")
    flipcard(b, 'g03b', x0 + w + gap, 200, w, h, 2, 'smile', 'Sopan banget<br>sama AI', t_dan - 0.1, t_sop - 0.3,
             ry=-5, label_size=36)
    b.js(f"OFF('#g03ac', {b.L(t_ngob)}); OFF('#g03ai', {b.L(t_ngob)});")
    b.lit('#g03bc', t_sop + 0.1)
    b.lit('#g03bi', t_sop + 0.1)
    # baris "ngobrol sama": Claude · Codex · LLM lain
    cx2 = x0 + w + gap
    b.el('NGOBROL SAMA', cx2, 728, cls='lab', t=t_ngob - 0.1, a='FADE', style='color:rgba(255,255,255,.55)')
    claude_chip(b, 'Claude', cx2 - 4, 766, t_cl - 0.12, sz=52, a='POP', o={'from': .6})
    b.chip('Codex', cx2 + 206, 766, t=t_cx - 0.1, ic='term', a='POP', o={'from': .6})
    b.chip('LLM lain', cx2 + 406, 766, t=t_llm - 0.12, ic='bot', a='POP', o={'from': .6})
    b.build()


# ═══════════════════════════ a04-kita (muka) ═══════════════════════════
def a04():
    """Muka. Kiri: kata kinetik 'Beda sama kita'. Kanan: kartu banding DIA (sopan) vs KITA (simbol sensor). Chip 'Saya juga pernah'."""
    t0, t1 = T('a04-kita')
    f = Face('a04-kita', t0, t1)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.3) 25%,rgba(6,6,6,0) 36%,rgba(6,6,6,0) 66%,rgba(6,6,6,.4) 76%,rgba(6,6,6,.82) 100%)', t=t0 + 0.05)
    t_beda, t_sama, t_kita = at('beda', 28.9), at('dengan', 29.3), at('kita', 29.5)
    t_mecut, t_kotor = at('mecut', 31), at('kata-kata', 32.8)
    t_gue = at('gue juga', 34)
    f.kw([('Beda', 0), ('sama', 0), ('kita', 1)], 64, 330, [t_beda - 0.1, t_sama - 0.1, t_kita - 0.1], w=500, size=72)
    dia = (f'<div class="row" style="gap:18px"><span class="tile on" id="a04dt" style="width:64px;height:64px;border-radius:18px">{icon("smile", 34)}</span>'
           f'<div><div class="k">DIA</div><div class="h" style="font-size:29px;margin-top:4px">Sopan banget sama AI</div></div></div>')
    f.glass(1372, 268, 500, None, dia, t=t0 + 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a04c')
    kita = (f'<div class="k" style="color:rgba(255,255,255,.55)">KITA</div>'
            f'<div class="h" style="font-size:29px;margin-top:4px">Kalau lagi mecut AI…</div>'
            f'<div id="a04bb" style="margin-top:18px;display:inline-flex;align-items:center;padding:14px 24px;border-radius:22px 22px 6px 22px;'
            f'background:rgba(255,90,78,.13);border:1.5px solid rgba(255,90,78,.65);box-shadow:0 0 30px rgba(255,90,78,.25);'
            f'font:700 50px/1 Mono;letter-spacing:.06em;color:#FF8A80"><span id="a04sym">#@!%&*</span></div>')
    f.glass(1372, 436, 500, None, kita, t=t_mecut - 0.2, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 40}, i='a04k')
    f.js(f"POP('#a04bb', {f.L(t_kotor - 0.15)}, {{from:.5}}); TYPE('#a04sym', {f.L(t_kotor - 0.05)}, '#@!%&*', 14);"
         f"TO('#a04c', {f.L(t_mecut - 0.15)}, {{opacity:.5}}, .4); OFF('#a04dt', {f.L(t_mecut - 0.15)});")
    f.chip('Saya juga pernah', 64, 520, t=t_gue - 0.1, ic='hand', o={'y': 20})
    f.build()


# ═══════════════════════════ a06-tesla (muka) ═══════════════════════════
def a06():
    """Muka. Kiri: 'Tesla' + chip 'punya Elon Musk'. Kanan: kartu 'dia yang ngurusin' + jalan + mobil nyetir sendiri. Tanpa 'mobil terbang'."""
    t0, t1 = T('a06-tesla')
    f = Face('a06-tesla', t0, t1)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.3) 25%,rgba(6,6,6,0) 36%,rgba(6,6,6,0) 66%,rgba(6,6,6,.4) 76%,rgba(6,6,6,.82) 100%)', t=t0 + 0.05)
    t_tesla, t_elon = at('Tesla', 51), at('Elon', 52)
    t_ngur, t_mobil = at('ngurusin', 55), at('mobil', 55.5)
    t_nyetir = at('nyetir', 57)
    f.el('<i></i>TAHU KAN?', 64, 262, cls='eyb', t=t_tesla - 0.45, o={'y': 14})
    f.kw([('Tesla', 0)], 64, 322, [t_tesla - 0.1], w=500, size=100)
    f.chip('punya Elon Musk', 64, 452, t=t_elon - 0.12, ic='user', o={'y': 20})
    road = ''.join(f'<i style="left:{k * 120}px"></i>' for k in range(9))
    card = (f'<div class="k">TUGAS DIA DI TESLA</div>'
            f'<div class="h" style="font-size:34px;margin-top:10px;line-height:1.22">Ngurusin mobil Tesla</div>'
            f'<div class="a06rd" style="margin-top:22px"><div class="a06ln" id="a06ln">{road}</div>'
            f'<div class="tile" id="a06car" style="position:absolute;left:150px;top:13px;width:92px;height:92px;border-radius:26px">{icon("car", 50)}</div></div>'
            f'<div id="a06sd" class="p" style="margin-top:20px;font-size:28px">supaya bisa <span class="hlw" id="a06h"><i></i><b>nyetir sendiri</b></span></div>')
    f.glass(1376, 330, 492, None, card, t=t_ngur - 0.25, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a06c')
    f.css.append('.a06rd{position:relative;height:118px;border-radius:20px;overflow:hidden;background:linear-gradient(180deg,rgba(255,255,255,.03),rgba(255,255,255,.07));'
                 'border:1.5px solid rgba(255,255,255,.09)}'
                 '.a06ln{position:absolute;left:0;top:57px;width:1200px;height:4px}'
                 '.a06ln i{position:absolute;top:0;width:58px;height:4px;border-radius:2px;background:rgba(255,255,255,.35)}')
    f.js(f"IN('#a06sd', {f.L(t_nyetir - 0.6)}, {{y:14, blur:6}}); HLW('#a06h', {f.L(t_nyetir - 0.05)});"
         f"ON('#a06car', {f.L(t_nyetir - 0.05)}); PULSE('#a06car', {f.L(t_nyetir - 0.05)}, 1.1);"
         f"tl.fromTo('#a06ln', {{x:0}}, {{x:-600, duration:DUR, ease:'none', immediateRender:false}}, 0);"
         f"FLOAT('#a06c', T0, DUR, 5, 6);")
    f.build()


# ═══════════════════════════ w07-vibe ═══════════════════════════
def w07():
    """Pola 5: plate x-vibe (postingan asli Feb 2025) + stabilo pas diucap; kartu definisi vibe coding di kanan."""
    t0, t1 = T('w07-vibe')
    b = G('w07-vibe', t0, t1)
    b.fade_in = 0.5
    t_dia, t_salah = at('Dia juga', 61.5), at('salah satu', 62)
    t_vibe = at('vibe', 64.5)
    t_vibe2, t_bikin, t_ngob = at('vibe', 66), at('bikin aplikasi', 67), at('ngobrol', 68)
    t_tanpa, t_nulis = at('Tanpa', 69.5), at('nulis', 70.5)
    b.head('Salah satu yang pertama ngenalin [vibe coding]', t_dia, eyebrow='Karpathy', y=48, size=50, t_title=t_salah - 0.1, hl=t_vibe - 0.05)
    w = b.window('x-vibe', 200, 196, 940, 660, t_dia + 0.25, url='x.com/karpathy', ry=10, rx=3)
    w.mark(t_vibe - 0.05, 'vibe coding')
    w.mark(t_tanpa - 0.1, 'forget that the code even exists', d=0.6)
    b.srcpill('x.com/karpathy · Feb 2025', 220, 884, t_dia + 0.9)

    # definisi: label + 3 baris kaca bertumpuk, masing-masing masuk pas diucap
    eyb = b.el('<i></i>VIBE CODING ITU…', 1236, 326, cls='eyb', t=t_vibe2 - 0.15, o={'y': 14})
    rows = [('w07r1', 'app', 'Bikin aplikasi', t_bikin - 0.12), ('w07r2', 'chat', 'Cuma ngobrol sama AI', t_ngob - 0.2),
            ('w07r3', 'code', 'Tanpa nulis kodenya', t_tanpa - 0.05)]
    for k, (i, ic, text, tt) in enumerate(rows):
        inner = (f'<div class="row" style="gap:22px;height:100%"><span class="tile" id="{i}t" style="width:80px;height:80px;border-radius:24px;position:relative">{icon(ic, 42)}</span>'
                 f'<div style="font:700 32px/1.2 Inter">{text}</div></div>')
        b.glass(1232, 394 + k * 132, 580, 112, inner, t=tt, cls='dark', o={'ry': -26, 'rx': 6, 'z': -200, 'x': 40, 'y': 0},
                style='padding:0 26px', i=i)
    b.js(f"ON('#w07r1, #w07r1t', {b.L(t_bikin)}); PULSE('#w07r1t', {b.L(t_bikin)}, 1.12); OFF('#w07r1, #w07r1t', {b.L(t_ngob + 0.1)});"
         f"ON('#w07r2, #w07r2t', {b.L(t_ngob + 0.1)}); PULSE('#w07r2t', {b.L(t_ngob + 0.1)}, 1.12); OFF('#w07r2, #w07r2t', {b.L(t_nulis - 0.05)});"
         f"ON('#w07r3t', {b.L(t_nulis - 0.05)}, 'bad'); ON('#w07r3', {b.L(t_nulis - 0.05)}, 'bad');")
    # coretan di tile kode
    b.css.append('#w07r3t::after{content:"";position:absolute;left:-8px;top:37px;width:96px;height:6px;border-radius:3px;background:#FF5A4E;'
                 'box-shadow:0 0 14px rgba(255,90,78,.8);transform:rotate(-38deg) scaleX(var(--sx,0));transform-origin:50% 50%}')
    b.js(f"tl.set('#w07r3t', {{'--sx':0}}, 0); tl.to('#w07r3t', {{'--sx':1, duration:.35, ease:'power3.out'}}, F({b.L(t_nulis + 0.05)}));")
    b.build()


# ═══════════════════════════ g09-peta8 ═══════════════════════════
def g09():
    """Pola 4: ringmap 8 KEBIASAAN, pill muncul beruntun; chip sumber 'postingan X' & 'komentar Hacker News' pas disebut."""
    t0, t1 = T('g09-peta8')
    b = G('g09-peta8', t0, t1)
    t_rang, t_8, t_keb = at('rangkum', 82.3), at('8', 82.5), at('kebiasaan', 82.8)
    t_dari, t_post, t_kom, t_ming = at('dari postingan', 84), at('postingan', 84.5), at('komentar', 85), at('minggu', 86)
    t_share, t_vibe, t_cl = at('share', 89), at('pubcoding', 92), at('cloud', 93)
    items = ['Cuma ngobrol', 'Bahasa sederhana', 'Perintah pendek', 'Minta gambar', 'Tes sendiri', 'Kesel? Bikin solusi', 'Saring dulu', 'Bagi datanya']
    order = [0, 4, 1, 5, 2, 6, 3, 7]          # kiri-kanan bergantian biar nyebar rata
    tt = {k: t_keb + 0.05 + j * 0.2 for j, k in enumerate(order)}
    on = {k: t_share - 0.1 + k * 0.17 for k in range(8)}
    eyb_c(b, 'Di video ini saya rangkum', 92, t_rang - 0.1)
    b.ringmap('8', 'KEBIASAAN', [dict(text=s, t=tt[k], on=on[k]) for k, s in enumerate(items)], t_8 - 0.2, cx=960, cy=450, r=190,
              colx=(150, 1390), pill_w=380)
    b.el('<i></i>RANGKUMAN DARI', 0, 712, 1920, cls='abs', t=t_dari - 0.15, a='FADE', i='g09lab', out=t_vibe - 0.35,
         style='display:flex;justify-content:center;font:400 16px Mono;letter-spacing:.18em;color:rgba(255,255,255,.55)')
    src = ('<div class="row" style="gap:18px;justify-content:center">'
           '<span class="chip sm g09c" id="g09s1" style="position:relative"><span class="ci">' + icon('file', 22, 2) + '</span><span>Postingan X</span></span>'
           '<span class="chip sm g09c" id="g09s2" style="position:relative"><span class="ci">' + icon('comment', 22, 2) + '</span><span>Komentar Hacker News</span></span>'
           '<span class="chip sm g09c" id="g09s3" style="position:relative"><span class="ci">' + icon('calendar', 22, 2) + '</span><span>Beberapa minggu terakhir</span></span></div>')
    b.raw(f'<div class="abs x" id="g09src" style="left:0;top:752px;width:1920px">{src}</div>')
    b.js(f"POP('#g09s1', {b.L(t_post - 0.12)}, {{from:.6}}); POP('#g09s2', {b.L(t_kom - 0.12)}, {{from:.6}}); POP('#g09s3', {b.L(t_ming - 0.3)}, {{from:.6}});")
    b.js(f"OUT('#g09src', {b.L(t_vibe - 0.35)});")
    b.raw(f'<div class="abs x" id="g09cl" style="left:0;top:752px;width:1920px;display:flex;justify-content:center">'
          f'<span class="chip on" style="position:relative;padding-left:11px">{kit.claude(52, 10)}<span>Proses vibe coding dia bareng Claude</span></span></div>')
    b.js(f"IN('#g09cl', {b.L(t_vibe - 0.1)}, {{y:20, blur:8}});")
    b.build()


# ═══════════════════════════ w10-desktop ═══════════════════════════
def w10():
    """Pola 5: plate x-hackertube, stabilo per potongan kalimat 'I use Claude Code (desktop app for Mac), Opus 5.5 on Medium effort' + kartu setup."""
    t0, t1 = T('w10-desktop')
    b = G('w10-desktop', t0, t1)
    t_nah, t_carp, t_cc = at('nah', 98.6), at('Carpati', 98.8), at('cloud code', 99.5)
    t_desk, t_mac = at('desktop', 100.8), at('Mac-nya', 101.4)
    t_opus = at('Opus', 102.5)
    t_peng, t_eff, t_med = at('pengaturan', 105), at('effortnya', 105.5), at('medium', 107)
    t_jar, t_max = at('jarang', 108), at('max', 108.6)
    b.head('Karpathy pakai [Claude Code] di Mac', t_nah, eyebrow='Alatnya', y=48, size=50, t_title=t_carp - 0.1, hl=t_cc - 0.05)
    w = b.window('x-hackertube', 150, 196, 940, 660, t_nah + 0.2, url='x.com/karpathy', ry=10, rx=3)
    w.cam(t_carp + 0.2, 300, 455, 1.0, d=1.0)
    mk(w, t_cc - 0.05, 15.5, 455, 141, 20)                 # I use Claude Code
    mk(w, t_desk - 0.05, 160, 455, 175, 20, d=0.6)        # (desktop app for Mac),
    mk(w, t_opus - 0.08, 338.5, 455, 71, 20)              # Opus 5.5
    mk(w, t_med - 0.1, 412.5, 455, 136, 20)               # on Medium effort
    w.rbox(t_med - 0.05, 412.5, 455, 136, 20, pad=5)       # kotak sorot 'on Medium effort' (tanpa punch-in: z>1 motong kalimatnya)
    b.srcpill('x.com/karpathy · Nov 2026', 170, 884, t_nah + 0.9)

    b.el('<i></i>SETUP DIA', 1184, 222, cls='eyb', t=t_cc - 0.3, o={'y': 14})

    def rowg(i, lead, title, sub, t, sub_id=None):
        inner = (f'<div class="row" style="gap:22px;height:100%">{lead}'
                 f'<div><div style="font:700 32px/1.15 Inter">{title}</div>'
                 f'<div {f"id={chr(34)}{sub_id}{chr(34)}" if sub_id else ""} style="font:400 23px Inter;color:rgba(255,255,255,.62);margin-top:4px">{sub}</div></div></div>')
        return b.glass(1180, 0, 620, 124, inner, t=t, cls='dark', o={'ry': -26, 'rx': 6, 'z': -200, 'x': 40, 'y': 0}, style='padding:0 26px', i=i)
    rowg('w10r1', f'<span class="tile" style="width:80px;height:80px;border-radius:24px">{icon("laptop", 42)}</span>', 'Claude Code',
         'aplikasi desktop · Mac', t_cc - 0.12, sub_id='w10r1s')
    rowg('w10r2', kit.claude(80, 17), 'Opus 5.5', 'modelnya', t_opus - 0.15)
    seg = ''.join(f'<span class="w10sg" id="w10e{k}">{s_}</span>' for k, s_ in enumerate(['LOW', 'MEDIUM', 'HIGH', 'XHIGH', 'MAX']))
    eff = (f'<div class="k" style="color:rgba(255,255,255,.6)">PENGATURAN EFFORT</div>'
           f'<div class="w10seg" style="margin-top:14px;position:relative">{seg}'
           f'<div class="strike" id="w10sk" style="left:auto;right:10px;top:30px;width:100px;transform:rotate(-14deg)"></div></div>')
    b.glass(1180, 0, 620, None, eff, t=t_peng - 0.12, cls='dark', o={'ry': -26, 'rx': 6, 'z': -200, 'x': 40, 'y': 0},
            style='padding:24px 22px 22px', i='w10r3')
    b.css.append('#w10r1{top:280px !important}#w10r2{top:420px !important}#w10r3{top:560px !important}'
                 '.w10seg{display:flex;gap:6px;padding:6px;border-radius:18px;background:rgba(0,0,0,.35);border:1.5px solid rgba(255,255,255,.1)}'
                 '.w10sg{flex:1;height:58px;border-radius:13px;display:flex;align-items:center;justify-content:center;font:400 18px Mono;letter-spacing:.04em;color:rgba(255,255,255,.55)}'
                 '.w10sg.on{background:#FF991C;color:#0A0A0A;font-weight:700;box-shadow:0 0 26px rgba(255,153,28,.55)}'
                 '.w10sg.dim{color:rgba(255,120,110,.85)}')
    b.js(f"IN('#w10r1s', {b.L(t_desk - 0.1)}, {{y:10, blur:6}}); PULSE('#w10r2 .claude', {b.L(t_opus + 0.2)}, 1.12);"
         f"ON('#w10e1', {b.L(t_med - 0.08)}); PULSE('#w10e1', {b.L(t_med - 0.08)}, 1.12); ON('#w10r3', {b.L(t_med - 0.08)});"
         f"ON('#w10e4', {b.L(t_jar - 0.05)}, 'dim'); STRIKE('#w10sk', {b.L(t_max - 0.3)});")
    b.build()


# ═══════════════════════════ g11-effort ═══════════════════════════
def g11():
    """Slider effort 3D (LOW..MAX) + bar 'waktu mikir'. Kenop lari ke MAX pas 'makin tinggi makin bagus', balik ke MEDIUM pas 'ternyata enggak'."""
    t0, t1 = T('g11-effort')
    b = G('g11-effort', t0, t1)
    t_eff, t_peng, t_sebe, t_mikir = at('effort', 109.6), at('pengaturan', 110.3), at('seberapa', 111.3), at('mikir', 112.4)
    t_jawab = at('jawab', 113.6)
    t_bany, t_tinggi, t_bagus = at('banyak orang', 114.9), at('tinggi', 116.5), at('bagus', 118)
    t_ter, t_engg = at('ternyata', 118.2), at('enggak', 118.6)
    t_karp, t_med, t_sehari = at('karpati', 119.4), at('medium', 121.2), at('sehari-hari', 122.3)
    b.head('Effort = seberapa lama Claude [mikir]', t_eff - 0.1, eyebrow='Apa itu effort?', y=52, size=56, t_title=t_sebe - 0.1, hl=t_mikir - 0.05)
    names = ['LOW', 'MEDIUM', 'HIGH', 'XHIGH', 'MAX']
    PW, PH = 1360, 400
    nx = [130 + i * 275 for i in range(5)]                 # x takik (relatif panel)
    ty = 118                                                # y rel
    fills = [0.1, 0.3, 0.52, 0.76, 1.0]
    notches = ''.join(f'<div class="g11n" style="left:{x - 4}px;top:{ty - 26}px"></div>'
                      f'<div class="g11l" id="g11l{k}" style="left:{x - 100}px;top:{ty + 44}px">{names[k]}</div>' for k, x in enumerate(nx))
    panel = (f'<div class="k" style="position:absolute;left:44px;top:30px">EFFORT</div>'
             f'<div class="g11tr" style="left:{nx[0]}px;top:{ty - 8}px;width:{nx[-1] - nx[0]}px"><i id="g11fill"></i></div>{notches}'
             f'<div class="g11kb" id="g11kb" style="left:{nx[0] - 38}px;top:{ty - 38}px"></div>'
             f'<div class="row" style="position:absolute;left:44px;top:262px;gap:18px"><span class="tile" id="g11ck" style="width:70px;height:70px;border-radius:20px">{icon("clock", 36)}</span>'
             f'<div style="font:400 20px Mono;letter-spacing:.16em;color:rgba(255,255,255,.65);width:170px">WAKTU<br>MIKIR</div></div>'
             f'<div class="g11bar" style="left:330px;top:284px;width:{PW - 330 - 60}px"><i id="g11tm"></i></div>'
             f'<div class="g11tag" id="g11tag" style="left:{nx[1] - 180}px;top:{ty - 168}px"><b>Karpathy</b> · sehari-hari</div>')
    b.raw(f'<div class="abs p3" style="left:{960 - PW / 2}px;top:268px;width:{PW}px;height:{PH}px;transform:rotateX(16deg)">'
          f'<div class="gl solid x" id="g11p" style="inset:0">{panel}</div></div>')
    b.css.append('.g11tr{position:absolute;height:16px;border-radius:8px;background:rgba(0,0,0,.55);box-shadow:inset 0 2px 6px rgba(0,0,0,.8),0 1px 0 rgba(255,255,255,.08);overflow:hidden}'
                 '.g11tr i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:8px;background:linear-gradient(90deg,#B86A08,#FF991C);transform-origin:0 50%;transform:scaleX(0)}'
                 '.g11n{position:absolute;width:8px;height:14px;border-radius:3px;background:rgba(255,255,255,.28)}'
                 '.g11l{position:absolute;width:200px;text-align:center;font:400 24px Mono;letter-spacing:.08em;color:rgba(255,255,255,.55)}'
                 '.g11l.on{color:#0A0A0A;font-weight:700}'
                 '.g11l.on::before{content:"";position:absolute;left:50%;top:-6px;width:150px;height:44px;margin-left:-75px;border-radius:12px;background:#FF991C;z-index:-1;box-shadow:0 0 28px rgba(255,153,28,.6)}'
                 '.g11l.dim{color:rgba(255,255,255,.85)}'
                 '.g11kb{position:absolute;width:76px;height:76px;border-radius:50%;transform:translateZ(40px);'
                 'background:radial-gradient(circle at 38% 30%,#FFF2D8 0%,#FFC266 22%,#FF991C 58%,#C46F07 100%);'
                 'box-shadow:0 0 0 6px rgba(255,153,28,.16),0 0 46px rgba(255,153,28,.75),0 18px 30px rgba(0,0,0,.7),inset 0 -6px 12px rgba(120,60,0,.5)}'
                 '.g11bar{position:absolute;height:26px;border-radius:13px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.1);overflow:hidden}'
                 '.g11bar i{position:absolute;left:0;top:0;bottom:0;width:100%;background:repeating-linear-gradient(90deg,rgba(255,255,255,.85) 0 18px,rgba(255,255,255,.55) 18px 22px);transform-origin:0 50%;transform:scaleX(0)}'
                 '.g11tag{position:absolute;width:360px;height:64px;border-radius:18px;display:flex;align-items:center;justify-content:center;gap:8px;'
                 'background:rgba(12,12,12,.95);border:1.5px solid rgba(255,170,70,.9);box-shadow:0 0 30px rgba(255,153,28,.4),0 20px 40px rgba(0,0,0,.6);font:400 27px Inter;color:#fff;transform:translateZ(60px)}'
                 '.g11tag b{color:#FF991C}')
    trk = nx[-1] - nx[0]

    def go(t, k, d=0.8):
        b.js(f"tl.to('#g11kb', {{x:{nx[k] - nx[0]}, duration:{d}, ease:'power3.inOut'}}, F({b.L(t)}));"
             f"tl.to('#g11fill', {{scaleX:{(nx[k] - nx[0]) / trk:.4f}, duration:{d}, ease:'power3.inOut'}}, F({b.L(t)}));"
             f"tl.to('#g11tm', {{scaleX:{fills[k]}, duration:{d + 0.2}, ease:'power2.out'}}, F({b.L(t)}));")
    b.js(f"IN3('#g11p', {b.L(t_peng - 0.2)}, {{ry:-18, rx:24, z:-300, y:60, d:.8}});")
    b.ilus('ILUSTRASI', t=t_peng + 0.3)
    go(t_peng + 0.6, 0, 0.5)                               # kenop + bar sedikit
    go(t_mikir - 0.1, 2, 1.3)                              # makin lama mikir → bar makin panjang
    b.pulse('#g11ck', t_mikir + 0.3, 1.12)
    go(t_jawab - 0.05, 0, 0.9)
    # kebanyakan orang ngira…
    b.raw(f'<div class="abs x" id="g11who" style="left:{960 - PW / 2 + 20}px;top:720px;display:flex;align-items:center;gap:18px">'
          f'<span class="tile" style="width:74px;height:74px;border-radius:22px">{icon("users", 40)}</span>'
          f'<div style="font:400 30px Inter;color:rgba(255,255,255,.7)">Banyak orang ngira:</div>'
          f'<div id="g11myth" style="position:relative;font:700 34px Inter;color:#fff">makin tinggi, makin bagus'
          f'<div class="strike" id="g11sk" style="left:-8px;top:20px;width:calc(100% + 16px)"></div></div></div>')
    b.js(f"IN('#g11who', {b.L(t_bany - 0.1)}, {{y:20, blur:8}}); IN('#g11myth', {b.L(t_tinggi - 0.5)}, {{x:20, y:0, blur:8}});")
    go(t_tinggi - 0.4, 4, 1.3)
    b.lit('#g11l4', t_tinggi + 0.8, 'dim')
    b.js(f"STRIKE('#g11sk', {b.L(t_engg - 0.05)}); TO('#g11who', {b.L(t_engg + 0.3)}, {{opacity:.45}}, .4);")
    b.unlit('#g11l4', t_karp)
    go(t_karp + 0.5, 1, 1.1)
    b.lit('#g11l1', t_med - 0.1)
    b.pulse('#g11kb', t_med - 0.05, 1.18)
    b.js(f"POP('#g11tag', {b.L(at('untuk', 121.5) - 0.1)}, {{from:.6}});")
    b.build()


# ═══════════════════════════ g12-aturan ═══════════════════════════
def g12():
    """Fase 1: 3 kartu aturan (gak baca/nulis kode, gak ngetik di terminal) + plate blog (stabilo per potongan).
    Fase 2: 'Kerjaannya cuma ngobrol sama Claude'. Fase 3: hub Claude → server/kode/terminal/keamanan."""
    t0, t1 = T('g12-aturan')
    b = G('g12-aturan', t0, t1)
    t_terus, t_aturan, t_pegang = at('terus', 123.2), at('aturan', 124), at('pegang', 125)
    t_mempu, t_file = at('mempunyai', 127), at('file', 129)
    t_baca, t_nulis, t_ngetik, t_term = at('baca', 131), at('nulis', 132.2), at('ngetik', 134.4), at('terminalnya', 135.4)
    t_kerja, t_ngob = at('Kerjaan', 136.3), at('ngobrol', 137)
    t_ngob2, t_cl = at('ngobrol', 138.7), at('Cloud', 139.4)
    t_semua, t_teknis, t_layar, t_serah, t_cl2 = at('semua', 140), at('teknis', 140.7), at('layar', 141.5), at('serahkan', 142.2), at('Cloud', 143)
    hd = b.head('Aturan yang udah lama dia [pegang]', t_terus, eyebrow='Kebiasaan 1', y=52, size=54, t_title=t_aturan - 0.1, hl=t_pegang - 0.05)
    # fase 1: tiga kartu aturan (masuk tertutup, dibuka pas diucap)
    cw, ch, gap = 290, 400, 28
    x0 = 104
    specs = [('eye', 'Gak baca<br>kode', t_baca - 0.32), ('pen', 'Gak nulis<br>kode', t_nulis - 0.3), ('term', 'Gak ngetik di<br>terminal', t_ngetik - 0.35)]
    for k, (ic, lab, tf) in enumerate(specs):
        flipcard(b, f'g12c{k}', x0 + k * (cw + gap), 300, cw, ch, k + 1, ic, lab, t_pegang + 0.15 + k * 0.15, tf,
                 ry=(1 - k) * 5, z=-abs(k - 1) * 30, label_size=29, icon_size=56, xmark=True)
        b.js(f"STRIKE('#g12c{k}k', {b.L(tf + 0.55)}); ON('#g12c{k}i', {b.L(tf + 0.55)}, 'bad'); PULSE('#g12c{k}c', {b.L(tf + 0.55)}, 1.04);")
    # plate blog (EDIT paragraf)
    w = b.window('blog', 1090, 262, 740, 520, t_mempu - 0.1, url='karpathy.bearblog.dev/hacker-tube', ry=-10, rx=3, view=(550, 1420, 1.48))
    w.cam(t_file, 550, 1450, 1.48, d=1.2)
    mk(w, t_baca - 0.05, 460.7, 1419.7, 128, 19)            # read/write code
    mk(w, t_ngetik - 0.05, 600, 1419.7, 226.3, 19, d=0.55)  # run commands in a terminal
    w.mark(t_ngob - 0.1, 'I only talk to Claude and have it do everything', d=0.7)
    b.srcpill('karpathy.bearblog.dev · Nov 2026', 1110, 824, t_mempu + 0.5)
    # fase 2: kerjaannya cuma ngobrol
    b.js(''.join(f"ON('#g12c{k}c', {b.L(t_kerja - 0.15)}, 'dim');" for k in range(3)))
    b.to('#g12c0, #g12c1, #g12c2', t_kerja - 0.15, {'opacity': 0.35, 'filter': 'blur(5px)'}, 0.45)
    chat = (f'<div class="row" style="gap:30px"><span class="tile on" id="g12ct" style="width:128px;height:128px;border-radius:36px">{icon("chat", 66)}</span>'
            f'<div><div class="k">KERJAANNYA CUMA</div>'
            f'<div style="font:700 52px/1.12 Unbounded;letter-spacing:-.035em;margin-top:10px"><span class="hlw" id="g12h"><i></i><b>Ngobrol</b></span><br>'
            f'<span style="display:inline-flex;align-items:center;gap:16px">sama {kit.claude(62, 12)} Claude</span></div></div></div>')
    b.glass(150, 380, None, None, chat, t=t_kerja - 0.1, cls='solid pad on', o={'ry': -20, 'rx': 8, 'z': -100, 'y': 40}, i='g12chat',
            style='padding:40px 44px')
    b.js(f"HLW('#g12h', {b.L(t_ngob - 0.05)}); PULSE('#g12chat .claude', {b.L(t_cl - 0.05)}, 1.18); PULSE('#g12ct', {b.L(t_ngob2 - 0.05)}, 1.1);")
    # fase 3: semua urusan teknis → Claude
    tout = t_semua - 0.4
    b.js(f"OUT('#{hd}', {b.L(tout)}); OUT3('#g12chat', {b.L(tout)}); OUT('#g12c0, #g12c1, #g12c2', {b.L(tout)}, {{s:.9}}); OUT3('#{w.id}', {b.L(tout)}, {{ry:24, z:-260}});")
    b.js(f"OUT('.srcp', {b.L(tout)});")
    b.head('Semua urusan teknis [diserahin ke Claude]', t_semua - 0.1, eyebrow='Di belakang layar', y=52, size=54, t_title=t_semua, hl=t_serah - 0.05)
    sats = [dict(icon='server', label='Server', t=t_teknis - 0.3, ang=205, on=t_serah + 0.6, pulse=t_serah),
            dict(icon='code', label='Kode', t=t_teknis - 0.1, ang=335, on=t_serah + 0.6, pulse=t_serah + 0.08),
            dict(icon='term', label='Terminal', t=t_teknis + 0.1, ang=155, on=t_serah + 0.6, pulse=t_serah + 0.16),
            dict(icon='shield', label='Keamanan', t=t_teknis + 0.3, ang=25, on=t_serah + 0.6, pulse=t_serah + 0.24)]
    b.hub({'html': f'{kit.claude(124, 24)}<div style="font:700 30px Unbounded;margin-top:2px">Claude</div>', 't': t_semua + 0.1},
          sats, cx=960, cy=590, rx=600, ry=250, csize=300, ssize=122, lbl=28)
    b.build()


ALL = [g02, g03, a04, a06, w07, g09, w10, g11, g12]
