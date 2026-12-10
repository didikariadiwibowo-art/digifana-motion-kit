#!/usr/bin/env python3
"""Agen 3 — kebiasaan 5 (gak gampang percaya benchmark): g21 … w29.
Waktu semua dari take (at()/T()). Bukti: epoch-faq, hn-eci, epoch-top, epoch, x-landwater. Peta titik g28 = mask darat Natural Earth 110m
(analysis/land-110m.json, world-atlas@2.0.2) dirasterisasi di sini (point-in-polygon numpy), cache analysis/landgrid-p3.json.
"""
import json
import math

import numpy as np

from core import at, P
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

# ═══════════════════════════ helper lokal ═══════════════════════════
LAND_SRC = P / 'analysis/land-110m.json'
LAND_GRID = P / 'analysis/landgrid-p3.json'


def landgrid(cols=120, rows=48, lat0=84.0, lat1=-60.0):
    """mask darat grid lat/lon (pusat sel). Balikin dict(cols, rows, lat0, lat1, mask=[str '0/1' per baris dari utara])."""
    key = f'{cols}x{rows}:{lat0}:{lat1}'
    if LAND_GRID.exists():
        d = json.loads(LAND_GRID.read_text())
        if d.get('key') == key:
            return d
    topo = json.loads(LAND_SRC.read_text())
    (sx, sy), (tx, ty) = topo['transform']['scale'], topo['transform']['translate']
    arcs = []
    for a in topo['arcs']:
        q = np.cumsum(np.array(a, float), 0)
        arcs.append(np.c_[q[:, 0] * sx + tx, q[:, 1] * sy + ty])

    def ring(idx):
        return np.vstack([(arcs[i] if i >= 0 else arcs[~i][::-1])[(1 if k else 0):] for k, i in enumerate(idx)])
    rings = []
    for g in topo['objects']['land']['geometries']:
        for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
            for r in poly:
                r = ring(r)
                j = np.where(np.abs(np.diff(r[:, 0])) > 180)[0]
                if len(j) == 1:      # keliling kutub (Antarktika) -> tutup lewat kutub
                    i = j[0]
                    a_, b_ = r[i], r[i + 1]
                    s = np.sign(a_[0])
                    pole = -90.0 if r[:, 1].mean() < 0 else 90.0
                    r = np.vstack([r[:i + 1], [[s * 180, a_[1]], [s * 180, pole], [-s * 180, pole], [-s * 180, b_[1]]], r[i + 1:]])
                elif len(j) >= 2:    # nyebrang garis tanggal 2x (Rusia, Fiji, Wrangel) -> unwrap
                    r = np.c_[np.unwrap(r[:, 0], period=360), r[:, 1]]
                rings.append(r)

    def in_ring(r, X, Y):
        x1, y1, x2, y2 = r[:-1, 0][None], r[:-1, 1][None], r[1:, 0][None], r[1:, 1][None]
        Xc, Yc = X[:, None], Y[:, None]
        cond = (y1 > Yc) != (y2 > Yc)
        xi = x1 + (Yc - y1) * (x2 - x1) / np.where(y2 == y1, 1e-12, y2 - y1)
        return ((cond & (Xc < xi)).sum(1) % 2).astype(bool)
    lons = -180 + (np.arange(cols) + .5) * 360 / cols
    lats = lat0 - (np.arange(rows) + .5) * (lat0 - lat1) / rows
    LO, LA = np.meshgrid(lons, lats)
    X, Y = LO.ravel(), LA.ravel()
    m = np.zeros(X.shape, bool)
    for r in rings:
        hit = in_ring(r, X, Y)
        if r[:, 0].max() > 180.5 or r[:, 0].min() < -180.5:
            hit |= in_ring(r, X + 360, Y) | in_ring(r, X - 360, Y)
        m ^= hit
    m = m.reshape(rows, cols)
    d = {'key': key, 'src': 'world-atlas@2.0.2 land-110m (Natural Earth)', 'cols': cols, 'rows': rows, 'lat0': lat0, 'lat1': lat1,
         'mask': [''.join('1' if v else '0' for v in row) for row in m]}
    LAND_GRID.write_text(json.dumps(d))
    return d


def bars(size=54, sw=1.9):
    """ikon papan skor (diagram batang) — icons.py gak punya; 'graph' di sana = diagram simpul"""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round"><path d="M3 21h18"/><rect x="4.6" y="11" width="3.6" height="7" rx="1"/><rect x="10.2" y="5" width="3.6" height="13" rx="1"/>'
            f'<rect x="15.8" y="13.5" width="3.6" height="4.5" rx="1"/></svg>')


def cmark(w, t, rects, d=0.45, step=0.18, pad=2):
    """stabilo di kotak plate bebas (px CSS plate) — sama dengan Win.mark, buat frasa yang belum ada di plates/<nama>.json"""
    for j, (x, y, ww, hh) in enumerate(rects):
        i = w.b.nid('m')
        w.ann.append(f'<div id="{i}" class="mk {"mul" if w.light else ""}" style="left:{x - pad}px;top:{y - 1}px;width:{ww + 2 * pad}px;height:{hh + 2}px"></div>')
        w.b.js(f"MARK('#{i}', {w.b.L(t + j * step)}, {d});")


def ilab(b, text, x, y, t, i=None):
    """label ILUSTRASI/CONTOH kecil (kit.ilus manggil FADE dengan durasi {} -> diganti ini)."""
    i = i or b.nid('il')
    b.body.append(f'<div id="{i}" class="x" style="position:absolute;left:{x}px;top:{y}px;font:400 15px Mono;letter-spacing:.18em;'
                  f'text-transform:uppercase;color:rgba(255,255,255,.42);white-space:nowrap">{esc(text)}</div>')
    b.js(f"FADE('#{i}', {b.L(t)}, .4);")
    return i


def gchip(b, label, glyph, x, y, t, cls='', i=None, a='POP'):
    """chip kaca dengan glyph bebas (html) di kotak ikon"""
    i = i or b.nid('gc')
    b.body.append(f'<div id="{i}" class="chip {cls} x" style="position:absolute;left:{x}px;top:{y}px"><span class="ci">{glyph}</span><span>{label}</span></div>')
    b.js(f"{a}('#{i}', {b.L(t)}, {{from:.55}});" if a == 'POP' else f"{a}('#{i}', {b.L(t)}, {{y:20}});")
    return i


def card(k, h, p=None, ic=None, ic_cls='', hs=32, tid=None, hid=None, pid=None):
    """isi kartu kaca standar: [tile] k / h / p"""
    tile = (f'<span class="tile {ic_cls}" {f"id={tid}" if tid else ""} style="width:64px;height:64px;border-radius:18px">{icon(ic, 32)}</span>'
            if ic else '')
    body = (f'<div style="min-width:0"><div class="k">{k}</div><div class="h" {f"id={hid}" if hid else ""} style="font-size:{hs}px;margin-top:8px;line-height:1.2">{h}</div>'
            + (f'<div class="p" {f"id={pid}" if pid else ""} style="margin-top:10px;font-size:23px">{p}</div>' if p else '') + '</div>')
    return f'<div class="row" style="gap:20px;align-items:flex-start">{tile}{body}</div>' if ic else body


def scard(k, h, ic, ic_cls='', hs=40, hid=None):
    """isi kartu kaca bertumpuk: [tile + k] sebaris, judul besar selebar kartu di bawahnya"""
    return (f'<div class="row" style="gap:16px"><span class="tile {ic_cls}" style="width:58px;height:58px;border-radius:17px">{icon(ic, 30)}</span>'
            f'<div class="k">{k}</div></div>'
            f'<div class="h" {f"id={hid}" if hid else ""} style="font-size:{hs}px;margin-top:18px;line-height:1.16;letter-spacing:-.01em">{h}</div>')


def hlw(text, i):
    """span stabilo (dinyalain pakai HLW)"""
    return f'<span class="hlw" id="{i}"><i></i><b>{esc(text)}</b></span>'


# ═══════════════════════════ g21 benchmark = ujian standar ═══════════════════════════
def g21():
    """Papan skor 3D (ILUSTRASI, tanpa angka) + model baru juara + piala; dipamerin ke semua platform (chip POP tiap nama)."""
    t0, t1 = T('g21-benchmark')
    b = G('g21-benchmark', t0, t1)
    b.fade_out = 0.5
    A = 301
    b.head('Semacam [ujian standar] buat model AI', at('benchmark', A) - 0.1, eyebrow='Benchmark', y=52, size=54,
           t_title=at('semacam', A) - 0.15, hl=at('ujian standar', A))
    t_sb = at('model AI', 303)
    t_new = at('model baru', 304)
    t_pamer = at('pamer', 305)
    t_nilai = at('nilai ujian', 306)
    # papan skor
    rows = [('Model A', .74), ('Model B', .61), ('Model C', .49)]
    rh = 96
    rhtml = ''
    for k, (nm, v) in enumerate(rows):
        rhtml += (f'<div class="abs g21row x" id="g21r{k}" style="left:0;right:0;top:{k * rh}px">'
                  f'<span class="g21ic">{icon("bot", 26)}</span><span class="g21nm">{nm}</span>'
                  f'<span class="g21bar"><i id="g21b{k}" style="transform:scaleX({v})"></i></span></div>')
    rhtml += (f'<div class="abs g21row on x" id="g21rn" style="left:0;right:0;top:0">'
              f'<span class="g21ic on">{icon("spark", 26)}</span><span class="g21nm">Model baru</span><span class="g21new">BARU</span>'
              f'<span class="g21bar on"><i id="g21bn" style="transform:scaleX(.93)"></i></span></div>')
    b.raw(f'<div class="abs p3" style="left:590px;top:244px;width:740px;height:580px;transform:rotateX(10deg) rotateY(-4deg)">'
          f'<div class="abs x" id="g21glow" style="left:-120px;right:-120px;top:420px;height:260px;border-radius:50%;'
          f'background:radial-gradient(closest-side,rgba(255,153,28,.20),rgba(255,153,28,0));transform:translateZ(-120px)"></div>'
          f'<div class="gl solid x" id="g21sb" style="inset:0">'
          f'<div class="abs" style="left:36px;right:36px;top:30px;display:flex;align-items:center;gap:16px">'
          f'<span class="tile" style="width:58px;height:58px;border-radius:17px">{bars(30)}</span>'
          f'<span style="font:600 32px Unbounded;letter-spacing:-.02em">Papan skor</span></div>'
          f'<div class="abs" style="right:36px;bottom:20px;font:400 15px Mono;letter-spacing:.18em;color:rgba(255,255,255,.42)">ILUSTRASI</div>'
          f'<div class="abs" style="left:36px;right:36px;top:128px;height:{4 * rh}px">{rhtml}</div></div>'
          f'<div class="abs x" id="g21tr" style="left:618px;top:-6px;transform:translateZ(50px)">'
          f'<div class="tile on" style="width:118px;height:118px;border-radius:34px">{icon("trophy", 58)}</div></div></div>')
    b.css.append('.g21row{height:78px;display:flex;align-items:center;gap:18px;padding:0 24px 0 14px;border-radius:20px;'
                 'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.08)}'
                 '.g21row.on{background:linear-gradient(90deg,rgba(255,153,28,.16),rgba(255,153,28,.04));border-color:rgba(255,170,70,.85);'
                 'box-shadow:0 0 34px rgba(255,153,28,.28),inset 0 1px 0 rgba(255,220,170,.3)}'
                 '.g21ic{display:flex;align-items:center;justify-content:center;width:50px;height:50px;border-radius:14px;flex:none;'
                 'background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.14);color:rgba(255,255,255,.8)}'
                 '.g21ic.on{background:#FF991C;border-color:#FFD08A;color:#0A0A0A}'
                 '.g21nm{font:700 27px Inter;width:170px;white-space:nowrap}'
                 '.g21new{font:700 15px Inter;letter-spacing:.14em;padding:6px 11px;border-radius:999px;background:#FF991C;color:#0A0A0A;margin-left:-6px}'
                 '.g21bar{position:relative;flex:1;height:16px;border-radius:8px;background:rgba(255,255,255,.07);overflow:hidden}'
                 '.g21bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:8px;background:linear-gradient(90deg,rgba(255,255,255,.35),rgba(255,255,255,.7));transform-origin:0 50%}'
                 '.g21bar.on i{background:linear-gradient(90deg,#E07A00,#FF991C 60%,#FFD08A);box-shadow:0 0 18px rgba(255,153,28,.8)}')
    b.js(f"IN3('#g21sb', {b.L(t_sb - .35)}, {{ry:-26, rx:14, z:-260, y:60, d:.75}}); FADE('#g21glow', {b.L(t_sb)}, .8);")
    for k, (nm, v) in enumerate(rows):
        b.js(f"IN('#g21r{k}', {b.L(t_sb + .05 + k * .12)}, {{x:-30, y:0, blur:8, d:.4}});"
             f"tl.fromTo('#g21b{k}', {{scaleX:0}}, {{scaleX:{v}, duration:.8, ease:'power3.out', immediateRender:true}}, F({b.L(t_sb + .2 + k * .12)}));")
    # model baru masuk paling atas, yang lama turun satu
    b.js(f"tl.to('#g21r0,#g21r1,#g21r2', {{y:{rh}, duration:.5, ease:'power3.inOut', stagger:.04}}, F({b.L(t_new - .2)}));"
         f"IN('#g21rn', {b.L(t_new + .1)}, {{x:-50, y:0, s:1.04, blur:10, d:.45}});"
         f"tl.fromTo('#g21bn', {{scaleX:0}}, {{scaleX:.93, duration:.9, ease:'power3.out', immediateRender:true}}, F({b.L(t_new + .25)}));")
    b.js(f"tl.set('#g21tr', {{autoAlpha:0}}, 0); tl.fromTo('#g21tr', {{autoAlpha:0, scale:.3, rotation:-25, y:60}}, "
         f"{{autoAlpha:1, scale:1, rotation:-8, y:0, duration:.6, ease:'back.out(2.2)', immediateRender:false}}, F({b.L(t_pamer)}));"
         f"FLOAT('#g21tr', T0, DUR, 7, 3.4);")
    b.pulse('#g21rn', t_nilai, 1.05)
    # dipamerin ke semua platform: kabel putus-putus -> chip POP tepat tiap nama
    t_pl = at('semua platform', 307)
    glyph = {'tw': icon('comment', 28, 2), 'th': '<span style="font:700 30px/1 Unbounded;margin-top:-4px">@</span>',
             'ig': icon('insta', 28, 2), 'yt': icon('play', 28, 2)}
    plats = [('tw', 'Twitter', at('twitter', 309), 128, 320, (590, 420)),
             ('th', 'Threads', at('trade', 310), 128, 600, (590, 640)),
             ('ig', 'Instagram', at('instagram', 310), 1452, 320, (1330, 420)),
             ('yt', 'YouTube', at('youtube', 311), 1452, 600, (1330, 640))]
    for k, (g, nm, tt, x, y, (ax, ay)) in enumerate(plats):
        ex = x + (262 if x < 960 else 0)
        ey = y + 37
        mx = (ax + ex) / 2
        b.wires.append(f'<path id="g21w{k}" class="dim dash x" d="M{ax} {ay} C{mx} {ay} {mx} {ey} {ex} {ey}"/>')
        b.js(f"FADE('#g21w{k}', {b.L(t_pl + k * .08)}, .5);")
        b.raw(f'<div class="pulse" id="g21p{k}"></div>')
        b.js(f"TRAVEL('#g21p{k}', '#g21w{k}', {b.L(tt - .35)}, .45);")
        gchip(b, nm, glyph[g], x, y, tt - .05, i=f'g21c{k}')
    b.css.append('#g21c0,#g21c1{min-width:262px}#g21c2,#g21c3{min-width:262px}')
    b.build()


# ═══════════════════════════ a22 kreator vs Karpathy (muka) ═══════════════════════════
FACE_CARD = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}


def a22():
    """Kanan: kartu kaca bergantian (kreator bikin uji -> Karpathy gak kemakan hype -> nilai dirilis pembuatnya sendiri). Kiri: kata kinetik."""
    t0, t1 = T('a22-hype')
    f = Face('a22-hype', t0, t1)
    A = 313
    t_kre, t_uji = at('banyak kreator', A), at('uji-uji', A)
    t_tern, t_andre = at('ternyata', 318), at('Andre', 318)
    t_ngg = at('nggak sama sekali', 320)
    t_ist, t_gamp = at('istilahnya', 321), at('nggak gampang', 322)
    t_hype, t_upg, t_ters = at('hype-hype', 323), at('upgrade', 325), at('tersebut', 327)
    t_nilai, t_diril, t_dari, t_plat = at('nilai-nilai', 328), at('dirilis', 329), at('kebanyakan dari', 331), at('platformnya', 332)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.55) 0%,rgba(6,6,6,.2) 22%,rgba(6,6,6,0) 32%)', t=t_kre - .3)
    # 1 kreator langsung bikin uji model baru
    vids = ''.join(f'<span class="tile" id="a22v{k}" style="width:92px;height:72px;border-radius:18px">{icon("play", 30)}</span>' for k in range(3))
    f.glass(1366, 300, 506, None,
            card('BANYAK KREATOR', 'Langsung bikin uji model baru', ic='users', hs=34) +
            f'<div class="row" style="gap:14px;margin-top:22px;padding-left:84px">{vids}</div>',
            t=t_kre - .1, cls='dark pad', o=FACE_CARD, out=t_ist - .1, i='a22c1')
    f.js(f"POP('#a22v0,#a22v1,#a22v2', {f.L(t_uji)}, {{from:.5, st:.12}});")
    # kiri: ternyata Karpathy gak sama sekali
    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)', t=t_tern - .3, out=t_nilai - .2)
    f.kw([('Ternyata', 0), ('Karpathy', 0), ('gak', 1), ('sama', 1), ('sekali.', 1)], 64, 330,
         [t_tern, t_andre, t_ngg, t_ngg + .3, t_ngg + .6], w=500, size=64, out=t_nilai - .3)
    # 2 gak gampang kemakan hype (nyala) + hype dicoret
    pills = ''.join(f'<div class="a22pl" id="a22p{k}">{icon("zap", 22, 2)}<span>{tx}</span><i id="a22s{k}"></i></div>'
                    for k, tx in enumerate(['hype terbaru', 'upgrade AI-nya']))
    f.glass(1366, 270, 506, None,
            card('KARPATHY', 'Gak gampang kemakan hype', ic='shield', ic_cls='on', hs=36) +
            f'<div style="display:flex;flex-direction:column;gap:12px;margin-top:24px;padding-left:84px">{pills}</div>',
            t=t_gamp - .1, cls='solid pad on', o=FACE_CARD, out=t_nilai - .3, i='a22c2')
    f.pulse('#a22c2', t_gamp + .5, 1.04)
    f.js(f"IN('#a22p0', {f.L(t_hype)}, {{x:20, y:0}}); IN('#a22p1', {f.L(t_upg)}, {{x:20, y:0}});"
         f"STRIKE('#a22s0', {f.L(t_ters - .2)}); STRIKE('#a22s1', {f.L(t_ters)});"
         f"TO('#a22p0,#a22p1', {f.L(t_ters + .1)}, {{opacity:.45}}, .3);")
    f.css.append('.a22pl{position:relative;display:inline-flex;align-self:flex-start;align-items:center;gap:10px;height:48px;padding:0 18px 0 14px;'
                 'border-radius:14px;background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.14);font:700 22px Inter;color:rgba(255,255,255,.85)}'
                 '.a22pl svg{color:#FF991C}.a22pl i{position:absolute;left:8px;right:8px;top:50%;height:4px;margin-top:-2px;border-radius:2px;'
                 'background:#FF5A4E;box-shadow:0 0 12px rgba(255,90,78,.7);transform-origin:0 50%}')
    # 3 nilai yang dipamerin -> kebanyakan dirilis pembuatnya sendiri
    f.glass(1366, 320, 506, None,
            scard('NILAI YANG DIPAMERIN',
                  f'<span id="a22h3a">Kebanyakan dirilis</span><br><span id="a22h3b">{hlw("pembuatnya sendiri", "a22hl")}</span>',
                  ic='trophy', hs=38),
            t=t_nilai - .1, cls='dark pad', o=FACE_CARD, i='a22c3')
    f.js(f"IN('#a22h3a', {f.L(t_diril - .1)}, {{y:16}}); IN('#a22h3b', {f.L(t_dari)}, {{y:16}}); HLW('#a22hl', {f.L(t_plat)});")
    f.build()


# ═══════════════════════════ a23 produk: yang dipamerin vs yang disembunyiin (muka) ═══════════════════════════
def a23():
    t0, t1 = T('a23-produk')
    f = Face('a23-produk', t0, t1)
    A = 334
    t_sama, t_ket, t_prod = at('sama aja', A), at('ketika', A), at('produk', 336)
    t_pamer, t_terb = at('pamerkan', 337), at('terbaik', 338)
    t_mana, t_jelek, t_tampil = at('Mana mau', 340), at('kejelekan', 341), at('akan ditampilkan', 343)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)', t=t_sama - .3)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.55) 0%,rgba(6,6,6,.2) 22%,rgba(6,6,6,0) 32%)', t=t_pamer - .3)
    f.kw([('Sama', 0), ('aja', 0), ('kayak', 0), ('produk', 1)], 64, 360, [t_sama, t_sama + .25, t_ket, t_prod], w=500, size=66)
    f.glass(1366, 230, 506, None,
            scard('YANG DIPAMERIN', '<span id="a23h1">Sisi terbaiknya <span class="am">★</span></span>', ic='star', ic_cls='on', hs=42),
            t=t_pamer - .1, cls='solid pad on', o=FACE_CARD, i='a23c1')
    f.js(f"IN('#a23h1', {f.L(t_terb - .1)}, {{y:16}});")
    f.pulse('#a23c1', t_terb + .1, 1.04)
    f.glass(1366, 480, 506, None,
            scard('YANG DISEMBUNYIIN', '<span id="a23h2">Kejelekannya</span>', ic='eye', hs=42) +
            f'<div class="abs hatch" id="a23cur" style="inset:0;border-radius:26px;background-color:rgba(10,10,10,.96);display:flex;align-items:center;justify-content:center">'
            f'<div class="row" style="gap:16px"><span class="tile" style="width:64px;height:64px;border-radius:18px">{icon("lock", 32)}</span>'
            f'<span style="font:700 32px Inter;color:rgba(255,255,255,.9)">Gak ditampilin</span></div></div>',
            t=t_mana - .1, cls='dark pad', o=FACE_CARD, i='a23c2', style='overflow:hidden')
    f.js(f"IN('#a23h2', {f.L(t_jelek - .1)}, {{y:16}});"
         f"tl.set('#a23cur', {{scaleX:0, transformOrigin:'0% 50%'}}, 0); tl.to('#a23cur', {{scaleX:1, duration:.45, ease:'power3.inOut'}}, F({f.L(t_tampil - .15)}));")
    f.build()


# ═══════════════════════════ g24 nilai ujian bisa diakalin ═══════════════════════════
def g24():
    """Kiri: plate epoch-faq (FAQ asli) kotak pertanyaan + stabilo 'model developers can optimize…'. Kanan: lembar ujian (ILUSTRASI)
    'dilatih khusus' -> bar nilai ujian tinggi vs 'dipakai beneran' rendah 'B aja'."""
    t0, t1 = T('g24-akalin')
    b = G('g24-akalin', t0, t1)
    b.fade_in = 0.5
    A = 345
    t_mas, t_nil, t_akal = at('Masalahnya', A), at('nilai ujian', A), at('diakalin', A)
    t_ada, t_lat, t_bag, t_tert = at('Ada model', 349), at('dilatih khusus', 349), at('bagus', 351), at('tertentu', 352)
    t_pad, t_pakai, t_has, t_baja = at('Padahal', 353), at('dipakai beneran', 354), at('hasilnya', 355), at('B aja', 356)
    b.head('Nilai ujian kayak gini [bisa diakalin]', t_mas, eyebrow='Masalahnya', y=52, size=52, t_title=t_nil - .1, hl=t_akal)
    w = b.window('epoch-faq', 150, 214, 830, 610, t_nil + .1, url='epoch.ai/eci', ry=7, rx=3, view=(641, 330, 2.0))
    w.rbox(t_akal + .2, 355, 212, 524, 54, out=t_lat - .2)
    w.mark(t_lat, 'model developers can optimize for high performance on certain benchmarks')
    b.srcpill('epoch.ai/eci · FAQ', 176, 864, t_nil + .6)
    # kanan: lembar ujian (ILUSTRASI)
    X = 1050
    b.raw(f'<div class="abs p3" style="left:{X}px;top:262px;width:760px;height:520px;transform:rotateY(-10deg) rotateX(4deg)">'
          f'<div class="gl solid pad x" id="g24ex" style="left:0;top:0;width:760px;height:520px;padding:34px 40px">'
          f'<div class="row" style="gap:18px"><span class="tile" id="g24t" style="width:72px;height:72px;border-radius:20px">{icon("file", 36)}</span>'
          f'<div><div class="k">LEMBAR UJIAN</div><div style="font:600 30px Unbounded;letter-spacing:-.02em;margin-top:6px">Ujian tertentu</div></div>'
          f'<span style="flex:1"></span><span style="font:400 15px Mono;letter-spacing:.18em;color:rgba(255,255,255,.42);align-self:flex-start">ILUSTRASI</span></div>'
          f'<div class="g24tag" id="g24lat">{icon("target", 26, 2)}<span>Dilatih khusus buat ujian ini</span></div>'
          f'<div class="g24m" id="g24m1"><div class="g24l"><span>Nilai di ujian</span><b id="g24v1">Bagus</b></div>'
          f'<div class="g24bar on"><i id="g24b1"></i></div></div>'
          f'<div class="g24m" id="g24m2"><div class="g24l"><span>Waktu dipakai beneran</span><b id="g24v2" class="g24meh">B aja</b></div>'
          f'<div class="g24bar"><i id="g24b2"></i></div></div>'
          f'</div></div>')
    b.css.append('.g24tag{display:inline-flex;align-items:center;gap:12px;margin-top:30px;height:58px;padding:0 22px 0 16px;border-radius:16px;'
                 'background:rgba(255,153,28,.12);border:1.5px solid rgba(255,153,28,.6);font:700 25px Inter;color:#FFD08A}'
                 '.g24m{margin-top:34px}.g24l{display:flex;align-items:baseline;justify-content:space-between;font:700 27px Inter}'
                 '.g24l b{font:700 30px Unbounded;letter-spacing:-.02em;color:#FF991C}.g24l b.g24meh{color:rgba(255,255,255,.75)}'
                 '.g24bar{position:relative;height:30px;margin-top:14px;border-radius:15px;background:rgba(255,255,255,.07);overflow:hidden;border:1.5px solid rgba(255,255,255,.08)}'
                 '.g24bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:15px;transform-origin:0 50%;background:linear-gradient(90deg,rgba(255,255,255,.3),rgba(255,255,255,.6))}'
                 '.g24bar.on i{background:linear-gradient(90deg,#E07A00,#FF991C 60%,#FFD08A);box-shadow:0 0 22px rgba(255,153,28,.8)}')
    b.js(f"IN3('#g24ex', {b.L(t_ada - .2)}, {{ry:-30, rx:10, z:-260, y:50}});"
         f"IN('#g24lat', {b.L(t_lat)}, {{x:-30, y:0, blur:8}}); ON('#g24t', {b.L(t_lat)}); PULSE('#g24t', {b.L(t_lat)});"
         f"IN('#g24m1', {b.L(t_bag - .5)}, {{y:20}}); tl.fromTo('#g24b1', {{scaleX:0}}, {{scaleX:.95, duration:.9, ease:'power3.out', immediateRender:true}}, F({b.L(t_bag - .3)}));"
         f"POP('#g24v1', {b.L(t_bag)}, {{from:.5}});"
         f"IN('#g24m2', {b.L(t_pakai - .2)}, {{y:20}}); tl.fromTo('#g24b2', {{scaleX:0}}, {{scaleX:.95, duration:.6, ease:'power2.out', immediateRender:true}}, F({b.L(t_pakai)}));"
         f"tl.to('#g24b2', {{scaleX:.42, duration:.6, ease:'power3.inOut'}}, F({b.L(t_has - .1)}));"
         f"POP('#g24v2', {b.L(t_has + .1)}, {{from:.5}}); TO('#g24m1', {b.L(t_has)}, {{opacity:.55}}, .4);")
    b.build()


# ═══════════════════════════ w25 komentar HN -> Epoch Capabilities Index ═══════════════════════════
def w25():
    """Fase 1 plate hn-eci (komentar asli Karpathy) stabilo "Currently I recommend Epoch's ECI"; fase 2 plate epoch-top (halaman + grafik ECI
    asli); fase 3 plate epoch stabilo 'over 50 distinct benchmarks' + 50 kotak benchmark ngumpul jadi 1 skor."""
    t0, t1 = T('w25-eci')
    b = G('w25-eci', t0, t1)
    A = 357
    t_mak, t_kom, t_hn, t_forum = at('Makanya', A), at('komentar', A), at('Hacker News', A), at('forum diskusi', A)
    t_nyar = at('nyaranin', 362)
    t_ep1, t_idx1, t_ep2 = at('Epoch Capabilities', 363), at('Index', 365), at('lihat Epoch', 366)
    t_ini, t_gab, t_pul, t_bm = at('Ini nilai gabungan', 367), at('gabungan', 368), at('puluhan', 369), at('brand mark', 369)
    t_hit, t_lemb = at('dihitung ulang', 370), at('lembaga riset', 371)
    # fase 1 — komentar Hacker News
    h1 = b.head('Komentar Karpathy di [Hacker News]', t_mak, eyebrow='Makanya', y=52, size=52, t_title=t_kom - .1, hl=t_hn)
    w1 = b.window('hn-eci', 210, 236, 1500, 470, t_mak + .1, url='news.ycombinator.com', ry=-6, rx=3, view=(440, 0, 1.0))
    w1.focus(t_nyar - .25, "Currently I recommend Epoch's ECI", z=1.12, dx=18)
    w1.mark(t_nyar, "Currently I recommend Epoch's ECI")
    b.chip('Forum diskusi orang teknologi', 236, 752, t=t_forum, ic='users', out=t_ep1 - .3)
    b.srcpill('news.ycombinator.com · komentar karpathy', 1080, 766, t_mak + .7, out=t_ep1 - .3)
    b.out(f'#{h1}', t_ep1 - .3)
    w1.out(t_ep1 - .35)
    # fase 2 — halaman Epoch Capabilities Index (grafik asli)
    b.head('Dia nyaranin [Epoch Capabilities Index]', t_ep1 - .1, eyebrow='Saran Karpathy', y=52, size=52, t_title=t_ep1, hl=t_idx1)
    w2 = b.window('epoch-top', 260, 214, 1400, 640, t_ep1 - .1, url='epoch.ai/eci', ry=6, rx=3)
    w2.rbox(t_idx1, 58, 180, 482, 50, out=t_ep2)
    w2.cam(t_ep2, 640, 700, 1.15, d=1.1)
    sp2 = b.srcpill('epoch.ai/eci', 280, 884, t_ep1 + .4, out=t_ini - .3)
    w2.out(t_ini - .35)
    # fase 3 — 50+ benchmark -> 1 skor
    w3 = b.window('epoch', 120, 236, 820, 600, t_ini - .2, url='epoch.ai/eci', ry=8, rx=3, view=(638, 420, 2.1))
    w3.mark(t_pul, 'over 50 distinct benchmarks')
    b.srcpill('epoch.ai/eci · dokumentasi ECI', 140, 878, t_ini + .3)
    gx, gy, cs, gap = 1086, 300, 54, 12
    cells = ''
    ox, oy = 1410, 610
    conv = []
    for k in range(50):
        r, c = divmod(k, 10)
        x, y = gx + c * (cs + gap), gy + r * (cs + gap)
        cells += f'<div class="abs w25c x" id="w25c{k}" style="left:{x}px;top:{y}px">{bars(24, 2)}</div>'
        conv.append((k, ox - (x + cs / 2), oy - (y + cs / 2)))
    b.raw(cells)
    b.el('<i></i>50+ benchmark', 1086, 238, cls='eyb', t=t_pul, o={'y': 14}, i='w25eb')
    b.css.append('.w25c{width:54px;height:54px;border-radius:15px;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.75);'
                 'background:linear-gradient(165deg,rgba(255,255,255,.12),rgba(255,255,255,.03));border:1.5px solid rgba(255,255,255,.16);'
                 'box-shadow:inset 0 1px 0 rgba(255,255,255,.2),0 10px 24px rgba(0,0,0,.45)}'
                 '#w25eb{position:absolute}')
    b.js(f"IN('.w25c', {b.L(t_gab - .1)}, {{y:24, s:.6, blur:6, d:.35, st:.014}});")
    for k, dx, dy in conv:
        tt = t_bm + .05 + (k % 10) * .018 + (k // 10) * .03
        b.js(f"tl.to('#w25c{k}', {{x:{dx:.0f}, y:{dy:.0f}, scale:.2, autoAlpha:0, duration:.55, ease:'power3.in'}}, F({b.L(tt)}));")
    b.raw(f'<div class="abs x" id="w25o" style="left:{ox - 108}px;top:{oy - 108}px;width:216px;height:216px">'
          f'<div class="gl solid on" style="inset:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
          f'<div style="font:700 50px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt">1 skor</span></div>'
          f'<div style="font:400 16px Mono;letter-spacing:.2em;color:rgba(255,255,255,.62)">ECI</div></div></div>')
    b.js(f"POP('#w25o', {b.L(t_bm + .55)}, {{from:.3, ease:'back.out(1.8)'}});")
    b.js(f"TO('#w25eb', {b.L(t_bm + .55)}, {{x:{ox - 1086 - 105}, y:{oy - 108 - 70 - 238}}}, .6, 'power3.inOut');")
    b.glass(1210, 766, 400, None, '<div class="k">DIHITUNG ULANG</div><div class="h" style="margin-top:10px;font-size:30px">Lembaga riset Epoch</div>',
            t=t_hit, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 30}, i='w25k')
    b.lit('#w25k', t_lemb)
    b.build()


# ═══════════════════════════ g26 timbangan: rasa vs papan skor ═══════════════════════════
def g26():
    """Timbangan 3D: piring kiri 'yang dia rasain waktu ngobrol langsung' (turun, nyala) vs kanan 'angka di papan skor' (naik, redup)."""
    t0, t1 = T('g26-rasa')
    b = G('g26-rasa', t0, t1)
    b.fade_out = 0.5
    A = 373
    t_men, t_karp, t_perc = at('menurut', A), at('karpati', 374), at('lebih percaya', 375)
    t_ras, t_ngob, t_lang = at('rasain', 376), at('ngobrol langsung', 377), at('langsung', 378)
    t_dib, t_ang = at('dibanding', 379), at('angka', 379)
    b.head('Karpathy lebih percaya [yang dia rasain]', t_men, eyebrow='Menurut saya', y=52, size=52, t_title=t_karp - .1, hl=t_ras)
    PX, PY, L = 960, 372, 500
    pan = lambda side, inner: (
        f'<div class="abs" id="g26{side}" style="left:{(PX - L if side == "L" else PX + L) - 220}px;top:{PY}px;width:440px;height:420px">'
        f'<svg class="abs" style="left:0;top:0;width:440px;height:130px;overflow:visible"><path d="M220 0 L30 122 M220 0 L410 122" '
        f'style="fill:none;stroke:rgba(255,220,170,.55);stroke-width:2.5"/><circle cx="220" cy="0" r="9" style="fill:#FFD08A"/></svg>'
        f'<div class="gl solid g26pan" id="g26c{side}" style="left:0;top:118px;width:440px;height:262px;padding:26px 30px">{inner}</div></div>')
    left = (f'<div class="row" style="gap:18px"><span class="tile" id="g26tl" style="width:76px;height:76px;border-radius:22px">{icon("chat", 38)}</span>'
            f'<div class="k" id="g26kl">YANG DIA RASAIN</div></div>'
            f'<div id="g26hl" style="margin-top:20px;font:700 31px/1.2 Inter">Waktu ngobrol langsung sama modelnya</div>')
    right = (f'<div class="row" style="gap:18px"><span class="tile" style="width:76px;height:76px;border-radius:22px">{bars(40)}</span>'
             f'<div class="k" id="g26kr" style="color:rgba(255,255,255,.55)">DIBANDING</div></div>'
             f'<div id="g26hr" style="margin-top:20px;font:700 31px/1.2 Inter">Angka di papan skor</div>')
    b.raw(f'<div class="abs p3 x" id="g26sc" style="left:0;top:0;width:1920px;height:1080px;transform-origin:960px 600px">'
          f'<div class="abs" style="left:{PX - 260}px;top:770px;width:520px;height:120px;border-radius:50%;'
          f'background:radial-gradient(closest-side,rgba(255,153,28,.22),rgba(255,153,28,0))"></div>'
          f'<div class="abs" style="left:{PX - 150}px;top:796px;width:300px;height:34px;border-radius:50%;background:linear-gradient(180deg,#3a3a3a,#141414);'
          f'border:1.5px solid rgba(255,255,255,.16);box-shadow:0 20px 40px rgba(0,0,0,.6)"></div>'
          f'<div class="abs" style="left:{PX - 13}px;top:{PY}px;width:26px;height:{812 - PY}px;border-radius:13px;'
          f'background:linear-gradient(90deg,#2a2a2a,#6a6a6a 45%,#222);border:1px solid rgba(255,255,255,.14)"></div>'
          f'<div class="abs" id="g26beam" style="left:{PX - L - 14}px;top:{PY - 9}px;width:{2 * L + 28}px;height:18px;border-radius:9px;'
          f'background:linear-gradient(180deg,#FFD08A,#FF991C 55%,#B86400);box-shadow:0 0 26px rgba(255,153,28,.5),0 10px 24px rgba(0,0,0,.5)"></div>'
          f'<div class="abs" style="left:{PX - 22}px;top:{PY - 22}px;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff3df,#FF991C 60%,#a85a00);'
          f'box-shadow:0 0 30px rgba(255,153,28,.7)"></div>'
          f'{pan("L", left)}{pan("R", right)}</div>')
    b.css.append('.g26pan{transition:none}')
    b.js(f"IN3('#g26sc', {b.L(t_karp - .2)}, {{ry:-14, rx:16, z:-300, y:80, d:.8}});"
         f"IN('#g26kl', {b.L(t_ras - .1)}, {{y:14}});"
         f"IN('#g26kr,#g26hr', {b.L(t_dib - .1)}, {{y:14, st:.12}});")
    b.js(f"IN('#g26hl', {b.L(t_ngob - .15)}, {{y:14}});")
    # miring: kiri (rasa) turun pas 'lebih percaya', makin berat pas 'angka'
    for t_, deg, ease in ((t_perc, 6, 'elastic.out(1,.55)'), (t_ang, 9, 'back.out(2)')):
        dy = L * math.sin(math.radians(deg))
        b.js(f"TO('#g26beam', {b.L(t_)}, {{rotation:{-deg}}}, 1.1, '{ease}');"
             f"TO('#g26L', {b.L(t_)}, {{y:{dy:.1f}, x:{L * (1 - math.cos(math.radians(deg))):.1f}}}, 1.1, '{ease}');"
             f"TO('#g26R', {b.L(t_)}, {{y:{-dy:.1f}, x:{-L * (1 - math.cos(math.radians(deg))):.1f}}}, 1.1, '{ease}');")
    b.lit('#g26cL', t_ras)
    b.lit('#g26tl', t_ras)
    b.pulse('#g26cL', t_lang, 1.04)
    b.lit('#g26cR', t_ang, 'dim')
    b.build()


# ═══════════════════════════ a27 pengalaman saya: Fable 5.2 vs Opus 5.5 (muka) ═══════════════════════════
def a27():
    """Kanan: kartu 'PENGALAMAN SAYA · ngedit video' Fable 5.2 vs Opus 5.5, Opus nyala 'lebih bagus'. Kiri: chip 'padahal … sama' beruntun."""
    t0, t1 = T('a27-pengalaman')
    f = Face('a27-pengalaman', t0, t1)
    A = 380.9
    t_real, t_fab, t_ngedit = at('real', A), at('fable', 384), at('ngedit video', 385)
    t_seb, t_opus = at('sebelumnya', 386), at('opus', 387)
    t_render, t_lebih, t_ditim = at('render', 391), at('lebih bagus', 392), at('ditimbang', 394)
    t_pad, t_prog, t_hist, t_cara = at('padahal programnya', 396), at('programnya', 396), at('historical', 398), at('cara', 399)
    t_motion, t_kont = at('motion', 402), at('konteksnya', 405)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t_real - .3)

    f.raw(f'<div class="eyb x" id="a27eb" style="left:1366px;top:236px"><i></i>PENGALAMAN SAYA<span id="a27sub">&nbsp;· NGEDIT VIDEO</span></div>')
    f.js(f"IN('#a27eb', {f.L(t_real - .1)}, {{y:14}}); tl.set('#a27sub', {{autoAlpha:0}}, 0); FADE('#a27sub', {f.L(t_ngedit)}, .4);")
    for k, (name, tag, tt) in enumerate([('Fable 5.2', 'KEMARIN', t_fab), ('Opus 5.5', 'SEBELUMNYA', t_opus)]):
        f.glass(1366, 300 + k * 116, 506, 98,
                f'<div class="a27row">{claude(56, 11)}<span class="a27nm">{name}</span><span style="flex:1"></span><span class="a27tg">{tag}</span></div>',
                t=tt - .15, cls='dark', o=FACE_CARD, i=f'a27r{k + 1}')
    f.glass(1366, 540, 506, None,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:58px;height:58px;border-radius:17px">{icon("video", 28)}</span>'
            f'<div class="k">HASIL RENDER</div></div>'
            f'<div class="a27pb"><i id="a27pbi"></i></div>'
            f'<div id="a27v" style="margin-top:16px;font:700 38px/1.15 Inter;letter-spacing:-.01em">Opus 5.5 {hlw("lebih bagus", "a27hl")}</div>',
            t=t_render - .15, cls='dark pad', o=FACE_CARD, i='a27rc')
    f.css.append('.a27row{position:absolute;inset:0;display:flex;align-items:center;gap:18px;padding:0 26px 0 20px}'
                 '#a27r2.on .a27nm{color:#fff}.a27nm{font:600 33px Unbounded;letter-spacing:-.02em;white-space:nowrap}'
                 '.a27tg{font:400 15px Mono;letter-spacing:.16em;color:rgba(255,255,255,.5)}'
                 '.a27pb{position:relative;height:10px;margin-top:20px;border-radius:5px;background:rgba(255,255,255,.08);overflow:hidden}'
                 '.a27pb i{position:absolute;inset:0;border-radius:5px;background:linear-gradient(90deg,rgba(255,255,255,.35),rgba(255,255,255,.75));transform-origin:0 50%}')
    f.js(f"tl.fromTo('#a27pbi', {{scaleX:0}}, {{scaleX:1, duration:{max(.4, t_lebih - t_render - .05):.2f}, ease:'power1.inOut', immediateRender:true}}, F({f.L(t_render)}));"
         f"IN('#a27v', {f.L(t_lebih - .1)}, {{y:16}}); HLW('#a27hl', {f.L(t_lebih + .25)});"
         f"ON('#a27r2', {f.L(t_lebih)}); PULSE('#a27r2', {f.L(t_lebih)}, 1.04);"
         f"TO('#a27r1', {f.L(t_ditim)}, {{opacity:.42}}, .4);")
    # kiri: padahal … semuanya sama
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.38) 25%,rgba(6,6,6,0) 37%)', t=t_pad - .3)
    f.el('<i></i>PADAHAL', 60, 300, cls='eyb', t=t_pad, o={'y': 14})
    for k, (tx, ic, tt) in enumerate([('Programnya sama', 'app', t_prog), ('Data lamanya sama', 'db', t_hist),
                                      ('Cara bikin videonya sama', 'video', t_cara), ('Konteksnya sama', 'layers', t_kont)]):
        f.chip(tx, 60, 366 + k * 92, t=tt - .1, ic=ic, i=f'a27k{k}', o={'x': -30, 'y': 0})
    f.pulse('#a27k2', t_motion, 1.06)
    f.build()


# ═══════════════════════════ g28 tes darat atau laut -> peta titik dunia ═══════════════════════════
def g28():
    """Grid titik dunia dari mask darat ASLI (Natural Earth 110m). Fase: model + 1 titik koordinat (CONTOH, Bandung) + garis lintang/bujur
    -> 'darat atau laut?' -> diulang: sapuan kolom kiri->kanan (urutan deterministik) -> titik darat terang, laut redup -> peta dunia."""
    t0, t1 = T('g28-peta')
    b = G('g28-peta', t0, t1)
    b.fade_in = 0.5
    A = 407
    t_sel, t_suka, t_tes = at('Selain itu', A), at('suka bikin', 408), at('tes aneh', 409)
    t_model, t_titik = at('Model AI', 412), at('titik koordinat', 413)
    t_lin, t_buj = at('lintang', 416), at('bujur', 417)
    t_tany, t_darat, t_laut, t_pert = at('ditanya', 417), at('darat atau', 418), at('laut', 419), at('Pertanyaan itu', 419)
    t_ulang, t_ribu = at('diulang', 420), at('ribuan titik', 421)
    t_jd, t_jl = at('darat itu diwarnai', 423), at('laut diwarnai', 425)
    t_has, t_peta = at('Hasilnya', 426), at('peta dunia', 427)
    G_ = landgrid()
    C, R, la0, la1 = G_['cols'], G_['rows'], G_['lat0'], G_['lat1']
    mask = G_['mask']
    cs = 12
    MW, MH = C * cs, R * cs
    MX, MY = 240, 236
    # titik CONTOH: Bandung (6,9° LS, 107,6° BT) -> sel darat terdekat
    lat_c, lon_c = -6.9, 107.6
    step_lat = (la0 - la1) / R
    rc, cc = int((la0 - lat_c) / step_lat), int((lon_c + 180) / (360 / C))
    cand = sorted(((abs(r - rc) + abs(c - cc), r, c) for r in range(rc - 2, rc + 3) for c in range(cc - 2, cc + 3) if mask[r][c] == '1'))
    _, rc, cc = cand[0]
    px, py = cc * cs + cs / 2, rc * cs + cs / 2
    # titik darat per kolom (urutan nyala = kolom kiri->kanan)
    cols_svg = []
    for c in range(C):
        dots = ''.join(f'<circle cx="{c * cs + cs / 2:.0f}" cy="{r * cs + cs / 2:.0f}" r="3.9"/>' for r in range(R) if mask[r][c] == '1')
        cols_svg.append(f'<g class="lc">{dots}</g>' if dots else '<g class="lc"></g>')
    pat = lambda a, rad: (f'background-image:radial-gradient(circle at {cs / 2}px {cs / 2}px,rgba(255,255,255,{a}) 0 {rad}px,transparent {rad + .7}px);'
                          f'background-size:{cs}px {cs}px')
    b.css.append(f'#g28m .lc{{fill:#F6F2EA}}'
                 f'#g28wire{{fill:none;stroke:#FF991C;stroke-width:3;stroke-linecap:round;filter:drop-shadow(0 0 6px rgba(255,153,28,.7))}}'
                 f'.g28x{{position:absolute;background:repeating-linear-gradient(90deg,rgba(255,170,60,.85) 0 10px,transparent 10px 18px)}}'
                 f'.g28y{{position:absolute;background:repeating-linear-gradient(180deg,rgba(255,170,60,.85) 0 10px,transparent 10px 18px)}}'
                 f'.g28ans{{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 24px;border-radius:16px;font:700 24px Inter;'
                 f'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.16);color:#fff}}'
                 f'.g28ans.on{{background:#FF991C;color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 30px rgba(255,153,28,.55)}}'
                 f'.g28lg{{display:flex;align-items:center;gap:14px;font:700 26px Inter}}')
    # kartu tag koordinat (CONTOH)
    tag = (f'<div class="gl dark x" id="g28tag" style="left:{px + 34:.0f}px;top:{py - 112:.0f}px;width:262px;padding:18px 22px">'
           f'<div class="row" style="justify-content:space-between"><span class="k">TITIK KOORDINAT</span></div>'
           f'<div id="g28lat" style="margin-top:12px;font:700 25px Inter;white-space:nowrap">Lintang <span class="am">6,9° LS</span></div>'
           f'<div id="g28lon" style="margin-top:8px;font:700 25px Inter;white-space:nowrap">Bujur <span class="am">107,6° BT</span></div>'
           f'<div style="margin-top:12px;font:400 14px Mono;letter-spacing:.18em;color:rgba(255,255,255,.42)">CONTOH</div></div>')
    model = (f'<div class="abs x" id="g28mod" style="left:34px;top:40px;width:150px;text-align:center">'
             f'<div class="tile on" style="margin:0 auto;width:104px;height:104px;border-radius:30px">{icon("bot", 50)}</div>'
             f'<div style="margin-top:10px;font:700 24px Inter">Model AI</div></div>')
    bubble = (f'<div class="gl solid x" id="g28q" style="left:30px;top:226px;width:340px;padding:22px 24px">'
              f'<div style="font:700 28px/1.2 Inter">Ini darat atau laut?</div>'
              f'<div class="row" style="gap:12px;margin-top:18px"><span class="g28ans" id="g28a1">Darat</span><span class="g28ans" id="g28a2">Laut</span></div></div>')
    wire = (f'<svg class="abs" style="left:0;top:0;width:{MW}px;height:{MH}px;overflow:visible">'
            f'<path id="g28wire" class="x" d="M{px:.0f} {py:.0f} C{px - 260:.0f} {py - 300:.0f} 520 -60 {184} 92"/></svg>'
            f'<div class="pulse" id="g28pu"></div>')
    pin = (f'<div class="abs x" id="g28ring" style="left:{px - 22:.0f}px;top:{py - 22:.0f}px;width:44px;height:44px;border-radius:50%;'
           f'border:3px solid #FF991C;box-shadow:0 0 22px rgba(255,153,28,.8)"></div>'
           f'<div class="abs x" id="g28pd" style="left:{px - 6:.0f}px;top:{py - 6:.0f}px;width:12px;height:12px;border-radius:50%;background:#F6F2EA;box-shadow:0 0 14px #fff"></div>'
           f'<div class="abs x" id="g28pin" style="left:{px - 28:.0f}px;top:{py - 86:.0f}px;width:56px;height:56px">'
           f'<div class="tile on" style="width:56px;height:56px;border-radius:17px">{icon("pin", 28)}</div></div>')
    cross = (f'<div class="g28x x" id="g28hx" style="left:0;top:{py - 1:.0f}px;width:{MW}px;height:2px;transform-origin:{px:.0f}px 50%"></div>'
             f'<div class="g28y x" id="g28vy" style="left:{px - 1:.0f}px;top:0;width:2px;height:{MH}px;transform-origin:50% {py:.0f}px"></div>')
    b.raw(f'<div class="abs p3" style="left:{MX}px;top:{MY}px;width:{MW}px;height:{MH}px;transform:rotateX(11deg);transform-origin:50% 60%">'
          f'<div class="abs x" id="g28m" style="left:0;top:0;width:{MW}px;height:{MH}px">'
          f'<div class="abs" id="g28pend" style="inset:0;{pat(.13, 1.6)}"></div>'
          f'<div class="abs" id="g28sea" style="inset:0;{pat(.32, 2.1)};clip-path:inset(0% 100% 0% 0%)"></div>'
          f'<svg class="abs" id="g28land" viewBox="0 0 {MW} {MH}" style="left:0;top:0;width:{MW}px;height:{MH}px;overflow:visible">{"".join(cols_svg)}</svg>'
          f'<div class="abs" id="g28scan" style="left:-2px;top:-14px;width:4px;height:{MH + 28}px;border-radius:2px;background:linear-gradient(180deg,rgba(255,153,28,0),#FFD08A 20%,#FF991C 80%,rgba(255,153,28,0));'
          f'box-shadow:0 0 24px 6px rgba(255,153,28,.55)"></div>'
          f'</div>{cross}{wire}{pin}{tag}{model}{bubble}</div>')
    # 1 judul
    h1 = b.head('Dia suka bikin [tes aneh] sendiri', t_sel, eyebrow='Selain itu', y=52, size=54, t_title=t_suka - .15, hl=t_tes)
    b.js(f"FADE('#g28m', {b.L(t_sel + .3)}, 1.2); tl.set('#g28land .lc', {{opacity:0}}, 0); tl.set('#g28scan', {{autoAlpha:0}}, 0);")
    # 2 model + 1 titik koordinat (CONTOH)
    b.js(f"POP('#g28mod', {b.L(t_model - .1)}, {{from:.5}});"
         f"tl.set('#g28pin', {{autoAlpha:0}}, 0); tl.fromTo('#g28pin', {{autoAlpha:0, y:-70}}, {{autoAlpha:1, y:0, duration:.5, ease:'bounce.out', immediateRender:false}}, F({b.L(t_titik - .15)}));"
         f"POP('#g28ring', {b.L(t_titik + .2)}, {{from:2.4, ease:'power3.out'}}); FADE('#g28pd', {b.L(t_titik + .2)}, .3);"
         f"IN3('#g28tag', {b.L(t_titik + .3)}, {{ry:-24, rx:8, z:-160, y:20, d:.6}});"
         f"tl.set('#g28lat,#g28lon', {{autoAlpha:0}}, 0); IN('#g28lat', {b.L(t_lin - .15)}, {{x:16, y:0}}); IN('#g28lon', {b.L(t_buj - .15)}, {{x:16, y:0}});"
         f"tl.set('#g28hx', {{scaleX:0, autoAlpha:1}}, 0); tl.to('#g28hx', {{scaleX:1, duration:.7, ease:'power2.out'}}, F({b.L(t_lin - .1)}));"
         f"tl.set('#g28vy', {{scaleY:0, autoAlpha:1}}, 0); tl.to('#g28vy', {{scaleY:1, duration:.6, ease:'power2.out'}}, F({b.L(t_buj - .1)}));"
         f"DRAW('#g28wire', {b.L(t_titik + .9)}, .7); TRAVEL('#g28pu', '#g28wire', {b.L(t_titik + 1.5)}, .8);")
    b.out(f'#{h1}', t_tany - .3)
    h2 = b.head('Ini [darat] atau [laut]?', t_tany - .1, y=52, size=60, t_title=t_tany - .1, hl=[t_darat, t_laut])
    b.js(f"IN('#g28q', {b.L(t_tany - .05)}, {{y:20, s:.94}}); POP('#g28a1', {b.L(t_darat)}, {{from:.6}}); POP('#g28a2', {b.L(t_laut)}, {{from:.6}});"
         f"ON('#g28a1', {b.L(t_pert)}); PULSE('#g28a1', {b.L(t_pert)}, 1.1); PULSE('#g28pd', {b.L(t_pert)}, 2.2);")
    # 3 diulang: sapuan kolom kiri -> kanan
    TS, TE = t_ulang + .2, t_has - .25
    D = TE - TS
    b.out('#g28tag,#g28q,#g28mod,#g28wire,#g28hx,#g28vy,#g28ring,#g28pin,#g28pd', t_ulang - .1)
    b.js(f"tl.set('#g28scan', {{autoAlpha:1, x:0}}, F({b.L(TS)})); tl.to('#g28scan', {{x:{MW}, duration:{D:.3f}, ease:'none'}}, F({b.L(TS)}));"
         f"tl.to('#g28scan', {{autoAlpha:0, duration:.25}}, F({b.L(TE)}));"
         f"tl.to('#g28sea', {{clipPath:'inset(0% 0% 0% 0%)', duration:{D:.3f}, ease:'none'}}, F({b.L(TS)}));"
         f"tl.fromTo('#g28land .lc', {{opacity:0}}, {{opacity:1, duration:.18, ease:'power1.out', stagger:{D / C:.4f}, immediateRender:false}}, F({b.L(TS + .02)}));"
         f"tl.fromTo('#g28land .lc', {{fill:'#FFB347'}}, {{fill:'#F6F2EA', duration:.9, ease:'power1.out', stagger:{D / C:.4f}, immediateRender:false}}, F({b.L(TS + .02)}));")
    b.el('diulang buat ribuan titik di seluruh dunia', 0, 150, 1920, cls='abs', t=t_ribu - .1, o={'y': 12}, out=t_has - .3,
         style='text-align:center;font:400 28px Inter;color:rgba(255,255,255,.68)')
    lg = lambda dot, tx: f'<div class="g28lg">{dot}<span>{tx}</span></div>'
    b.el(lg('<span style="width:16px;height:16px;border-radius:50%;background:#F6F2EA;box-shadow:0 0 10px rgba(255,255,255,.6)"></span>', 'darat'),
         MX, 862, t=t_jd - .1, o={'x': -20, 'y': 0})
    b.el(lg('<span style="width:8px;height:8px;margin:0 4px;border-radius:50%;background:rgba(255,255,255,.4)"></span>', 'laut'),
         MX + 170, 862, t=t_jl - .1, o={'x': -20, 'y': 0})
    ilab(b, 'ILUSTRASI · peta darat asli (Natural Earth)', 1150, 870, t_jd)
    # 4 hasilnya: peta dunia
    b.out(f'#{h2}', t_has - .25)
    b.head('Hasilnya kebentuk [peta dunia]', t_has, y=52, size=58, t_title=t_has, hl=t_peta)
    b.js(f"TO('#g28land .lc', {b.L(t_peta - .2)}, {{fill:'#FFB347'}}, .7, 'power1.inOut');"
         f"tl.fromTo('#g28m', {{scale:1}}, {{scale:1.025, duration:.5, yoyo:true, repeat:1, ease:'power2.out', immediateRender:false}}, F({b.L(t_peta - .2)}));")
    b.build()


# ═══════════════════════════ w29 plate x-landwater: model gak pernah dikasih peta ═══════════════════════════
def w29():
    """Plate x-landwater (postingan asli Karpathy 2 Okt 2026 + gambar peta 12 Claude): stabilo 'Land or Water?', 'coordinate as text',
    fokus ke gambar peta, stabilo 'The models know.'; kanan: kartu 'gak pernah dikasih gambar peta' -> 'kesimpen di otak model'
    -> 'nilai sendiri, gak nunggu benchmark' (ikon papan skor dicoret)."""
    t0, t1 = T('w29-plot')
    b = G('w29-plot', t0, t1)
    A = 429.7
    t_pad, t_pern, t_gamb = at('Padahal model', A), at('pernah dikasih', 430), at('gambar peta', 431)
    t_arti, t_peng, t_bumi, t_kes, t_otak = at('Artinya', 432), at('pengetahuan', 433), at('bentuk bumi', 434), at('kesimpen', 435), at('otak', 436)
    t_tes, t_karp, t_nilai, t_pint = at('tekstek kecil', 437), at('Carpati', 438), at('nilai sendiri', 439), at('pintar', 441)
    t_tanpa, t_nunggu = at('Tanpa nunggu', 442), at('nunggu', 443)
    w = b.window('x-landwater', 130, 126, 780, 712, t0 + .1, url='x.com/karpathy', ry=8, rx=3)
    w.mark(t_pad + .3, 'Land or Water?')
    cmark(w, t_pern, [(479, 119, 92, 20), (16, 143, 221, 20)])          # 'latitude and longitude coordinate as text'
    b.srcpill('x.com/karpathy · 2 Okt 2026', 156, 876, t0 + .7)
    MAPS = (22, 300, 556, 440)                                         # gambar 'How 12 blind Claudes see the Earth' (px CSS plate)
    w.cam(t_arti, 300, 522, 1.0, d=1.0)
    w.rbox(t_bumi, *MAPS, out=t_kes - .5)
    w.top(t_kes - .45, d=.8)
    w.mark(t_kes + .2, 'The models know.')
    w.cam(t_tes, 300, 522, 1.0, d=1.0)
    # kanan 1: gak pernah dikasih gambar peta
    X, Wd = 990, 820
    b.glass(X, 196, Wd, None,
            f'<div class="row" style="gap:22px"><div class="abs" style="left:0;top:0;width:0;height:0"></div>'
            f'<span class="tile" id="w29ti" style="position:relative;width:84px;height:84px;border-radius:24px">{icon("image", 40)}'
            f'<i class="w29x" id="w29s1"></i></span>'
            f'<div><div class="k">PADAHAL</div><div class="h" style="margin-top:8px;font-size:36px">Model gak pernah dikasih gambar peta</div>'
            f'<div class="p" id="w29p1" style="margin-top:8px">Cuma dikasih teks angka koordinat.</div></div></div>',
            t=t_gamb - .15, cls='dark pad', o={'ry': -26, 'rx': 8, 'z': -220, 'y': 40}, out=t_tes - .25, i='w29c1')
    b.css.append('.w29x{position:absolute;left:8px;right:8px;top:50%;height:6px;margin-top:-3px;border-radius:3px;background:#FF5A4E;'
                 'box-shadow:0 0 14px rgba(255,90,78,.8);transform:rotate(-38deg) scaleX(0);transform-origin:50% 50%}')
    b.js(f"tl.set('#w29s1', {{scaleX:0, rotation:-38}}, 0); tl.to('#w29s1', {{scaleX:1, duration:.35, ease:'power3.out'}}, F({b.L(t_gamb + .3)}));"
         f"tl.set('#w29p1', {{autoAlpha:0}}, 0); IN('#w29p1', {b.L(t_gamb + .5)}, {{y:12}});")
    # kanan 2: kesimpen di otak model
    b.glass(X, 470, Wd, None,
            f'<div class="row" style="gap:22px"><span class="tile" id="w29tb" style="width:84px;height:84px;border-radius:24px">{icon("brain", 42)}</span>'
            f'<div><div class="k">ARTINYA</div><div class="h" style="margin-top:8px;font-size:36px">Bentuk bumi udah kesimpen di otak model</div></div></div>',
            t=t_peng - .1, cls='dark pad', o={'ry': -26, 'rx': 8, 'z': -220, 'y': 40}, out=t_tes - .25, i='w29c2')
    b.lit('#w29c2', t_otak - .1)
    b.lit('#w29tb', t_otak - .1)
    b.pulse('#w29c2', t_otak - .1, 1.03)
    # kanan 3: nilai sendiri, gak nunggu benchmark (3 potong, masing-masing pas katanya)
    b.chip('Tes kecil kayak gini', X, 236, t=t_tes - .1, ic='target', cls='on')
    b.glass(X, 336, Wd, None,
            f'<div style="font:700 46px/1.16 Inter;letter-spacing:-.01em">Karpathy {hlw("nilai sendiri", "w29hl")} seberapa pintar modelnya</div>',
            t=t_karp - .15, cls='solid pad', o={'ry': -26, 'rx': 8, 'z': -220, 'y': 40}, i='w29c3')
    b.js(f"HLW('#w29hl', {b.L(t_nilai)});")
    b.glass(X, 560, Wd, None,
            f'<div class="row" style="gap:22px"><span class="tile" style="position:relative;width:76px;height:76px;border-radius:22px">{bars(38)}<i class="w29x" id="w29s3"></i></span>'
            f'<span style="font:700 34px Inter">Gak nunggu angka benchmark</span></div>',
            t=t_tanpa - .15, cls='dark pad', o={'ry': -26, 'rx': 8, 'z': -220, 'y': 40}, i='w29c4')
    b.js(f"tl.set('#w29s3', {{scaleX:0, rotation:-38}}, 0); tl.to('#w29s3', {{scaleX:1, duration:.35, ease:'power3.out'}}, F({b.L(t_nunggu)}));")
    b.build()


ALL = [g21, a22, a23, g24, w25, g26, a27, g28, w29]
