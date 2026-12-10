#!/usr/bin/env python3
"""Agen 7 — intro level 4 + trik 30–34 (a7-manajer … g7-fork). Kartu lv4, k30..k34 punya koordinator.
Bukti: p7-pragmatic (2.500 → 30.000/hari), p7-cache-top + p7-cache-ttl (cache 1 jam di paket langganan), p7-mods (definisi mod),
p7-agentview (claude agents + status sesi). Semua waktu dari take (at()/T())."""
from core import at
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

FACE_CARD = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}
RX = 1420           # kolom kanan muka (rak baju) x 1420..1880
RW = 460


# ═══════════════════════════ helper lokal ═══════════════════════════
def ilab(b, text, x, y, t, i=None):
    """label ILUSTRASI/CONTOH kecil (kit.ilus manggil FADE dengan durasi {} -> diganti ini)."""
    i = i or b.nid('il')
    b.body.append(f'<div id="{i}" class="x" style="position:absolute;left:{x}px;top:{y}px;font:400 15px Mono;letter-spacing:.18em;'
                  f'text-transform:uppercase;color:rgba(255,255,255,.42);white-space:nowrap">{esc(text)}</div>')
    b.js(f"FADE('#{i}', {b.L(t)}, .4);")
    return i


def hlw(text, i):
    return f'<span class="hlw" id="{i}"><i></i><b>{esc(text)}</b></span>'


def card(k, h, p=None, ic=None, ic_cls='', hs=32, hid=None, pid=None, tid=None):
    tile = (f'<span class="tile {ic_cls}" {f"id={tid}" if tid else ""} style="width:64px;height:64px;border-radius:18px">{icon(ic, 32)}</span>'
            if ic else '')
    body = (f'<div style="min-width:0"><div class="k">{k}</div><div class="h" {f"id={hid}" if hid else ""} style="font-size:{hs}px;margin-top:8px;line-height:1.2">{h}</div>'
            + (f'<div class="p" {f"id={pid}" if pid else ""} style="margin-top:10px;font-size:23px">{p}</div>' if p else '') + '</div>')
    return f'<div class="row" style="gap:20px;align-items:flex-start">{tile}{body}</div>' if ic else body


def bars_html(n, pre, w_me=(.55, .42, .5), w_ai=(.82, .7, .9, .76), h=30, gap=14, start=0):
    """baris pesan percakapan (abstrak): ganjil = kamu (kanan), genap = Claude (kiri)."""
    out = ''
    for k in range(n):
        me = (k + start) % 2 == 1
        w = (w_me if me else w_ai)[k % (3 if me else 4)]
        out += (f'<div class="p7bar {"me" if me else "ai"}" id="{pre}{k}" style="height:{h}px;width:{w * 100:.0f}%;'
                f'margin-left:{"auto" if me else "0"};margin-bottom:{gap}px"></div>')
    return out


CSS = '''
.p7bar{border-radius:10px;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.10)}
.p7bar.me{background:rgba(255,255,255,.18)}
.p7bar.on{background:rgba(255,153,28,.30);border-color:rgba(255,170,70,.75);box-shadow:0 0 18px rgba(255,153,28,.35)}
.p7bar.new{background:linear-gradient(90deg,#E07A00,#FF991C 60%,#FFD08A);border-color:#FFD08A;box-shadow:0 0 22px rgba(255,153,28,.6)}
.p7bar.bad{background:rgba(255,90,78,.16);border-color:rgba(255,90,78,.6)}
.p7term{position:absolute;border-radius:24px;overflow:hidden;background:#0c0c0d;border:1.5px solid rgba(255,255,255,.16);box-shadow:0 40px 110px rgba(0,0,0,.75),0 0 70px rgba(255,153,28,.10)}
.p7term .tb{height:52px;display:flex;align-items:center;gap:10px;padding:0 20px;background:linear-gradient(#1d1d1e,#151516);border-bottom:1px solid rgba(255,255,255,.08);font:400 17px Mono;color:rgba(255,255,255,.55)}
.p7term .tb i{width:13px;height:13px;border-radius:50%;background:#3b3b3e;flex:none}
.p7term .ln{font:400 25px/1.55 Mono;color:rgba(255,255,255,.55);white-space:nowrap}
.p7term .pr{font:400 28px/1.5 Mono;color:#ececec;white-space:nowrap}
.p7term .pr b{color:#FF991C;font-weight:400;margin-right:14px}
.p7lane{position:absolute;border-radius:26px;border:2px dashed rgba(255,255,255,.16);background:rgba(255,255,255,.02)}
.p7spin{width:34px;height:34px;border-radius:50%;border:4px solid rgba(255,153,28,.25);border-top-color:#FF991C;flex:none}
.p7num{font:700 64px/1 Unbounded;letter-spacing:-.04em}
'''


# ═══════════════════════════ a7-manajer: engineer Anthropic = manajer banyak sesi (muka) ═══════════════════════════
def a7_manajer():
    t0, t1 = T('a7-manajer')
    f = Face('a7-manajer', t0, t1)
    f.css.append(CSS)
    A = 1008.5
    t_beg, t_eng, t_anth = at('Begini', A), at('engineer', A), at('Anthropic', 1010)
    t_ker, t_mirip, t_man, t_ngat, t_bny, t_ss, t_sek = (at('Kerjaan mereka', 1011), at('mirip', 1012), at('manajer', 1012), at('ngatur', 1013),
                                                          at('banyak sesi', 1013), at('sesi', 1013.5), at('sekaligus', 1014))
    t_sesi, t_jend, t_perc, t_sama = at('Sesi itu', 1015), at('jendela', 1015.5), at('percakapan sama', 1016), at('cloud', 1017)
    # kiri: kata kinetik
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.36) 25%,rgba(6,6,6,0) 37%)', t=t_beg - .3)
    f.el('<i></i>ENGINEER ANTHROPIC SEKARANG', 60, 268, cls='eyb', t=t_eng - .1, o={'y': 14})
    f.kw([('Kerjanya', 0), ('mirip', 0), ('manajer', 1), ('yang', 0), ('ngatur', 0), ('banyak', 1), ('sesi', 1), ('Claude', 0)], 60, 340,
         [t_ker, t_mirip, t_man, t_ngat - .05, t_ngat, t_bny, t_ss, t_sek - .1], w=500, size=58)
    # kanan: 6 sesi kecil nyala satu-satu
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t_man - .3)
    cells = ''
    for k in range(6):
        r, c = divmod(k, 2)
        cells += (f'<div class="abs a7mg" id="a7s{k}" style="left:{c * 206}px;top:{58 + r * 118}px">'
                  f'<div class="row" style="gap:10px">{claude(34, 7)}<span style="font:700 18px Inter">Sesi {k + 1}</span>'
                  f'<span class="a7dot" id="a7d{k}"></span></div><div class="a7ln"></div><div class="a7ln" style="width:60%"></div></div>')
    f.glass(RX, 250, RW, 470,
            f'<div class="k">BANYAK SESI CLAUDE · SEKALIGUS</div><div class="abs" style="left:28px;top:20px;right:28px;bottom:20px">{cells}</div>',
            t=t_man - .15, cls='dark pad', o=FACE_CARD, out=t_sesi - .15, i='a7c1')
    f.css.append('.a7mg{width:192px;height:104px;padding:14px 14px;border-radius:18px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.12)}'
                 '.a7mg.on{border-color:rgba(255,170,70,.85);box-shadow:0 0 22px rgba(255,153,28,.3)}'
                 '.a7ln{height:9px;margin-top:12px;border-radius:5px;background:rgba(255,255,255,.12)}'
                 '.a7dot{width:11px;height:11px;border-radius:50%;margin-left:auto;background:#FF991C;box-shadow:0 0 10px #FF991C}')
    f.js(f"POP('.a7mg', {f.L(t_bny - .1)}, {{from:.6, st:.09}});")
    f.lit('.a7mg', t_sek)
    f.pulse('#a7c1', t_sek, 1.03)
    # definisi sesi
    win = (f'<div class="a7win"><div class="row" style="gap:8px;padding:10px 14px;border-bottom:1px solid rgba(255,255,255,.08)">'
           f'<i></i><i></i><i></i></div><div style="padding:14px 16px">'
           f'<div class="p7bar ai" style="height:20px;width:80%;margin-bottom:10px"></div>'
           f'<div class="p7bar me" style="height:20px;width:52%;margin:0 0 10px auto"></div>'
           f'<div class="p7bar ai" style="height:20px;width:70%"></div></div></div>')
    f.css.append('.a7win{margin-top:22px;border-radius:16px;background:#0d0d0e;border:1.5px solid rgba(255,255,255,.14)}'
                 '.a7win i{width:10px;height:10px;border-radius:50%;background:#3b3b3e}')
    f.glass(RX, 300, RW, None,
            f'<div class="row" style="gap:16px">{claude(58, 11)}<div class="k">SESI ITU APA?</div></div>'
            f'<div class="h" style="margin-top:18px;font-size:34px;line-height:1.22"><span id="a7h1">Satu {hlw("jendela percakapan", "a7hl")}</span>'
            f'<span id="a7h2"> sama Claude</span></div>{win}',
            t=t_sesi - .1, cls='solid pad', o=FACE_CARD, i='a7c2')
    f.js(f"tl.set('#a7h2', {{autoAlpha:0}}, 0); FADE('#a7h2', {f.L(t_sama - .2)}, .3); HLW('#a7hl', {f.L(t_perc - .1)});")
    f.build()


# ═══════════════════════════ w7-gabung: plate 2.500 -> 30.000 per hari ═══════════════════════════
def w7_gabung():
    t0, t1 = T('w7-gabung')
    b = G('w7-gabung', t0, t1)
    b.css.append(CSS)
    A = 1017.3
    t_cer, t_per, t_gab, t_tiap = at('cerita', A), at('perubahan kode', A), at('gabungin', 1019), at('tiap hari', 1020)
    t_naik, t_25, t_mei = at('naik', 1021), at('2.500', 1022), at('Mei', 1023.5)
    t_lebih, t_30, t_sep = at('lebih dari', 1024.5), at('30.000', 1025), at('September', 1026)
    b.head('Perubahan kode yang digabung [tiap hari]', t0 + .1, eyebrow='Anthropic cerita', y=50, size=50, t_title=t_per - .1, hl=t_tiap)
    w = b.window('p7-pragmatic', 110, 196, 960, 640, t0 + .15, url='newsletter.pragmaticengineer.com', ry=9, rx=3, light=True, view=(550, 330, 1.0))
    w.focus(t_25 - .5, '2,500 code changes merged per day', z=1.25, dx=-153, dy=20)
    w.mark(t_25 - .1, '2,500 code changes merged per day')
    w.mark(t_mei - .1, 'In May 2026')
    w.mark(t_30 - .1, 'over 30,000 per day')
    b.srcpill('newsletter.pragmaticengineer.com · kutipan blog Anthropic', 130, 880, t0 + .7)
    # kanan: hitungan angka per bulan
    X, W = 1150, 680
    row = lambda k, lab, num, sub: (
        f'<div class="abs" id="w7r{k}" style="left:0;right:0;top:{k * 250}px">'
        f'<div class="k" style="color:rgba(255,255,255,.6)">{lab}</div>'
        f'<div class="row" style="gap:14px;margin-top:10px;align-items:baseline"><span class="p7num" id="w7n{k}">{num}</span>'
        f'<span style="font:700 26px Inter;color:rgba(255,255,255,.75)">{sub}</span></div>'
        f'<div class="w7bar"><i id="w7b{k}"></i></div></div>')
    b.glass(X, 236, W, 560,
            f'<div class="abs" style="left:40px;right:40px;top:40px;bottom:30px">'
            f'{row(0, "BULAN MEI 2026", "±2.500", "per hari")}{row(1, "BULAN SEPTEMBER 2026", "&gt;30.000", "per hari")}</div>',
            t=t_naik - .3, cls='solid', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='w7k')
    b.css.append('.w7bar{position:relative;height:30px;margin-top:22px;border-radius:15px;background:rgba(255,255,255,.07);overflow:hidden;border:1.5px solid rgba(255,255,255,.08)}'
                 '.w7bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:15px;transform-origin:0 50%;'
                 'background:linear-gradient(90deg,#E07A00,#FF991C 60%,#FFD08A);box-shadow:0 0 22px rgba(255,153,28,.8)}'
                 '#w7n1{color:#FF991C}')
    b.js(f"tl.set('#w7r0,#w7r1', {{autoAlpha:0}}, 0); IN('#w7r0', {b.L(t_25 - .25)}, {{y:16}}); IN('#w7r1', {b.L(t_lebih)}, {{y:16}});"
         f"tl.fromTo('#w7b0', {{scaleX:0}}, {{scaleX:{2500 / 30000:.3f}, duration:.6, ease:'power3.out', immediateRender:true}}, F({b.L(t_25)}));"
         f"tl.fromTo('#w7b1', {{scaleX:0}}, {{scaleX:1, duration:1.0, ease:'power3.out', immediateRender:true}}, F({b.L(t_30 - .1)}));")
    b.count('#w7n0', t_25 - .1, 0, 2500, .7, "v=>'±'+Math.round(v).toLocaleString('id-ID')")
    b.count('#w7n1', t_30 - .15, 2500, 30000, .9, "v=>'>'+Math.round(v).toLocaleString('id-ID')")
    b.pulse('#w7r1', t_sep, 1.04)
    b.sfx(t_30, 'impact-bass.mp3', -8)
    b.build()


# ═══════════════════════════ g7-folder: semua masuk satu folder induk ═══════════════════════════
def g7_folder():
    t0, t1 = T('g7-folder')
    b = G('g7-folder', t0, t1)
    b.css.append(CSS)
    A = 1030.5
    t_sk, t_pg, t_cat, t_proj = at('Skill', A), at('pengaturan', A), at('catatan bisnis', A), at('projek', 1033)
    t_taruh, t_satu = at('taruh', 1034), at('satu folder', 1034.8)
    t_kode, t_akses, t_semua, t_tmp = at('Kode', 1035.5), at('akses', 1036.5), at('semua itu', 1037), at('satu tempat', 1038)
    b.head('Satu [folder induk] buat semuanya', t0 + .1, eyebrow='Trik 30', y=52, size=52, t_title=t0 + .15, hl=t_satu)
    CX, CY = 960, 560
    # folder induk tengah
    b.raw(f'<div class="abs x" id="g7f" style="left:{CX - 170}px;top:{CY - 150}px;width:340px;height:300px">'
          f'<div class="gl solid" id="g7fc" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">'
          f'<span class="tile" id="g7ft" style="width:150px;height:150px;border-radius:42px">{icon("folder", 76)}</span>'
          f'<div style="font:600 28px Unbounded;letter-spacing:-.02em">Folder induk</div></div></div>')
    b.js(f"IN3('#g7f', {b.L(t0 + .3)}, {{ry:-20, rx:12, z:-300, y:50, d:.7}});")
    items = [('Skill', 'spark', t_sk, 150, 330), ('Pengaturan', 'sliders', t_pg, 1420, 330),
             ('Catatan bisnis', 'file', t_cat, 150, 690), ('Semua project', 'layers', t_proj, 1420, 690)]
    for k, (lab, ic, tt, x, y) in enumerate(items):
        b.chip(lab, x, y, t=tt - .1, ic=ic, i=f'g7i{k}', a='POP')
        dx, dy = CX - (x + 160), CY - (y + 37)
        b.js(f"tl.to('#g7i{k}', {{x:{dx:.0f}, y:{dy:.0f}, scale:.3, autoAlpha:0, duration:.5, ease:'power3.in'}}, F({b.L(t_taruh + k * .12)}));")
    b.css.append('#g7i0,#g7i1,#g7i2,#g7i3{min-width:320px}')
    b.lit('#g7fc', t_satu)
    b.lit('#g7ft', t_satu)
    b.pulse('#g7f', t_satu, 1.06)
    # Claude akses dari satu tempat
    b.raw(f'<div class="abs x" id="g7cl" style="left:330px;top:{CY - 70}px;width:200px;text-align:center">{claude(140, 26)}'
          f'<div style="margin-top:14px;font:700 26px Inter">Claude</div></div>')
    b.js(f"POP('#g7cl', {b.L(t_kode - .1)}, {{from:.5}});")
    b.wires.append(f'<path id="g7w" class="x" d="M540 {CY} L{CX - 180} {CY}"/>')
    b.raw('<div class="pulse" id="g7p"></div><div class="pulse" id="g7p2"></div>')
    b.js(f"DRAW('#g7w', {b.L(t_kode + .2)}, .4); TRAVEL('#g7p', '#g7w', {b.L(t_akses - .1)}, .6); TRAVEL('#g7p2', '#g7w', {b.L(t_semua + .1)}, .6);")
    b.chip('Akses semuanya dari satu tempat', 1190, 520, t=t_semua - .1, ic='check', cls='on', i='g7ok', o={'x': 30, 'y': 0})
    b.build()


# ═══════════════════════════ a7-github: simpan ke GitHub + project klien dipisah (muka) ═══════════════════════════
def a7_github():
    t0, t1 = T('a7-github')
    f = Face('a7-github', t0, t1)
    f.css.append(CSS)
    A = 1038.8
    t_ny, t_gh, t_gh2 = at('nyimpan', 1040), at('GitHub', 1041.5), at('GitHub itu', 1042.3)
    t_tmp, t_onl, t_riw, t_perub = at('tempat nyimpan', 1043), at('online', 1044.5), at('riwayat', 1046), at('perubahannya', 1046.5)
    t_kec, t_kl, t_kl2, t_dip, t_rapi, t_rah = (at('Pengecualiannya', 1047), at('projek klien', 1048), at('Projek klien', 1049),
                                               at('dipisah', 1050.3), at('rapi', 1051.5), at('rahasia', 1052))
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t_ny - .6)
    # kanan 1: folder induk -> GitHub + riwayat perubahan
    hist = ''.join(f'<div class="row a7hr" id="a7hr{k}" style="gap:14px;margin-top:14px"><span class="a7cm"></span>'
                   f'<span style="font:700 21px Inter">{tx}</span><span style="margin-left:auto;font:400 15px Mono;color:rgba(255,255,255,.45)">{wk}</span></div>'
                   for k, (tx, wk) in enumerate([('Tambah skill caption', 'HARI INI'), ('Ubah pengaturan izin', 'KEMARIN'), ('Update catatan bisnis', '3 HARI')]))
    f.glass(RX, 210, RW, None,
            f'<div class="row" style="gap:14px"><span class="tile" style="width:76px;height:76px;border-radius:22px">{icon("folder", 38)}</span>'
            f'<span id="a7ar" style="font:700 34px Inter;color:#FF991C">→</span>'
            f'<span class="tile" id="a7gt" style="width:76px;height:76px;border-radius:22px">{icon("github", 38)}</span>'
            f'<span style="font:600 28px Unbounded;letter-spacing:-.02em">GitHub</span></div>'
            f'<div class="h" id="a7gd" style="margin-top:22px;font-size:30px;line-height:1.24">Tempat nyimpan kode secara online</div>'
            f'<div id="a7hx" style="margin-top:18px;padding-top:6px;border-top:1px solid rgba(255,255,255,.1)">'
            f'<div class="k" style="margin-top:14px">RIWAYAT PERUBAHAN</div>{hist}'
            f'<div style="margin-top:16px;font:400 14px Mono;letter-spacing:.18em;color:rgba(255,255,255,.4)">CONTOH</div></div>',
            t=t_ny - .2, cls='dark pad', o=FACE_CARD, out=t_kec - .15, i='a7g1')
    f.css.append('.a7cm{width:16px;height:16px;border-radius:50%;border:3px solid #FF991C;flex:none;box-shadow:0 0 10px rgba(255,153,28,.6)}')
    f.js(f"tl.set('#a7gd,#a7hx', {{autoAlpha:0}}, 0); IN('#a7gd', {f.L(t_tmp - .1)}, {{y:14}}); IN('#a7hx', {f.L(t_riw - .2)}, {{y:14}});"
         f"IN('.a7hr', {f.L(t_riw)}, {{x:20, y:0, st:.14}});")
    f.lit('#a7gt', t_gh)
    f.pulse('#a7gt', t_gh, 1.12)
    # kiri: pengecualian
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.36) 25%,rgba(6,6,6,0) 37%)', t=t_kec - .3)
    f.el('<i></i>PENGECUALIANNYA', 60, 290, cls='eyb', t=t_kec - .05, o={'y': 14})
    f.kw([('Project', 1), ('klien', 1), ('sebaiknya', 0), ('dipisah', 0)], 60, 362, [t_kl, t_kl + .25, t_dip - .55, t_dip], w=500, size=62)
    # kanan 2: folder klien terkunci, terpisah dari folder induk
    f.glass(RX, 290, RW, None,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:64px;height:64px;border-radius:18px;opacity:.45">{icon("folder", 32)}</span>'
            f'<span style="font:700 22px Inter;color:rgba(255,255,255,.5)">Folder induk</span></div>'
            f'<div style="height:2px;margin:22px 0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.25) 0 10px,transparent 10px 18px)"></div>'
            f'<div class="row" style="gap:16px"><span class="tile on" id="a7lk" style="width:76px;height:76px;border-radius:22px">{icon("lock", 38)}</span>'
            f'<div><div class="k">PROJECT KLIEN</div><div class="h" style="margin-top:6px;font-size:30px">Folder sendiri</div></div></div>'
            f'<div class="h" id="a7kr" style="margin-top:22px;font-size:30px;line-height:1.25">Biar tetap {hlw("rapi", "a7hl1")} dan {hlw("rahasia", "a7hl2")}</div>',
            t=t_kl2 - .1, cls='solid pad', o=FACE_CARD, i='a7g2')
    f.js(f"tl.set('#a7kr', {{autoAlpha:0}}, 0); IN('#a7kr', {f.L(t_rapi - .5)}, {{y:14}}); HLW('#a7hl1', {f.L(t_rapi - .1)}); HLW('#a7hl2', {f.L(t_rah - .2)});")
    f.pulse('#a7lk', t_dip, 1.12)
    f.build()


# ═══════════════════════════ g7-ulang: tiap pesan baca ulang seluruh percakapan; cache ═══════════════════════════
def g7_ulang():
    t0, t1 = T('g7-ulang')
    b = G('g7-ulang', t0, t1)
    b.css.append(CSS)
    A = 1055.4
    t_tiap, t_kirim, t_cl, t_baca, t_ulang, t_sel = (at('tiap', A), at('kirim pesan', A), at('claudia', 1056.5), at('ngebaca', 1057),
                                                     at('ulang', 1057.8), at('seluruh', 1058))
    t_bikin, t_murah, t_cache, t_ing, t_sem = at('yang bikin', 1059), at('murah', 1060), at('chacenya', 1060.8), at('ingatan', 1061.8), at('sementara', 1062.3)
    t_ngg, t_dip, t_nol = at('nggak diproses', 1063.8), at('diproses', 1064), at('nol', 1064.8)
    h1 = b.head('Tiap kirim pesan, Claude [baca ulang] semuanya', t_tiap - .1, y=52, size=50, t_title=t_tiap - .1, hl=t_baca)
    # panel percakapan kiri
    PX, PY, PW, PH = 150, 200, 700, 660
    N = 8
    b.raw(f'<div class="abs p3" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;transform:rotateY(10deg) rotateX(3deg)">'
          f'<div class="gl solid x" id="g7cv" style="inset:0;overflow:hidden">'
          f'<div class="row" style="gap:14px;padding:22px 28px;border-bottom:1.5px solid rgba(255,255,255,.08)">{claude(46, 9)}'
          f'<span style="font:600 22px Unbounded">Percakapan</span></div>'
          f'<div class="abs" style="left:30px;right:30px;top:112px">{bars_html(N, "g7m", h=40, gap=18)}'
          f'<div class="p7bar new" id="g7mn" style="height:40px;width:50%;margin-left:auto"></div></div>'
          f'<div class="abs x" id="g7scan" style="left:14px;right:14px;top:100px;height:6px;border-radius:3px;background:linear-gradient(90deg,rgba(255,153,28,0),#FFD08A 30%,#FF991C 70%,rgba(255,153,28,0));'
          f'box-shadow:0 0 22px 6px rgba(255,153,28,.5)"></div>'
          f'<div class="abs x" id="g7cb" style="left:16px;top:100px;width:{PW - 32}px;height:{N * 58 + 6}px;border-radius:18px;border:2.5px solid #FF991C;'
          f'background:rgba(255,153,28,.07);box-shadow:0 0 30px rgba(255,153,28,.35)">'
          f'<span class="abs" style="right:14px;top:-17px;padding:4px 14px;border-radius:999px;background:#FF991C;color:#0A0A0A;font:700 16px Inter;letter-spacing:.12em">CACHE</span></div>'
          f'</div></div>')
    b.js(f"IN3('#g7cv', {b.L(t0 + .1)}, {{ry:-24, rx:8, z:-240, y:40}});"
         f"tl.set('#g7mn', {{autoAlpha:0}}, 0); IN('#g7mn', {b.L(t_kirim - .05)}, {{x:40, y:0, blur:8}});"
         f"tl.set('#g7scan', {{autoAlpha:0}}, 0);")
    # scan 1: baca ulang SEMUA dari atas
    span = N * 58 + 58
    b.js(f"tl.set('#g7scan', {{autoAlpha:1, y:0}}, F({b.L(t_baca - .15)}));"
         f"tl.to('#g7scan', {{y:{span}, duration:1.2, ease:'none'}}, F({b.L(t_baca - .15)}));"
         f"tl.to('#g7scan', {{autoAlpha:0, duration:.2}}, F({b.L(t_baca + 1.05)}));")
    for k in range(N):
        tt = t_baca - .15 + k * 1.2 / (N + 1)
        b.js(f"ON('#g7m{k}', {b.L(tt)}); OFF('#g7m{k}', {b.L(tt + .5)});")
    b.chip('Dibaca ulang dari awal', 960, 430, t=t_ulang - .1, ic='refresh', i='g7c1', out=t_bikin - .25, o={'x': 30, 'y': 0})
    w = b.window('p7-cache-top', 960, 540, 860, 330, t_sel - .6, url='code.claude.com/docs/en/prompt-caching', ry=-8, rx=3,
                 view=(640, 420, 1.55), drift=False)
    w.mark(t_sel, 'Without caching, the API would reprocess your full history on every turn.')
    w.out(t_bikin - .3)
    sp = b.srcpill('code.claude.com/docs · prompt caching', 980, 890, t_sel - .3, out=t_bikin - .3)
    # fase 2: cache = ingatan sementara
    b.out(f'#{h1}', t_bikin - .3)
    b.head('Yang bikin murah: [cache]', t_bikin - .1, y=52, size=54, t_title=t_bikin - .1, hl=t_cache)
    b.js(f"tl.set('#g7cb', {{autoAlpha:0, scale:1.05}}, 0); tl.to('#g7cb', {{autoAlpha:1, scale:1, duration:.45, ease:'power3.out'}}, F({b.L(t_cache - .1)}));")
    b.glass(960, 300, 820, None,
            f'<div class="row" style="gap:22px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("brain", 42)}</span>'
            f'<div><div class="k">CACHE</div><div class="h" style="margin-top:8px;font-size:40px">Ingatan sementara</div></div></div>',
            t=t_ing - .15, cls='solid pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='g7k1')
    b.glass(960, 520, 820, None,
            f'<div class="row" style="gap:22px"><span class="tile" id="g7k2t" style="width:84px;height:84px;border-radius:24px">{icon("zap", 42)}</span>'
            f'<div class="h" style="font-size:34px;line-height:1.24">Percakapannya gak diproses dari nol</div></div>',
            t=t_ngg - .15, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='g7k2')
    b.lit('#g7k2t', t_nol - .1)
    b.pulse('#g7mn', t_dip, 1.08)
    ilab(b, 'ILUSTRASI', 170, 882, t_bikin)
    b.build()


# ═══════════════════════════ w7-ttl: plate 1 jam di paket langganan + jam pasir cache ═══════════════════════════
def w7_ttl():
    t0, t1 = T('w7-ttl')
    b = G('w7-ttl', t0, t1)
    b.css.append(CSS)
    A = 1065.3
    t_pak, t_bert, t_jam, t_sel, t_kuo = at('paket langganan', A), at('bertahan', 1067.8), at('satu jam', 1068.3), at('selama', 1069), at('kota paket', 1070.5)
    t_lew, t_pes, t_seluruh, t_ulang = at('lewat dari', 1071.3), at('pesan berikutnya', 1072), at('seluruh percakapan', 1073), at('diproses ulang', 1074)
    b.head('Paket langganan: cache tahan [±1 jam]', t0 + .1, y=50, size=50, t_title=t_pak - .1, hl=t_jam)
    w = b.window('p7-cache-ttl', 100, 186, 1000, 650, t0 + .15, url='code.claude.com/docs/en/prompt-caching', ry=9, rx=3, view=(640, 330, 1.0))
    w.focus(t_pak - .3, "requests the one-hour TTL only on a Claude subscription within your plan", z=1.3, dy=60)
    w.mark(t_pak + .1, "requests the one-hour TTL only on a Claude subscription within your plan")
    w.box(t_jam - .05, 'One hour')
    w.top(t_lew, z=1.0)
    b.srcpill('code.claude.com/docs · prompt caching', 120, 882, t0 + .7)
    # kanan: jam cache 60:00 -> habis
    X, W = 1180, 640
    R = 150
    C = 2 * 3.14159 * R
    b.raw(f'<div class="abs x" id="w7tm" style="left:{X}px;top:220px;width:{W}px;height:420px">'
          f'<div class="gl solid" style="inset:0"></div>'
          f'<svg class="abs" style="left:{W / 2 - R - 14}px;top:46px;width:{2 * R + 28}px;height:{2 * R + 28}px;overflow:visible">'
          f'<circle cx="{R + 14}" cy="{R + 14}" r="{R}" style="fill:none;stroke:rgba(255,255,255,.08);stroke-width:16"/>'
          f'<circle id="w7ring" cx="{R + 14}" cy="{R + 14}" r="{R}" style="fill:none;stroke:#FF991C;stroke-width:16;stroke-linecap:round;'
          f'stroke-dasharray:{C:.1f};stroke-dashoffset:{C:.1f};transform:rotate(-90deg);transform-origin:{R + 14}px {R + 14}px;filter:drop-shadow(0 0 10px rgba(255,153,28,.7))"/></svg>'
          f'<div class="abs" style="left:0;right:0;top:{46 + R - 52}px;text-align:center">'
          f'<div class="k" style="color:rgba(255,255,255,.6)">CACHE</div>'
          f'<div id="w7cd" style="margin-top:8px;font:700 64px/1 Unbounded;letter-spacing:-.03em">00:00</div></div></div>')
    b.js(f"IN3('#w7tm', {b.L(t_bert - .3)}, {{ry:-24, rx:6, z:-220, y:40}});"
         f"tl.to('#w7ring', {{strokeDashoffset:0, duration:.9, ease:'power2.out'}}, F({b.L(t_jam - .15)}));")
    b.count('#w7cd', t_jam - .15, 0, 3600, .9, 'mmss')
    b.chip('Selama pemakaian masih di dalam kuota paket', X - 20, 680, t=t_kuo - .4, ic='gauge', i='w7q', o={'y': 20})
    b.css.append('#w7q{font-size:23px}')
    # lewat 1 jam: habis -> diproses ulang
    b.js(f"tl.to('#w7ring', {{strokeDashoffset:{C:.1f}, duration:1.0, ease:'power2.in'}}, F({b.L(t_lew)}));")
    b.count('#w7cd', t_lew, 3600, 0, 1.0, "v=>{v=Math.max(0,Math.round(v));return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}")
    b.out('#w7q', t_pes - .3)
    b.glass(X - 20, 670, W + 20, None,
            f'<div class="row" style="gap:20px"><span class="tile" id="w7rt" style="width:72px;height:72px;border-radius:20px">{icon("refresh", 36)}</span>'
            f'<div class="h" style="font-size:29px;line-height:1.22">Pesan berikutnya: <span id="w7rs">seluruh percakapan diproses ulang</span></div></div>',
            t=t_pes - .15, cls='dark pad', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 30}, i='w7rc')
    b.lit('#w7rt', t_ulang)
    b.lit('#w7rc', t_ulang)
    b.build()


# ═══════════════════════════ a7-jauh: selisih biaya jauh banget (muka) ═══════════════════════════
def a7_jauh():
    t0, t1 = T('a7-jauh')
    f = Face('a7-jauh', t0, t1)
    f.css.append(CSS)
    t_perc, t_pjg, t_sel, t_bia, t_jauh = at('percakapan yang panjang', 1075), at('panjang', 1076), at('selisih', 1076.5), at('biayanya', 1077), at('jauh banget', 1078)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.36) 25%,rgba(6,6,6,0) 37%)', t=t0)
    f.el('<i></i>DI PERCAKAPAN PANJANG', 60, 300, cls='eyb', t=t_perc, o={'y': 14})
    f.kw([('Selisih', 0), ('biayanya', 0), ('bisa', 0), ('jauh', 1), ('banget', 1)], 60, 372,
         [t_sel - .05, t_bia - .05, t_bia + .4, t_jauh - .35, t_jauh - .2], w=500, size=66)
    # kanan: percakapan panjang (tumpukan baris)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.55) 0%,rgba(6,6,6,.2) 22%,rgba(6,6,6,0) 32%)', t=t0)
    f.glass(RX, 200, RW, 560,
            f'<div class="row" style="gap:14px">{claude(44, 9)}<div class="k">PERCAKAPAN PANJANG</div></div>'
            f'<div class="abs" style="left:30px;right:30px;top:96px">{bars_html(12, "a7j", h=24, gap=12)}</div>',
            t=t_perc - .1, cls='dark pad', o=FACE_CARD, i='a7jc')
    f.js(f"IN('[id^=a7j]', {f.L(t_pjg - .2)}, {{y:14, blur:4, d:.3, st:.05}});")
    f.build()


# ═══════════════════════════ g7-biaya: contoh hitungan $3,5 vs 8 sen ═══════════════════════════
def g7_biaya():
    t0, t1 = T('g7-biaya')
    b = G('g7-biaya', t0, t1)
    b.css.append(CSS)
    A = 1078.6
    t_con, t_hit, t_harga, t_per = at('contohnya', A), at('dihitung', 1079.5), at('harga bayar', 1080), at('pemakaian', 1081)
    t_satu, t_kena, t_35, t_dol, t_dip, t_nol = (at('satu percakapan', 1081.8), at('kena', 1083), at('3,5', 1083.9), at('dolar', 1084.4),
                                                 at('diproses ulang', 1085), at('0', 1086.3))
    t_nah, t_cache, t_ada, t_cuma, t_8, t_cent = at('nah kalau', 1086.6), at('saatnya', 1087), at('masih ada', 1087.5), at('cuma', 1089), at('8', 1089.8), at('cent', 1090)
    b.head('Contoh: [satu percakapan panjang]', t_con - .1, eyebrow='Contoh hitungan', y=50, size=50, t_title=t_con, hl=t_satu)
    b.chip('Dihitung pakai harga bayar per pemakaian', 560, 214, t=t_hit - .1, ic='coin', cls='sm', i='g7hp')
    b.css.append('#g7hp{min-width:800px;justify-content:center}')
    # dua kolom: batang tinggi vs batang tipis
    BH = 360
    col = lambda k, x, lab, ic, num, sub: (
        f'<div class="abs x" id="g7col{k}" style="left:{x}px;top:300px;width:560px;height:580px">'
        f'<div class="gl {"solid" if k == 0 else "solid"}" id="g7cc{k}" style="inset:0;padding:30px 34px">'
        f'<div class="row" style="gap:18px"><span class="tile" id="g7ct{k}" style="width:70px;height:70px;border-radius:20px">{icon(ic, 34)}</span>'
        f'<div class="k" style="color:rgba(255,255,255,.7)">{lab}</div></div>'
        f'<div class="abs" style="left:34px;right:34px;bottom:34px;height:{BH}px;display:flex;align-items:flex-end;gap:30px">'
        f'<div style="position:relative;width:150px;height:{BH}px"><i class="g7bar {"on" if k else ""}" id="g7b{k}"></i></div>'
        f'<div style="padding-bottom:6px"><div id="g7v{k}" class="p7num" style="font-size:72px">{num}</div>'
        f'<div style="margin-top:12px;font:400 24px/1.3 Inter;color:rgba(255,255,255,.65)">{sub}</div></div></div></div></div>')
    b.raw(col(0, 340, 'DIPROSES ULANG DARI NOL', 'refresh', '$0', 'per percakapan') +
          col(1, 1020, 'CACHE MASIH ADA', 'zap', '0 sen', 'per percakapan'))
    b.css.append('.g7bar{position:absolute;left:0;right:0;bottom:0;height:100%;border-radius:18px;transform-origin:50% 100%;'
                 'background:linear-gradient(0deg,rgba(255,255,255,.25),rgba(255,255,255,.6));border:1.5px solid rgba(255,255,255,.3)}'
                 '.g7bar.on{background:linear-gradient(0deg,#E07A00,#FF991C 60%,#FFD08A);border-color:#FFD08A;box-shadow:0 0 26px rgba(255,153,28,.8)}'
                 '#g7v1{color:#FF991C}')
    b.js(f"IN3('#g7col0', {b.L(t_satu - .1)}, {{ry:-20, rx:8, z:-240, y:50}});"
         f"tl.fromTo('#g7b0', {{scaleY:0}}, {{scaleY:1, duration:1.0, ease:'power3.out', immediateRender:true}}, F({b.L(t_kena - .1)}));")
    b.count('#g7v0', t_kena - .1, 0, 3.5, 1.0, "v=>'±$'+v.toFixed(1).replace('.',',')")
    # angka baru kelihatan pas mulai dihitung — biar gak sempat kebaca '±0'
    b.js(f"tl.fromTo('#g7v0', {{opacity:0}}, {{opacity:1, duration:.2, immediateRender:true}}, F({b.L(t_kena - .1)}));"
         f"tl.fromTo('#g7v1', {{opacity:0}}, {{opacity:1, duration:.2, immediateRender:true}}, F({b.L(t_cuma)}));")
    b.pulse('#g7col0', t_dip, 1.03)
    b.js(f"IN3('#g7col1', {b.L(t_nah - .1)}, {{ry:-20, rx:8, z:-240, y:50}});"
         f"tl.fromTo('#g7b1', {{scaleY:0}}, {{scaleY:{0.08 / 3.5:.4f}, duration:.6, ease:'power3.out', immediateRender:true}}, F({b.L(t_cuma)}));")
    b.count('#g7v1', t_cuma, 0, 8, .7, "v=>'±'+Math.round(v)+' sen'")
    b.lit('#g7cc1', t_8 - .1)
    b.lit('#g7ct1', t_8 - .1)
    b.pulse('#g7col1', t_8, 1.04)
    b.to('#g7col0', t_cuma, {'opacity': .55}, .4)
    b.sfx(t_8, 'pop.mp3', -7)
    ilab(b, 'CONTOH HITUNGAN', 340, 900, t_satu)
    b.build()


# ═══════════════════════════ a7-nganggur: jangan biarin nganggur (muka) ═══════════════════════════
def a7_nganggur():
    t0, t1 = T('a7-nganggur')
    f = Face('a7-nganggur', t0, t1)
    t_jg, t_bi, t_pc, t_pt, t_kl, t_ng = (at('jangan', 1090.9), at('biarin', 1091.3), at('percakapan', 1091.6), at('penting', 1092.3),
                                         at('kelamaan', 1093), at('nganggur', 1093.5))
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.36) 25%,rgba(6,6,6,0) 37%)', t=t0)
    f.el('<i></i>JADI', 60, 290, cls='eyb', t=t0 + .15, o={'y': 14})
    f.kw([('Jangan', 0), ('biarin', 0), ('percakapan', 0), ('penting', 1), ('kelamaan', 0), ('nganggur', 1)], 60, 360,
         [t_jg - .05, t_bi - .05, t_pc - .05, t_pt - .05, t_kl - .1, t_ng - .3], w=500, size=58)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.5) 0%,rgba(6,6,6,.18) 22%,rgba(6,6,6,0) 32%)', t=t_pt - .4)
    f.glass(RX, 420, RW, None,
            f'<div class="row" style="gap:18px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("clock", 36)}</span>'
            f'<div><div class="k">CACHE PAKET LANGGANAN</div><div class="h" style="margin-top:6px;font-size:32px">Tahan ±1 jam</div></div></div>',
            t=t_pt - .2, cls='dark pad', o=FACE_CARD, i='a7nc')
    f.build()


# ═══════════════════════════ w7-mod: plate definisi mod ═══════════════════════════
def w7_mod():
    t0, t1 = T('w7-mod')
    b = G('w7-mod', t0, t1)
    b.css.append(CSS)
    A = 1096.9
    t_tam, t_ubah, t_tamp, t_per, t_cc = at('tambahan', A), at('mengubah', A), at('tampilan', 1098), at('perilaku', 1099), at('code', 1099.8)
    t_min, t_bikin, t_buat, t_ngap, t_aja = at('meminta', 1100.5), at('bikin mood', 1101), at('buat kamu', 1101.8), at('ngapain', 1103), at('aja', 1103.8)
    b.head('Mod ngubah [tampilan dan perilaku] Claude Code', t0 + .1, eyebrow='Tambahan', y=44, size=48, t_title=t_tam - .1, hl=t_tamp)
    w = b.window('p7-mods', 100, 200, 1000, 640, t0 + .15, url='code.claude.com/docs/en/plugins/mods/overview', ry=9, rx=3, view=(640, 330, 1.0))
    w.focus(t_ubah - .5, 'changes how Claude Code looks and behaves', z=1.5, dx=-80)
    w.mark(t_ubah, 'changes how Claude Code looks and behaves')
    w.top(t_min - .2, z=1.0)
    b.srcpill('code.claude.com/docs · mods overview', 120, 882, t0 + .7)
    X = 1190
    # minta Claude bikinin mod
    b.el('<i></i>KAMU BISA MINTA CLAUDE', X, 230, cls='eyb', t=t_min - .3, o={'y': 14})
    b.raw(f'<div class="prompt x" id="w7pr" style="left:{X}px;top:296px;width:630px;min-height:96px;font-size:26px">'
          f'<span class="pr">&gt;</span> <span id="w7pt"></span><span class="cur"></span></div>')
    b.js(f"IN('#w7pr', {b.L(t_min - .2)}, {{y:20, s:.96}});")
    b.type('#w7pt', t_min + .1, 'Bikinin saya mod yang …', 22)
    ilab(b, 'ILUSTRASI', X + 6, 412, t_min)
    b.el('<i></i>MOD BISA NGAPAIN AJA, MISALNYA', X, 490, cls='eyb', t=t_ngap - .3, o={'y': 14})
    for k, (lab, ic) in enumerate([('Panel baru di samping', 'layers'), ('Perintah baru', 'term'), ('Aturan buat tool', 'shield')]):
        b.chip(lab, X, 560 + k * 92, t=t_ngap - .1 + k * .14, ic=ic, cls='sm', i=f'w7d{k}', o={'x': 30, 'y': 0})
    b.build()


# ═══════════════════════════ g7-modcache: contoh mod penjaga cache + sisa waktu ═══════════════════════════
def g7_modcache():
    t0, t1 = T('g7-modcache')
    b = G('g7-modcache', t0, t1)
    b.css.append(CSS)
    A = 1104.5
    t_mis, t_mod, t_jaga, t_cache, t_pjg = at('misalnya', A), at('mood yang', 1105.5), at('menjaga', 1105.9), at('charge', 1106.5), at('panjang', 1107.3)
    t_gak, t_hil, t_nun, t_sisa, t_wkt, t_ch = at('biar gak', 1108), at('hilang', 1108.6), at('nunjukin', 1109.8), at('sisa', 1110.3), at('waktu', 1110.6), at('charge-nya', 1110.9)
    b.head('Contoh: mod [penjaga cache]', t_mis - .1, eyebrow='Misalnya', y=50, size=50, t_title=t_mod - .1, hl=t_jaga)
    X, Y, W, H = 330, 200, 1260, 680
    lines = ''.join(f'<div class="ln" id="g7l{k}">{esc(tx)}</div>' for k, tx in enumerate(
        ['✓ Baca 14 file di folder project', '✓ Rapikan struktur catatan', '● Lanjut nulis ringkasan …']))
    b.raw(f'<div class="abs p3" style="left:{X}px;top:{Y}px;width:{W}px;height:{H}px;transform:rotateX(6deg)">'
          f'<div class="p7term x" id="g7tm" style="inset:0">'
          f'<div class="tb"><i></i><i></i><i></i><span style="margin-left:14px">Claude Code · percakapan panjang</span></div>'
          f'<div style="padding:30px 40px">{lines}</div>'
          f'<div class="abs" id="g7band" style="left:40px;right:40px;top:330px;height:120px;border-radius:20px;'
          f'background:linear-gradient(90deg,rgba(255,153,28,.16),rgba(255,153,28,.05));border:2px solid rgba(255,170,70,.85);'
          f'box-shadow:0 0 36px rgba(255,153,28,.3);display:flex;align-items:center;gap:22px;padding:0 28px">'
          f'<span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("shield", 36)}</span>'
          f'<div><div class="k">MOD · PENJAGA CACHE</div><div id="g7bs" style="margin-top:6px;font:700 30px Inter">Cache kamu dijaga biar gak hilang</div></div>'
          f'<div id="g7tmr" style="margin-left:auto;text-align:right"><div class="k" style="color:rgba(255,255,255,.6)">SISA WAKTU CACHE</div>'
          f'<div id="g7cdn" style="margin-top:6px;font:700 46px/1 Unbounded;color:#FF991C">47:12</div></div></div>'
          f'<div class="abs pr" style="left:40px;bottom:46px"><b>&gt;</b><span style="color:rgba(255,255,255,.4)">tulis pesan …</span></div>'
          f'</div></div>')
    b.js(f"IN3('#g7tm', {b.L(t0 + .1)}, {{ry:0, rx:16, z:-300, y:60}});"
         f"tl.set('.p7term .ln', {{autoAlpha:0}}, 0); IN('.p7term .ln', {b.L(t0 + .4)}, {{x:-20, y:0, st:.18}});"
         f"tl.set('#g7band', {{autoAlpha:0}}, 0); IN('#g7band', {b.L(t_jaga - .15)}, {{y:30, s:.96, blur:10}});"
         f"tl.set('#g7tmr', {{autoAlpha:0}}, 0); IN('#g7tmr', {b.L(t_sisa - .15)}, {{x:30, y:0}});")
    b.pulse('#g7band', t_hil - .1, 1.03)
    b.count('#g7cdn', t_wkt, 2832, 2826, 1.4, 'mmss')
    ilab(b, 'ILUSTRASI', X, 902, t0 + .5)
    b.build()


# ═══════════════════════════ g7-serah: catatan serah terima -> sesi baru ═══════════════════════════
def g7_serah():
    t0, t1 = T('g7-serah')
    b = G('g7-serah', t0, t1)
    b.css.append(CSS)
    A = 1114.6
    t_pjg, t_suruh, t_cat, t_isi, t_dik, t_dip, t_lang = (at('panjang', 1115.8), at('suruh', 1116.5), at('catatan serah', 1117.3), at('isinya', 1118.5),
                                                          at('dikerjakan', 1119.6), at('diputuskan', 1121), at('langkah berikutnya', 1122.3))
    t_buka, t_baru, t_kirim, t_pert = at('buka sesi', 1123.5), at('baru', 1124), at('kirim catatan', 1124.6), at('pertama', 1126.3)
    t_nah, t_kes, t_tanpa, t_gagal, t_ltahu, t_lanj = (at('nah sesi baru', 1126.8), at('kesimpulannya', 1128.4), at('tanpa', 1129.3), at('gagal', 1130.9),
                                                       at('langsung tahu', 1132), at('lanjut dari', 1132.9))
    b.head('Catatan [serah terima] → sesi baru', t0 + .1, y=48, size=48, t_title=t_suruh - .1, hl=t_cat)
    # sesi lama (kiri) — percakapan panjang, ada percobaan gagal
    rows = ''
    pat = ['ai', 'me', 'bad', 'ai', 'me', 'bad', 'ai', 'me', 'ai', 'bad', 'me', 'ai']
    for k, kind in enumerate(pat):
        w = {'ai': .82, 'me': .5, 'bad': .7}[kind]
        rows += (f'<div class="p7bar {"me" if kind == "me" else "ai"} {"g7bd" if kind == "bad" else ""}" id="g7o{k}" '
                 f'style="height:26px;width:{w * 100:.0f}%;margin:{"0 0 12px auto" if kind == "me" else "0 0 12px 0"};position:relative">'
                 + (f'<span class="g7x">✕</span>' if kind == 'bad' else '') + '</div>')
    b.raw(f'<div class="abs x" id="g7old" style="left:110px;top:190px;width:470px;height:690px">'
          f'<div class="gl solid" style="inset:0;padding:26px 30px;overflow:hidden">'
          f'<div class="row" style="gap:12px">{claude(40, 8)}<div class="k" style="color:rgba(255,255,255,.7)">SESI LAMA</div></div>'
          f'<div style="margin-top:24px">{rows}</div></div></div>')
    b.css.append('.g7x{position:absolute;right:-30px;top:-2px;font:700 22px Inter;color:#FF5A4E;opacity:0}'
                 '.p7bar.g7bd.bad .g7x{opacity:1}')
    b.js(f"IN3('#g7old', {b.L(t0 + .1)}, {{ry:-24, rx:8, z:-240, y:40}});"
         f"IN('[id^=g7o]', {b.L(t0 + .3)}, {{y:12, blur:4, d:.3, st:.08}});")
    # catatan serah terima (tengah)
    items = [('check', 'Yang udah dikerjain', t_dik), ('flag', 'Yang udah diputusin', t_dip), ('send', 'Langkah berikutnya', t_lang)]
    rws = ''.join(f'<div class="row g7nr" id="g7n{k}" style="gap:16px;margin-top:22px"><span class="tile" id="g7nt{k}" style="width:56px;height:56px;border-radius:16px">'
                  f'{icon(ic, 28)}</span><span style="font:700 27px Inter">{tx}</span></div>' for k, (ic, tx, _) in enumerate(items))
    b.raw(f'<div class="abs x" id="g7note" style="left:690px;top:300px;width:540px;height:430px">'
          f'<div class="gl dark on" style="inset:0;padding:30px 34px">'
          f'<div class="row" style="gap:16px"><span class="tile on" style="width:64px;height:64px;border-radius:18px">{icon("file", 32)}</span>'
          f'<div class="k">CATATAN SERAH TERIMA</div></div>{rws}</div></div>')
    b.js(f"IN3('#g7note', {b.L(t_cat - .2)}, {{ry:-20, rx:10, z:-260, y:50}});")
    for k, (_, _, tt) in enumerate(items):
        b.js(f"tl.set('#g7n{k}', {{autoAlpha:0}}, 0); IN('#g7n{k}', {b.L(tt - .35)}, {{x:24, y:0}}); ON('#g7nt{k}', {b.L(tt)});")
    b.wires.append('<path id="g7w1" class="dim dash x" d="M585 520 L690 520"/>')
    b.js(f"FADE('#g7w1', {b.L(t_cat)}, .4);")
    # sesi baru (kanan)
    b.raw(f'<div class="abs x" id="g7new" style="left:1340px;top:190px;width:470px;height:690px">'
          f'<div class="gl solid" id="g7nc" style="inset:0;padding:26px 30px">'
          f'<div class="row" style="gap:12px">{claude(40, 8)}<div class="k">SESI BARU</div></div>'
          f'<div class="row" id="g7first" style="gap:12px;margin-top:26px;padding:14px 18px;border-radius:16px;background:rgba(255,153,28,.14);border:1.5px solid rgba(255,170,70,.8)">'
          f'<span class="tile on" style="width:48px;height:48px;border-radius:14px">{icon("file", 24)}</span>'
          f'<div><div style="font:700 22px Inter">Catatan serah terima</div><div style="font:400 15px Mono;letter-spacing:.14em;color:rgba(255,255,255,.55);margin-top:4px">PESAN PERTAMA</div></div></div>'
          f'<div id="g7kes" style="margin-top:26px"><div class="k" style="color:rgba(255,255,255,.6)">YANG DIA DAPAT</div>'
          f'<div class="row" style="gap:12px;margin-top:14px"><span class="chk">{icon("check", 20, 2.6)}</span><span style="font:700 25px Inter">Kesimpulannya aja</span></div>'
          f'<div class="row" id="g7nog" style="gap:12px;margin-top:14px"><span class="xk">✕</span><span style="font:700 25px Inter;color:rgba(255,255,255,.6)">Percobaan yang gagal</span></div></div>'
          f'<div class="row" id="g7go" style="gap:14px;margin-top:30px;padding:16px 20px;border-radius:18px;background:#FF991C;color:#0A0A0A">'
          f'{icon("send", 28, 2.2)}<span style="font:700 25px Inter">Langsung lanjut dari sini</span></div>'
          f'</div></div>')
    b.js(f"IN3('#g7new', {b.L(t_buka - .15)}, {{ry:24, rx:8, z:-240, y:40}});"
         f"tl.set('#g7first,#g7kes,#g7nog,#g7go', {{autoAlpha:0}}, 0);")
    # catatan terbang jadi pesan pertama
    b.raw(f'<div class="abs x" id="g7fly" style="left:850px;top:470px;padding:12px 20px;border-radius:16px;background:#FF991C;color:#0A0A0A;'
          f'font:700 22px Inter;white-space:nowrap;display:flex;gap:10px;align-items:center">{icon("file", 22, 2.2)}Catatan serah terima</div>')
    b.js(f"tl.set('#g7fly', {{autoAlpha:0}}, 0); tl.set('#g7fly', {{autoAlpha:1}}, F({b.L(t_kirim - .1)}));"
         f"tl.fromTo('#g7fly', {{x:0, y:0, scale:.8}}, {{x:530, y:-170, scale:1, duration:.8, ease:'power3.inOut', immediateRender:false}}, F({b.L(t_kirim - .1)}));"
         f"tl.to('#g7fly', {{autoAlpha:0, duration:.15}}, F({b.L(t_kirim + .7)}));"
         f"IN('#g7first', {b.L(t_kirim + .65)}, {{y:10, s:.95, blur:4, d:.3}}); PULSE('#g7first', {b.L(t_pert)}, 1.05);")
    b.wires.append('<path id="g7w2" class="dim dash x" d="M1230 520 L1340 520"/>')
    b.js(f"FADE('#g7w2', {b.L(t_buka)}, .4);")
    # fase 3: cuma kesimpulan, tanpa percobaan gagal
    b.js(f"IN('#g7kes', {b.L(t_kes - .3)}, {{y:14}}); TO('#g7note', {b.L(t_kes - .3)}, {{opacity:.5}}, .4);"
         f"ON('.g7bd', {b.L(t_tanpa)}, 'bad'); IN('#g7nog', {b.L(t_gagal - .4)}, {{x:20, y:0}});"
         f"TO('#g7old', {b.L(t_gagal)}, {{opacity:.45}}, .4);"
         f"IN('#g7go', {b.L(t_ltahu - .1)}, {{y:16, s:.95}}); PULSE('#g7go', {b.L(t_lanj)}, 1.05);")
    b.lit('#g7nc', t_ltahu)
    ilab(b, 'ILUSTRASI', 112, 900, t0 + .5)
    b.build()


# ═══════════════════════════ a7-nanya: kenapa serah terima kalau auto compact udah diturunin (muka) ═══════════════════════════
def a7_nanya():
    t0, t1 = T('a7-nanya')
    f = Face('a7-nanya', t0, t1)
    A = 1133.8
    t_mung, t_kenapa, t_kok, t_harus, t_serah = at('Mungkin', A), at('kenapa', A), at('kok', A), at('harus serah', A), at('terima', 1135.6)
    t_pad, t_bat, t_auto, t_turun = at('Padahal', 1136), at('batas', 1136.9), at('auto-compact', 1137.3), at('diturunin', 1138)
    t_bed, t_cara, t_kerja = at('Bedanya', 1138.7), at('cara kerja', 1139.5), at('kamu', 1140.3)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.36) 25%,rgba(6,6,6,0) 37%)', t=t_mung - .2)
    f.el('<i></i>MUNGKIN KAMU NANYA', 60, 300, cls='eyb', t=t_mung, o={'y': 14}, out=t_bed - .3)
    f.kw([('Kenapa', 0), ('harus', 0), ('serah', 1), ('terima?', 1)], 60, 372, [t_kenapa, t_harus, t_serah - .2, t_serah],
         w=500, size=66, out=t_bed - .3)
    f.el('<i></i>JAWABANNYA', 60, 300, cls='eyb', t=t_bed - .1, o={'y': 14})
    f.kw([('Bedanya', 0), ('ada', 0), ('di', 0), ('cara', 1), ('kerja', 1), ('kamu', 0)], 60, 372,
         [t_bed, t_bed + .3, t_bed + .5, t_cara, t_cara + .25, t_kerja - .1], w=500, size=66)
    # kanan: padahal batas auto compact udah diturunin (trik 4)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.55) 0%,rgba(6,6,6,.2) 22%,rgba(6,6,6,0) 32%)', t=t_pad - .3)
    f.glass(RX, 300, RW, None,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:64px;height:64px;border-radius:18px">{icon("layers", 32)}</span>'
            f'<div><div class="k">PADAHAL · TRIK 4</div><div class="h" style="margin-top:6px;font-size:30px;line-height:1.2">Batas auto compact udah diturunin</div></div></div>'
            f'<div class="a7tr"><i id="a7tf"></i><b id="a7tm"></b></div>'
            f'<div class="row" style="justify-content:space-between;margin-top:10px;font:400 15px Mono;letter-spacing:.14em;color:rgba(255,255,255,.45)">'
            f'<span>CONTEXT</span><span>PENUH</span></div>',
            t=t_pad - .1, cls='dark pad', o=FACE_CARD, i='a7nq')
    f.css.append('.a7tr{position:relative;height:26px;margin-top:26px;border-radius:13px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.1)}'
                 '.a7tr i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:13px;transform-origin:0 50%;transform:scaleX(.92);'
                 'background:linear-gradient(90deg,rgba(255,255,255,.2),rgba(255,255,255,.45))}'
                 '.a7tr b{position:absolute;top:-10px;bottom:-10px;width:5px;margin-left:-2px;border-radius:3px;left:92%;background:#FF991C;box-shadow:0 0 14px #FF991C}')
    f.js(f"TO('#a7tm', {f.L(t_turun - .2)}, {{left:'40%'}}, .7, 'power3.inOut'); TO('#a7tf', {f.L(t_turun - .2)}, {{scaleX:.4}}, .7, 'power3.inOut');")
    f.build()


# ═══════════════════════════ g7-banding: auto compact vs serah terima ═══════════════════════════
def g7_banding():
    t0, t1 = T('g7-banding')
    b = G('g7-banding', t0, t1)
    A = 1140.6
    t_ac, t_coc, t_tug, t_ting = at('Auto-compact', A), at('cocok', 1141.5), at('tugas panjang', 1142), at('tinggal', 1143.3)
    t_st, t_coc2, t_sen, t_nyet, t_tiap = at('serah', 1144.3), at('cocok', 1145.3), at('sendiri', 1146.5), at('nyetir', 1147.2), at('tiap', 1147.6)
    b.head('Pilih sesuai [cara kerja kamu]', t0 + .1, y=52, size=52, t_title=t0 + .15, hl=t_ac + .4)
    cardh = lambda k, ic, lab, title, sub_ic, sub: (
        f'<div class="abs p3" style="left:{200 + k * 820}px;top:250px;width:700px;height:560px;transform:rotateY({10 - 20 * k}deg)">'
        f'<div class="gl solid x" id="g7v{k}" style="inset:0;padding:40px 44px">'
        f'<div class="row" style="gap:22px"><span class="tile {"on" if k else ""}" id="g7vt{k}" style="width:96px;height:96px;border-radius:28px">{icon(ic, 48)}</span>'
        f'<div style="font:600 40px Unbounded;letter-spacing:-.03em">{lab}</div></div>'
        f'<div class="k" style="margin-top:40px;color:rgba(255,255,255,.6)">COCOK BUAT</div>'
        f'<div id="g7vh{k}" style="margin-top:14px;font:700 42px/1.2 Inter;letter-spacing:-.01em">{title}</div>'
        f'<div class="row" id="g7vs{k}" style="gap:16px;margin-top:34px;padding:18px 22px;border-radius:20px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.1)">'
        f'<span class="tile" style="width:60px;height:60px;border-radius:17px">{icon(sub_ic, 30)}</span><span style="font:700 26px Inter">{sub}</span></div>'
        f'</div></div>')
    b.raw(cardh(0, 'layers', 'Auto compact', 'Tugas panjang yang kamu tinggal', 'bot', 'Claude jalan sendiri') +
          cardh(1, 'refresh', 'Serah terima', 'Kamu sendiri yang nyetir tiap prompt', 'hand', 'Kamu pegang kendali'))
    b.raw('<div class="abs x" id="g7vs" style="left:910px;top:490px;width:100px;height:100px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
          'background:#0f0f0f;border:2px solid rgba(255,255,255,.2);font:700 30px Unbounded;color:rgba(255,255,255,.75)">vs</div>')
    b.js(f"IN3('#g7v0', {b.L(t_ac - .15)}, {{ry:-26, rx:8, z:-260, y:50}});"
         f"tl.set('#g7vh0,#g7vs0,#g7vh1,#g7vs1', {{autoAlpha:0}}, 0);"
         f"IN('#g7vh0', {b.L(t_tug - .2)}, {{y:16}}); IN('#g7vs0', {b.L(t_ting - .2)}, {{y:16}});"
         f"POP('#g7vs', {b.L(t_st - .3)}, {{from:.5}});"
         f"IN3('#g7v1', {b.L(t_st - .15)}, {{ry:26, rx:8, z:-260, y:50}});"
         f"IN('#g7vh1', {b.L(t_coc2 + .1)}, {{y:16}}); IN('#g7vs1', {b.L(t_nyet - .2)}, {{y:16}});"
         f"TO('#g7v0', {b.L(t_sen)}, {{opacity:.55}}, .4);")
    b.lit('#g7v1', t_nyet)
    b.pulse('#g7v1', t_nyet, 1.03)
    b.build()


# ═══════════════════════════ g7-bg: /background — sesi tetap kerja, terminal bebas ═══════════════════════════
def g7_bg():
    t0, t1 = T('g7-bg')
    b = G('g7-bg', t0, t1)
    b.css.append(CSS)
    A = 1152.2
    t_per, t_slash, t_bgw, t_bikin, t_tetap, t_kerja = at('Perintah', A), at('slash', A), at('background', 1153), at('bikin sesi', 1153.4), at('tetap', 1154), at('kerja', 1154.2)
    t_sem, t_term, t_pakai, t_hal, t_lain = at('Sementara', 1154.5), at('terminal kamu', 1155.3), at('dipakai', 1156.2), at('hal yang', 1157), at('lain', 1157.7)
    t_t2, t_jend, t_ngetik = at('Terminal itu', 1158), at('jendela', 1158.9), at('ngetik', 1159.8)
    b.head('[/background]: sesi tetap kerja di belakang', t0 + .1, y=52, size=50, t_title=t0 + .15, hl=t_bgw - .1)
    X, Y, W, H = 140, 210, 860, 560
    b.raw(f'<div class="abs p3" style="left:{X}px;top:{Y}px;width:{W}px;height:{H}px;transform:rotateY(8deg) rotateX(3deg)">'
          f'<div class="p7term x" id="g7tt" style="inset:0">'
          f'<div class="tb"><i></i><i></i><i></i><span style="margin-left:14px">Terminal</span></div>'
          f'<div class="abs" id="g7ses" style="left:34px;right:34px;top:84px;padding:22px 24px;border-radius:20px;background:rgba(255,255,255,.04);border:1.5px solid rgba(255,255,255,.12)">'
          f'<div class="row" style="gap:12px">{claude(40, 8)}<span style="font:700 23px Inter">Sesi Claude</span></div>'
          f'<div class="ln" style="margin-top:12px">● Lagi nyusun laporan mingguan …</div></div>'
          f'<div class="abs pr" id="g7c1" style="left:34px;top:300px"><b>&gt;</b><span id="g7c1t"></span></div>'
          f'<div class="abs pr" id="g7c2" style="left:34px;top:300px"><b>&gt;</b><span id="g7c2t"></span></div>'
          f'</div></div>')
    b.js(f"IN3('#g7tt', {b.L(t0 + .15)}, {{ry:-20, rx:8, z:-260, y:40}}); tl.set('#g7c2', {{autoAlpha:0}}, 0);")
    b.type('#g7c1t', t_slash - .1, '/background', 18)
    # sesi pindah ke lajur latar belakang
    LX = 1120
    b.raw(f'<div class="p7lane x" id="g7lane" style="left:{LX}px;top:210px;width:690px;height:340px"></div>'
          f'<div class="lab x" id="g7ll" style="left:{LX + 30}px;top:232px">LATAR BELAKANG</div>')
    b.js(f"FADE('#g7lane,#g7ll', {b.L(t_slash)}, .4);")
    b.raw(f'<div class="abs x" id="g7bgc" style="left:{LX + 40}px;top:300px;width:610px">'
          f'<div class="gl solid on" style="position:relative;padding:26px 28px">'
          f'<div class="row" style="gap:14px">{claude(48, 9)}<span style="font:700 26px Inter">Sesi Claude</span>'
          f'<span class="p7spin" id="g7sp" style="margin-left:auto"></span></div>'
          f'<div style="margin-top:14px;font:400 24px Mono;color:rgba(255,255,255,.7)">tetap kerja …</div></div></div>')
    b.js(f"tl.set('#g7bgc', {{autoAlpha:0}}, 0);"
         f"tl.to('#g7ses', {{x:260, autoAlpha:0, duration:.45, ease:'power3.in'}}, F({b.L(t_bikin - .1)}));"
         f"IN('#g7bgc', {b.L(t_bikin + .25)}, {{x:-120, y:0, blur:10, d:.5}}); SPIN('#g7sp', T0, DUR, 300);"
         f"PULSE('#g7bgc', {b.L(t_kerja)}, 1.04);")
    # terminal bebas dipakai buat hal lain
    b.js(f"tl.to('#g7c1', {{autoAlpha:0, duration:.2}}, F({b.L(t_sem)})); tl.to('#g7c2', {{autoAlpha:1, y:-216, duration:.01}}, F({b.L(t_sem)}));")
    b.type('#g7c2t', t_pakai - .2, 'rapikan catatan meeting', 16)
    b.chip('Terminal bebas buat hal lain', LX, 600, t=t_lain - .5, ic='check', cls='on', i='g7ok', o={'x': 30, 'y': 0})
    # definisi terminal
    b.chip('Terminal = jendela tempat kamu ngetik perintah', X, 810, t=t_t2 - .1, ic='term', i='g7td', a='POP')
    b.css.append('#g7td{font-size:24px}')
    ilab(b, 'ILUSTRASI', LX + 560, 560, t0 + .5)
    b.build()


# ═══════════════════════════ w7-agentview: claude agents + status sesi (plate) ═══════════════════════════
def w7_agentview():
    t0, t1 = T('w7-agentview')
    b = G('w7-agentview', t0, t1)
    A = 1160.5
    t_tam, t_av, t_dib, t_cmd, t_ag = at('tampilan agent', A), at('view', 1161.8), at('dibuka', 1162.6), at('perintah cloud', 1163.6), at('agent', 1164.6)
    t_nunj, t_jalan, t_nunggu, t_sel = at('nunjukin', 1166), at('jalan', 1167.4), at('nunggu', 1168.4), at('selesai', 1169.8)
    b.head('Agent view: semua sesi di [satu layar]', t0 + .1, y=48, size=48, t_title=t_tam - .1, hl=t_av)
    w = b.window('p7-agentview', 90, 180, 1060, 660, t0 + .15, url='code.claude.com/docs/en/agent-view', ry=9, rx=3, view=(640, 430, 1.0))
    w.focus(t_dib - .2, 'Agent view, opened with', z=1.6, dx=120)
    w.rbox(t_ag - .3, 549, 426, 132, 24)
    w.cam(t_nunj - .2, 628, 735, 1.55, d=.9)
    w.rbox(t_jalan - .15, 373, 702, 512, 22)
    w.rbox(t_nunggu - .15, 373, 670, 512, 22)
    w.rbox(t_sel - .15, 373, 735, 512, 32)
    b.srcpill('code.claude.com/docs · agent view', 110, 884, t0 + .7)
    X = 1230
    b.raw(f'<div class="abs x" id="w7cmd" style="left:{X}px;top:220px;padding:20px 28px;border-radius:20px;background:#0c0c0d;'
          f'border:1.5px solid rgba(255,170,70,.85);box-shadow:0 0 34px rgba(255,153,28,.3);font:400 34px Mono;color:#fff;white-space:nowrap">'
          f'<span style="color:#FF991C">$</span> <span id="w7ct"></span></div>')
    b.js(f"IN('#w7cmd', {b.L(t_cmd - .3)}, {{x:30, y:0}});")
    b.type('#w7ct', t_cmd, 'claude agents', 16)
    for k, (lab, ic, tt, cls) in enumerate([('Lagi jalan', 'pulse', t_jalan, ''), ('Nunggu kamu', 'bell', t_nunggu, 'on'),
                                            ('Udah selesai', 'check', t_sel, '')]):
        b.chip(lab, X, 400 + k * 110, t=tt - .15, ic=ic, cls=cls, i=f'w7s{k}', o={'x': 30, 'y': 0})
    b.css.append('#w7s0,#w7s1,#w7s2{min-width:360px}')
    b.build()


# ═══════════════════════════ g7-fork: /fork cabang + salinan kode; sesi saling kirim pesan ═══════════════════════════
def g7_fork():
    t0, t1 = T('g7-fork')
    b = G('g7-fork', t0, t1)
    A = 1170.4
    t_ada, t_fork, t_bik, t_cab, t_sal, t_kode = at('Ada juga', A), at('fork', 1171.3), at('bikin cabang', 1171.8), at('cabang', 1172), at('salinan', 1173.2), at('kodenya', 1173.6)
    t_jadi, t_dua, t_numpuk = at('Jadi dua', 1174.5), at('dua sesi', 1174.8), at('numpuk', 1175.8)
    t_sek, t_saling, t_kirim, t_pesan = at('Sekarang sesi-sesi', 1176.5), at('saling kirim', 1178.8), at('kirim pesan', 1179.1), at('pesan', 1179.4)
    t_ubah, t_ses, t_butuh, t_lain = at('ngubah', 1180.4), at('sesuatu', 1180.8), at('dibutuhkan', 1181.5), at('sesi lain', 1182)
    h1 = b.head('[/fork]: cabang percakapan + salinan kode', t_ada - .1, y=52, size=50, t_title=t_ada, hl=t_fork - .1)
    sess = lambda k, x, lab, sub, code_lbl: (
        f'<div class="abs x" id="g7s{k}" style="left:{x}px;top:280px;width:520px;height:400px">'
        f'<div class="gl solid" id="g7sc{k}" style="inset:0;padding:30px 34px">'
        f'<div class="row" style="gap:16px">{claude(64, 12)}<div><div style="font:600 32px Unbounded;letter-spacing:-.02em">{lab}</div>'
        f'<div style="font:400 20px Inter;color:rgba(255,255,255,.6);margin-top:4px">{sub}</div></div></div>'
        f'<div style="margin-top:28px">{bars_html(3, f"g7b{k}x", h=24, gap=12)}</div>'
        f'<div class="row" id="g7kd{k}" style="gap:14px;margin-top:20px;padding:14px 18px;border-radius:18px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.12)">'
        f'<span class="tile" id="g7kt{k}" style="width:56px;height:56px;border-radius:16px">{icon("folder", 28)}</span>'
        f'<span style="font:700 24px Inter">{code_lbl}</span></div>'
        f'<div class="abs" id="g7ch{k}" style="right:24px;top:24px;padding:6px 14px;border-radius:999px;background:#FF991C;color:#0A0A0A;font:700 16px Inter;letter-spacing:.1em">DIUBAH</div>'
        f'</div></div>')
    b.raw(sess(0, 220, 'Sesi utama', 'percakapan asli', 'Kode sesi utama') + sess(1, 1180, 'Cabang', 'hasil /fork', 'Salinan kode sendiri'))
    b.css.append('.p7bar{border-radius:10px;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.10)}.p7bar.me{background:rgba(255,255,255,.18)}')
    b.js(f"IN3('#g7s0', {b.L(t_ada - .1)}, {{ry:-24, rx:8, z:-240, y:40}}); tl.set('#g7ch0,#g7ch1', {{autoAlpha:0}}, 0);"
         f"tl.set('#g7kd1', {{autoAlpha:0}}, 0);")
    # cabang (kabel melengkung atas)
    b.wires.append('<path id="g7br" class="x" d="M740 360 C900 360 960 250 1060 250 C1120 250 1140 330 1180 360"/>')
    b.raw('<div class="pulse" id="g7bp"></div>')
    b.js(f"DRAW('#g7br', {b.L(t_bik - .1)}, .5); TRAVEL('#g7bp', '#g7br', {b.L(t_cab)}, .6);"
         f"IN3('#g7s1', {b.L(t_cab + .1)}, {{ry:24, rx:8, z:-240, y:40}});"
         f"IN('#g7kd1', {b.L(t_sal - .1)}, {{y:14}}); ON('#g7kt1', {b.L(t_kode)}); PULSE('#g7kd1', {b.L(t_kode)}, 1.05);")
    b.chip('Dua sesi gak saling numpuk kerjaan', 620, 740, t=t_numpuk - .6, ic='check', cls='on', i='g7nm', out=t_sek - .2, a='POP')
    # fase 2: saling kirim pesan
    b.out(f'#{h1}', t_sek - .3)
    b.head('Sesi bisa [saling kirim pesan]', t_sek - .1, y=52, size=52, t_title=t_sek, hl=t_saling)
    b.wires.append('<path id="g7mw" class="dim dash x" d="M740 600 L1180 600"/>')
    b.raw(f'<div class="abs x" id="g7env" style="left:-34px;top:-34px;width:68px;height:68px;border-radius:20px;display:flex;align-items:center;justify-content:center;'
          f'background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);color:#0A0A0A;box-shadow:0 0 30px rgba(255,153,28,.7)">{icon("mail", 34, 2.2)}</div>')
    b.js(f"FADE('#g7mw', {b.L(t_saling - .3)}, .4);")
    b.js(f"tl.set('#g7env', {{autoAlpha:0}}, 0);")
    for tt, d in ((t_kirim - .1, .9), (t_butuh - .1, .9)):
        b.js(f"TRAVEL('#g7env', '#g7mw', {b.L(tt)}, {d});")
    b.js(f"POP('#g7ch0', {b.L(t_ubah - .1)}, {{from:.5}}); ON('#g7sc0', {b.L(t_ubah)});"
         f"ON('#g7sc1', {b.L(t_lain - .2)}); PULSE('#g7s1', {b.L(t_lain - .2)}, 1.04);")
    ilab(b, 'ILUSTRASI', 222, 700, t0 + .5)
    b.build()


ALL = [a7_manajer, w7_gabung, g7_folder, a7_github, g7_ulang, w7_ttl, a7_jauh, g7_biaya, a7_nganggur,
       w7_mod, g7_modcache, g7_serah, a7_nanya, g7_banding, g7_bg, w7_agentview, g7_fork]
