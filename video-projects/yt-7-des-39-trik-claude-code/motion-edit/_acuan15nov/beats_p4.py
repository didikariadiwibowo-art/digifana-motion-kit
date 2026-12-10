#!/usr/bin/env python3
"""Agen 4 — kebiasaan 6, 7, 8: g30 YouTube asal-asalan, w31 HackerTube, g32 saringan, g33 kantor Opus/Sonnet,
g34 bagi data (bukan aplikasi), a35 bungkus (muka), g36 jaga datanya.
Bukti: plate blog, ht-home, x-hackertube, ht-about (6,454 · aturan saringan · kredit Sonnet/Opus). '7,000' di ht-about
sengaja gak pernah masuk bingkai (jendela g32 dipotong tepat di atas barisnya)."""
import json

from core import at
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T


# ═══════════════════════════ helper lokal ═══════════════════════════
def mark_xy(w, t, rects, d=0.45, step=0.18, pad=2):
    """stabilo di koordinat plate bebas (buat kalimat yang gak ada kuncinya di plates-catalog)."""
    ids = []
    for j, (x, y, ww, hh) in enumerate(rects):
        i = w.b.nid('m')
        w.ann.append(f'<div id="{i}" class="mk {"mul" if w.light else ""}" style="left:{x - pad}px;top:{y - 1}px;width:{ww + 2 * pad}px;height:{hh + 2}px"></div>')
        w.b.js(f"MARK('#{i}', {w.b.L(t + j * step)}, {d});")
        ids.append(i)
    return ids


def pulse_dot(b, i):
    b.body.append(f'<div class="pulse" id="{i}"></div>')
    return i


def travel(b, dot, path, t, d=0.7):
    b.js(f"TRAVEL('#{dot}', '#{path}', {b.L(t)}, {d});")


def path_el(b, i, d, cls=''):
    """path SVG tanpa animasi masuk (dipakai buat jalur pulse)."""
    b.wires.append(f'<path id="{i}" class="{cls} x" d="{d}"/>')
    return i


def done(b):
    """build + workaround bug bersama: Win nambah plate ke b.media tiap jendela -> plate yang sama 2x bikin os.link FileExistsError."""
    b.media = list(dict.fromkeys(b.media))
    b.build()


def iso_lit(b, sid, k, t, n, lift=46):
    """pengganti iso_on: lapis k nyala + naik dikit di tempat (iso_on geser x-150/y+150 -> lapis kelempar keluar bingkai)."""
    b.js(f"ON('#{sid}L{k}', {b.L(t)}); tl.to('#{sid}L{k}', {{z:{lift}, duration:.6, ease:'back.out(1.4)'}}, F({b.L(t)}));"
         f"ON('#{sid}T{k}', {b.L(t)}, 'labon'); PULSE('#{sid}T{k}', {b.L(t)});")
    for i in range(n):
        if i != k:
            b.js(f"tl.to('#{sid}L{i}, #{sid}T{i}', {{opacity:.38, duration:.4}}, F({b.L(t)}));")


def custom_out(b, lead=0.24, d=0.17):
    """ganti auto-out bawaan (0,34 dtk sebelum habis) biar kata yang diucap mepet akhir beat sempat kebaca."""
    b.auto_out = False
    b.js(f"OUT('.x', {max(b.dur - lead, 0):.3f}, {{y:-14, d:{d}}});")


def mini_app(kind, w, h, cls=''):
    """mockup aplikasi abstrak (tanpa teks/merek/orang). kind: grid | list | wide"""
    blk = 'position:absolute;border-radius:8px;background:rgba(255,255,255,{a})'
    bar = (f'<div style="position:absolute;left:0;right:0;top:0;height:30px;border-bottom:1px solid rgba(255,255,255,.08);'
           f'display:flex;align-items:center;gap:7px;padding-left:12px"><i style="width:9px;height:9px;border-radius:50%;background:#3b3b3e"></i>'
           f'<i style="width:9px;height:9px;border-radius:50%;background:#3b3b3e"></i><i style="width:9px;height:9px;border-radius:50%;background:#3b3b3e"></i></div>')
    iw, ih = w - 28, h - 30 - 24
    x0, y0 = 14, 42
    s = ''
    if kind == 'grid':
        cw, chh = (iw - 2 * 10) / 3, (ih - 10) / 2
        for r in range(2):
            for c in range(3):
                a = .30 if (r + c) % 2 == 0 else .18
                s += f'<div style="{blk.format(a=a)};left:{x0 + c * (cw + 10):.0f}px;top:{y0 + r * (chh + 10):.0f}px;width:{cw:.0f}px;height:{chh * .68:.0f}px"></div>'
                s += f'<div style="{blk.format(a=.10)};left:{x0 + c * (cw + 10):.0f}px;top:{y0 + r * (chh + 10) + chh * .74:.0f}px;width:{cw * .8:.0f}px;height:7px"></div>'
    elif kind == 'list':
        rh = (ih - 3 * 8) / 4
        for r in range(4):
            s += f'<div style="{blk.format(a=.26 if r == 0 else .16)};left:{x0}px;top:{y0 + r * (rh + 8):.0f}px;width:{rh * 1.6:.0f}px;height:{rh:.0f}px"></div>'
            s += f'<div style="{blk.format(a=.14)};left:{x0 + rh * 1.6 + 12:.0f}px;top:{y0 + r * (rh + 8) + rh * .22:.0f}px;width:{iw - rh * 1.6 - 40:.0f}px;height:8px"></div>'
            s += f'<div style="{blk.format(a=.08)};left:{x0 + rh * 1.6 + 12:.0f}px;top:{y0 + r * (rh + 8) + rh * .58:.0f}px;width:{(iw - rh * 1.6) * .45:.0f}px;height:7px"></div>'
    else:  # wide: satu layar besar + kolom kecil
        s += (f'<div style="{blk.format(a=.30)};left:{x0}px;top:{y0}px;width:{iw * .66:.0f}px;height:{ih:.0f}px;display:flex;align-items:center;justify-content:center">'
              f'<span style="color:rgba(10,10,10,.75)">{icon("play", int(ih * .32), 2.2)}</span></div>')
        for r in range(3):
            s += f'<div style="{blk.format(a=.16)};left:{x0 + iw * .66 + 10:.0f}px;top:{y0 + r * (ih / 3 + 2):.0f}px;width:{iw * .34 - 10:.0f}px;height:{ih / 3 - 6:.0f}px"></div>'
    return (f'<div class="{cls}" style="position:absolute;inset:0;border-radius:inherit;overflow:hidden">{bar}{s}</div>')


# ═══════════════════════════ g30 — YouTube penuh video asal-asalan ═══════════════════════════
G30_THUMBS = [
    ('#ff3d2e', '#ffb300', '!!', 'arrow'), ('#6a2cff', '#ff3dbb', '?!', 'ring'), ('#00b89a', '#d4ff3d', 'WOW', 'burst'),
    ('#ff7a00', '#ff2d55', '!!!', 'ring'), ('#2d6bff', '#00e1ff', '?!?', 'arrow'), ('#ffd400', '#ff5a00', 'OMG', 'burst'),
    ('#c2185b', '#ff8a00', '!!', 'arrow'), ('#00a2ff', '#7c4dff', '???', 'ring'), ('#e53935', '#fdd835', 'WOW', 'burst'),
]


def _g30_window():
    cw, chh, gx, gy = 344, 194, 22, 252
    th = ''
    for k, (c1, c2, tx, deco) in enumerate(G30_THUMBS):
        r, c = divmod(k, 3)
        x, y = 200 + c * (cw + gx), 20 + r * gy
        dec = {'arrow': '<svg class="g30-dec" style="right:22px;top:26px" width="110" height="110" viewBox="0 0 24 24"><path d="M4 20 L17 7 M9 6h9v9" '
                         'stroke="#ff1f1f" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
               'ring': '<div class="g30-dec" style="right:26px;top:30px;width:118px;height:118px;border-radius:50%;border:7px solid #ff1f1f;box-shadow:0 0 18px rgba(255,31,31,.6)"></div>',
               'burst': '<div class="g30-dec g30-burst" style="right:20px;top:24px"></div>'}[deco]
        th += (f'<div class="g30-th" style="left:{x}px;top:{y}px;background:linear-gradient(135deg,{c1},{c2})">'
               f'<div class="g30-tx" style="left:22px;bottom:18px">{tx}</div>{dec}<div class="g30-bd"></div></div>'
               f'<div class="g30-ln" style="left:{x}px;top:{y + chh + 14}px;width:{300 - 40 * (k % 3)}px"></div>'
               f'<div class="g30-ln g30-ln2" style="left:{x}px;top:{y + chh + 38}px;width:{170 + 30 * (k % 2)}px"></div>')
    nav = ''.join('<i style="width:{}px"></i>'.format(w) for w in (96, 74, 110, 84, 66, 100))
    strikes = ('<div class="strike" id="g30k1" style="left:250px;top:125px;width:1052px;height:11px;border-radius:6px;transform:rotate(24.1deg)"></div>'
               '<div class="strike" id="g30k2" style="left:250px;top:555px;width:1052px;height:11px;border-radius:6px;transform:rotate(-24.1deg)"></div>')
    return (f'<div class="abs p3" id="g30w" style="left:310px;top:196px;width:1300px;height:656px">'
            f'<div class="abs p3" style="inset:0;transform:rotateY(-5deg) rotateX(4deg)">'
            f'<div class="wwin x" id="g30win" style="inset:0">'
            f'<div class="wtb"><i></i><i></i><i></i><div class="url">{icon("play", 15, 2)}beranda · rekomendasi untukmu</div></div>'
            f'<div class="wbody"><div class="g30-nav">{nav}</div>{th}{strikes}</div><div class="glare"></div></div></div></div>')


def g30():
    bid = 'g30-youtube'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tC = at('Contoh', 448)
    tBuka = at('buka YouTube', 449.5)
    tRek = at('rekomendasinya', 450.5)
    tDan = at('dan isinya', 451.8)
    tIsi = at('isinya video', 452)
    tAsal = at('asal-asalan', 452.5)
    b.css.append('.g30-nav{position:absolute;left:0;top:0;bottom:0;width:180px;padding:30px 18px;border-right:1px solid rgba(255,255,255,.06)}'
                 '.g30-nav i{position:relative;display:block;height:15px;border-radius:8px;background:rgba(255,255,255,.10);margin:0 0 30px 36px}'
                 '.g30-nav i:before{content:"";position:absolute;left:-36px;top:-4px;width:23px;height:23px;border-radius:7px;background:rgba(255,255,255,.13)}'
                 '.g30-th{position:absolute;width:344px;height:194px;border-radius:14px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}'
                 '.g30-tx{position:absolute;font:700 70px/1 Unbounded;letter-spacing:-.04em;color:#fff;-webkit-text-stroke:4px #0A0A0A;paint-order:stroke fill;'
                 'text-shadow:0 6px 0 rgba(0,0,0,.55)}'
                 '.g30-dec{position:absolute}'
                 '.g30-burst{width:120px;height:120px;background:#fff200;clip-path:polygon(50% 0,61% 32%,95% 22%,72% 50%,98% 76%,62% 68%,50% 100%,38% 68%,4% 78%,28% 50%,6% 22%,39% 32%);'
                 'filter:drop-shadow(0 0 10px rgba(255,240,0,.6))}'
                 '.g30-bd{position:absolute;right:10px;bottom:10px;width:58px;height:24px;border-radius:6px;background:rgba(0,0,0,.82)}'
                 '.g30-ln{position:absolute;height:15px;border-radius:8px;background:rgba(255,255,255,.17)}.g30-ln2{background:rgba(255,255,255,.09)}')
    b.head('Rekomendasinya [asal-asalan] semua', tC - 0.08, eyebrow='Contoh · beberapa minggu lalu', y=46, size=56,
           t_title=tRek - 0.12, hl=tAsal - 0.1)
    b.raw(_g30_window())
    b.js(f"IN3('#g30win', {b.L(tBuka - 0.2)}, {{ry:-26, rx:8, z:-260, y:50, d:.7}});")
    b.js(f"POP('.g30-th', {b.L(tRek - 0.35)}, {{from:.72, st:.055, d:.36}}); FADE('.g30-ln', {b.L(tRek - 0.1)}, .3);")
    # "isinya video asal-asalan": semua thumbnail redup + coret silang, jendela mundur ke kiri buat bukti blog
    b.js(f"TO('.g30-th', {b.L(tIsi - 0.05)}, {{filter:'grayscale(1) brightness(.42)'}}, .45, 'power1.out');"
         f"TO('.g30-ln', {b.L(tIsi - 0.05)}, {{opacity:.35}}, .45);")
    b.js(f"TO('#g30w', {b.L(tDan)}, {{x:-372, z:-170, rotationY:13, scale:.84}}, .8, 'power3.inOut');")
    b.js(f"STRIKE('#g30k1', {b.L(tAsal - 0.12)}, .3); STRIKE('#g30k2', {b.L(tAsal + 0.08)}, .3);")
    b.sfx(tAsal - 0.1, 'pop.mp3', -8)
    b.ilus('ILUSTRASI', t=tBuka)
    # bukti: blog Karpathy 'an enshittified wall of slop'
    w = b.window('blog', 1040, 286, 740, 300, tDan + 0.12, url='karpathy.bearblog.dev/hacker-tube', ry=-10, rx=3, view=(548, 306, 1.52))
    w.mark(tAsal - 0.14, 'enshittified wall of slop')
    b.srcpill('karpathy.bearblog.dev', 1064, 628, tDan + 0.4)
    done(b)


# ═══════════════════════════ w31 — HackerTube ═══════════════════════════
def w31():
    bid = 'w31-hackertube'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tClaude = at('Cloud bikin', 454)
    tBikin = at('bikin YouTube', 454.9)
    tNama = at('namanya', 456)
    tHT = at('HackerTube', 456.5)
    tNyisir = at('Cloudnya nyisir', 457)
    tKom = at('komentar hacker', 458)
    t20 = at('20 tahun', 460)
    tNgum = at('ngumpulin', 461)
    tVid = at('video Youtube', 462)
    tBerk = at('berkali-kali', 462.5)
    tRek = at('direkomendasikan', 463)
    tHasil = at('Hasilnya', 465)
    t6400 = at('6400', 466)
    tVideo2 = at('video yang udah', 467)
    tDipil = at('dipilihin', 468)
    tNah = at('Nah menurut', 470)
    tSitus = at('situs itu', 471.5)
    tWaktu = at('waktu sekitar', 472.5)
    t2 = at('2 jam', 473)
    WX, WY, WW, WH = 140, 196, 980, 640
    RX = 1200
    b.css.append('.w31-trk{position:relative;margin-top:26px;height:64px}'
                 '.w31-trk .bar{left:0;right:0;top:0;height:16px;border-radius:8px}'
                 '.w31-trk .y{position:absolute;top:28px;font:700 22px Unbounded;color:rgba(255,255,255,.75)}'
                 '.w31-big{font:700 150px/1 Unbounded;letter-spacing:-.05em;white-space:nowrap}'
                 '.w31-cap{position:absolute;text-align:center;font:700 25px/1.3 Inter;color:#fff}')
    b.head('Namanya [HackerTube]', tClaude - 0.5, eyebrow='Solusinya', y=46, size=58, t_title=tNama - 0.12, hl=tHT - 0.05)

    # ── A: minta Claude → situs aslinya (hackertube.org) ──
    b.glass(RX, 300, 620, None,
            f'<div class="row" style="gap:22px">{claude(84, 16)}<div><div class="k">DIA MINTA CLAUDE</div>'
            f'<div class="h" style="margin-top:8px;font-size:34px;line-height:1.22">Bikin YouTube versi dia sendiri</div></div></div>',
            t=tClaude - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tNyisir - 0.3)
    wa = b.window('ht-home', WX, WY, WW, WH, tBikin - 0.1, url='hackertube.org', ry=8, rx=3)
    wa.cam(tBikin + 0.9, 640, 720, 1.0, d=1.6)
    wa.out(tNyisir - 0.22)
    b.srcpill('hackertube.org', WX + 30, 884, tBikin + 0.45, out=tNyisir - 0.22)

    # ── B: Claude nyisir komentar HN hampir 20 tahun (x.com/karpathy: '43M comments over 20 years of HN') ──
    wb = b.window('x-hackertube', WX, WY, WW, WH, tNyisir - 0.06, url='x.com/karpathy', ry=8, rx=3, view=(300, 222, 1.0))
    wb.mark(t20 - 0.28, '43M comments over 20 years of HN')
    mark_xy(wb, tBerk - 0.12, [(234, 167, 241, 20)])           # 'that keep being recommended'
    wb.out(tHasil - 0.25)
    b.srcpill('x.com/karpathy · 1 Nov 2026', WX + 30, 884, tNyisir + 0.4, out=tHasil - 0.25)
    b.glass(RX, 300, 620, None,
                 f'<div class="row" style="gap:20px"><span class="tile on" style="width:76px;height:76px;border-radius:22px">{icon("comment", 38)}</span>'
                 f'<div><div class="k">CLAUDE NYISIR</div><div class="h" style="margin-top:8px;font-size:34px">Komentar Hacker News</div></div></div>',
                 t=tKom - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tNgum - 0.3)
    b.glass(RX, 470, 620, None,
            f'<div class="k">HAMPIR 20 TAHUN KE BELAKANG</div>'
            f'<div class="w31-trk"><div class="bar"><i id="w31fill"></i></div>'
            f'<span class="y" style="left:0">2007</span><span class="y" style="right:0">2026</span></div>',
            t=t20 - 0.3, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tNgum - 0.3)
    b.js(f"tl.set('#w31fill', {{scaleX:0}}, 0); BARTO('#w31fill', {b.L(t20 - 0.05)}, 1, .9, 'power2.inOut');")

    # ── C: ngumpulin video yang berkali-kali direkomendasiin ──
    cy0, cstep, cs = 330, 124, 84
    vx, vy, vs = 1590, 452, 140
    cw = []
    for k in range(4):
        y = cy0 + k * cstep
        b.tile('comment', RX + 10, y, cs, t=tNgum - 0.1 + k * 0.1, i=f'w31c{k}', out=tHasil - 0.25)
        sx, sy, ex, ey = RX + 10 + cs + 6, y + cs / 2, vx - 8, vy + vs / 2
        mx = (sx + ex) / 2
        pid = b.wire(f'M{sx:.0f} {sy:.0f} C{mx:.0f} {sy:.0f} {mx:.0f} {ey:.0f} {ex:.0f} {ey:.0f}', tBerk - 0.18, dur=0.5)
        cw.append(pid)
        pulse_dot(b, f'w31p{k}')
        travel(b, f'w31p{k}', pid, tBerk + 0.05 + k * 0.22, 0.6)
    b.out('#' + ',#'.join(cw), tHasil - 0.25)
    b.tile('play', vx, vy, vs, t=tVid - 0.15, cls='on', i='w31v', out=tHasil - 0.25)
    b.pulse('#w31v', tRek + 0.35, 1.1)
    b.el('Video yang berkali-kali<br>direkomendasiin', 1480, vy + vs + 22, 360, cls='w31-cap', t=tBerk - 0.1, out=tHasil - 0.25)

    # ── D: hasilnya 6.454 video (hackertube.org/about) ──
    wc = b.window('ht-about', WX, WY, WW, WH, tHasil - 0.12, url='hackertube.org/about', ry=8, rx=3, view=(760, 230, 1.73))
    wc.box(t6400 - 0.15, '6,454')
    b.sfx(t6400 - 0.12, 'impact-bass.mp3', -9)
    wc.out(tNah - 0.15)
    b.srcpill('hackertube.org/about', WX + 30, 884, tHasil + 0.3, out=tNah - 0.15)
    b.el('<span class="goldtxt" id="w31n">0</span>', RX + 4, 300, cls='w31-big', t=tHasil - 0.1, o={'y': 30, 's': .9, 'blur': 14}, out=tNah - 0.15)
    b.count('#w31n', tHasil - 0.02, 0, 6454, 1.35, 'id')
    b.el('<span class="chrome">video</span>', RX + 10, 470, cls='', t=tVideo2 - 0.15, o={'y': 18},
         style='font:700 48px/1 Unbounded;letter-spacing:-.03em', out=tNah - 0.15)
    b.chip('Dipilihin orang-orang teknologi', RX, 580, t=tDipil - 0.15, ic='users', out=tNah - 0.15)

    # ── E: jadi dalam ±2 jam (x.com/karpathy '~2 hours with Opus 5.5') ──
    wd = b.window('x-hackertube', WX, WY, WW, WH, tNah, url='x.com/karpathy', ry=8, rx=3, view=(300, 214, 1.0))
    wd.mark(tWaktu - 0.25, '~2 hours with Opus 5.5')
    b.srcpill('x.com/karpathy · 1 Nov 2026', WX + 30, 884, tNah + 0.4)
    b.glass(RX, 300, 620, None,
            f'<div class="row" style="gap:20px"><span class="tile" id="w31clk" style="width:76px;height:76px;border-radius:22px">{icon("clock", 38)}</span>'
            f'<div><div class="k">MENURUT BERITA</div><div class="h" style="margin-top:8px;font-size:32px">Situs itu jadi dalam waktu…</div></div></div>',
            t=tSitus - 0.1, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w31e')
    b.el('<span class="goldtxt">±2 jam</span>', RX + 6, 470, cls='', t=tWaktu - 0.05, a='POP', o={'from': .6, 'd': .3},
         style='font:700 150px/1 Unbounded;letter-spacing:-.05em;white-space:nowrap')
    b.el(f'{claude(44, 8)}<span style="font:400 25px Inter;color:rgba(255,255,255,.72)">pakai <b style="color:#fff">Opus 5.5</b></span>',
         RX + 10, 650, cls='row', t=tWaktu + 0.1, o={'y': 12, 'd': .3})
    b.lit('#w31clk', tWaktu - 0.05)
    b.lit('#w31e', tWaktu - 0.05)
    custom_out(b)
    done(b)


# ═══════════════════════════ g32 — saringan program biasa dulu ═══════════════════════════
def g32():
    bid = 'g32-saring'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tData = at('data dalam', 483.5)
    tNggak = at('nggak langsung', 485)
    tLempar = at('ngelempar', 486)
    tAI = at('ke AI', 486.8)
    tMinta = at('minta cloud', 487.5)
    tSaringan = at('saringan sederhana', 488.5)
    tSederhana = at('sederhana', 489)
    tBuang = at('ngebuang', 490.5)
    tLink = at('link', 493)
    tSpam = at('spam', 494)
    tText = at('text', 494.5)
    tSar2 = at('Saringan kayak', 496.5)
    tGratis = at('gratis', 497.5)
    tCepat = at('cepat', 498)
    tProg = at('program biasa', 500)
    tBukan = at('bukan AI', 501)
    tKarena2 = at('Karena yang jalan itu', 501.5)
    tProg2 = at('program biasa', 502.5)
    RX = 1300
    b.css.append('.g32-vs{display:flex;align-items:center;gap:18px}.g32-vs .t{font:700 26px Inter}')
    h1 = b.head('Gak langsung dilempar ke [AI]', tData - 0.1, eyebrow='Data jumlah besar', y=46, size=54, t_title=tNggak - 0.12, hl=tAI - 0.05)
    b.out('#' + h1, tMinta - 0.18)
    h2 = b.head('Bikin [saringan sederhana] dulu', tMinta - 0.04, eyebrow='Dia minta Claude', y=46, size=54, t_title=tSaringan - 0.12,
                hl=tSederhana - 0.05)
    b.out('#' + h2, tSar2 - 0.25)
    b.head('Saringannya [gratis] dan [cepat]', tSar2 - 0.1, y=60, size=54, hl=[tGratis - 0.05, tCepat - 0.05])

    sid = b.iso([dict(name='Data mentah', icon='db', t=tData - 0.1, sub='jumlah besar'),
                 dict(name='Saringan', icon='filter', t=tSaringan - 0.1, sub='dibikin Claude'),
                 dict(name='AI', icon='bot', t=tAI - 0.3, sub='model AI')],
                cx=600, cy=640, size=380, gapz=150, lx=960, ly0=700, lstep=150)
    # titik-titik data di lapis bawah (jumlah besar)
    b.css.append(f'#{sid}L0 .isogrid{{background-image:radial-gradient(rgba(255,196,120,.75) 2.4px,transparent 3px);background-size:24px 24px}}')
    iso_lit(b, sid, 1, tSederhana - 0.1, 3)
    # jalur langsung data → AI dicoret ("gak langsung ngelempar semuanya ke AI")
    dr = b.wire('M370 690 C190 560 210 330 400 300', tLempar - 0.1, cls='dash', dur=0.4)
    b.js(f"tl.fromTo('#{dr}', {{strokeDashoffset:0}}, {{strokeDashoffset:-64, duration:1.2, ease:'none', immediateRender:false}}, F({b.L(tLempar)}));")
    b.el(f'<span style="display:flex;align-items:center;justify-content:center;width:70px;height:70px;border-radius:50%;background:#FF5A4E;color:#fff;'
         f'box-shadow:0 0 0 5px #0A0A0A,0 0 30px rgba(255,90,78,.7)">{icon("x", 38, 3)}</span>', 200, 430, t=tAI - 0.12, a='POP', o={'from': .4},
         i='g32x', out=tMinta - 0.15)
    b.sfx(tAI - 0.1, 'pop.mp3', -8)
    b.out('#' + dr, tMinta - 0.15)

    # ── buang: link, spam, teks sampah (keluar dari saringan, masuk tempat buangan) ──
    b.glass(RX, 250, 520, None,
            f'<div class="row" style="gap:18px"><span class="tile bad" style="width:64px;height:64px;border-radius:18px">{icon("trash", 32)}</span>'
            f'<div><div class="k" style="color:#FF8A80">DIBUANG</div><div class="h" style="margin-top:6px;font-size:29px">Data yang jelas gak berguna</div></div></div>',
            t=tBuang - 0.12, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tSar2 - 0.25)
    for k, (tt, ic, lab) in enumerate(((tLink, 'link', 'Link'), (tSpam, 'ban', 'Spam'), (tText, 'file', 'Teks yang polanya sampah'))):
        b.chip(lab, RX + 20, 410 + k * 96, t=tt - 0.15, ic=ic, cls='bad', o={'x': -320, 'y': 0, 's': .8, 'blur': 10, 'd': .45}, out=tSar2 - 0.25)
        b.pulse(f'#{sid}T1', tt - 0.1, 1.05)
        b.sfx(tt - 0.12, 'pop.mp3', -9)

    # saringan "jalan": sinar scan nyapu lapis saringan berulang (program biasa lagi kerja)
    scan = ('<div id="g32scan" style="position:absolute;top:6px;bottom:6px;left:6px;width:70px;border-radius:28px;'
            'background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.7),rgba(255,255,255,0))"></div>')
    b.js(f"document.getElementById('{sid}L1').insertAdjacentHTML('beforeend', {json.dumps(scan)});"
         f"tl.set('#g32scan', {{opacity:0}}, 0);"
         f"tl.fromTo('#g32scan', {{x:0, opacity:.85}}, {{x:298, duration:.85, repeat:8, ease:'power1.inOut', immediateRender:false}}, F({b.L(tSar2 - 0.05)}));")
    # ── gratis & cepat · yang jalan program biasa, bukan AI ──
    b.js(f"OUT('[id^={sid}T]', {b.L(tSar2 - 0.2)}, {{x:30, y:0}});")
    PX = 940
    for k, (tt, ic, lab) in enumerate(((tGratis, 'coin', 'Gratis'), (tCepat, 'zap', 'Cepat'))):
        b.glass(PX + k * 350, 236, 330, 150,
                f'<div class="row" style="gap:22px;height:100%;padding:0 28px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon(ic, 42)}</span>'
                f'<span style="font:700 40px Unbounded;letter-spacing:-.03em">{lab}</span></div>',
                t=tt - 0.15, cls='solid on', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tKarena2 - 0.15)
    pc = b.glass(PX, 420, 600, None,
                 f'<div class="k">KARENA YANG JALAN</div>'
                 f'<div class="g32-vs" style="margin-top:16px"><span class="tile on" id="g32pt" style="width:72px;height:72px;border-radius:20px">{icon("code", 36)}</span>'
                 f'<span class="t">Program biasa</span>'
                 f'<div class="g32-vs" id="g32ai" style="position:relative;margin-left:34px"><span class="tile" style="width:72px;height:72px;border-radius:20px;opacity:.5">{icon("bot", 36)}</span>'
                 f'<span class="t" style="color:rgba(255,255,255,.5)">AI</span>'
                 f'<div class="strike" id="g32aik" style="left:-8px;top:33px;width:146px"></div></div></div>',
                 t=tProg - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40})
    b.js(f"IN('#g32ai', {b.L(tBukan - 0.25)}, {{y:14}}); STRIKE('#g32aik', {b.L(tBukan + 0.02)}, .3); PULSE('#g32pt', {b.L(tProg)}, 1.12);"
         f"PULSE('#g32pt', {b.L(tProg2)}, 1.12);")
    b.to('#' + pc, tKarena2 - 0.1, {'y': -184}, .6, 'power3.inOut')

    # ── bukti: aturan saringan asli HackerTube (dipotong tepat di atas baris '7,000') ──
    w = b.window('ht-about', PX - 10, 470, 900, 265, tKarena2 + 0.05, url='hackertube.org/about', ry=6, rx=3, view=(765, 651.5, 1.754), drift=False)
    w.mark(tProg2 - 0.12, 'A video makes the cut if at least three different people linked it')
    b.srcpill('hackertube.org/about', PX + 10, 786, tKarena2 + 0.4)
    b.js(f"OUT('#{sid}iso', {max(b.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")   # bug bersama: lapis iso gak punya kelas .x
    b.ilus('ILUSTRASI CARA KERJA', t=tData)
    done(b)


# ═══════════════════════════ g33 — kantor: Opus manajer, Sonnet tim ═══════════════════════════
def g33():
    bid = 'g33-kantor'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tSisa = at('sisa data', 504.8)
    tDikirim = at('dikirimkan', 506)
    tAgent = at('agent AI', 507)
    tSonnet = at('Sonnet', 508.5)
    tModel = at('model cloud', 509.3)
    tMurah = at('lebih murah', 510.2)
    tCepat = at('lebih cepat', 511)
    tOpus = at('dari Opus', 511.9)
    tPola = at('Pola kerjanya', 512.5)
    tKantor = at('kantor', 513.5)
    tOpus2 = at('Opus jadi', 514)
    tMgr = at('manajer', 514.5)
    tNgatur = at('ngatur', 515.5)
    tPemb = at('pembagian kerja', 516)
    tSon2 = at('beberapa Sonnet', 517.8)
    tTim = at('jadi tim', 518.8)
    tBagian = at('bagian-bagiannya', 519.8)
    tJadi = at('Jadi model', 521)
    tMahal = at('mahal', 521.8)
    tKerjaan = at('kerjaan yang banyak', 524.4)
    tBerulang = at('berulang', 525.5)
    tDikerjain = at('dikerjain', 526.3)
    # fase 1 bagan di tengah (CX), pas kartu kanan masuk semua bagan geser ke kiri (CXF). Opus/Manajer/Tim muncul setelah geser -> langsung di CXF.
    CX, CXF, N, CW, CH, GAP, CY = 960, 560, 5, 172, 196, 20, 590
    x0 = CX - (N * CW + (N - 1) * GAP) / 2
    RX = 1090
    b.css.append(f'.g33-c{{position:absolute;width:{CW}px;height:{CH}px;border-radius:26px;display:flex;flex-direction:column;align-items:center;padding-top:24px}}'
                 '.g33-lb{position:relative;height:34px;width:100%;margin-top:16px}'
                 '.g33-lb span{position:absolute;left:0;right:0;text-align:center;font:600 25px Unbounded;letter-spacing:-.02em}'
                 '.g33-c .bar{left:22px;right:22px;bottom:22px;height:11px}'
                 f'.g33-op{{position:absolute;width:400px;height:172px;border-radius:30px;display:flex;align-items:center;gap:26px;padding:0 34px}}'
                 f'.g33-mg{{position:absolute;left:{CXF + 70}px;top:190px;display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 20px 0 14px;border-radius:999px;'
                 'background:#FF991C;color:#0A0A0A;font:700 24px Inter;box-shadow:0 0 0 4px #0A0A0A,0 0 34px rgba(255,153,28,.6)}'
                 '.g33-row{display:flex;align-items:center;gap:16px;margin-top:14px;font:700 27px Inter}')
    h1 = b.head('Lalu dikirim ke [Sonnet]', tSisa - 0.1, eyebrow='Sisa data yang lolos', y=46, size=54, t_title=tDikirim - 0.12, hl=tSonnet - 0.05)
    b.out('#' + h1, tPola - 0.2)
    b.head('Pola kerjanya mirip [kantor]', tPola - 0.08, y=60, size=56, hl=tKantor - 0.05)

    # kabel (abu dulu, nanti amber pas Opus ngatur) + pulse
    dim_ids, am_ids = [], []
    for i in range(N):
        xc = x0 + i * (CW + GAP) + CW / 2
        d = f'M{CX} 392 C{CX} 490 {xc:.0f} 480 {xc:.0f} {CY - 4}'
        dim_ids.append(b.wire(d, tDikirim - 0.12 + i * 0.04, cls='dim', dur=0.5))
        am_ids.append(b.wire(d, tNgatur - 0.12 + i * 0.05, dur=0.5))
        travel(b, f'g33p{i}', dim_ids[-1], tDikirim + 0.15 + i * 0.06, 0.65)
        for k, tp in enumerate((tPemb - 0.1, tBerulang - 0.2, tBerulang + 0.45, tDikerjain + 0.5)):
            travel(b, f'g33p{i}', am_ids[-1], tp + i * 0.07, 0.6)
    b.raw('<div class="abs" id="g33pw" style="left:0;top:0;width:0;height:0">' + ''.join(f'<div class="pulse" id="g33p{i}"></div>' for i in range(N)) + '</div>')
    # kartu Sonnet
    for i in range(N):
        x = x0 + i * (CW + GAP)
        b.el(f'{claude(64, 12)}<div class="g33-lb"><span id="g33a{i}">Agen AI</span><span id="g33s{i}">Sonnet</span></div>'
             f'<div class="bar"><i id="g33b{i}"></i></div>', round(x), CY, cls='gl solid g33-c', t=tAgent - 0.12 + i * 0.07, a='IN3',
             o={'ry': -24, 'rx': 10, 'z': -200, 'y': 50, 'd': .55}, i=f'g33c{i}')
        b.js(f"tl.set('#g33s{i}', {{autoAlpha:0}}, 0); FOUT('#g33a{i}', {b.L(tSonnet - 0.12)}, .2); FADE('#g33s{i}', {b.L(tSonnet - 0.05 + i * 0.05)}, .25);"
             f"tl.set('#g33b{i}', {{scaleX:0}}, 0);"
             f"BARTO('#g33b{i}', {b.L(tBagian - 0.15 + i * 0.12)}, 1, .7, 'power2.inOut');"
             f"tl.fromTo('#g33b{i}', {{scaleX:0}}, {{scaleX:1, duration:.55, ease:'power1.inOut', repeat:2, immediateRender:false}}, F({b.L(tBerulang - 0.1 + i * 0.09)}));")
        b.lit(f'#g33c{i}', tSon2 + 0.3 + i * 0.08)
        b.unlit(f'#g33c{i}', tJadi - 0.1)
    # data lolos (dulu) → Opus manajer (ganti di tempat yang sama)
    b.el(f'<span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("filter", 42)}</span>'
         f'<div><div style="font:400 16px Mono;letter-spacing:.16em;color:var(--am)">LOLOS SARINGAN</div><div style="font:700 34px Inter;margin-top:8px">Sisa data</div></div>',
         CX - 200, 218, cls='gl solid g33-op', t=tSisa - 0.12, a='IN3', o={'ry': -24, 'rx': 10, 'z': -200, 'y': 40}, out=tOpus - 0.28, i='g33d')
    b.to('svg.wires, #g33pw, .g33-c, #g33d', tModel - 0.55, {'x': CXF - CX}, .9, 'power3.inOut')
    b.el(f'{claude(100, 18)}<div><div style="font:400 16px Mono;letter-spacing:.16em;color:rgba(255,255,255,.55)">CLAUDE</div>'
         f'<div style="font:700 50px/1 Unbounded;letter-spacing:-.03em;margin-top:8px">Opus</div></div>',
         CXF - 200, 218, cls='gl solid g33-op', t=tOpus - 0.1, a='IN3', o={'ry': -24, 'rx': 10, 'z': -200, 'y': 40}, i='g33o')
    b.el(f'{icon("crown", 26, 2.2)}Manajer', cls='g33-mg', t=tMgr - 0.12, a='POP', o={'from': .5}, i='g33mg')
    b.sfx(tMgr - 0.1, 'pop.mp3', -8)
    b.lit('#g33o', tMgr - 0.12)
    b.pulse('#g33o', tMgr - 0.1, 1.06)
    b.pulse('#g33o', tMahal - 0.1, 1.06)

    # ── Sonnet: lebih murah & cepat dari Opus ──
    b.glass(RX, 550, 560, None,
            f'<div class="k">SONNET</div>'
            f'<div class="g33-row" id="g33r1"><span class="tile on" style="width:60px;height:60px;border-radius:18px">{icon("coin", 30)}</span>Lebih murah</div>'
            f'<div class="g33-row" id="g33r2"><span class="tile on" style="width:60px;height:60px;border-radius:18px">{icon("zap", 30)}</span>Lebih cepat</div>'
            f'<div class="p" id="g33r3" style="margin-top:12px">dibanding <b>Opus</b></div>',
            t=tModel - 0.1, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, out=tOpus2 - 0.3)
    b.js(f"IN('#g33r1', {b.L(tMurah - 0.12)}, {{x:-20, y:0}}); IN('#g33r2', {b.L(tCepat - 0.12)}, {{x:-20, y:0}}); IN('#g33r3', {b.L(tOpus - 0.12)}, {{y:10}});")

    # ── bukti: kredit hackertube.org/about ──
    w = b.window('ht-about', 990, 236, 840, 172, tOpus2 - 0.15, url='hackertube.org/about', ry=6, rx=3, view=(758, 2319, 1.768), drift=False)
    w.mark(tMgr - 0.1, 'teams of Claude Sonnet 5.5 agents that Claude Opus coordinated')
    w.out(tJadi - 0.15)
    b.srcpill('hackertube.org/about', 1010, 446, tOpus2 + 0.3, out=tJadi - 0.15)
    b.chip('Tim yang ngerjain bagian-bagiannya', round(CXF - 245), 818, t=tTim - 0.12, ic='users', cls='sm', out=tJadi - 0.1)

    # ── mahal = mikir, murah = kerjaan banyak & berulang ──
    b.glass(RX, 230, 600, None,
            f'<div class="row" style="gap:20px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("brain", 36)}</span>'
            f'<div><div class="k">MODEL MAHAL</div><div class="h" style="margin-top:6px;font-size:32px">Cuma buat mikir</div></div></div>',
            t=tMahal - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40})
    b.glass(RX, 560, 600, None,
            f'<div class="row" style="gap:20px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("refresh", 36)}</span>'
            f'<div><div class="k">SEDANGKAN</div><div class="h" style="margin-top:6px;font-size:32px">Kerjaan banyak &amp; berulang</div></div></div>'
            f'<div class="p" id="g33mr" style="margin-top:14px">dikerjain model yang <b>lebih murah</b></div>',
            t=tKerjaan - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40})
    b.js(f"IN('#g33mr', {b.L(tDikerjain - 0.12)}, {{y:12}});")
    b.ilus('ILUSTRASI CARA KERJA', t=tAgent)
    done(b)


# ═══════════════════════════ g34 — yang dibagi data + perintah, bukan aplikasinya ═══════════════════════════
def g34():
    bid = 'g34-bagi'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.fade_out = 0.5
    tMinta = at('minta aplikasi', 535.5)
    tApl = at('aplikasi buatan', 535.8)
    tKarpati = at('Karpati', 537)
    tNggak = at('nggak ngebagiin', 537.5)
    tAplNya = at('aplikasinya', 538.5)
    tYang = at('Yang dia bagi', 539.5)
    tDua = at('dua hal', 540.3)
    tSumber = at('sumber datanya', 541.5)
    tPerintah = at('perintah', 542.5)
    tAlasan = at('alasannya', 543.5)
    tTiap = at('tiap orang', 545)
    tCloud = at('cloud bikin', 546)
    tBikin = at('bikin aplikasinya', 546.4)
    tSendiri = at('sendiri', 547)
    tData = at('data yang sama', 547.8)
    tSama = at('sama', 548.5)
    tPas = at('pas sama', 550)
    AW, AH, AX, AY = 520, 380, 900, 300
    b.css.append('.g34-half{position:absolute;inset:0}'
                 '.g34-app{position:absolute;inset:0;border-radius:24px;background:linear-gradient(165deg,#1d1d1d,#121212 45%,#0f0f0f);'
                 'border:1.5px solid rgba(255,255,255,.14);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.2),0 30px 80px rgba(0,0,0,.6);overflow:hidden}'
                 '.g34-cap{position:absolute;left:0;right:0;text-align:center;font:700 24px Inter;color:rgba(255,255,255,.75)}'
                 '.g34-card .k{font:400 16px Mono;letter-spacing:.16em;color:var(--am)}')
    # ── 1: aplikasi buatan dia gak dibagi (retak, pecah) ──
    h1 = b.head('Karpathy [gak ngebagiin] aplikasinya', tKarpati - 0.12, y=46, size=54, hl=tNggak - 0.02)
    b.out('#' + h1, tYang - 0.25)
    b.tile('users', 500, 420, 120, t=tMinta - 0.25, i='g34u', out=tYang - 0.25)
    b.el('Ada yang minta', 450, 560, 220, cls='g34-cap', t=tMinta - 0.15, out=tYang - 0.25, style='position:absolute')
    wid = b.wire(f'M640 480 L{AX - 30} 480', tMinta, cls='dim dash')
    b.out('#' + wid, tNggak)
    app = mini_app('grid', AW, AH)
    cl = 'polygon(0 0,272px 0,244px 92px,288px 176px,236px 262px,276px 380px,0 380px)'
    cr = 'polygon(272px 0,520px 0,520px 380px,276px 380px,236px 262px,288px 176px,244px 92px)'
    b.raw(f'<div class="abs p3 x" id="g34a" style="left:{AX}px;top:{AY}px;width:{AW}px;height:{AH}px">'
          f'<div class="g34-half" id="g34L" style="clip-path:{cl}"><div class="g34-app">{app}</div></div>'
          f'<div class="g34-half" id="g34R" style="clip-path:{cr}"><div class="g34-app">{app}</div></div>'
          f'<svg class="abs" style="left:0;top:0;overflow:visible" width="{AW}" height="{AH}"><polyline id="g34ck" points="272,0 244,92 288,176 236,262 276,380" '
          f'fill="none" stroke="#FFD08A" stroke-width="4" stroke-linejoin="round" style="filter:drop-shadow(0 0 8px rgba(255,153,28,.9))"/></svg></div>')
    b.el('Aplikasi buatan dia', AX, AY + AH + 22, AW, cls='g34-cap', t=tApl - 0.05, out=tNggak + 0.2, style='position:absolute')
    b.js(f"IN3('#g34a', {b.L(tApl - 0.18)}, {{ry:-26, rx:8, z:-240, y:40}}); DRAW('#g34ck', {b.L(tNggak - 0.05)}, .35);"
         f"TO('#g34ck', {b.L(tNggak + 0.4)}, {{opacity:0}}, .2);"
         f"TO('#g34L', {b.L(tNggak + 0.35)}, {{x:-130, y:40, rotation:-9, opacity:.3}}, .7, 'power3.out');"
         f"TO('#g34R', {b.L(tNggak + 0.35)}, {{x:130, y:52, rotation:8, opacity:.3}}, .7, 'power3.out');")
    b.el(f'<span style="display:flex;align-items:center;justify-content:center;width:86px;height:86px;border-radius:50%;background:#FF5A4E;color:#fff;'
         f'box-shadow:0 0 0 6px #0A0A0A,0 0 34px rgba(255,90,78,.7)">{icon("x", 46, 3)}</span>', AX + AW / 2 - 43, AY + AH / 2 - 43,
         t=tAplNya - 0.12, a='POP', o={'from': .4}, i='g34x')
    b.out('#g34a,#g34x', tYang - 0.25)
    b.sfx(tNggak - 0.03, 'impact-bass.mp3', -9)
    b.sfx(tAplNya - 0.1, 'pop.mp3', -8)
    i1 = b.ilus('ILUSTRASI', t=tApl)
    b.out('#' + i1, tYang - 0.25)

    # ── 2: yang dibagi cuma dua hal: sumber data + perintah ──
    h2 = b.head('Yang dia bagi cuma [dua hal]', tYang - 0.06, y=46, size=54, hl=tDua - 0.05)
    b.out('#' + h2, tAlasan - 0.15)
    b.glass(140, 300, 500, None,
            f'<div class="row" style="gap:22px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("box", 42)}</span>'
            f'<div><div class="k">1 · SUMBER DATA</div><div class="h" style="margin-top:8px;font-size:32px">Datanya</div>'
            f'<div class="p" style="margin-top:4px;font-size:22px">satu file zip</div></div></div>',
            t=tSumber - 0.15, cls='solid pad g34-card', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40}, i='g34d')
    b.glass(140, 510, 500, None,
            f'<div class="row" style="gap:22px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("chat", 42)}</span>'
            f'<div><div class="k">2 · PERINTAH</div><div class="h" style="margin-top:8px;font-size:32px">Perintahnya</div>'
            f'<div class="p" style="margin-top:4px;font-size:22px">“ask for your own version”</div></div></div>',
            t=tPerintah - 0.15, cls='solid pad g34-card', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40}, out=tAlasan - 0.15)
    w = b.window('x-hackertube', 720, 226, 1080, 520, tDua - 0.1, url='x.com/karpathy', ry=6, rx=3, view=(300, 393.5, 1.0))
    mark_xy(w, tSumber - 0.15, [(27, 335, 449, 20)])                  # 'Underlying data … as one zip file'
    w.mark(tPerintah - 0.1, 'point your Claude at it and ask for your own version')
    w.out(tAlasan - 0.15)
    b.srcpill('x.com/karpathy · 1 Nov 2026', 750, 790, tDua + 0.25, out=tAlasan - 0.15)

    # ── 3: tiap orang bikin aplikasinya sendiri dari data yang sama ──
    b.to('#g34d', tAlasan - 0.05, {'x': 570, 'y': -104}, .8, 'power3.inOut')
    b.head('Tiap orang bisa bikin [aplikasinya sendiri]', tAlasan - 0.02, eyebrow='Alasannya', y=46, size=54, t_title=tTiap - 0.12, hl=tSendiri - 0.1)
    apps = [('grid', 360, 'Buat nonton santai'), ('list', 960, 'Buat belajar'), ('wide', 1560, 'Buat cari cepat')]
    BW, BH, BY = 380, 214, 540
    for k, (kind, xc, lab) in enumerate(apps):
        x = xc - BW / 2
        pid = b.wire(f'M960 352 C960 450 {xc} 440 {xc} {BY - 6}', tData - 0.15 + k * 0.05, dur=0.45)
        pulse_dot(b, f'g34p{k}')
        travel(b, f'g34p{k}', pid, tSama - 0.3 + k * 0.1, 0.6)
        b.el(f'<div class="g34-app">{mini_app(kind, BW, BH)}</div>', round(x), BY, BW, BH, cls='abs', t=tBikin - 0.15 + k * 0.18, a='IN3',
             o={'ry': -22, 'rx': 10, 'z': -200, 'y': 40, 'd': .55}, i=f'g34m{k}')
        b.tile('user', round(x) - 44, round(BY + BH / 2 - 40), 80, t=tTiap - 0.1 + k * 0.15, i=f'g34uu{k}')
        b.el(claude(48, 9), round(x + BW - 30), BY - 22, cls='abs', t=tCloud + 0.15 + k * 0.18, a='POP', i=f'g34cl{k}')
        b.chip(lab, round(x), BY + BH + 28, t=tPas - 0.15 + k * 0.22, ic='check', cls='sm on')
    b.ilus('ILUSTRASI', t=tBikin)
    done(b)


# ═══════════════════════════ a35 — aplikasi cuma bungkus, isinya data (muka) ═══════════════════════════
def a35():
    bid = 'a35-bungkus'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tPel = at('pelajaran', 552.5)
    tApl = at('aplikasi itu', 554.5)
    tItu = at('itu cuma', 555)
    tCuma = at('cuma bungkus', 555.3)
    tBung = at('bungkus', 555.7)
    tIsi = at('isi yang', 556.9)
    tYang = at('yang sebenarnya', 557.3)
    tBer = at('berharga', 558.2)
    tAdl = at('adalah datanya', 559)
    tData = at('datanya', 559.4)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.82) 0%,rgba(6,6,6,.45) 22%,rgba(6,6,6,0) 33%,rgba(6,6,6,0) 68%,rgba(6,6,6,.45) 80%,rgba(6,6,6,.78) 100%)', t=t0 + 0.1)
    f.css.append('.a35-core{position:absolute;left:70px;top:70px;width:280px;height:280px;border-radius:48px;display:flex;flex-direction:column;align-items:center;'
                 'justify-content:center;gap:16px;color:#0A0A0A;background:radial-gradient(circle at 50% 28%,#FFD08A,#FF991C 58%,#E9860F);'
                 'border:2px solid rgba(255,220,170,.9);box-shadow:inset 0 3px 0 rgba(255,255,255,.55),0 0 90px rgba(255,153,28,.6),0 30px 60px rgba(0,0,0,.6)}'
                 '.a35-wr{position:absolute;inset:0;border-radius:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}'
                 '.a35-lab{position:absolute;left:0;right:0;text-align:center;font:400 17px Mono;letter-spacing:.18em;color:rgba(255,255,255,.75)}'
                 '.a35-rb{position:absolute;background:linear-gradient(180deg,#FFC46B,#FF991C 55%,#D97A08);box-shadow:0 0 22px rgba(255,153,28,.45)}'
                 '.a35-pl{position:absolute;left:50%;bottom:30px;transform:translateX(-50%);padding:10px 22px;border-radius:999px;background:rgba(10,10,10,.92);'
                 'border:1.5px solid rgba(255,255,255,.16);font:600 26px Unbounded;letter-spacing:-.02em;white-space:nowrap}')
    f.el('<i></i>PELAJARAN PALING DALAM', 64, 236, cls='eyb', t=tPel - 0.1, o={'y': 14})
    f.kw([('Aplikasi', 0), ('itu', 0), ('cuma', 0), ('bungkus', 1)], 64, 300, [tApl - 0.08, tItu - 0.05, tCuma - 0.05, tBung - 0.08], w=500, size=58)
    f.kw([('Isi', 0), ('yang', 0), ('berharga:', 0), ('datanya', 1)], 64, 540, [tIsi - 0.08, tYang - 0.05, tBer - 0.1, tAdl + 0.1], w=500, size=58)
    # kanan: kotak bungkus → kebuka → isinya inti amber 'DATA'
    f.raw(f'<div class="abs p3 x" id="a35bx" style="left:1440px;top:200px;width:420px;height:420px">'
          f'<div class="a35-core" id="a35c">{icon("db", 96, 2)}<div id="a35dl" style="font:700 40px/1 Unbounded;letter-spacing:-.03em">DATA</div></div>'
          f'<div class="gl solid a35-wr" id="a35w" style="transform:translateZ(60px);overflow:hidden">'
          f'<i class="a35-rb" style="left:50%;top:0;bottom:0;width:34px;margin-left:-17px"></i>'
          f'<i class="a35-rb" style="top:50%;left:0;right:0;height:34px;margin-top:-17px"></i>'
          f'<span class="tile" style="position:relative;width:128px;height:128px;border-radius:36px;background:radial-gradient(circle at 50% 22%,#2e2e2e,#141414 70%)">{icon("app", 60)}</span>'
          f'<div class="a35-pl">Aplikasi</div></div></div>'
          f'<div class="a35-lab x" id="a35lb" style="left:1440px;width:420px;top:650px">ISI YANG BERHARGA</div>')
    f.js(f"IN3('#a35bx', {f.L(tBung - 0.15)}, {{ry:-30, rx:10, z:-260, y:40}});"
         f"tl.set('#a35c', {{autoAlpha:0, scale:.8}}, 0);"
         f"tl.to('#a35w', {{y:-250, rotationX:58, z:140, autoAlpha:0, duration:.75, ease:'power3.inOut'}}, F({f.L(tIsi - 0.1)}));"
         f"tl.to('#a35c', {{autoAlpha:1, scale:1, duration:.6, ease:'back.out(1.6)'}}, F({f.L(tIsi + 0.05)}));"
         f"tl.set('#a35dl', {{autoAlpha:0}}, 0); POP('#a35dl', {f.L(tData - 0.26)}, {{from:.5}}); PULSE('#a35c', {f.L(tData - 0.2)}, 1.08);"
         f"FADE('#a35lb', {f.L(tBer - 0.1)}, .35);")
    f.sfx(tData - 0.24, 'pop.mp3', -8)
    custom_out(f, lead=0.2, d=0.14)
    done(f)


# ═══════════════════════════ g36 — jaga & kumpulin datanya, bukan aplikasinya ═══════════════════════════
def g36():
    bid = 'g36-data'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.fade_in = 0.5
    tKalau = at('kalau EA', 560)
    tBikin = at('bikin bungkus', 560.6)
    tBung = at('bungkus apa', 561)
    tApa = at('apa aja', 561.5)
    tHit = at('hitungan menit', 562)
    tMenit = at('menit', 562.5)
    tPerlu = at('perlu kamu', 563.5)
    tJaga = at('jaga', 564)
    tKump = at('kumpulkan', 564.8)
    tDatanya = at('datanya bukan', 565.5)
    tBukan = at('bukan aplikasinya', 566.3)
    S, GZ, CX, CY = 440, 196, 680, 572
    b.css.append(f'.g36-pl{{position:absolute;left:{-S // 2}px;top:{-S // 2}px;width:{S}px;height:{S}px;border-radius:34px;'
                 'background:linear-gradient(160deg,rgba(44,44,44,.96),rgba(18,18,18,.96))}'
                 '.g36-pl .grid{position:absolute;inset:0;border-radius:34px;background-image:linear-gradient(rgba(255,255,255,.07) 1.5px,transparent 1.5px),'
                 'linear-gradient(90deg,rgba(255,255,255,.07) 1.5px,transparent 1.5px);background-size:50px 50px}'
                 '.g36-dot{position:absolute;inset:26px;border-radius:24px;background-image:radial-gradient(rgba(10,10,10,.55) 3px,transparent 3.6px);background-size:30px 30px}'
                 '.g36-dot2{background-size:15px 15px;background-position:7px 7px}'
                 '#g36L0.on{background:linear-gradient(160deg,rgba(255,176,70,.97),rgba(214,118,10,.94))}'
                 '#g36L0:not(.on) .g36-dot{background-image:radial-gradient(rgba(255,196,120,.7) 3px,transparent 3.6px)}'
                 '.g36-lab{position:absolute;display:flex;align-items:center;gap:20px}'
                 '.g36-lab .n{width:66px;height:66px;border-radius:20px;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,.06);'
                 'border:1.5px solid rgba(255,255,255,.14);flex:none}'
                 '.g36-lab .n.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A}'
                 '.g36-lab .nm{font:600 38px Unbounded;letter-spacing:-.02em;white-space:nowrap}'
                 '.g36-lab .sb{font:400 22px Inter;color:rgba(255,255,255,.62);margin-top:6px}')
    h1 = b.head('AI bisa bikin [bungkus] apa aja', tKalau, y=56, size=56, t_title=tKalau + 0.12, hl=tBung - 0.05)
    b.out('#' + h1, tPerlu - 0.3)
    b.head('Yang perlu kamu [jaga] & [kumpulin]', tPerlu - 0.12, y=56, size=56, hl=[tJaga - 0.05, tKump - 0.05])
    apps = ''.join(f'<div class="abs" id="g36a{k}" style="inset:30px;border-radius:22px;background:rgba(10,10,10,.35);border:1.5px solid rgba(255,255,255,.12)">'
                   f'{mini_app(kind, S - 60, S - 60)}</div>' for k, kind in enumerate(('grid', 'list', 'wide')))
    b.raw(f'<div class="abs p3" style="left:{CX}px;top:{CY}px;width:0;height:0;transform:rotateX(58deg) rotateZ(-40deg)">'
          f'<div class="abs p3 x" id="g36s0" style="left:0;top:0;transform:translateZ(0px)">'
          f'<div class="gl g36-pl" id="g36L0"><div class="grid"></div>'
          f'<div class="g36-dot"></div><div class="g36-dot g36-dot2" id="g36d2"></div></div></div>'
          f'<div class="abs p3 x" id="g36s1" style="left:0;top:0;transform:translateZ({GZ}px)">'
          f'<div class="gl g36-pl" id="g36L1"><div class="grid"></div>{apps}</div></div>'
          f'</div>')
    # label kanan
    LX = 1190
    b.raw(f'<div class="g36-lab x" id="g36T1" style="left:{LX}px;top:270px"><div class="n">{icon("app", 34)}</div>'
          f'<div style="position:relative"><div class="nm" id="g36n1">Bungkus</div><div class="sb">aplikasi apa aja</div>'
          f'<div class="strike" id="g36k" style="left:-4px;top:22px;width:250px"></div></div></div>'
          f'<div class="g36-lab x" id="g36T0" style="left:{LX}px;top:560px"><div class="n" id="g36n0">{icon("lock", 34)}</div>'
          f'<div><div class="nm"><span class="hlw" id="g36hd"><i></i><b>Datanya</b></span></div></div></div>')
    b.chip('Dalam hitungan menit', LX, 392, t=tHit - 0.15, ic='clock', cls='sm', out=tPerlu - 0.3)
    b.js(f"IN('#g36s1', {b.L(tBikin - 0.2)}, {{y:0, z:-300, s:.8, d:.6}}); IN('#g36T1', {b.L(tBung - 0.15)}, {{x:40, y:0}});")
    # bungkus gonta-ganti cepat
    seq = [(0, tBikin - 0.2), (1, tApa - 0.08), (2, tHit - 0.05), (0, tMenit - 0.02), (1, tMenit + 0.32)]
    b.js("tl.set('#g36a1,#g36a2', {autoAlpha:0}, 0);")
    for (k, tt), (k2, _) in zip(seq[1:], seq[:-1]):
        b.js(f"tl.set('#g36a{k2}', {{autoAlpha:0}}, F({b.L(tt)})); tl.set('#g36a{k}', {{autoAlpha:1}}, F({b.L(tt)})); PULSE('#g36s1', {b.L(tt)}, 1.04);")
    # data: masuk, nyala + gembok pas 'jaga', makin padat pas 'kumpulin'
    b.js(f"IN('#g36s0', {b.L(tPerlu - 0.15)}, {{y:0, z:-300, s:.8, d:.6}}); IN('#g36T0', {b.L(tPerlu - 0.05)}, {{x:40, y:0}});"
         f"tl.set('#g36hd b', {{color:'#fff'}}, 0);"
         f"tl.set('#g36d2', {{autoAlpha:0}}, 0); FADE('#g36d2', {b.L(tKump - 0.1)}, .5);"
         f"tl.set('#g36T0 .hlw', {{autoAlpha:0}}, 0); FADE('#g36T0 .hlw', {b.L(tDatanya - 0.28)}, .2); HLW('#g36hd', {b.L(tDatanya - 0.2)});")
    b.lit('#g36L0', tJaga - 0.08)
    b.sfx(tJaga - 0.06, 'click-soft.mp3', -6)
    b.lit('#g36n0', tJaga - 0.08)
    b.pulse('#g36T0', tJaga - 0.05, 1.06)
    b.js(f"tl.to('#g36s0', {{z:-30, duration:.5, ease:'back.out(1.5)'}}, F({b.L(tJaga - 0.08)}));")
    # bukan aplikasinya: bungkus redup + dicoret
    b.js(f"tl.set('#g36k', {{scaleX:0}}, 0); STRIKE('#g36k', {b.L(tBukan - 0.05)}, .3);"
         f"tl.to('#g36s1, #g36T1', {{opacity:.32, duration:.4}}, F({b.L(tBukan - 0.05)}));")
    b.ilus('ILUSTRASI', t=tBikin)
    done(b)


ALL = [g30, w31, g32, g33, g34, a35, g36]
