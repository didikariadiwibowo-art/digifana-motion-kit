#!/usr/bin/env python3
"""Agen 5 — project 6 "bikin ulang satu aplikasi" + cerita tanda tangan elektronik (670,0–779,1 dtk):
g41-ganti, g42-tanya3, g43-5fitur, g43b-gratis, a44-cerita, g45-esign, g45b-api, g45c-2jam.
Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya ikut acuan (pola Nate Herk, brand DIGIFANA).
Cerita = "seorang AI engineer yang punya perusahaan jasa AI" — TANPA nama orang / perusahaan / aplikasi asli. Semua UI = ILUSTRASI.
Benang merah di file ini: "Aplikasi kamu sendiri" (5 fitur, g43 → g43b) dan ubin "Sistem pusat" (zap emas, g43b → g45c)."""
import math

import kit
from core import at
from icons import icon
from kit import Face, esc, J
from nate import G, sfx
from timeline import T

# ═══════════════════════════ CSS bersama file ini (prefix p5) ═══════════════════════════
P5CSS = (
    '.p5win{position:absolute;inset:0;border-radius:24px;overflow:hidden;background:linear-gradient(170deg,#19191b,#0f0f10);'
    'border:1.5px solid rgba(255,255,255,.14);box-shadow:0 60px 140px rgba(0,0,0,.8),0 0 0 1px rgba(255,255,255,.04)}'
    '.p5win.on{border-color:rgba(255,170,70,.95);box-shadow:0 0 0 1px rgba(255,153,28,.35),0 0 60px rgba(255,153,28,.35),0 60px 140px rgba(0,0,0,.8)}'
    '.p5tb{position:absolute;left:0;right:0;top:0;height:58px;display:flex;align-items:center;gap:14px;padding:0 18px 0 100px;'
    'background:linear-gradient(#212123,#18181a);border-bottom:1px solid rgba(255,255,255,.08);font:700 21px Inter;color:rgba(255,255,255,.9);white-space:nowrap}'
    '.p5tb .tile{width:36px;height:36px;border-radius:11px}'
    '.p5dots{position:absolute;left:22px;top:22px;display:flex;gap:9px}.p5dots i{width:14px;height:14px;border-radius:50%;background:#3b3b3e}'
    '.p5bd{position:absolute;left:0;right:0;top:58px;bottom:0;overflow:hidden}'
    '.p5il{font:400 14px Mono;letter-spacing:.14em;color:rgba(255,255,255,.42);text-transform:uppercase;white-space:nowrap}'
    '.p5lab{position:absolute;text-align:center;font:600 28px/1.15 Unbounded;letter-spacing:-.02em;color:#fff}'
    '.p5lab small{display:block;margin-top:8px;font:400 21px/1.3 Inter;letter-spacing:0;color:rgba(255,255,255,.62)}'
    '.p5sl{position:absolute;text-align:center;font:700 21px/1.2 Inter;color:rgba(255,255,255,.78);white-space:nowrap}'
    '.p5ring{position:absolute;border-radius:50%;border:1.5px dashed rgba(255,196,120,.38)}'
    # baris fitur (aplikasi kamu sendiri)
    '.p5row{position:absolute;left:24px;right:24px;height:80px;border-radius:18px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08)}'
    '.p5row .tile{position:absolute;left:12px;top:12px;width:54px;height:54px;border-radius:15px}'
    '.p5row b{position:absolute;left:86px;top:0;line-height:78px;font:700 25px/78px Inter;color:#fff;white-space:nowrap}'
    # mini baris (versi kecil)
    '.p5mr{display:flex;align-items:center;gap:14px;height:44px;margin-top:12px;padding:0 12px 0 6px;border-radius:13px;background:rgba(255,255,255,.04);'
    'border:1px solid rgba(255,255,255,.07);font:700 19px Inter;color:rgba(255,255,255,.88);white-space:nowrap}'
    '.p5mr .tile{width:34px;height:34px;border-radius:10px}'
    '.p5fc{backface-visibility:hidden;-webkit-backface-visibility:hidden}'
    '.p5ok{position:absolute;right:-16px;top:-16px;width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
    'color:#0A0A0A;background:#FF991C;box-shadow:0 0 0 4px #0A0A0A,0 0 24px rgba(255,153,28,.7)}'
)

FEAT5 = [('box', 'Pesanan masuk'), ('layers', 'Stok barang'), ('users', 'Data pelanggan'), ('coin', 'Tagihan'), ('graph', 'Laporan harian')]
CHECK = icon('check', 26, 3)


def css(b):
    if P5CSS not in b.css:
        b.css.append(P5CSS)


def win_html(title, ic, body, on=False, tile_on=True, extra='', i=None):
    """jendela aplikasi karangan (bar judul + isi). Id jendela {i} (kelas p5win, bisa di-ON)."""
    idattr = f' id="{i}"' if i else ''
    return (f'<div class="p5win{" on" if on else ""}"{idattr}><div class="p5tb"><div class="p5dots"><i></i><i></i><i></i></div>'
            f'<span class="tile{" on" if tile_on else ""}">{icon(ic, 19, 2.2)}</span><span>{esc(title)}</span>{extra}</div>'
            f'<div class="p5bd">{body}</div></div>')


def winbox(b, i, x, y, w, h, html_, t=None, o=None, ry=0, rx=0):
    """pembungkus 3D + jendela. Id elemen animasi = i (kelas x)."""
    b.raw(f'<div class="abs p3" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotateY({ry}deg) rotateX({rx}deg)">'
          f'<div class="abs x" id="{i}" style="inset:0">{html_}</div></div>')
    if t is not None:
        b.js(f"IN3('#{i}', {b.L(t)}, {J(o or {'ry': -26, 'rx': 9, 'z': -320, 'y': 60, 'd': .75})});")
        sfx(b, t, 'whoosh-short.mp3', -9)
    return i


def center_chip(b, i, inner, y, t, cls='', x=0, w=1920, ic=None, o=None, claude=False):
    """chip di tengah (lebar otomatis). inner = HTML. Balikin id pembungkus (kena OUT). Isi chip id {i}c."""
    lead = (kit.claude(52, 10) if claude else (f'<span class="ci">{icon(ic, 28, 2)}</span>' if ic else ''))
    pad = 'padding-left:9px' if claude else ('' if ic else 'padding-left:30px')
    b.el(f'<span class="chip {cls}" id="{i}c" style="position:relative;{pad}">{lead}<span>{inner}</span></span>', x, y, w, i=i,
         t=t, a='IN', o=o or {'y': 20}, style='display:flex;justify-content:center')
    return i


def hlw(i, text):
    return f'<span class="hlw" id="{i}"><i></i><b>{esc(text)}</b></span>'


def zstrike(b, i, x, y, w, t, rot=0, z=60):
    """coret merah yang didorong ke depan (translateZ) biar gak ketutup kartu 3D yang miring"""
    b.raw(f'<div class="abs p3" style="left:0;top:0;width:1920px;height:1080px;transform:translateZ({z}px);pointer-events:none">'
          f'<div class="strike x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div></div>')
    b.js(f"STRIKE('#{i}', {b.L(t)});")
    return i


def label(b, i, cx, y, text, t, sub=None, w=420, cls='p5lab', a='IN'):
    s = f'<small>{sub}</small>' if sub else ''
    return b.el(f'{text}{s}', cx - w / 2, y, w, cls=cls, t=t, a=a, o={'y': 14, 'blur': 8} if a == 'IN' else None, i=i)


def pusat(b, p, cx, cy, t, size=160, t_lab=None, lab='Sistem pusat', sub=None, sats=(), t_sats=None, ic='zap'):
    """ubin 'Sistem pusat' (zap emas + cincin putus-putus berputar) + label. sats = [(ikon, label, x, y)] ubin redup yang udah nyambung.
    Id: {p}hub (ubin), {p}rg (cincin), {p}lb (label), {p}s{k} (satelit), {p}sl{k} (garis satelit)."""
    for k, (sic, slb, sx, sy) in enumerate(sats):
        b.wires.append(f'<path id="{p}sl{k}" class="dim x" d="M{cx} {cy} L{sx} {sy}"/>')
    r = size / 2 + 26
    b.el('', cx - r, cy - r, 2 * r, 2 * r, cls='p5ring', i=f'{p}rg', t=t + .15, a='FADE')
    b.js(f"SPIN('#{p}rg', T0, DUR, 14);")
    b.tile(ic, cx - size / 2, cy - size / 2, size, t=t, cls='on', i=f'{p}hub', o={'from': .4})
    sfx(b, t, 'pop.mp3', -7)
    label(b, f'{p}lb', cx, cy + size / 2 + 24, lab, t_lab if t_lab is not None else t + .15, sub=sub, w=440)
    ts = t_sats if t_sats is not None else t + .3
    for k, (sic, slb, sx, sy) in enumerate(sats):
        b.js(f"DRAW('#{p}sl{k}', {b.L(ts + k * .12)}, .4);")
        b.el(f'<span class="tile" style="width:84px;height:84px;border-radius:24px;margin:0 auto">{icon(sic, 40)}</span>'
             f'<div style="margin-top:10px;font:700 20px Inter;color:rgba(255,255,255,.7)">{esc(slb)}</div>',
             sx - 90, sy - 42, 180, i=f'{p}s{k}', t=ts + k * .12 + .15, a='POP', o={'from': .5}, style='text-align:center;opacity:.85')
    return f'{p}hub'


def flipcard(b, sid, x, y, w, h, n, ic, lab, t_in, t_flip, sub=None, t_sub=None, ry=0.0, z=0, label_size=30, icon_size=58):
    """kartu kaca bernomor: masuk tertutup (punggung = angka chrome), dibalik pas kata diucap (port acuan 2 DES).
    Id: {sid} (pembungkus), {sid}f (flip), {sid}c (muka .gl), {sid}i (tile), {sid}s (sub), {sid}ok (badge centang, tersembunyi)."""
    tile = 124
    ty = round(h * .17)
    ly = ty + tile + 28
    sub_html = (f'<div class="abs" id="{sid}s" style="left:24px;right:24px;top:{ly + 100}px;text-align:center;font:400 23px/1.36 Inter;'
                f'color:rgba(255,255,255,.68)">{sub}</div>' if sub else '')
    front = (f'<div class="gl solid p5fc" id="{sid}c" style="inset:0">'
             f'<div class="abs" style="left:28px;top:22px;font:700 60px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{n}</span></div>'
             f'<div class="tile abs" id="{sid}i" style="left:{(w - tile) / 2:.0f}px;top:{ty}px;width:{tile}px;height:{tile}px;border-radius:34px">{icon(ic, icon_size)}</div>'
             f'<div class="abs" style="left:18px;right:18px;top:{ly}px;text-align:center;font:600 {label_size}px/1.18 Unbounded;letter-spacing:-.025em">{lab}</div>'
             f'{sub_html}<span class="p5ok" id="{sid}ok">{CHECK}</span></div>')
    back = (f'<div class="gl p5fc" style="inset:0;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center">'
            f'<div style="font:700 170px/1 Unbounded;transform:skewX(-9deg)"><span class="chrome" style="opacity:.6">{n}</span></div></div>')
    b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;transform:translateZ({z}px) rotateY({ry}deg)">'
          f'<div class="abs x" id="{sid}" style="inset:0"><div class="abs p3" id="{sid}f" style="inset:0">{front}{back}</div></div></div>')
    b.js(f"IN('#{sid}', {b.L(t_in)}, {{y:60, s:.85, blur:12, d:.55}}); gsap.set('#{sid}f', {{rotationY:180, transformPerspective:1600}});"
         f"tl.set('#{sid}ok', {{autoAlpha:0}}, 0);")
    b.js(f"tl.to('#{sid}f', {{rotationY:0, duration:.75, ease:'back.out(1.25)'}}, F({b.L(t_flip)}));")
    sfx(b, t_flip + 0.05, 'pop.mp3', -7)
    if sub and t_sub is not None:
        b.js(f"IN('#{sid}s', {b.L(t_sub)}, {{y:14, blur:6}});")
    return sid


def _shade(f, i, t):
    """bayangan sisi buat beat muka, didorong ke belakang (translateZ) biar kartu 3D gak ikut gelap (port acuan 2 DES)."""
    sh = ('linear-gradient(90deg,rgba(6,6,6,.72) 0%,rgba(6,6,6,.28) 21%,rgba(6,6,6,0) 29%,rgba(6,6,6,0) 71%,'
          'rgba(6,6,6,.36) 77%,rgba(6,6,6,.8) 100%)')
    f.body.insert(0, f'<div id="{i}" class="shade" style="background:{sh};transform-origin:650px 480px;transform:translateZ(-700px) scale(1.42)"></div>')
    f.js(f"FADE('#{i}', {f.L(t)}, 0.5); FOUT('#{i}', {round(f.dur - 0.4, 3)}, 0.35);")


def ui_body(p, gold=False):
    """isi aplikasi generik (sidebar + 2 angka + 3 baris), buat jendela 'aplikasi yang dipakai'. Id potongan {p}u0..{p}u5."""
    ac = '#FF991C' if gold else 'rgba(255,255,255,.22)'
    acs = 'rgba(255,153,28,.16)' if gold else 'rgba(255,255,255,.05)'
    nav = ''.join(f'<div style="height:16px;width:{w}px;border-radius:8px;margin-top:20px;background:{ac if k == 0 else "rgba(255,255,255,.12)"}"></div>'
                  for k, w in enumerate((86, 70, 92, 60)))
    kpi = ''.join(f'<div id="{p}u{k}" style="flex:1;height:96px;border-radius:16px;background:{acs};border:1px solid rgba(255,255,255,.09);padding:16px">'
                  f'<div style="height:12px;width:60%;border-radius:6px;background:rgba(255,255,255,.18)"></div>'
                  f'<div style="height:26px;width:72%;border-radius:8px;margin-top:16px;background:{ac}"></div></div>' for k in range(2))
    rows = ''.join(f'<div id="{p}u{k + 2}" style="display:flex;align-items:center;gap:14px;height:46px;margin-top:14px;padding:0 14px;border-radius:12px;'
                   f'background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.07)"><i style="width:22px;height:22px;border-radius:7px;background:{ac}"></i>'
                   f'<i style="height:12px;width:{w}%;border-radius:6px;background:rgba(255,255,255,.16)"></i></div>' for k, w in enumerate((62, 48, 70)))
    return (f'<div class="abs" style="left:0;top:0;bottom:0;width:130px;padding:6px 20px;border-right:1px solid rgba(255,255,255,.07);'
            f'background:rgba(255,255,255,.02)">{nav}</div>'
            f'<div class="abs" style="left:150px;right:22px;top:22px"><div style="display:flex;gap:14px">{kpi}</div>{rows}</div>')


def mini_rows(p, n=5, gold=True):
    return ''.join(f'<div class="p5mr" id="{p}r{k}"><span class="tile{" on" if gold else ""}">{icon(ic, 18, 2.2)}</span>{esc(lb)}</div>'
                   for k, (ic, lb) in enumerate(FEAT5[:n]))


# ═══════════════════════════ g41-ganti ═══════════════════════════
def g41():
    """Head 'Bikin ulang [satu aplikasi]'. Fase 1: ubin refresh muter ('bikin ulang') → jendela aplikasi yang dipakai (redup) → jendela
    versi bikin ulang (emas) tersusun; chip 'Selama ini dipakai bisnis'. Fase 2: 3 kartu Dashboard · Alat kerja admin · CRM lengkap masuk
    tepat kata (isi mini hidup). Fase 3: badge centang tiap kartu + chip 'Sekarang bikin ulang aplikasi udah [lebih gampang]'."""
    t0, t1 = T('g41-ganti')
    b = G('g41-ganti', t0, t1)
    css(b)
    t_proy, t_bikin, t_satu, t_apl = at('proyek ini isinya', 670), at('bikin ulang satu', 670), at('satu aplikasi', 671), at('aplikasi dan selama', 671)
    t_dipakai, t_berupa = at('dipakai untuk', 673), at('Aplikasinya bisa berupa', 675)
    t_dash, t_alat, t_admin, t_crm, t_lengkap = at('dashboard', 676), at('alat kerja', 676.5), at('admin', 677.5), at('CRM', 678.5), at('lengkap', 679)
    t_skrg, t_bu2, t_gampang = at('sekarang bikin ulang', 679.5), at('bikin ulang aplikasi itu', 680), at('gampang', 681)
    b.head('Bikin ulang [satu aplikasi]', t_proy + 0.05, eyebrow='Project 6 · isinya', y=52, size=56, t_title=t_bikin - 0.12, hl=t_apl - 0.05)
    # ── fase 1
    tp_out = t_berupa - 0.3
    winbox(b, 'g41ow', 230, 290, 560, 380, win_html('Aplikasi yang dipakai', 'app', ui_body('g41a'), tile_on=False), t=t_satu - 0.18,
           o={'ry': -26, 'rx': 9, 'z': -320, 'y': 50, 'd': .7})
    b.js(f"tl.to('#g41ow', {{opacity:.55, duration:.5}}, F({b.L(t_apl + 0.6)}));")
    b.tile('refresh', 895, 415, 130, t=t_bikin - 0.08, cls='on', i='g41rf', o={'from': .4})
    b.js(f"tl.fromTo('#g41rf svg', {{rotation:-260}}, {{rotation:0, duration:1.1, ease:'power3.out', immediateRender:false}}, F({b.L(t_bikin - 0.08)}));"
         f"tl.fromTo('#g41rf svg', {{rotation:0}}, {{rotation:360, duration:1.0, ease:'power2.inOut', immediateRender:false}}, F({b.L(t_dipakai - 0.4)}));")
    sfx(b, t_bikin - 0.08, 'pop.mp3', -7)
    b.el('BIKIN ULANG', 860, 560, 200, cls='p5il', t=t_bikin + 0.1, a='FADE', i='g41rfl', style='text-align:center;color:#FF991C')
    w1 = b.wire('M790 480 L895 480', t_satu + 0.25, cls='dim dash', dur=.4)
    w2 = b.wire('M1025 480 L1130 480', t_apl + 0.2, dur=.4)
    winbox(b, 'g41nw', 1130, 290, 560, 380, win_html('Dibikin ulang', 'refresh', ui_body('g41b', gold=True), on=True), t=t_apl + 0.25,
           o={'ry': 26, 'rx': 9, 'z': -320, 'y': 50, 'd': .7})
    for k in range(6):
        b.js(f"IN('#g41bu{k}', {b.L(t_apl + 0.55 + k * 0.13)}, {{y:12, s:.9, blur:6, d:.3}});")
    b.chip('Selama ini dipakai bisnis', 230, 712, t=t_dipakai - 0.12, ic='box', i='g41ch1')
    b.ilus('ILUSTRASI', t=t_satu)
    b.js(f"OUT3('#g41ow', {b.L(tp_out)}, {{ry:24, z:-260}}); OUT3('#g41nw', {b.L(tp_out)}, {{ry:-24, z:-260}});"
         f"OUT('#g41rf, #g41rfl, #g41ch1', {b.L(tp_out)}); FOUT('#{w1}, #{w2}', {b.L(tp_out)}, .25);")
    # ── fase 2: 3 kartu
    b.el('APLIKASINYA BISA BERUPA', 250, 262, cls='p5il', t=t_berupa, a='FADE', i='g41eb', style='color:rgba(255,255,255,.55)')
    bars = [40, 62, 50, 84, 70, 98, 120]
    mini_dash = ('<div class="g41bars">' + ''.join(f'<i id="g41bar{k}" style="height:{h}px;{"background:#FF991C;box-shadow:0 0 18px rgba(255,153,28,.6)" if k == 6 else ""}"></i>'
                                                    for k, h in enumerate(bars)) + '</div>')
    mini_adm = ''.join(f'<div class="g41ck"><span id="g41cb{k}">{icon("check", 18, 3)}</span><i style="width:{w}%"></i></div>' for k, w in enumerate((70, 52, 62)))
    mini_crm = ''.join(f'<div class="g41ct"><span>{ch}</span><div><i style="width:{w1_}%"></i><i style="width:{w2_}%;opacity:.55"></i></div>'
                       f'<em>{st}</em></div>' for ch, w1_, w2_, st in (('A', 64, 42, 'baru'), ('B', 52, 60, 'follow-up'), ('C', 70, 36, 'beli')))
    cards = [('dash', 'Dashboard', None, mini_dash, t_dash), ('wrench', 'Alat kerja<br>admin', None, mini_adm, t_alat),
             ('users', 'CRM lengkap', 'data pelanggan &amp; penjualan', mini_crm, t_crm)]
    CW, CH, GAP = 440, 420, 50
    x0 = 960 - (3 * CW + 2 * GAP) / 2
    for k, (ic, lb, sub, mini, tt) in enumerate(cards):
        x = x0 + k * (CW + GAP)
        subh = f'<div style="margin-top:6px;font:400 19px Mono;letter-spacing:.04em;color:rgba(255,255,255,.5)">{sub}</div>' if sub else ''
        inner = (f'<div class="gl solid" id="g41c{k}" style="inset:0;padding:30px 30px">'
                 f'<div class="row" style="gap:18px;align-items:center"><span class="tile" id="g41t{k}" style="width:88px;height:88px;border-radius:25px">{icon(ic, 44)}</span>'
                 f'<div><div style="font:600 30px/1.15 Unbounded;letter-spacing:-.025em">{lb}</div>{subh}</div></div>'
                 f'<div class="abs" style="left:30px;right:30px;top:158px;bottom:28px">{mini}</div>'
                 f'<span class="p5ok" id="g41ok{k}">{CHECK}</span></div>')
        b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:300px;width:{CW}px;height:{CH}px;transform:rotateY({(1 - k) * 5}deg) translateZ({-abs(1 - k) * 30}px)">'
              f'<div class="abs x" id="g41w{k}" style="inset:0">{inner}</div></div>')
        b.js(f"IN3('#g41w{k}', {b.L(tt - 0.15)}, {{ry:-24, rx:8, z:-220, y:60, d:.6}}); ON('#g41t{k}', {b.L(tt)}); PULSE('#g41t{k}', {b.L(tt)}, 1.12);"
             f"tl.set('#g41ok{k}', {{autoAlpha:0}}, 0);")
        sfx(b, tt - 0.1, 'pop.mp3', -9)
    # isi mini hidup
    b.js(f"tl.fromTo('#g41w0 .g41bars i', {{scaleY:0}}, {{scaleY:1, duration:.5, ease:'power3.out', stagger:.05, immediateRender:false}}, F({b.L(t_dash)}));"
         f"gsap.set('#g41w0 .g41bars i', {{scaleY:0, transformOrigin:'50% 100%'}});")
    for k, tt in enumerate((t_alat + 0.3, t_admin - 0.1, t_admin + 0.2)):
        b.lit(f'#g41cb{k}', tt)
    b.js(f"IN('#g41w2 .g41ct', {b.L(t_crm + 0.1)}, {{x:20, y:0, blur:6, d:.3, st:.12}});")
    b.pulse('#g41c2', t_lengkap, 1.04)
    # ── fase 3
    for k in range(3):
        b.js(f"POP('#g41ok{k}', {b.L(t_bu2 + k * 0.14)}, {{from:.3}}); ON('#g41c{k}', {b.L(t_bu2 + k * 0.14)});")
    sfx(b, t_bu2, 'chime.mp3', -12)
    center_chip(b, 'g41c2x', f'Sekarang bikin ulang aplikasi udah {hlw("g41h", "lebih gampang")}', 762, t_skrg - 0.12, ic='sparkles', cls='on')
    b.js(f"HLW('#g41h', {b.L(t_gampang - 0.12)});")
    b.css.append('.g41bars{position:absolute;left:0;right:0;bottom:0;height:150px;display:flex;align-items:flex-end;gap:14px;padding:0 6px;'
                 'border-bottom:1.5px solid rgba(255,255,255,.14)}'
                 '.g41bars i{flex:1;border-radius:8px 8px 3px 3px;background:rgba(255,255,255,.2)}'
                 '.g41ck{display:flex;align-items:center;gap:16px;height:52px;margin-top:6px}'
                 '.g41ck span{display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:11px;flex:none;'
                 'border:2px solid rgba(255,255,255,.25);color:transparent}'
                 '.g41ck span.on{background:#FF991C;border-color:#FFD08A;color:#0A0A0A;box-shadow:0 0 18px rgba(255,153,28,.6)}'
                 '.g41ck i{height:14px;border-radius:7px;background:rgba(255,255,255,.18)}'
                 '.g41ct{display:flex;align-items:center;gap:14px;height:56px;margin-top:2px}'
                 '.g41ct span{display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:50%;flex:none;'
                 'font:700 18px Inter;background:rgba(255,153,28,.16);border:1.5px solid rgba(255,153,28,.55);color:#FFB347}'
                 '.g41ct div{flex:1;display:flex;flex-direction:column;gap:8px}.g41ct div i{height:11px;border-radius:6px;background:rgba(255,255,255,.2)}'
                 '.g41ct em{font:400 14px Mono;font-style:normal;letter-spacing:.06em;color:rgba(255,255,255,.55);padding:4px 9px;border-radius:8px;'
                 'border:1px solid rgba(255,255,255,.14)}')
    b.build()


# ═══════════════════════════ g42-tanya3 ═══════════════════════════
def g42():
    """Fase 1: 'Jadi, pertanyaannya' + pil merah 'bukan' + kartu 'Bisa dibikin atau gak?' dicoret merah. Fase 2: head '[Pertanyaannya] adalah…'
    + 3 kartu bernomor dibalik tepat tiap pertanyaan (apa yang dibutuhin · aman & gak bocor · akses cuma yang berhak).
    Fase 3: head 'Kalau [ketiga hal] ini udah jelas' + centang tiap kartu + chip logo Claude 'Bagian bikin aplikasinya bisa [dibantu AI]'."""
    t0, t1 = T('g42-tanya3')
    b = G('g42-tanya3', t0, t1)
    css(b)
    t_pert, t_bukan, t_bisa, t_enggak = at('pertanyaannya itu bukan', 683), at('bukan bisa', 683.5), at('bisa bikin atau', 684), at('enggak', 685)
    t_pert2, t_apa, t_butuh = at('pertanyaannya adalah', 685.5), at('apa yang sebenarnya', 686), at('dibutuhkan', 687.5)
    t_gimana, t_aman, t_bocor = at('gimana caranya', 689), at('aman', 690.5), at('bocor', 691.5)
    t_bagai, t_akses, t_berhak = at('bagaimana caranya', 692.5), at('akses suma', 693.5), at('berhak', 695)
    t_nah, t_ketiga, t_jelas = at('nah kalau ketiga', 695.7), at('ketiga hal', 696), at('jelas', 696.8)
    t_bagian, t_dibantu = at('bagian bikin', 697.3), at('dibantu AI', 699)
    # ── fase 1
    b.el(f'<span class="eyebrow" id="g42e1">Jadi, pertanyaannya</span><span class="chip sm" id="g42e2" style="position:relative;padding:0 24px;color:#FFB3AC;border-color:rgba(255,90,78,.8);background:rgba(255,90,78,.16);box-shadow:0 0 30px rgba(255,90,78,.35)">bukan</span>',
         0, 262, 1920, i='g42e', style='display:flex;justify-content:center;align-items:center;gap:16px')
    b.js(f"IN('#g42e1', {b.L(t_pert - 0.12)}, {{y:16}}); POP('#g42e2', {b.L(t_bukan - 0.05)}, {{from:.5}});")
    sfx(b, t_bukan - 0.05, 'pop.mp3', -8)
    q = (f'<div class="row" style="gap:28px;align-items:center"><span class="tile" id="g42qt" style="width:110px;height:110px;border-radius:30px">{icon("help", 56)}</span>'
         f'<div style="font:600 46px/1.1 Unbounded;letter-spacing:-.035em;white-space:nowrap">Bisa dibikin atau gak?</div></div>')
    b.glass(555, 360, 810, None, q, t=t_pert + 0.05, cls='solid pad', i='g42q', style='padding:34px 44px', o={'ry': -20, 'rx': 8, 'z': -240, 'y': 40})
    b.strike(585, 448, 750, t_enggak - 0.05, rot=-3, i='g42sk')
    b.lit('#g42q', t_enggak, 'bad')
    b.lit('#g42qt', t_enggak, 'bad')
    sfx(b, t_enggak, 'impact-bass.mp3', -12)
    tq = t_pert2 - 0.28
    b.js(f"OUT('#g42e, #g42q, #g42sk', {b.L(tq)});")
    # ── fase 2: 3 kartu
    hd = b.head('[Pertanyaannya] adalah…', t_pert2 - 0.05, y=64, size=56, hl=t_pert2 + 0.35)
    CW, CH, GAP = 420, 440, 46
    x0 = 960 - (3 * CW + 2 * GAP) / 2
    items = [('target', 'Apa yang<br>dibutuhin?', 'yang sebenarnya dibutuhin bisnis itu', t_apa, t_butuh - 0.1),
             ('shield', 'Aman, data<br>gak bocor?', 'aplikasinya aman dan datanya gak bocor', t_gimana, t_aman - 0.1),
             ('key', 'Akses cuma<br>yang berhak?', 'akses cuma dikasih ke orang yang berhak', t_bagai, t_akses - 0.1)]
    for k, (ic, lb, sub, tf, ton) in enumerate(items):
        kk = k - 1
        flipcard(b, f'g42k{k}', x0 + k * (CW + GAP), 280, CW, CH, k + 1, ic, lb, t_pert2 + 0.15 + k * 0.1, tf - 0.15, sub=sub, t_sub=ton,
                 ry=-kk * 5, z=-abs(kk) * 30, label_size=30)
        b.lit(f'#g42k{k}c', ton)
        b.lit(f'#g42k{k}i', ton)
        b.pulse(f'#g42k{k}c', ton, 1.04)
        if k:
            b.unlit(f'#g42k{k - 1}c', tf - 0.15)
            b.unlit(f'#g42k{k - 1}i', tf - 0.15)
    b.pulse('#g42k1i', t_bocor - 0.05, 1.14)
    b.pulse('#g42k2i', t_berhak - 0.05, 1.14)
    # ── fase 3
    b.out(f'#{hd}', t_nah - 0.05)
    hd2 = b.head('Kalau [ketiga hal] ini udah jelas', t_nah + 0.15, y=64, size=56, hl=t_ketiga + 0.05)
    for k in range(3):
        tk = t_jelas - 0.35 + k * 0.12
        b.js(f"POP('#g42k{k}ok', {b.L(tk)}, {{from:.3}}); ON('#g42k{k}c', {b.L(tk)}); ON('#g42k{k}i', {b.L(tk)});")
    sfx(b, t_jelas - 0.3, 'chime.mp3', -12)
    center_chip(b, 'g42cl', f'Bagian bikin aplikasinya bisa {hlw("g42h", "dibantu AI")}', 772, t_bagian - 0.12, claude=True)
    b.js(f"HLW('#g42h', {b.L(t_dibantu - 0.05)});")
    _ = hd2
    b.build()


# ═══════════════════════════ g43-5fitur ═══════════════════════════
G43_SEL = [(1, 2), (2, 9), (4, 5), (5, 10), (6, 3)]           # (baris, kolom) 5 fitur yang dipakai → FEAT5 urut
G43_IC = ['mail', 'calendar', 'image', 'chat', 'file', 'globe', 'bell', 'tag', 'pin', 'video', 'star', 'map', 'lock', 'search', 'folder',
          'sliders', 'list', 'clock', 'link', 'flag', 'book', 'slides', 'design', 'gift', 'heart', 'phone', 'send', 'eye', 'db', 'code',
          'term', 'mic', 'cloud', 'shield', 'key', 'bot', 'pen', 'filter', 'compass', 'trophy', 'thumb', 'help', 'kbd', 'pdf']


def g43():
    """Jendela 'Aplikasi langganan' berisi grid 96 ubin fitur (muncul pas 'fiturnya banyak banget') + chip 'Ratusan fitur'.
    'yang dipakai cuma 5': ubin lain redup, 5 nyala emas + kartu besar 'Yang dipakai cuma 5'. 'Daripada bayar langganan semua fitur' chip merah.
    'bikin ulang 5 fitur': jendela lama mundur, 5 ubin terbang ke jendela baru 'Aplikasi kamu sendiri' (5 baris fitur).
    'sesuaikan … cara kerja': chip sliders + 2 baris tukar posisi. 'lebih sederhana & pas': jendela baru nyala + chip emas."""
    t0, t1 = T('g43-5fitur')
    b = G('g43-5fitur', t0, t1)
    css(b)
    t_banyak, t_bayar, t_fitur, t_ratus = at('Banyak bisnis yang bayar', 700), at('bayar aplikasi', 701), at('fiturnya', 701.8), at('ratusan', 703)
    t_padahal, t_dipakai, t_cuma, t_5 = at('Padahal', 704), at('dipakai cuma', 704.5), at('cuma 5', 705), at('5', 705.3)
    t_bl, t_semua = at('bayar langganan', 706), at('semua fitur', 706.8)
    t_kamu, t_bu, t_benar, t_dip2 = at('Kamu bikin ulang', 707.9), at('bikin ulang 5', 708.3), at('benar-benar', 709.8), at('dipakai', 710.3)
    t_sesuai, t_cara = at('sesuaikan', 711.5), at('cara kerja', 712.5)
    t_apl2, t_sederhana, t_pas = at('Aplikasinya akan', 714), at('sederhana', 715.3), at('pas sama', 716.3)
    OX, OY, OW, OH = 130, 150, 900, 640
    TS, TG = 54, 14
    gx0, gy0 = OX + 49, OY + 58 + 26
    sel = {rc: k for k, rc in enumerate(G43_SEL)}
    cells = ''
    n = 0
    for r in range(8):
        for c in range(12):
            if (r, c) in sel:
                k = sel[(r, c)]
                cells += (f'<span class="p5ft k5" id="g43f{k}" style="left:{49 + c * (TS + TG)}px;top:{26 + r * (TS + TG)}px">'
                          f'{icon(FEAT5[k][0], 24, 2)}</span>')
            else:
                cells += (f'<span class="p5ft kn" style="left:{49 + c * (TS + TG)}px;top:{26 + r * (TS + TG)}px">'
                          f'{icon(G43_IC[(n * 7 + r) % len(G43_IC)], 22, 1.8)}</span>')
                n += 1
    pill = (f'<span id="g43pay" style="margin-left:auto;display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border-radius:999px;'
            f'border:1.5px solid rgba(255,153,28,.6);color:#FFB347;font:700 17px Inter">{icon("coin", 18, 2.2)}Bayar langganan</span>')
    winbox(b, 'g43ow', OX, OY, OW, OH, win_html('Aplikasi langganan', 'app', f'<div id="g43grid">{cells}</div>', tile_on=False, extra=pill),
           t=t_banyak + 0.05, o={'ry': -22, 'rx': 8, 'z': -300, 'y': 50, 'd': .75})
    b.js(f"POP('#g43pay', {b.L(t_bayar - 0.1)}, {{from:.6}});")
    b.js(f"(function(){{const els=$$('#g43grid .p5ft'); tl.set(els,{{autoAlpha:0}},0);"
         f"tl.fromTo(els,{{autoAlpha:0, scale:.3}},{{autoAlpha:1, scale:1, duration:.32, ease:'back.out(1.8)', immediateRender:false,"
         f" stagger:{{each:.009, grid:[8,12], from:'center'}}}}, F({b.L(t_fitur - 0.05)}));}})();")
    sfx(b, t_fitur, 'whoosh-short.mp3', -10)
    b.ilus('ILUSTRASI', t=t_banyak + 0.4)
    # kanan fase 1
    b.chip('Ratusan fitur', 1110, 250, t=t_ratus - 0.12, ic='layers', i='g43c1', out=t_dipakai - 0.35)
    b.js(f"TO('#g43grid .kn', {b.L(t_dipakai - 0.1)}, {{opacity:.16}}, .45);")
    for k in range(5):
        b.lit(f'#g43f{k}', t_cuma - 0.05 + k * 0.08)
        b.pulse(f'#g43f{k}', t_cuma - 0.05 + k * 0.08, 1.25)
    sfx(b, t_cuma, 'chime.mp3', -12)
    five = ''.join(f'<span class="tile on" id="g43s{k}" style="width:56px;height:56px;border-radius:16px">{icon(ic, 26, 2)}</span>' for k, (ic, _) in enumerate(FEAT5))
    card = (f'<div class="k">YANG DIPAKAI CUMA</div>'
            f'<div class="row" style="align-items:flex-end;gap:22px;margin-top:6px"><div id="g43n5" style="font:700 210px/.9 Unbounded;letter-spacing:-.06em">'
            f'<span class="goldtxt">5</span></div><div style="font:600 46px/1 Unbounded;padding-bottom:22px">fitur</div></div>'
            f'<div class="row" style="gap:12px;margin-top:24px">{five}</div>')
    b.glass(1110, 222, 600, None, card, t=t_dipakai - 0.2, cls='solid pad', i='g43k5', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40})
    b.js(f"POP('#g43n5', {b.L(t_5 - 0.1)}, {{from:.4}}); IN('#g43k5 .row .tile', {b.L(t_cuma)}, {{y:14, s:.6, blur:4, d:.3, st:.08}});")
    b.chip('Bayar langganan semua fitur', 1110, 652, t=t_bl - 0.12, ic='coin', cls='bad', i='g43c2')
    b.pulse('#g43pay', t_semua, 1.15)
    tp2 = t_kamu - 0.2
    b.out('#g43k5, #g43c2', tp2)
    # fase 2: jendela baru + 5 ubin terbang
    NX, NY, NW_, NH = 1150, 180, 620, 580
    rows = ''.join(f'<div class="p5row" id="g43r{k}" style="top:{22 + k * 96}px"><span class="tile on" id="g43rt{k}">{icon(ic, 26, 2)}</span>'
                   f'<b id="g43rl{k}">{esc(lb)}</b></div>' for k, (ic, lb) in enumerate(FEAT5))
    winbox(b, 'g43nw', NX, NY, NW_, NH, win_html('Aplikasi kamu sendiri', 'app', rows, i='g43nwin'), t=t_kamu - 0.05,
           o={'ry': 24, 'rx': 8, 'z': -300, 'y': 50, 'd': .7})
    tf = t_bu - 0.05
    for k, (r, c) in enumerate(G43_SEL):
        gx, gy = gx0 + c * (TS + TG), gy0 + r * (TS + TG)
        tx, ty = NX + 24 + 12, NY + 58 + 22 + k * 96 + 12
        b.raw(f'<span class="p5ft on x" id="g43fly{k}" style="left:{gx}px;top:{gy}px">{icon(FEAT5[k][0], 24, 2)}</span>')
        tl_ = tf + k * 0.07
        land = tl_ + 0.85
        b.js(f"tl.set('#g43fly{k}', {{autoAlpha:0}}, 0); tl.set('#g43fly{k}', {{autoAlpha:1}}, F({b.L(tl_)})); tl.set('#g43f{k}', {{autoAlpha:0}}, F({b.L(tl_)}));"
             f"tl.fromTo('#g43fly{k}', {{x:0, y:0, scale:1}}, {{x:{tx - gx}, y:{ty - gy}, scale:1, duration:.85, ease:'power3.inOut', immediateRender:false}}, F({b.L(tl_)}));"
             f"tl.set('#g43fly{k}', {{autoAlpha:0}}, F({b.L(land)})); tl.set('#g43rt{k}', {{autoAlpha:0}}, 0); tl.set('#g43rt{k}', {{autoAlpha:1}}, F({b.L(land)}));"
             f"IN('#g43rl{k}', {b.L(land + 0.02)}, {{x:-16, y:0, blur:6, d:.3}}); PULSE('#g43rt{k}', {b.L(land)}, 1.15);")
    sfx(b, tf, 'whoosh-short.mp3', -8)
    b.js(f"tl.to('#g43ow', {{x:-60, y:16, z:-420, opacity:.4, filter:'blur(1.5px)', duration:.9, ease:'power2.inOut'}}, F({b.L(tf)}));")
    b.chip('5 fitur yang benar-benar dipakai', NX + 24, NY + NH + 30, t=t_benar - 0.2, ic='check', cls='on', i='g43c3', out=t_sesuai - 0.3)
    # sesuaikan: chip + baris 2 & 4 tukar posisi
    b.chip('Disesuaikan sama cara kerja bisnis', NX + 24, NY + NH + 30, t=t_sesuai - 0.15, ic='sliders', i='g43c4', out=t_apl2 - 0.2)
    b.js(f"tl.to('#g43r1', {{y:192, duration:.6, ease:'power3.inOut'}}, F({b.L(t_cara - 0.05)}));"
         f"tl.to('#g43r3', {{y:-192, duration:.6, ease:'power3.inOut'}}, F({b.L(t_cara - 0.05)}));"
         f"PULSE('#g43r1, #g43r3', {b.L(t_cara + 0.6)}, 1.03);")
    # lebih sederhana & pas
    b.js(f"tl.to('#g43ow', {{opacity:.18, duration:.5}}, F({b.L(t_apl2)}));")
    b.lit('#g43nwin', t_sederhana - 0.1)
    b.pulse('#g43nw', t_sederhana - 0.1, 1.02)
    sfx(b, t_sederhana - 0.1, 'chime.mp3', -12)
    center_chip(b, 'g43c5', f'Lebih sederhana &amp; {hlw("g43h", "pas")} sama proses bisnisnya', NY + NH + 30, t_sederhana - 0.2, x=NX - 140, w=NW_ + 280,
                ic='target', cls='on')
    b.js(f"HLW('#g43h', {b.L(t_pas - 0.05)});")
    b.css.append('.p5ft{position:absolute;display:flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:15px;'
                 'background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.11);color:rgba(255,255,255,.5)}'
                 '.p5ft.on{color:#0A0A0A;background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);border-color:rgba(255,220,170,.9);'
                 'box-shadow:0 0 26px rgba(255,153,28,.6)}'
                 '#g43grid{position:absolute;inset:0}')
    b.build()


# ═══════════════════════════ g43b-gratis ═══════════════════════════
def g43b():
    """Fase 1: head 'Biayanya [hampir gratis]' + 3 kartu tagihan '$ / bulan' dicoret pas 'langganan bulanan' + chip merah 'ditagih pakai dolar'.
    Fase 2: 'Aplikasi kamu sendiri' (mini) + ubin Server pas 'dipasang di server'. Fase 3: Server jadi ubin emas 'Sistem pusat' (udah nyambung ke
    3 aplikasi), aplikasi kecil geser lalu nyolok ke situ (garis emas + titik cahaya) pas 'tinggal dipasang di situ'."""
    t0, t1 = T('g43b-gratis')
    b = G('g43b-gratis', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_biaya, t_hampir = at('Biayanya', 717.9), at('hampir gratis', 719)
    t_karena, t_bulanan = at('karena nggak', 720), at('bulanan', 721)
    t_apalagi, t_tagih, t_dolar = at('Apalagi', 721.4), at('ditagihkan', 722.3), at('dolar', 723)
    t_memang, t_dipasang, t_server = at('Memang aplikasinya', 723.6), at('dipasang di server', 724.9), at('server', 725.4)
    t_tapi, t_sistem, t_tadi = at('Tapi kalau', 726.3), at('sistem pusat', 727.4), at('tadi', 728)
    t_aplik, t_tinggal, t_situ = at('aplikasinya itu tinggal', 728.5), at('tinggal', 729.2), at('dipasang di situ', 729.4)
    # ── fase 1
    hd = b.head('Biayanya [hampir gratis]', t_biaya - 0.1, y=70, size=60, hl=t_hampir - 0.05)
    IW, IH, GAP = 380, 290, 40
    x0 = 960 - (3 * IW + 2 * GAP) / 2
    for k in range(3):
        inv = (f'<div class="row" style="gap:12px"><span class="tile" style="width:48px;height:48px;border-radius:14px">{icon("file", 24, 2)}</span>'
               f'<span class="k">TAGIHAN LANGGANAN</span></div>'
               f'<div style="margin-top:36px;font:700 70px/1 Unbounded;letter-spacing:-.04em"><span class="g43bd" id="g43bd{k}">$</span>'
               f'<span style="font-size:34px;color:rgba(255,255,255,.62)"> / bulan</span></div>'
               f'<div class="p5il" style="margin-top:40px">BULAN {k + 1}</div>')
        b.raw(f'<div class="abs p3" style="left:{x0 + k * (IW + GAP):.0f}px;top:250px;width:{IW}px;height:{IH}px;transform:rotateY({(1 - k) * 6}deg)">'
              f'<div class="abs x" id="g43bw{k}" style="inset:0"><div class="gl solid pad" id="g43bi{k}" style="inset:0;padding:28px 30px">{inv}</div></div></div>')
        b.js(f"IN3('#g43bw{k}', {b.L(t_karena - 0.12 + k * 0.12)}, {{ry:-24, rx:8, z:-220, y:50, d:.55}});")
        b.to(f'#g43bi{k}', t_bulanan + 0.1, {'opacity': .5}, .3)
    sfx(b, t_karena - 0.1, 'whoosh-short.mp3', -10)
    sk = zstrike(b, 'g43bsk', x0 - 30, 392, 3 * IW + 2 * GAP + 60, t_bulanan - 0.05, rot=-3)
    sfx(b, t_bulanan - 0.05, 'impact-bass.mp3', -12)
    center_chip(b, 'g43bc1', 'Apalagi yang ditagih pakai dolar', 612, t_tagih - 0.15, ic='coin', cls='bad')
    b.js(f"tl.to('.g43bd', {{color:'#FF5A4E', textShadow:'0 0 26px rgba(255,90,78,.8)', duration:.25}}, F({b.L(t_dolar - 0.08)}));"
         f"PULSE('.g43bd', {b.L(t_dolar - 0.08)}, 1.25);")
    b.ilus('ILUSTRASI', t=t_karena)
    tp = t_memang - 0.25
    b.js(f"OUT('#{hd}, #{sk}, #g43bc1', {b.L(tp)});" + ''.join(f"OUT3('#g43bw{k}', {b.L(tp + k * 0.04)}, {{ry:22, z:-240}});" for k in range(3)))
    # ── fase 2: aplikasi kecil + server
    AX, AY, AW, AH = 250, 300, 500, 380
    body = f'<div style="padding:8px 22px">{mini_rows("g43ba")}</div>'
    winbox(b, 'g43bap', AX, AY, AW, AH, win_html('Aplikasi kamu sendiri', 'app', body, i='g43bwin'), t=t_memang - 0.08,
           o={'ry': -24, 'rx': 8, 'z': -300, 'y': 50, 'd': .7})
    HX, HY, HS = 1330, 490, 160
    b.tile('server', HX - HS / 2, HY - HS / 2, HS, t=t_server - 0.15, i='g43bsv', o={'from': .4})
    sfx(b, t_server - 0.15, 'pop.mp3', -8)
    label(b, 'g43bsvl', HX, HY + HS / 2 + 24, 'Server', t_server - 0.05, w=420)
    wd = b.wire(f'M{AX + AW + 10} {HY} L{HX - HS / 2 - 14} {HY}', t_dipasang, cls='dim dash', dur=.4)
    center_chip(b, 'g43bc2', 'Tetap harus dipasang di server', 772, t_dipasang - 0.15, ic='server')
    # ── fase 3: server → sistem pusat
    tsw = t_sistem - 0.12
    b.js(f"OUT('#g43bc2, #g43bsvl', {b.L(t_tapi - 0.05)}); FOUT('#{wd}', {b.L(t_tapi - 0.05)}, .25);"
         f"tl.to('#g43bsv', {{autoAlpha:0, scale:.6, duration:.25, ease:'power2.in'}}, F({b.L(tsw)}));")
    sats = [('wa', 'WhatsApp', 1650, 300), ('graph', 'Excel', 1700, 520), ('book', 'Pembukuan', 1610, 730)]
    pusat(b, 'g43bp', HX, HY, tsw + 0.08, size=HS, lab='Sistem pusat', sub='yang udah kamu punya', t_lab=tsw + 0.2, sats=sats, t_sats=t_tadi - 0.3)
    # aplikasi kecil geser + nyolok
    shift = 300
    b.js(f"tl.to('#g43bap', {{x:{shift}, duration:.75, ease:'power3.inOut'}}, F({b.L(t_aplik - 0.05)}));")
    wg = f'M{AX + AW + shift + 6} {HY} L{HX - HS / 2 - 30} {HY}'
    b.wires.append(f'<path id="g43bwg" class="x" d="{wg}"/>')
    b.js(f"DRAW('#g43bwg', {b.L(t_tinggal - 0.15)}, .35);")
    b.wires.append(f'<path id="g43btr" d="{wg}" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g43bpu"></div><div class="pulse x" id="g43bpu2"></div>')
    b.js(f"TRAVEL('#g43bpu', '#g43btr', {b.L(t_tinggal + 0.2)}, .5); TRAVEL('#g43bpu2', '#g43btr', {b.L(t_tinggal + 0.55)}, .5);")
    b.lit('#g43bwin', t_tinggal + 0.05)
    b.pulse('#g43bp' + 'hub', t_tinggal + 0.7, 1.1)
    sfx(b, t_tinggal, 'chime.mp3', -11)
    center_chip(b, 'g43bc3', f'Aplikasinya tinggal {hlw("g43bh", "dipasang di situ")}', 812, t_aplik - 0.1, ic='plug', cls='on')
    b.js(f"HLW('#g43bh', {b.L(t_situ - 0.05)});")
    b.css.append('.g43bd{color:#FFB347}')
    b.build()


# ═══════════════════════════ a44-cerita (muka) ═══════════════════════════
def a44():
    """Muka. Kiri: kata kinetik 'Satu cerita yang bikin saya yakin'. Kanan: kartu kaca CERITA — 'Seorang AI engineer' lalu
    'Punya perusahaan jasa AI' (tanpa nama orang / perusahaan)."""
    t0, t1 = T('a44-cerita')
    f = Face('a44-cerita', t0, t1)
    css(f)
    _shade(f, 'a44sh', t0 + 0.05)
    t_satu, t_cer, t_yang, t_bikin, t_gue, t_yakin = (at('satu cerita', 730.6), at('cerita', 730.9), at('yang bikin gue', 731.3),
                                                      at('bikin gue', 731.5), at('gue yakin', 731.9), at('yakin', 732.2))
    t_seorang, t_eng, t_punya, t_jasa, t_pernah = at('seorang', 733.2), at('AI Engineer', 733.8), at('punya perusahaan', 735), at('jasa AI', 735.6), at('pernah bercerita', 736.3)
    f.kw([('Satu', 0), ('cerita', 1), ('yang', 0), ('bikin', 0), ('saya', 0), ('yakin', 1)], 56, 330,
         [t_satu - 0.12, t_cer - 0.1, t_yang - 0.1, t_bikin - 0.1, t_gue - 0.1, t_yakin - 0.1], w=390, size=56)
    card = (f'<div class="row" style="justify-content:space-between"><span class="k">CERITA</span>'
            f'<span style="color:#FF991C">{icon("book", 26, 2)}</span></div>'
            f'<div class="row" id="a44r1" style="gap:16px;margin-top:22px;align-items:center"><span class="tile" id="a44t1" style="width:66px;height:66px;border-radius:19px">{icon("user", 34)}</span>'
            f'<div style="font:600 30px/1.18 Unbounded;letter-spacing:-.025em">Seorang<br>AI engineer</div></div>'
            f'<div style="height:1.5px;background:rgba(255,255,255,.09);margin:22px 0 4px"></div>'
            f'<div class="row" id="a44r2" style="gap:16px;margin-top:16px;align-items:center"><span class="tile" id="a44t2" style="width:66px;height:66px;border-radius:19px">{icon("server", 34)}</span>'
            f'<div style="font:700 26px/1.3 Inter">Punya perusahaan<br>jasa AI</div></div>')
    f.glass(1464, 260, 412, None, card, t=t_seorang - 0.25, cls='dark pad', i='a44c', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30})
    sfx(f, t_seorang - 0.2, 'whoosh-short.mp3', -11)
    f.js(f"tl.set('#a44r1 > div', {{autoAlpha:0}}, 0); IN('#a44r1 > div', {f.L(t_eng - 0.15)}, {{x:20, y:0, blur:6, d:.35}});"
         f"ON('#a44t1', {f.L(t_eng)}); PULSE('#a44t1', {f.L(t_eng)}, 1.12);"
         f"IN('#a44r2', {f.L(t_punya - 0.12)}, {{x:20, y:0, blur:6, d:.35}}); ON('#a44t2', {f.L(t_jasa - 0.05)}); OFF('#a44t1', {f.L(t_jasa - 0.05)});"
         f"PULSE('#a44t2', {f.L(t_jasa - 0.05)}, 1.12); PULSE('#a44c', {f.L(t_pernah)}, 1.03);")
    f.build()


# ═══════════════════════════ g45-esign ═══════════════════════════
SIG = 'M8 52 C22 18 34 14 30 44 C27 66 52 30 66 22 C76 16 70 52 82 46 C94 40 98 26 110 30 C118 33 112 50 124 48 C150 44 168 24 196 28'


def g45():
    """Jendela 'Aplikasi tanda tangan elektronik' (pil 'Langganan') berisi kontrak + tombol Kirim + kotak tanda tangan (tergambar pas 'minta
    tanda tangan'). Kartu kamus ARTINYA. Lalu garis nyambung ke ubin 'Sistem otomasi' + titik cahaya pas 'kekirim otomatis'."""
    t0, t1 = T('g45-esign')
    b = G('g45-esign', t0, t1)
    b.fade_in = 0.5
    css(b)
    t_dia, t_lang, t_apl, t_tanda, t_elek = at('Dia langganan', 737.6), at('langganan aplikasi tanda', 737.8), at('aplikasi tanda tangan', 738.2), \
        at('tanda tangan elektronik', 738.9), at('elektronik', 739.5)
    t_yaitu, t_kirim, t_kontrak, t_minta, t_tt, t_online = at('Yaitu', 740), at('ngirim kontrak', 741), at('kontrak dan minta', 741.4), \
        at('minta tanda', 742), at('tanda tangan secara', 742.3), at('online', 743.3)
    t_apl2, t_samb, t_sist = at('Aplikasi itu udah', 743.7), at('sambungin', 744.9), at('sistem otomasinya', 745.5)
    t_jadi, t_kontrak2, t_kekirim, t_otom = at('Jadi kontraknya', 746.6), at('kontraknya', 747), at('kekirim', 747.7), at('otomatis', 748.1)
    WX, WY, WW, WH = 170, 150, 740, 620
    lines = ''.join(f'<i style="width:{w}%"></i>' for w in (92, 84, 96, 70, 88, 58))
    paper = (f'<div class="g45pp"><div class="g45pt">KONTRAK KERJA SAMA</div><div class="g45ln">{lines}</div>'
             f'<div class="g45sg" id="g45sg"><span>TANDA TANGAN</span>'
             f'<svg viewBox="0 0 204 70" width="250" height="86"><path id="g45sig" d="{SIG}" fill="none" stroke="#141414" stroke-width="3.6" '
             f'stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>')
    side = (f'<div class="g45sd"><span class="btn" id="g45send" style="height:52px;padding:0 26px;font-size:21px">{icon("send", 20, 2.2)}Kirim</span>'
            f'<div class="p5il" style="margin-top:30px">KE</div>'
            f'<div class="row" style="gap:10px;margin-top:10px;font:700 21px Inter"><span class="tile" style="width:40px;height:40px;border-radius:12px">{icon("user", 20)}</span>Klien</div>'
            f'<div class="p5il" style="margin-top:30px">STATUS</div>'
            f'<div style="position:relative;height:46px;margin-top:10px">'
            f'<span class="g45st" id="g45st0">Belum dikirim</span>'
            f'<span class="g45st on" id="g45st1">{icon("check", 18, 3)}Ditandatangani</span></div></div>')
    pill = (f'<span id="g45lg" style="margin-left:auto;display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border-radius:999px;'
            f'border:1.5px solid rgba(255,153,28,.6);color:#FFB347;font:700 17px Inter">{icon("coin", 18, 2.2)}Langganan</span>')
    winbox(b, 'g45w', WX, WY, WW, WH, win_html('Aplikasi tanda tangan elektronik', 'pen', paper + side, extra=pill, i='g45win'),
           t=t_dia - 0.05, o={'ry': -24, 'rx': 8, 'z': -300, 'y': 50, 'd': .7})
    b.js(f"POP('#g45lg', {b.L(t_lang - 0.05)}, {{from:.6}}); PULSE('#g45w .p5tb .tile', {b.L(t_tanda)}, 1.2);"
         f"tl.set('#g45st1', {{autoAlpha:0}}, 0);")
    b.ilus('ILUSTRASI', t=t_dia + 0.3)
    # kirim kontrak → tanda tangan tergambar
    b.js(f"PULSE('#g45send', {b.L(t_kontrak - 0.1)}, 1.12);"
         f"tl.to('#g45sg', {{borderColor:'rgba(255,153,28,.95)', backgroundColor:'rgba(255,153,28,.10)', duration:.3}}, F({b.L(t_minta - 0.1)}));"
         f"DRAW('#g45sig', {b.L(t_tt - 0.05)}, .9);"
         f"tl.to('#g45st0', {{autoAlpha:0, duration:.2}}, F({b.L(t_tt + 0.85)})); tl.to('#g45st1', {{autoAlpha:1, duration:.25}}, F({b.L(t_tt + 0.85)}));")
    sfx(b, t_tt + 0.9, 'click-soft.mp3', -8)
    # kamus
    kam = (f'<div class="k">ARTINYA</div><div style="font:700 36px/1.2 Inter;margin-top:12px">Tanda tangan elektronik</div>'
           f'<div class="p" style="margin-top:12px;font-size:27px">Aplikasi buat ngirim kontrak dan minta tanda tangan {hlw("g45h", "secara online")}</div>')
    b.glass(1010, 190, 760, None, kam, t=t_yaitu - 0.12, cls='dark pad', i='g45km', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40}, out=t_apl2 - 0.2)
    b.js(f"HLW('#g45h', {b.L(t_online - 0.08)});")
    # nyambung ke sistem otomasi
    HX, HY, HS = 1460, 470, 160
    wire = f'M{WX + WW + 8} {HY} L{HX - HS / 2 - 30} {HY}'
    b.wire(wire, t_samb - 0.12, dur=.55)
    b.tile('plug', 1105, HY - 34, 68, t=t_samb + 0.1, cls='on', i='g45plug', o={'from': .4})
    pusat(b, 'g45p', HX, HY, t_sist - 0.1, size=HS, lab='Sistem otomasi', t_lab=t_sist + 0.05)
    b.wires.append(f'<path id="g45tr" d="M{HX - HS / 2 - 30} {HY} L{WX + WW + 8} {HY}" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g45pu"></div><div class="pulse x" id="g45pu2"></div>')
    b.js(f"TRAVEL('#g45pu', '#g45tr', {b.L(t_kontrak2 - 0.15)}, .55); TRAVEL('#g45pu2', '#g45tr', {b.L(t_kekirim - 0.2)}, .5);"
         f"PULSE('#g45send', {b.L(t_kekirim + 0.25)}, 1.15);")
    center_chip(b, 'g45c1', f'Kontraknya bisa kekirim {hlw("g45h2", "otomatis")}', 800, t_jadi - 0.1, x=560, w=1300, ic='send', cls='on')
    b.js(f"HLW('#g45h2', {b.L(t_otom - 0.1)});")
    sfx(b, t_otom - 0.1, 'chime.mp3', -12)
    b.css.append('.g45pp{position:absolute;left:30px;top:28px;width:430px;height:500px;border-radius:14px;background:linear-gradient(170deg,#efece6,#dcd8cf);'
                 'padding:30px 30px;box-shadow:0 20px 40px rgba(0,0,0,.45)}'
                 '.g45pt{font:400 17px Mono;letter-spacing:.14em;color:#3a3833}'
                 '.g45ln i{display:block;height:12px;border-radius:6px;background:rgba(40,36,30,.18);margin-top:20px}'
                 '.g45sg{position:absolute;left:30px;right:30px;bottom:30px;height:150px;border-radius:12px;border:2px dashed rgba(40,36,30,.3);'
                 'display:flex;align-items:flex-end;justify-content:center;padding-bottom:12px}'
                 '.g45sg span{position:absolute;left:14px;top:10px;font:400 13px Mono;letter-spacing:.14em;color:rgba(40,36,30,.55)}'
                 '.g45sd{position:absolute;left:490px;top:30px;width:220px}'
                 '.g45st{position:absolute;left:0;top:0;display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 14px;border-radius:12px;'
                 'font:700 18px Inter;white-space:nowrap;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);color:rgba(255,255,255,.6)}'
                 '.g45st.on{background:rgba(255,153,28,.14);border-color:rgba(255,153,28,.7);color:#FFB347}')
    b.build()


# ═══════════════════════════ g45b-api ═══════════════════════════
def g45b():
    """Fase 1: email 'Perubahan paket langganan' — daftar isi paket, baris 'Akses API' jadi merah + dicoret 'dihapus dari paket kamu',
    tombol 'Pindah ke paket yang [lebih mahal]'. Fase 2: kamus API (ikon plug) + dua ubin aplikasi disambung lewat 'pintu' API, titik cahaya
    bolak-balik pas 'ngobrol'. Fase 3: colokan API lepas jatuh, garis jadi merah patah, chip merah 'Tanpa API, otomasinya putus'."""
    t0, t1 = T('g45b-api')
    b = G('g45b-api', t0, t1)
    css(b)
    t_suatu, t_ganti, t_paket = at('Suatu hari', 748.7), at('ganti paket', 750), at('paket langganan', 750.6)
    t_di, t_akses, t_hapus = at('Di paket yang dia', 751.5), at('akses API-nya', 752.9), at('dihapus', 754.2)
    t_pindah, t_mahal = at('pindah', 755.7), at('mahal', 757)
    t_api2, t_pintu, t_satu, t_ngobrol, t_lain = at('API itu adalah', 757.7), at('pintu', 758.6), at('satu aplikasi buat', 759.6), \
        at('ngobrol', 760.4), at('aplikasi lain', 761.2)
    t_tanpa, t_api3, t_putus = at('Tanpa API', 762), at('API', 762.4), at('putus', 763.5)
    # ── fase 1: email
    EX, EY, EW, EH = 460, 160, 1000, 556
    feats = [('Kirim kontrak', 'g45bf0'), ('Tanda tangan online', 'g45bf1'), ('Akses API', 'g45bf2')]
    rows = ''.join(f'<div class="g45brw" id="{i}"><span class="chk" id="{i}k">{icon("check", 20, 3)}</span><span class="xk" id="{i}x">{icon("x", 20, 3)}</span>'
                   f'<b id="{i}t">{esc(t)}{"<i class=g45bss id=g45bf2s></i>" if i == "g45bf2" else ""}</b>{"<em id=g45bdel>dihapus dari paket kamu</em>" if i == "g45bf2" else ""}</div>' for t, i in feats)
    body = (f'<div class="abs" style="left:40px;right:40px;top:26px">'
            f'<div class="row" style="gap:14px"><span class="tile" style="width:46px;height:46px;border-radius:14px">{icon("pen", 22, 2)}</span>'
            f'<b style="font:700 22px Inter">Aplikasi tanda tangan elektronik</b></div>'
            f'<div id="g45bsub" style="margin-top:22px;font:600 40px/1.15 Unbounded;letter-spacing:-.03em">{hlw("g45bh1", "Perubahan paket langganan")}</div>'
            f'<div style="height:1.5px;background:rgba(255,255,255,.09);margin:24px 0 18px"></div>'
            f'<div class="p5il" id="g45bpk">PAKET YANG KAMU PAKAI</div>{rows}'
            f'<div id="g45bbtn" style="margin-top:26px;display:inline-flex;align-items:center;gap:12px;height:62px;padding:0 30px;border-radius:999px;'
            f'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.22);font:700 24px Inter">{icon("coin", 24, 2.2)}'
            f'Pindah ke paket yang {hlw("g45bh2", "lebih mahal")}</div></div>')
    winbox(b, 'g45bm', EX, EY, EW, EH, win_html('Email masuk', 'mail', body), t=t_suatu, o={'ry': -20, 'rx': 8, 'z': -300, 'y': 50, 'd': .7})
    b.js(f"tl.set('#g45bsub', {{autoAlpha:0}}, 0); IN('#g45bsub', {b.L(t_ganti - 0.12)}, {{y:14, blur:8}}); HLW('#g45bh1', {b.L(t_paket - 0.05)});"
         f"IN('#g45bpk', {b.L(t_di - 0.12)}, {{y:10, blur:4}}); IN('#g45bm .g45brw', {b.L(t_di)}, {{x:-20, y:0, blur:6, d:.3, st:.14}});"
         f"tl.set('.g45brw .xk, #g45bdel', {{autoAlpha:0}}, 0);")
    # akses API dihapus
    b.js(f"tl.to('#g45bf2', {{backgroundColor:'rgba(255,153,28,.10)', borderColor:'rgba(255,153,28,.7)', duration:.25}}, F({b.L(t_akses - 0.05)}));"
         f"tl.to('#g45bf2', {{backgroundColor:'rgba(255,90,78,.12)', borderColor:'rgba(255,90,78,.8)', duration:.25}}, F({b.L(t_hapus - 0.05)}));"
         f"tl.to('#g45bf2k', {{autoAlpha:0, duration:.15}}, F({b.L(t_hapus - 0.05)})); POP('#g45bf2x', {b.L(t_hapus - 0.05)}, {{from:.4}});"
         f"tl.to('#g45bf2t', {{color:'#FF8A80', duration:.2}}, F({b.L(t_hapus - 0.05)}));"
         f"STRIKE('#g45bf2s', {b.L(t_hapus)}, .3); IN('#g45bdel', {b.L(t_hapus + 0.1)}, {{x:-14, y:0, blur:6}});")
    b.css.append('#g45bf2 b{position:relative}')
    sfx(b, t_hapus, 'impact-bass.mp3', -12)
    b.js(f"tl.set('#g45bbtn', {{autoAlpha:0}}, 0); IN('#g45bbtn', {b.L(t_pindah - 0.15)}, {{y:18, s:.9, blur:8}});"
         f"HLW('#g45bh2', {b.L(t_mahal - 0.12)}); PULSE('#g45bbtn', {b.L(t_mahal - 0.12)}, 1.05);")
    b.ilus('ILUSTRASI', t=t_suatu + 0.4)
    b.js(f"OUT3('#g45bm', {b.L(t_api2 - 0.3)}, {{ry:24, z:-260}});")
    # ── fase 2: API = pintu
    kam = (f'<div class="row" style="gap:24px;align-items:center"><span class="tile on" style="width:92px;height:92px;border-radius:26px">{icon("plug", 46)}</span>'
           f'<div><div class="k">ARTINYA</div><div style="font:700 30px/1.3 Inter;margin-top:8px"><span style="font:700 34px Unbounded;color:#FFB347">API</span> = '
           f'pintu yang dipakai satu aplikasi<br>buat {hlw("g45bh3", "ngobrol")} dengan aplikasi lain</div></div></div>')
    b.glass(560, 96, 800, None, kam, t=t_api2 - 0.1, cls='dark pad', i='g45bkm', o={'ry': -20, 'rx': 8, 'z': -240, 'y': 40})
    b.js(f"HLW('#g45bh3', {b.L(t_ngobrol - 0.05)});")
    AY = 560
    ax, bx, px = 470, 1450, 960
    b.wires.append(f'<path id="g45bl1" class="x" d="M{ax + 85} {AY} L{px - 75} {AY}"/>')
    b.wires.append(f'<path id="g45bl2" class="x" d="M{px + 75} {AY} L{bx - 85} {AY}"/>')
    b.tile('plug', px - 65, AY - 65, 130, t=t_pintu - 0.12, cls='on', i='g45bpl', o={'from': .4})
    sfx(b, t_pintu - 0.1, 'pop.mp3', -8)
    label(b, 'g45bpll', px, AY + 90, 'API', t_pintu, sub='pintunya', w=300)
    b.tile('pen', ax - 75, AY - 75, 150, t=t_satu - 0.12, i='g45ba', o={'from': .4})
    label(b, 'g45bal', ax, AY + 96, 'Aplikasi<br>tanda tangan', t_satu, w=360)
    b.tile('zap', bx - 75, AY - 75, 150, t=t_ngobrol - 0.35, i='g45bb', o={'from': .4})
    label(b, 'g45bbl', bx, AY + 96, 'Sistem<br>otomasi', t_ngobrol - 0.25, w=360)
    b.js(f"DRAW('#g45bl1', {b.L(t_satu + 0.1)}, .4); DRAW('#g45bl2', {b.L(t_ngobrol - 0.3)}, .35);")
    b.wires.append(f'<path id="g45btf" d="M{ax + 85} {AY} L{bx - 85} {AY}" style="stroke:none"/>')
    b.wires.append(f'<path id="g45btb" d="M{bx - 85} {AY} L{ax + 85} {AY}" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g45bp1"></div><div class="pulse x" id="g45bp2"></div><div class="pulse x" id="g45bp3"></div>')
    b.js(f"TRAVEL('#g45bp1', '#g45btf', {b.L(t_ngobrol + 0.1)}, .7); TRAVEL('#g45bp2', '#g45btb', {b.L(t_lain - 0.2)}, .7);"
         f"TRAVEL('#g45bp3', '#g45btf', {b.L(t_lain + 0.4)}, .6);")
    # ── fase 3: putus
    tb = t_tanpa - 0.05
    b.js(f"OUT('#g45bkm', {b.L(tb)}); ON('#g45bpl', {b.L(tb)}, 'bad');"
         f"tl.to('#g45bpl', {{y:200, rotation:-38, autoAlpha:0, duration:.7, ease:'power2.in'}}, F({b.L(t_api3 + 0.05)}));"
         f"OUT('#g45bpll', {b.L(t_api3)}); FOUT('#g45bl1, #g45bl2', {b.L(t_api3 + 0.05)}, .15);")
    b.wire(f'M{ax + 85} {AY} L{px - 120} {AY} L{px - 104} {AY - 16} L{px - 92} {AY + 14}', t_api3 + 0.08, cls='g45bred', dur=.3)
    b.wire(f'M{bx - 85} {AY} L{px + 120} {AY} L{px + 104} {AY + 16} L{px + 92} {AY - 14}', t_api3 + 0.08, cls='g45bred', dur=.3)
    sfx(b, t_api3 + 0.05, 'impact-bass.mp3', -10)
    b.to('#g45ba, #g45bb, #g45bal, #g45bbl', t_putus - 0.1, {'opacity': .35}, .35)      # kelas .dim kalah sama opacity inline hasil POP
    center_chip(b, 'g45bc', f'Tanpa API, otomasinya putus', 790, t_tanpa, ic='ban', cls='bad')
    b.css.append('.g45brw{position:relative;display:flex;align-items:center;gap:16px;height:54px;margin-top:10px;padding:0 18px 0 10px;border-radius:14px;'
                 'background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.08);font:700 24px Inter;white-space:nowrap}'
                 '.g45brw .xk{position:absolute;left:10px;top:10px}'
                 '.g45brw em{margin-left:auto;font:700 21px Inter;font-style:normal;color:#FF8A80}'
                 '.g45bss{position:absolute;left:-4px;right:-4px;top:50%;height:4px;margin-top:-2px;border-radius:2px;background:#FF5A4E;'
                 'box-shadow:0 0 10px rgba(255,90,78,.7);transform:scaleX(0);transform-origin:0 50%}'
                 'svg.wires path.g45bred{stroke:#FF5A4E;filter:drop-shadow(0 0 8px rgba(255,90,78,.7))}')
    b.build()


# ═══════════════════════════ g45c-2jam ═══════════════════════════
def g45c():
    """Fase 1: eyebrow 'Karena kesal' + head 'Dia bikin ulang [aplikasinya sendiri]', jam besar (jarum muter 0 → 2) + teks besar '2 jam'
    + chip 'Aplikasinya udah jalan'. Fase 2: head '[2 jam] itu bisa karena…' + ubin emas 'Sistem pusat' (udah punya) + halaman web sederhana
    'Tanda tangan · buatan sendiri' nyolok ke situ. Fase 3: halaman 'Jalan', kartu 'Langganan lama' di-stempel merah 'Berhenti langganan'."""
    t0, t1 = T('g45c-2jam')
    b = G('g45c-2jam', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_karena, t_bikin, t_sendiri = at('Karena kesal', 764.2), at('bikin ulang aplikasinya', 765.3), at('sendiri', 766.5)
    t_2, t_jam, t_jalan = at('2 jam aplikasinya', 767.3), at('jam', 767.7), at('jalan', 768.8)
    t_2b, t_karena2, t_sp = at('2 jam itu', 769.2), at('karena dia udah', 771), at('sistem pusat', 772.2)
    t_cuma, t_hal, t_sed, t_nyamb, t_situ = at('Dia cuma perlu', 772.9), at('halaman web', 773.7), at('sederhana', 774.2), at('nyambungin', 774.9), at('situ', 775.6)
    t_setelah, t_jalan2, t_lang, t_lama, t_berh = at('Setelah', 776), at('jalan', 776.7), at('langganan lamanya', 777.2), at('lamanya', 777.8), at('berhentikan', 778.4)
    # ── fase 1
    hd = b.head('Dia bikin ulang [aplikasinya sendiri]', t_karena - 0.08, eyebrow='Karena kesal', y=52, size=54, t_title=t_bikin - 0.12, hl=t_sendiri - 0.05)
    CX, CY, R = 640, 470, 165
    ticks = ''.join(f'<line x1="{170 + 140 * math.sin(k * 0.5236):.1f}" y1="{170 - 140 * math.cos(k * 0.5236):.1f}" '
                    f'x2="{170 + (124 if k % 3 else 116) * math.sin(k * 0.5236):.1f}" y2="{170 - (124 if k % 3 else 116) * math.cos(k * 0.5236):.1f}" '
                    f'stroke="rgba(255,255,255,{.5 if k % 3 else .85})" stroke-width="{3 if k % 3 else 5}" stroke-linecap="round"/>' for k in range(12))
    clock = (f'<svg width="340" height="340" viewBox="0 0 340 340" style="position:absolute;left:0;top:0">'
             f'<circle cx="170" cy="170" r="158" fill="rgba(18,18,18,.92)" stroke="rgba(255,255,255,.16)" stroke-width="3"/>'
             f'<path id="g45carc" d="M170 64 A106 106 0 0 1 261.8 117" fill="none" stroke="#FF991C" stroke-width="14" stroke-linecap="round" '
             f'style="filter:drop-shadow(0 0 10px rgba(255,153,28,.8))"/>{ticks}</svg>'
             f'<div class="g45chd" id="g45chh" style="left:165px;top:94px;width:10px;height:76px;background:#fff"></div>'
             f'<div class="g45chd" id="g45chm" style="left:167px;top:52px;width:6px;height:118px;background:rgba(255,255,255,.75)"></div>'
             f'<div style="position:absolute;left:158px;top:158px;width:24px;height:24px;border-radius:50%;background:#FF991C;box-shadow:0 0 16px rgba(255,153,28,.8)"></div>')
    b.el(clock, CX - 170, CY - 170, 340, 340, i='g45cck', t=t_bikin + 0.2, a='POP', o={'from': .5},
         style='border-radius:50%;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 60px rgba(255,153,28,.12)')
    tr = t_2 - 0.1
    b.js(f"gsap.set('#g45chh, #g45chm', {{transformOrigin:'50% 100%'}});"
         f"tl.fromTo('#g45chh', {{rotation:0}}, {{rotation:60, duration:1.1, ease:'power2.inOut', immediateRender:false}}, F({b.L(tr)}));"
         f"tl.fromTo('#g45chm', {{rotation:0}}, {{rotation:720, duration:1.1, ease:'power2.inOut', immediateRender:false}}, F({b.L(tr)}));"
         f"DRAW('#g45carc', {b.L(tr)}, 1.1);")
    sfx(b, tr, 'whoosh-short.mp3', -10)
    b.bigt('[2 jam]', 880, 330, t_2 - 0.05, size=160)
    b.chip('Aplikasinya udah jalan', 892, 540, t=t_jalan - 0.2, ic='check', cls='on', i='g45cc1')
    sfx(b, t_jalan - 0.2, 'chime.mp3', -11)
    tp = t_2b - 0.3
    b.js(f"OUT('#{hd}, #g45cck, #g45cc1', {b.L(tp)}); OUT('.bigt', {b.L(tp)});")
    # ── fase 2
    hd2 = b.head('[2 jam] itu bisa karena…', t_2b - 0.05, y=60, size=56, hl=t_2b + 0.3)
    HX, HY, HS = 1330, 500, 160
    sats = [('wa', 'WhatsApp', 1660, 330), ('graph', 'Excel', 1660, 680)]
    pusat(b, 'g45cp', HX, HY, t_karena2 + 0.2, size=HS, lab='Sistem pusat', sub='udah dia punya', t_lab=t_sp - 0.12, sats=sats, t_sats=t_sp + 0.1)
    b.pulse('#g45cphub', t_sp - 0.05, 1.12)
    BX, BY, BW, BH = 230, 300, 620, 400
    page = (f'<div class="abs" style="left:0;right:0;top:0;height:44px;display:flex;align-items:center;gap:10px;padding:0 18px;background:#141416;'
            f'border-bottom:1px solid rgba(255,255,255,.06)"><span style="display:flex;align-items:center;gap:8px;height:28px;padding:0 12px;border-radius:9px;'
            f'background:rgba(255,255,255,.06);font:400 14px Mono;color:rgba(255,255,255,.55)">halaman web sederhana</span></div>'
            f'<div class="abs" style="left:24px;right:24px;top:62px">'
            f'<div class="row" style="justify-content:space-between"><b style="font:700 22px Inter">Kontrak klien</b>'
            f'<span class="btn" style="height:42px;padding:0 20px;font-size:18px">{icon("send", 17, 2.2)}Kirim</span></div>'
            + ''.join(f'<div class="p5mr" style="margin-top:12px"><span class="tile">{icon("file", 17, 2.2)}</span>Kontrak {n}'
                      f'<span style="margin-left:auto;font:400 14px Mono;letter-spacing:.08em;color:{c}">{s}</span></div>'
                      for n, s, c in (('A', 'DITANDATANGANI', '#FFB347'), ('B', 'TERKIRIM', 'rgba(255,255,255,.55)'), ('C', 'DRAF', 'rgba(255,255,255,.4)')))
            + '</div>')
    winbox(b, 'g45cbw', BX, BY, BW, BH, win_html('Tanda tangan · buatan sendiri', 'pen', page, i='g45cwin'), t=t_hal - 0.15,
           o={'ry': -24, 'rx': 8, 'z': -300, 'y': 50, 'd': .7})
    b.ilus('ILUSTRASI', t=t_hal)
    wg = f'M{BX + BW + 8} {HY} L{HX - HS / 2 - 30} {HY}'
    b.wires.append(f'<path id="g45cwg" class="x" d="{wg}"/>')
    b.js(f"DRAW('#g45cwg', {b.L(t_nyamb - 0.12)}, .5);")
    b.wires.append(f'<path id="g45ctr" d="{wg}" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g45cpu"></div><div class="pulse x" id="g45cpu2"></div>')
    b.js(f"TRAVEL('#g45cpu', '#g45ctr', {b.L(t_nyamb + 0.35)}, .5); TRAVEL('#g45cpu2', '#g45ctr', {b.L(t_situ)}, .5);")
    sfx(b, t_nyamb, 'click-soft.mp3', -9)
    # ── fase 3
    b.lit('#g45cwin', t_jalan2 - 0.2)
    b.el(f'{icon("check", 22, 3)}Jalan', BX + BW - 150, BY - 30, cls='tag', t=t_jalan2 - 0.2, a='POP', o={'from': .6}, i='g45ctag',
         style='height:50px;font-size:24px;line-height:50px')
    sfx(b, t_jalan2 - 0.2, 'pop.mp3', -8)
    tq = t_lang - 0.45
    b.js(f"OUT('#{hd2}', {b.L(tq)}); OUT('#g45cphub, #g45cprg, #g45cplb, #g45cps0, #g45cps1', {b.L(tq)});"
         f"FOUT('#g45cpsl0, #g45cpsl1, #g45cwg', {b.L(tq)}, .25);")
    old = (f'<div class="row" style="gap:18px;align-items:center"><span class="tile" style="width:76px;height:76px;border-radius:22px">{icon("pen", 38)}</span>'
           f'<div><div class="k" style="color:rgba(255,255,255,.55)">LANGGANAN LAMA</div>'
           f'<div style="font:700 27px/1.25 Inter;margin-top:6px">Aplikasi tanda tangan<br>elektronik</div></div></div>'
           f'<div style="margin-top:26px;font:700 62px/1 Unbounded;letter-spacing:-.04em;color:rgba(255,255,255,.75)">$'
           f'<span style="font-size:32px;color:rgba(255,255,255,.5)"> / bulan</span></div>')
    b.glass(1060, 300, 640, None, old, t=t_lang - 0.15, cls='solid pad', i='g45cold', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40},
            style='padding:34px 38px')
    b.el('Berhenti langganan', 1100, 440, cls='g45cst', i='g45cst')
    ts = t_lama + 0.02
    b.js(f"tl.set('#g45cst', {{autoAlpha:0}}, 0); tl.fromTo('#g45cst', {{autoAlpha:0, scale:1.9, rotation:-14}},"
         f" {{autoAlpha:1, scale:1, rotation:-9, duration:.28, ease:'power4.in', immediateRender:false}}, F({b.L(ts)}));"
         f"tl.to('#g45cold', {{x:-8, duration:.05, yoyo:true, repeat:3}}, F({b.L(ts + 0.28)})); TO('#g45cold', {b.L(ts + 0.28)}, {{opacity:.5}}, .3);")
    sfx(b, ts + 0.26, 'impact-bass.mp3', -6)
    b.css.append('.g45chd{position:absolute;border-radius:6px;box-shadow:0 0 10px rgba(0,0,0,.5)}'
                 '.g45cst{position:absolute;white-space:nowrap;padding:14px 30px;border-radius:16px;border:6px solid #FF5A4E;color:#FF5A4E;'
                 'background:rgba(40,8,6,.55);font:700 38px/1 Unbounded;letter-spacing:-.02em;text-transform:uppercase;'
                 'box-shadow:0 0 40px rgba(255,90,78,.45),inset 0 0 20px rgba(255,90,78,.2);text-shadow:0 0 16px rgba(255,90,78,.5)}')
    b.build()


ALL = [g41, g42, g43, g43b, a44, g45, g45b, g45c]
