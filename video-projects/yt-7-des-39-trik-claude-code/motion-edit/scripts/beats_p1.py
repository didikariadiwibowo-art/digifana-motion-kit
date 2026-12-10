#!/usr/bin/env python3
"""Agen 1 — pembuka + trik 1 (auto mode) + trik 2 (effort). Rentang 0 → k03 (151,0).
a1-hook, g1-lama, g1-cc, g1-39, g1-level, a1-gampang | g1-izin, g1-alur, g1-shift, w1-89, a1-celah | g1-effort, w1-effort.
Semua waktu absolut dari at(). Gaya ikut beats_p0 / _acuan15nov (pola Nate Herk, brand DIGIFANA)."""
import math

import kit
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

SHADE_R = 'linear-gradient(90deg,rgba(6,6,6,0) 0%,rgba(6,6,6,0) 66%,rgba(6,6,6,.4) 76%,rgba(6,6,6,.82) 100%)'
SHADE_LR = ('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.3) 25%,rgba(6,6,6,0) 36%,rgba(6,6,6,0) 66%,'
            'rgba(6,6,6,.4) 76%,rgba(6,6,6,.82) 100%)')
CARD3 = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}          # kartu kaca sisi kanan (muka)
CARD3L = {'ry': -26, 'rx': 6, 'z': -200, 'y': 30}        # kartu kaca sisi kiri (muka)


def eyb_c(b, text, y, t, i=None):
    """pil eyebrow (titik amber) di tengah layar"""
    i = i or b.nid('eb')
    b.raw(f'<div class="abs x" id="{i}" style="left:0;top:{y}px;width:1920px;display:flex;justify-content:center">'
          f'<span class="eyb" style="position:relative"><i></i>{esc(text)}</span></div>')
    b.js(f"IN('#{i}', {b.L(t)}, {{y:14}});")
    return i


def row_card(ic, title, sub=None, tile_cls='', tid=None, size=30):
    """isi kartu: tile ikon + judul (+ sub)"""
    tid = f' id="{tid}"' if tid else ''
    s = f'<div style="font:400 22px/1.35 Inter;color:rgba(255,255,255,.62);margin-top:4px">{sub}</div>' if sub else ''
    return (f'<div class="row" style="gap:20px;height:100%"><span class="tile {tile_cls}"{tid} style="width:72px;height:72px;border-radius:21px;flex:none">'
            f'{icon(ic, 38)}</span><div><div style="font:700 {size}px/1.2 Inter">{title}</div>{s}</div></div>')


# ═══════════════════════════ a1-hook (muka) ═══════════════════════════
def a1_hook():
    """Muka. Kiri: chip 'Claude Code · tiap hari' → kata kinetik 'Masalahnya bukan di Claude Code kamu'.
    Kanan: kartu kaca HASILNYA — 'kadang bagus' ✓ lalu 'kadang ngaco' ✗."""
    t0, t1 = T('a1-hook')
    f = Face('a1-hook', t0, t1)
    f.shade(SHADE_LR, t=t0 + 0.05)
    t_cc, t_has, t_bag, t_ngaco = at('cloud code', 1), at('hasilnya', 2.5), at('bagus', 3.3), at('ngaco', 3.8)
    t_bisa, t_mas = at('Bisa jadi', 4), at('masalahnya', 4.6)
    inner = f'{kit.claude(52, 10)}<span>Claude Code · tiap hari</span>'
    f.el(inner, 64, 300, cls='chip', t=t_cc - 0.1, o={'y': 20}, i='a1hc', style='padding-left:11px')
    f.to('#a1hc', t_bisa, {'opacity': 0.4}, 0.4)
    card = (f'<div class="k">HASILNYA</div>'
            f'<div class="row" id="a1hr1" style="gap:18px;margin-top:18px"><span class="tile" id="a1ht1" style="width:64px;height:64px;border-radius:18px">{icon("check", 34)}</span>'
            f'<div class="h" style="font-size:32px">Kadang bagus</div></div>'
            f'<div class="row" id="a1hr2" style="gap:18px;margin-top:16px"><span class="tile" id="a1ht2" style="width:64px;height:64px;border-radius:18px">{icon("x", 34)}</span>'
            f'<div class="h" style="font-size:32px">Kadang ngaco</div></div>')
    f.glass(1420, 330, 440, None, card, t=t_has - 0.2, cls='dark pad', o=CARD3, i='a1hk')
    f.js(f"IN('#a1hr1', {f.L(t_bag - 0.15)}, {{x:20, y:0, blur:6}}); ON('#a1ht1', {f.L(t_bag - 0.05)}); PULSE('#a1ht1', {f.L(t_bag - 0.05)}, 1.12);"
         f"IN('#a1hr2', {f.L(t_ngaco - 0.15)}, {{x:20, y:0, blur:6}}); OFF('#a1ht1', {f.L(t_ngaco - 0.05)}); TO('#a1hr1', {f.L(t_ngaco - 0.05)}, {{opacity:.45}}, .3);"
         f"ON('#a1ht2', {f.L(t_ngaco - 0.05)}, 'bad'); PULSE('#a1ht2', {f.L(t_ngaco - 0.05)}, 1.12);")
    ts = [t_mas - 0.12 + k * 0.12 for k in range(6)]
    f.kw([('Masalahnya', 0), ('bukan', 1), ('di', 0), ('Claude', 0), ('Code', 0), ('kamu', 0)], 64, 410, ts, w=500, size=52)
    f.build()


# ═══════════════════════════ g1-lama ═══════════════════════════
def g1_lama():
    """Kartu 'saran lama' (buat model versi sebelumnya) meredup → kartu 'sekarang': model ganti + fitur nambah (chip fitur nyembul)."""
    t0, t1 = T('g1-lama')
    b = G('g1-lama', t0, t1)
    b.fade_in = 0.5
    t_bany, t_saran, t_lama = at('Banyak setup', 6), at('saran', 8.5), at('lama', 9.1)
    t_ditulis, t_model = at('ditulis', 9.6), at('model', 10.3)
    t_padahal, t_ganti, t_fitur, t_bany2 = at('Padahal', 11.8), at('ganti', 13), at('fiturnya', 13.8), at('banyak', 14.8)
    b.head('Setup kamu masih pakai [saran lama]?', t_bany - 0.05, eyebrow='Masalahnya', y=56, size=54, t_title=t_bany + 0.4, hl=t_lama - 0.1)
    old = (f'<div class="k" style="color:rgba(255,255,255,.55)">SARAN LAMA</div>'
           f'<div class="row" style="gap:22px;margin-top:26px"><span class="tile" style="width:96px;height:96px;border-radius:28px;flex:none">{icon("file", 50)}</span>'
           f'<div style="font:700 40px/1.2 Inter">Instruksi &amp; setup<br>yang udah lama</div></div>'
           f'<div id="g1lo" style="margin-top:34px;padding-top:26px;border-top:1.5px solid rgba(255,255,255,.1);font:400 31px/1.4 Inter;color:rgba(255,255,255,.7)">'
           f'Ditulis buat <b style="color:#fff">model AI versi sebelumnya</b></div>')
    b.glass(170, 330, 640, None, old, t=t_saran - 0.2, cls='solid pad', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40}, i='g1lc', style='padding:36px 40px')
    b.js(f"IN('#g1lo', {b.L(t_ditulis - 0.1)}, {{y:16, blur:6}});")
    b.lit('#g1lc', t_padahal - 0.1, 'dim')
    b.to('#g1lc', t_padahal - 0.1, {'opacity': 0.5}, 0.4)
    # panah tengah
    b.wire('M830 540 C930 540 990 540 1090 540', t_padahal, cls='dim dash')
    b.raw('<div class="pulse" id="g1lp"></div><svg class="abs" style="left:0;top:0;width:1920px;height:1080px;overflow:visible" viewBox="0 0 1920 1080">'
          '<path id="g1lw" d="M830 540 L1090 540" fill="none" stroke="none"/></svg>')
    b.js(f"TRAVEL('#g1lp', '#g1lw', {b.L(t_padahal + 0.2)}, .7);")
    feats = ['auto mode', '/goal', '/ship', 'artifact']
    chips = ''.join(f'<span class="chip sm g1lf" id="g1lf{k}" style="position:relative;padding:0 20px">{esc(s)}</span>' for k, s in enumerate(feats))
    new = (f'<div class="k">SEKARANG</div>'
           f'<div class="row" style="gap:22px;margin-top:26px"><span class="tile" id="g1lt1" style="width:96px;height:96px;border-radius:28px;flex:none">{icon("refresh", 50)}</span>'
           f'<div style="font:700 40px/1.2 Inter">Modelnya<br>udah ganti</div></div>'
           f'<div id="g1lf" style="margin-top:30px;padding-top:24px;border-top:1.5px solid rgba(255,255,255,.1)">'
           f'<div style="font:400 31px/1.4 Inter;color:rgba(255,255,255,.7)">Fiturnya <b style="color:#fff">udah nambah banyak</b></div>'
           f'<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:16px">{chips}</div></div>')
    b.glass(1110, 330, 640, None, new, t=t_padahal + 0.3, cls='solid pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='g1ln', style='padding:36px 40px')
    b.js(f"ON('#g1ln', {b.L(t_ganti - 0.1)}); ON('#g1lt1', {b.L(t_ganti - 0.1)}); PULSE('#g1lt1', {b.L(t_ganti - 0.1)}, 1.12);"
         f"IN('#g1lf', {b.L(t_fitur - 0.15)}, {{y:16, blur:6}}); POP('.g1lf', {b.L(t_fitur + 0.1)}, {{from:.5, st:.1}});")
    b.build()


# ═══════════════════════════ g1-cc ═══════════════════════════
def g1_cc():
    """Hub: Claude Code (logo Claude asli) di tengah → baca folder · bikin & edit file · jalanin perintah."""
    t0, t1 = T('g1-cc')
    b = G('g1-cc', t0, t1)
    t_buat, t_cl, t_komp = at('Buat yang baru', 15), at('cloud', 16.9), at('komputer', 18)
    t_baca, t_bikin, t_edit, t_jal = at('baca', 19.1), at('bikin', 20.1), at('ngedit', 20.8), at('jalanin', 21.8)
    b.head('Claude yang kerja langsung [di komputer kamu]', t_buat, eyebrow='Claude Code itu…', y=56, size=54, t_title=t_cl - 0.1, hl=t_komp - 0.05)
    sats = [dict(icon='folder', label='Baca folder', t=t_baca - 0.3, ang=195, on=t_baca + 0.1, pulse=t_baca),
            dict(icon='pen', label='Bikin &amp; edit file', t=t_bikin - 0.3, ang=345, on=t_edit, pulse=t_edit - 0.1),
            dict(icon='term', label='Jalanin perintah sendiri', t=t_jal - 0.3, ang=90, on=t_jal + 0.1, pulse=t_jal)]
    b.hub({'html': f'{kit.claude(110, 22)}<div style="font:700 28px Unbounded;margin-top:2px">Claude Code</div>', 't': t_cl - 0.2},
          sats, cx=960, cy=500, rx=600, ry=255, csize=300, ssize=128, lbl=30)
    b.build()


# ═══════════════════════════ g1-39 ═══════════════════════════
LEVELS = [(1, 10), (11, 18), (19, 29), (30, 39)]


def g1_39():
    """Angka 39 menghitung → rel 39 ruas dikelompokkan 4 level (sama kayak rel kartu trik) → chip 'bisa dipakai hari ini'."""
    t0, t1 = T('g1-39')
    b = G('g1-39', t0, t1)
    t_vid, t_39, t_trik, t_baru = at('Di video ini', 23), at('39', 25), at('trik', 25.5), at('terbaru', 26.3)
    t_4, t_lv, t_pakai, t_hari = at('4', 28), at('level', 28.3), at('pakai', 29.6), at('hari', 30)
    eyb_c(b, 'Di video ini', 80, t_vid)
    b.raw('<div class="abs x" id="g1n" style="left:0;top:150px;width:1920px;text-align:center;font:700 300px/1 Unbounded;letter-spacing:-.05em">'
          '<span class="goldtxt" id="g1nn">0</span></div>')
    b.js(f"IN('#g1n', {b.L(t_39 - 0.45)}, {{y:40, s:.8, blur:20, d:.55}});")
    b.count('#g1nn', t_39 - 0.4, 0, 39, 0.8, 'int')
    sfx(b, t_39 - 0.3, 'impact-bass.mp3', -8)
    b.raw(f'<div class="abs x" id="g1nt" style="left:0;top:476px;width:1920px;text-align:center;font:700 54px/1.1 Unbounded;letter-spacing:-.03em">'
          f'<span class="chrome">trik Claude Code</span> <span class="hlw" id="g1nh"><i></i><b>terbaru</b></span></div>')
    b.js(f"IN('#g1nt', {b.L(t_trik - 0.1)}, {{y:24, blur:10}}); HLW('#g1nh', {b.L(t_baru - 0.05)});")
    # rel 39 ruas per level
    grp = ''
    for lv, (a, z) in enumerate(LEVELS, 1):
        ticks = ''.join('<i></i>' for _ in range(a, z + 1))
        grp += f'<div class="grp" id="g1g{lv}"><div class="lb">Level {lv}</div><div class="ticks">{ticks}</div></div>'
    b.raw(f'<div class="g1rail x" id="g1r" style="left:0;top:636px;width:1920px">{grp}</div>')
    b.css.append('.g1rail{position:absolute;display:flex;justify-content:center;gap:26px;align-items:flex-end}'
                 '.g1rail .grp{display:flex;flex-direction:column;gap:12px}'
                 '.g1rail .lb{font:700 24px Mono;letter-spacing:.16em;color:var(--am);text-transform:uppercase}'
                 '.g1rail .ticks{display:flex;gap:5px}'
                 '.g1rail .ticks i{display:block;width:34px;height:34px;border-radius:6px;background:rgba(255,153,28,.30);border:1px solid rgba(255,153,28,.5)}')
    b.js(f"gsap.set('#g1r', {{autoAlpha:1}}); IN('#g1r .grp', {b.L(t_4 - 0.1)}, {{y:20, blur:6, d:.4, st:.12}});")
    b.js(f"tl.fromTo('#g1r .ticks i', {{scaleY:.2, autoAlpha:0}}, {{scaleY:1, autoAlpha:1, duration:.25, stagger:.012, ease:'power2.out', immediateRender:false}}, F({b.L(t_4 - 0.05)}));"
         f"gsap.set('#g1r .ticks i', {{autoAlpha:0}});")
    b.raw(f'<div class="abs x" id="g1hi" style="left:0;top:790px;width:1920px;display:flex;justify-content:center">'
          f'<span class="chip on" style="position:relative"><span class="ci">{icon("check", 28, 2)}</span><span>Bisa kamu pakai hari ini juga</span></span></div>')
    b.js(f"IN('#g1hi', {b.L(t_pakai - 0.15)}, {{y:20, blur:8}});")
    b.build()


# ═══════════════════════════ g1-level ═══════════════════════════
def g1_level():
    """Pola 6: tangga 4 lapis isometrik, tiap level nyala pas disebut. Level 4 + chip 'kayak cara kerja tim Anthropic'."""
    t0, t1 = T('g1-level')
    b = G('g1-level', t0, t1)
    t_l1, t_rap = at('level pertama', 30.9), at('rapikan', 32)
    t_l2, t_ngom = at('level kedua', 34.5), at('ngomong', 36.5)
    t_l3, t_kar = at('level ketiga', 37.6), at('karyawan', 39.7)
    t_l4, t_bany = at('level keempat', 40.7), at('banyak', 42.6)
    t_pers, t_antr = at('persis', 44.2), at('antropik', 45.8)
    eyb_c(b, '39 trik · 4 level', 70, t0 + 0.2)
    layers = [dict(name='Rapikan setup', icon='wrench', t=t_l1 - 0.1, sub='trik 1–10'),
              dict(name='Cara ngomong', icon='chat', t=t_l2 - 0.1, sub='ke Claude · trik 11–18'),
              dict(name='Karyawan baru', icon='user', t=t_l3 - 0.1, sub='perlakukan Claude kayak karyawan baru · trik 19–29'),
              dict(name='Banyak Claude', icon='layers', t=t_l4 - 0.1, sub='jalanin sekaligus · trik 30–39')]
    sid = b.iso(layers, cx=640, cy=600, size=330, gapz=82, lx=1120, lstep=128)

    def lv_on(k, t):          # versi pelan iso_on: angkat dikit biar gak keluar frame
        b.js(f"ON('#{sid}L{k}', {b.L(t)}); tl.to('#{sid}L{k}', {{x:-50, y:50, z:36, duration:.55, ease:'back.out(1.4)'}}, F({b.L(t)}));"
             f"ON('#{sid}T{k}', {b.L(t)}, 'labon'); PULSE('#{sid}T{k}', {b.L(t)});")
        for i in range(4):
            if i != k:
                b.js(f"tl.to('#{sid}L{i}, #{sid}T{i}', {{opacity:.35, duration:.4}}, F({b.L(t)}));")
    for k, tt in enumerate((t_rap, t_ngom, t_kar, t_bany)):
        if k:
            b.iso_back(sid, k - 1, tt - 0.1)
        lv_on(k, tt - 0.1)
    tc = t_pers - 0.1
    b.el(f'<span class="ci">{icon("users", 28, 2)}</span><span>Persis cara kerja tim Anthropic</span>', 1120, 196, cls='chip', t=tc, o={'y': 20}, i='g1lvA')
    b.lit('#g1lvA', t_antr - 0.1)
    b.pulse('#g1lvA', t_antr - 0.1, 1.06)
    b.build()


# ═══════════════════════════ a1-gampang (muka) ═══════════════════════════
def a1_gampang():
    """Muka. Kiri: 'Kedengarannya ribet?' → kartu 'saya pakai tiap hari buat automation'. Kanan: kartu 'Level 2: cara paling gampang'."""
    t0, t1 = T('a1-gampang')
    f = Face('a1-gampang', t0, t1)
    f.shade(SHADE_LR, t=t0 + 0.05)
    t_ribet, t_lv2, t_cara, t_pal, t_mas = at('ribet', 50.5), at('level kedua', 51.2), at('cara', 53), at('paling', 53.4), at('masangnya', 54.3)
    t_nah, t_seb, t_pakai, t_auto, t_hari = at('nah', 55), at('sebagian', 55.3), at('pakai', 57), at('automation', 58.4), at('setiap hari', 59)
    f.kw([('Kedengarannya', 0), ('ribet?', 1)], 64, 330, [t_ribet - 0.75, t_ribet - 0.1], w=500, size=49, out=t_nah - 0.1)
    card = (f'<div class="row" style="gap:18px"><span class="tile on" style="width:64px;height:64px;border-radius:18px;font:700 26px Unbounded">2</span>'
            f'<div class="k">DI LEVEL 2</div></div>'
            f'<div class="h" style="font-size:33px;margin-top:18px;line-height:1.25">Saya kasih cara <span class="hlw" id="a1gh"><i></i><b>paling gampang</b></span> buat masangnya</div>')
    f.glass(1420, 330, 440, None, card, t=t_lv2 - 0.15, cls='dark pad', o=CARD3, i='a1gk')
    f.js(f"HLW('#a1gh', {f.L(t_pal - 0.05)});")
    me = (f'<div class="k">SAYA SENDIRI</div>'
          f'<div class="h" style="font-size:30px;margin-top:12px;line-height:1.28">Sebagian besar trik ini saya pakai <span class="am">tiap hari</span></div>'
          f'<div class="row" id="a1gc" style="gap:14px;margin-top:18px"><span class="tile on" style="width:56px;height:56px;border-radius:16px">{icon("zap", 30)}</span>'
          f'<div style="font:700 26px Inter">buat kerjaan automation</div></div>')
    f.glass(64, 300, 470, None, me, t=t_seb - 0.1, cls='dark pad', o=CARD3L, i='a1gm')
    f.js(f"IN('#a1gc', {f.L(t_auto - 0.2)}, {{x:-16, y:0, blur:6}}); ON('#a1gm', {f.L(t_hari - 0.1)}); TO('#a1gk', {f.L(t_seb - 0.1)}, {{opacity:.5}}, .4);")
    f.build()


# ═══════════════════════════ g1-izin ═══════════════════════════
def g1_izin():
    """Dulu: permintaan izin numpuk, kursor klik Allow terus-terusan + hitungan klik. ILUSTRASI."""
    t0, t1 = T('g1-izin')
    b = G('g1-izin', t0, t1)
    t_jal, t_per, t_izin = at('jalan', 70.6), at('perintah', 71), at('izin', 72.1)
    t_jadi, t_klik, t_allow, t_terus = at('jadi kamu', 73.2), at('klik', 73.9), at('allow', 74.3), at('terus-terusan', 74.7)
    eyb_c(b, 'Dulu, sebelum auto mode', 70, t0 + 0.1)
    b.ilus('ILUSTRASI', t=t0 + 0.4)
    cmds = ['npm run build', 'git status', 'rm -rf dist']
    tck = [t_jadi + 0.1, t_klik + 0.1, t_allow + 0.15]          # detik klik Allow
    tin = [t_per - 0.2, tck[0] + 0.22, tck[1] + 0.2]           # kartu baru muncul habis klik sebelumnya
    X0, Y0 = 250, 400
    for k, (c, ti) in enumerate(zip(cmds, tin)):
        inner = (f'<div class="row" style="gap:14px"><span class="tile" style="width:52px;height:52px;border-radius:15px">{icon("term", 28)}</span>'
                 f'<div style="font:400 24px Mono;color:#fff">Bash(<span class="am">{esc(c)}</span>)</div></div>'
                 f'<div style="font:700 28px/1.3 Inter;margin-top:16px">Claude mau jalanin perintah ini. <span id="g1q{k}" style="display:inline-block">Izinkan?</span></div>'
                 f'<div class="row" style="gap:14px;margin-top:20px"><span class="g1btn on" id="g1a{k}">Allow</span><span class="g1btn">Deny</span></div>')
        b.glass(X0, Y0, 760, 250, inner, t=ti, cls='solid pad', a='IN', o={'y': 60, 's': 0.94, 'blur': 6, 'd': 0.3}, i=f'g1p{k}',
                style='padding:26px 30px;background:linear-gradient(165deg,#1d1d1d,#121212 45%,#0f0f0f)')
        for j in range(k):          # kartu lama mundur ke belakang (tumpukan notifikasi)
            lv = k - j
            b.js(f"tl.to('#g1p{j}', {{y:{-40 * lv}, scale:{1 - 0.05 * lv:.2f}, opacity:{max(0.25, 0.6 - 0.2 * (lv - 1)):.2f}, duration:.3, ease:'power2.out'}}, F({b.L(ti)}));")
    b.pulse('#g1q0', t_izin, 1.15)
    b.css.append('.g1btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 30px;border-radius:14px;font:700 24px Inter;'
                 'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.16);color:rgba(255,255,255,.75)}'
                 '.g1btn.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 24px rgba(255,153,28,.45)}')
    # kursor klik Allow di kartu paling depan
    ax, ay = X0 + 30 + 62, Y0 + 26 + 52 + 16 + 36 + 20 + 26
    c = b.cursor(1000, 760, t_jadi - 0.35)
    b.move(c, t_jadi - 0.3, ax, ay, 0.35)
    for k, tc in enumerate(tck):
        if k:
            b.move(c, tc - 0.12, ax, ay, 0.1)
        b.click(c, tc, f'#g1a{k}')
    # hitungan klik kanan
    cnt = (f'<div class="k">KLIK ALLOW</div><div style="font:700 150px/1 Unbounded;letter-spacing:-.05em;margin-top:14px">'
           f'<span class="goldtxt">×<span id="g1cn">0</span></span></div>'
           f'<div class="p" id="g1ct" style="margin-top:12px">terus-terusan</div>')
    b.glass(1240, 330, 480, 350, cnt, t=t_jadi - 0.1, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 40}, i='g1cc', style='padding:34px 40px')
    for k, tc in enumerate(tck):
        b.count('#g1cn', tc + 0.05, k, k + 1, 0.1, 'int')
    b.lit('#g1cc', t_terus)
    b.build()


# ═══════════════════════════ g1-alur ═══════════════════════════
def g1_alur():
    """Alur auto mode: langkah Claude → (jelas aman → langsung jalan) / (lainnya → dicek model AI kedua → disetujui / diblokir)."""
    t0, t1 = T('g1-alur')
    b = G('g1-alur', t0, t1)
    t_am, t_jel, t_baca, t_lang = at('auto', 75.6), at('jelas', 76.8), at('baca', 78), at('langsung', 79.2)
    t_lain, t_dicek, t_model, t_kedua = at('langkah yang lain', 79.9), at('dicek', 80.7), at('model', 82.2), at('kedua', 82.8)
    t_aman2, t_setuju, t_risk, t_blok = at('aman', 84), at('disetujui', 84.2), at('berisiko', 85.8), at('blokir', 86.7)
    b.head('Cara kerja [auto mode]', t0 + 0.1, eyebrow='Trik 1', y=52, size=54, t_title=t_am - 0.15, hl=t_am + 0.25)
    # simpul awal
    b.raw(f'<div class="abs x" id="g1s" style="left:110px;top:470px;width:230px;text-align:center">'
          f'<span class="tile on" style="margin:0 auto;width:130px;height:130px;border-radius:36px">{icon("bot", 66)}</span>'
          f'<div style="font:700 26px/1.25 Inter;margin-top:14px">Tiap langkah<br>Claude</div></div>')
    b.js(f"POP('#g1s', {b.L(t_am)}, {{from:.6}});")

    def node(i, x, y, w, ic, title, sub, t, cls='dark'):
        b.glass(x, y, w, 116, row_card(ic, title, sub, tid=f'{i}t', size=29), t=t, cls=cls, o={'ry': -20, 'rx': 6, 'z': -180, 'x': 30, 'y': 0},
                style='padding:0 24px', i=i)
    node('g1nA', 520, 268, 470, 'file', 'Jelas aman', None, t_jel - 0.15)
    b.el('kayak baca file', 645, 352, cls='abs', t=t_baca - 0.1, o={'y': 10, 'blur': 6}, i='g1nAs',
         style='font:400 22px Inter;color:rgba(255,255,255,.62)')
    node('g1nB', 1150, 268, 440, 'check', 'Langsung jalan', None, t_lang - 0.2)
    node('g1nC', 520, 640, 530, 'shield', 'Langkah lainnya', 'dicek dulu sama model AI kedua', t_lain - 0.15)
    node('g1nD', 1190, 560, 440, 'check', 'Aman → disetujui', None, t_setuju - 0.2)
    node('g1nE', 1190, 730, 440, 'ban', 'Berisiko → diblokir', None, t_risk - 0.15)
    # garis
    wires = [('g1w1', 'M345 535 C440 535 430 326 520 326', t_jel - 0.3), ('g1w2', 'M990 326 L1150 326', t_lang - 0.35),
             ('g1w3', 'M345 600 C440 600 430 698 520 698', t_lain - 0.3), ('g1w4', 'M1050 698 C1120 698 1120 618 1190 618', t_setuju - 0.35),
             ('g1w5', 'M1050 698 C1120 698 1120 788 1190 788', t_risk - 0.3)]
    for i, d, t in wires:
        b.wires.append(f'<path id="{i}" class="x" d="{d}"/>')
        b.js(f"DRAW('#{i}', {b.L(t)}, .4);")
        b.raw(f'<div class="pulse" id="{i}p"></div>')
        b.js(f"TRAVEL('#{i}p', '#{i}', {b.L(t + 0.3)}, .6);")
    b.js(f"ON('#g1nB', {b.L(t_lang)}); ON('#g1nBt', {b.L(t_lang)}); PULSE('#g1nB', {b.L(t_lang)}, 1.05);"
         f"ON('#g1nCt', {b.L(t_model)}); PULSE('#g1nCt', {b.L(t_kedua)}, 1.12);"
         f"ON('#g1nD', {b.L(t_setuju)}); ON('#g1nDt', {b.L(t_setuju)}); PULSE('#g1nD', {b.L(t_setuju)}, 1.05);"
         f"ON('#g1nE', {b.L(t_risk + 0.1)}, 'bad'); ON('#g1nEt', {b.L(t_risk + 0.1)}, 'bad'); PULSE('#g1nE', {b.L(t_blok - 0.3)}, 1.05);"
         f"TO('#g1nB', {b.L(t_lain - 0.1)}, {{opacity:.5}}, .4);")
    b.build()


# ═══════════════════════════ g1-shift ═══════════════════════════
def g1_shift():
    """Kiri: auto mode = mode bawaan di paket berbayar (Pro · Max · Ultra · Team, sumber blog). Kanan: tombol Shift + Tab ditekan beberapa kali → auto mode."""
    t0, t1 = T('g1-shift')
    b = G('g1-shift', t0, t1)
    t_pak, t_bayar, t_auto, t_baw = at('paket', 87.4), at('berbayar', 87.6), at('auto mode', 88.3), at('bawaan', 90)
    t_kal, t_belum, t_tekan, t_shift, t_bebe, t_kali = at('Kalau di', 90.6), at('belum', 91.8), at('tekan', 92.5), at('shift-nya', 92.8), at('beberapa', 93.1), at('kali', 93.5)
    t_ket, t_auto2 = at('ketemu', 94.3), at('auto', 94.8)
    b.head('Auto mode sekarang jadi [mode bawaan]', t0 + 0.1, eyebrow='Paket berbayar', y=52, size=54, t_title=t_auto - 0.1, hl=t_baw - 0.05)
    plans = ''.join(f'<span class="chip sm g1pl" style="position:relative;padding:0 22px">{p}</span>' for p in ('Pro', 'Max', 'Ultra', 'Team'))
    left = (f'<div class="k">PAKET BERBAYAR</div><div id="g1plr" style="display:flex;gap:12px;margin-top:18px">{plans}</div>'
            f'<div class="row" style="gap:22px;margin-top:40px;padding-top:30px;border-top:1.5px solid rgba(255,255,255,.1)">'
            f'<span class="tile" id="g1sht" style="width:96px;height:96px;border-radius:28px;flex:none">{icon("shield", 50)}</span>'
            f'<div><div style="font:700 36px/1.2 Inter">Auto mode</div><div style="font:400 25px Inter;color:rgba(255,255,255,.66);margin-top:6px">nyala dari awal sesi</div></div></div>')
    b.glass(150, 300, 680, None, left, t=t_pak - 0.15, cls='solid pad', o={'ry': 22, 'rx': 6, 'z': -220, 'y': 40}, i='g1shl', style='padding:36px 40px')
    b.js(f"POP('.g1pl', {b.L(t_bayar)}, {{from:.6, st:.1}}); ON('#g1shl', {b.L(t_baw - 0.05)}); ON('#g1sht', {b.L(t_baw - 0.05)}); PULSE('#g1sht', {b.L(t_baw)}, 1.12);")
    b.srcpill('claude.com/blog · Agu 2026', 170, 740, t_pak + 0.4)
    # kanan: tombol
    b.el('<i></i>BELUM AKTIF?', 1000, 290, cls='eyb', t=t_belum - 0.2, o={'y': 14})
    keys = (f'<div class="g1key" id="g1k1" style="width:300px"><span>⇧</span> Shift</div>'
            f'<div style="font:700 60px Unbounded;color:rgba(255,255,255,.5)">+</div>'
            f'<div class="g1key" id="g1k2" style="width:230px"><span>⇥</span> Tab</div>')
    b.raw(f'<div class="abs p3 x" id="g1keys" style="left:1000px;top:380px;width:760px;height:160px;display:flex;align-items:center;gap:26px;'
          f'transform:rotateX(26deg)">{keys}</div>')
    b.css.append('.g1key{height:150px;border-radius:30px;display:flex;align-items:center;justify-content:center;gap:16px;font:700 44px Inter;color:#fff;'
                 'background:linear-gradient(180deg,#2a2a2a,#141414);border:1.5px solid rgba(255,255,255,.16);'
                 'box-shadow:0 14px 0 #050505,0 18px 40px rgba(0,0,0,.7),inset 0 2px 0 rgba(255,255,255,.14)}'
                 '.g1key span{font-size:40px;color:var(--am)}'
                 '.g1mode{position:absolute;display:flex;align-items:center;gap:14px;height:88px;padding:0 36px;border-radius:24px;font:400 34px Mono;'
                 'background:#0d0d0e;border:1.5px solid rgba(255,255,255,.14);color:rgba(255,255,255,.5);white-space:nowrap}'
                 '.g1mode.on{color:#0A0A0A;background:#FF991C;border-color:#FFD08A;box-shadow:0 0 36px rgba(255,153,28,.55);font-weight:700}')
    b.js(f"IN3('#g1keys', {b.L(t_tekan - 0.25)}, {{ry:-20, rx:30, z:-200, y:40, toRx:26}});")
    presses = [t_shift, t_bebe + 0.1, t_kali, t_ket - 0.05]
    for tp in presses:
        b.js(f"tl.to('#g1k1, #g1k2', {{y:12, boxShadow:'0 2px 0 #050505,0 6px 16px rgba(0,0,0,.7),inset 0 2px 0 rgba(255,255,255,.14)', duration:.08, ease:'power2.in'}}, F({b.L(tp)}));"
             f"tl.to('#g1k1, #g1k2', {{y:0, boxShadow:'0 14px 0 #050505,0 18px 40px rgba(0,0,0,.7),inset 0 2px 0 rgba(255,255,255,.14)', duration:.16, ease:'power2.out'}}, F({b.L(tp + 0.1)}));")
    # baris mode: ganti tiap tekan, terakhir 'auto mode'
    b.el('mode lain…', 1000, 610, cls='g1mode', t=presses[0] + 0.05, a='FADE', i='g1m1')
    b.js(f"TO('#g1m1', {b.L(presses[1])}, {{opacity:0}}, .1);")
    b.el('mode lain…', 1000, 610, cls='g1mode', t=presses[1] + 0.05, a='FADE', i='g1m2')
    b.js(f"TO('#g1m2', {b.L(presses[2])}, {{opacity:0}}, .1);")
    b.el('mode lain…', 1000, 610, cls='g1mode', t=presses[2] + 0.05, a='FADE', i='g1m3')
    b.js(f"TO('#g1m3', {b.L(presses[3])}, {{opacity:0}}, .1);")
    b.el('⏵⏵ auto mode', 1000, 610, cls='g1mode on', t=presses[3] + 0.05, a='POP', o={'from': .7}, i='g1m4')
    b.el('tekan beberapa kali sampai ketemu', 1000, 722, cls='abs', t=t_bebe - 0.1, o={'y': 10, 'blur': 6}, i='g1sk',
         style='font:400 27px Inter;color:rgba(255,255,255,.62)')
    b.ilus('ILUSTRASI', t=t_tekan)
    b.build()


# ═══════════════════════════ w1-89 ═══════════════════════════
PCT = "v=>v.toFixed(1).replace('.',',')+'%'"


def w1_89():
    """Pola 5: plate ASLI blog auto mode (grafik 13,6% vs 89%) + stabilo pas diucap; kartu hitung kanan; lalu '±1 dari 10 lolos'."""
    t0, t1 = T('w1-89')
    b = G('w1-89', t0, t1)
    b.fade_in = 0.3
    t_uji, t_trop, t_auto, t_89, t_bahaya = at('uji', 95.6), at('tropik', 96.2), at('auto mode', 96.9), at('89%', 98.7), at('berbahaya', 100.5)
    t_orang, t_man, t_14 = at('Orang', 101.3), at('manual', 102), at('14%', 103.6)
    t_tapi, t_1, t_10, t_lolos = at('Tapi artinya', 104.8), at('1', 106.6), at('10', 107.3), at('lolos', 109)
    w = b.window('p1-auto89', 120, 140, 980, 690, t0 + 0.15, url='claude.com/blog/auto-mode-default-in-claude-code', ry=10, rx=3, light=True,
                 view=(640, 470, 1.0))
    w.cam(t_trop, 640, 560, 1.25, d=1.0)
    w.mark(t_uji + 0.6, '1,053 paid professional testers')
    w.focus(t_89 - 0.35, 'auto mode caught 89%', z=1.55, dy=-200, dx=-60)
    w.rbox(t_89 - 0.05, 732, 452, 66, 34, pad=6)                     # label grafik 89%
    w.mark(t_89 + 0.3, 'auto mode caught 89%')
    w.cam(t_orang - 0.2, 640, 560, 1.25, d=0.9)
    w.focus(t_14 - 0.5, 'human review caught just 13.6% of dangerous commands', z=1.5, dy=-150, dx=-80)
    w.rbox(t_14 - 0.05, 505, 576, 70, 34, pad=6)                     # label grafik 13.6%
    w.mark(t_14 + 0.25, 'human review caught just 13.6% of dangerous commands')
    w.top(t_tapi - 0.1, z=1.0, y=230)
    b.srcpill('claude.com/blog · uji 1.053 penguji', 140, 872, t0 + 0.8)
    # kartu hitung kanan
    c1 = (f'<div class="k">AUTO MODE</div><div style="font:700 112px/1 Unbounded;letter-spacing:-.05em;margin-top:12px"><span class="goldtxt" id="w1c1">0%</span></div>'
          f'<div class="p" style="margin-top:10px">perintah berbahaya <b>diblokir</b></div>')
    b.glass(1180, 190, 640, 300, c1, t=t_auto - 0.1, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 40}, i='w1k1', style='padding:30px 38px')
    b.count('#w1c1', t_89 - 0.6, 0, 89, 0.7, "v=>Math.round(v)+'%'")
    b.lit('#w1k1', t_89 - 0.05)
    c2 = (f'<div class="k" style="color:rgba(255,255,255,.6)">ORANG YANG NGECEK MANUAL</div><div style="font:700 112px/1 Unbounded;letter-spacing:-.05em;margin-top:12px">'
          f'<span class="chrome" id="w1c2">0,0%</span></div><div class="p" style="margin-top:10px">yang <b>ketangkep</b></div>')
    b.glass(1180, 520, 640, 300, c2, t=t_orang - 0.1, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 40}, i='w1k2', style='padding:30px 38px')
    b.count('#w1c2', t_14 - 0.6, 0, 13.6, 0.7, PCT)
    b.unlit('#w1k1', t_14 - 0.3)
    # fase 3: 1 dari 10 lolos
    b.js(f"OUT3('#w1k1, #w1k2', {b.L(t_tapi - 0.15)}, {{ry:-20, z:-200}});")
    dots = ''.join(f'<span class="w1d{" w1bad" if k == 9 else ""}" id="w1d{k}">{icon("shield" if k < 9 else "alert", 40)}</span>' for k in range(10))
    c3 = (f'<div class="k">ARTINYA</div>'
          f'<div style="font:700 44px/1.18 Unbounded;letter-spacing:-.03em;margin-top:14px">Sekitar <span class="am">1 dari 10</span><br>masih lolos</div>'
          f'<div class="w1g" style="margin-top:30px">{dots}</div>'
          f'<div id="w1l" style="margin-top:22px;font:400 24px Inter;color:rgba(255,255,255,.66)"><b style="color:#fff">9</b> diblokir · <b style="color:#FF8A80">1</b> lolos</div>')
    b.glass(1180, 220, 640, None, c3, t=t_tapi + 0.1, cls='solid pad', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 40}, i='w1k3', style='padding:34px 40px')
    b.css.append('.w1g{display:grid;grid-template-columns:repeat(5,92px);gap:14px}'
                 '.w1d{display:flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:24px;color:#0A0A0A;'
                 'background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);border:1.5px solid rgba(255,220,170,.9)}'
                 '.w1d.w1bad{color:#fff;background:radial-gradient(circle at 50% 25%,rgba(255,120,110,.55),rgba(200,40,30,.35) 70%);border-color:rgba(255,120,110,.8);'
                 'box-shadow:0 0 40px rgba(255,90,78,.55)}')
    b.js(f"POP('#w1k3 .w1d:not(.w1bad)', {b.L(t_1 - 0.3)}, {{from:.4, st:.06}}); POP('#w1d9', {b.L(t_10)}, {{from:.3}});"
         f"PULSE('#w1d9', {b.L(t_lolos - 0.15)}, 1.18); IN('#w1l', {b.L(t_lolos - 0.3)}, {{y:10, blur:6}});")
    b.build()


# ═══════════════════════════ a1-celah (muka) ═══════════════════════════
def a1_celah():
    """Muka. Kiri: chip 'Celahnya ditutup di level 3' → kotak perintah /auto-mode-setup diketik + 'biar dia belajar mana yang normal'."""
    t0, t1 = T('a1-celah')
    f = Face('a1-celah', t0, t1)
    f.shade(SHADE_LR, t=t0 + 0.05)
    t_celah, t_tutup, t_lv3 = at('celah', 110.1), at('tutup', 111), at('level ketiga', 111.4)
    t_terus, t_sering, t_kerja = at('Terus', 112), at('sering', 113.7), at('kerjaan biasa', 114.4)
    t_jal, t_slash, t_bel, t_norm = at('jalankan', 115.4), at('slash', 116), at('belajar', 117.6), at('normal', 118.6)
    gap = (f'<div class="k">CELAH 1 DARI 10</div><div class="row" style="gap:16px;margin-top:14px">'
           f'<span class="tile" id="a1ct" style="width:60px;height:60px;border-radius:17px">{icon("lock", 32)}</span>'
           f'<div class="h" style="font-size:27px;white-space:nowrap">Ditutup nanti di <span class="am">level 3</span></div></div>')
    f.glass(1420, 330, 450, None, gap, t=t_celah - 0.1, cls='dark pad', o=CARD3, i='a1cg')
    f.js(f"ON('#a1ct', {f.L(t_lv3)}); PULSE('#a1ct', {f.L(t_lv3)}, 1.12); TO('#a1cg', {f.L(t_terus)}, {{opacity:.45}}, .4);")
    blk = (f'<div class="k">SERING NGEBLOKIR KERJAAN BIASA?</div>'
           f'<div class="g1pr" style="margin-top:18px"><span class="am">&gt;</span> <span id="a1cty"></span><span class="g1cur"></span></div>'
           f'<div id="a1cs" class="p" style="margin-top:18px;font-size:25px">Biar dia belajar mana yang <b>normal buat kamu</b></div>')
    f.glass(64, 300, 480, None, blk, t=t_sering - 0.15, cls='dark pad', o=CARD3L, i='a1cb')
    f.css.append('.g1pr{padding:18px 20px;border-radius:16px;background:#0b0b0c;border:1.5px solid rgba(255,255,255,.16);font:400 27px Mono;color:#fff;white-space:nowrap}'
                 '.g1cur{display:inline-block;width:12px;height:28px;background:var(--am);vertical-align:-4px;margin-left:3px}')
    f.type('#a1cty', t_slash - 0.05, '/auto-mode-setup', 18)
    f.js(f"IN('#a1cs', {f.L(t_bel - 0.15)}, {{y:12, blur:6}}); ON('#a1cb', {f.L(t_norm - 0.1)});")
    f.build()


# ═══════════════════════════ g1-effort ═══════════════════════════
NAMES = ['LOW', 'MEDIUM', 'HIGH', 'XHIGH', 'MAX']


def _seg(cx, cy, r, a1, a2):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = p(a1), p(a2)
    return f'M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}'


def g1_effort():
    """Dial setengah lingkaran LOW..MAX + jarum. Medium nyala ('mulai dari sini'), naik-turun, HIGH ke atas = jarang, kecuali tugas berat."""
    t0, t1 = T('g1-effort')
    b = G('g1-effort', t0, t1)
    t_nent, t_keras, t_mikir = at('nentuin', 122.7), at('keras', 123.7), at('mikir', 124.3)
    t_mulai, t_med, t_naik, t_turun, t_sesuai = at('Mulai', 124.8), at('medium', 125.6), at('naikin', 126.3), at('turunin', 127.2), at('sesuai', 127.6)
    t_high, t_jar, t_butuh = at('Level high', 129.2), at('jarang', 130), at('butuhkan', 130.9)
    t_kec, t_komp, t_berat = at('Kecuali', 131.5), at('kompleks', 133.3), at('berat', 134)
    t_mis, t_urai, t_gede = at('Misalnya', 134.4), at('mengurai', 134.9), at('gede', 136.5)
    b.head('Effort = seberapa keras [Claude mikir]', t0 + 0.1, eyebrow='Trik 2', y=52, size=54, t_title=t_nent - 0.05, hl=t_mikir - 0.1)
    cx, cy, R = 400, 400, 300
    segs, labs = '', ''
    for i in range(5):
        a1, a2 = 180 + 36 * i + 2, 180 + 36 * (i + 1) - 2
        segs += f'<path class="g1sg" id="g1sg{i}" d="{_seg(cx, cy, R, a1, a2)}"/>'
        am = math.radians(198 + 36 * i)
        lx, ly = cx + (R + 74) * math.cos(am), cy + (R + 74) * math.sin(am)
        labs += f'<div class="g1lb" id="g1lb{i}" style="left:{lx - 90:.0f}px;top:{ly - 17:.0f}px">{NAMES[i]}</div>'
    rare = _seg(cx, cy, R + 34, 252, 358)
    svg = (f'<svg class="abs" viewBox="0 0 800 460" style="left:0;top:0;width:800px;height:460px;overflow:visible">{segs}'
           f'<path id="g1rare" d="{rare}" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3" stroke-dasharray="6 8"/></svg>')
    needle = (f'<div id="g1nd" class="abs" style="left:{cx - 8}px;top:{cy - 262}px;width:16px;height:262px;border-radius:8px;'
              f'background:linear-gradient(180deg,#FFE2B0,#FF991C);box-shadow:0 0 26px rgba(255,153,28,.7)"></div>'
              f'<div class="abs" style="left:{cx - 34}px;top:{cy - 34}px;width:68px;height:68px;border-radius:50%;'
              f'background:radial-gradient(circle at 38% 30%,#FFF2D8,#FFC266 22%,#FF991C 58%,#C46F07);box-shadow:0 0 0 8px rgba(255,153,28,.15),0 0 40px rgba(255,153,28,.7)"></div>')
    b.raw(f'<div class="abs p3 x" id="g1gz" style="left:560px;top:300px;width:800px;height:460px">{svg}{labs}{needle}</div>')
    b.css.append('.g1sg{fill:none;stroke:rgba(255,255,255,.13);stroke-width:46}'
                 '.g1sg.on{stroke:#FF991C;filter:drop-shadow(0 0 16px rgba(255,153,28,.7))}'
                 '.g1sg.dim{stroke:rgba(255,255,255,.06)}'
                 '.g1lb{position:absolute;width:180px;text-align:center;font:400 24px Mono;letter-spacing:.08em;color:rgba(255,255,255,.6)}'
                 '.g1lb.on{color:#FF991C;font-weight:700}'
                 '.g1lb.dim{color:rgba(255,255,255,.28)}')
    b.js(f"IN3('#g1gz', {b.L(t0 + 0.3)}, {{ry:0, rx:30, z:-300, y:60, d:.8}}); "
         "gsap.set('#g1nd', {rotation:-72, transformOrigin:'50% 100%'});")

    def needle_to(t, k, d=0.7, ease='power3.inOut'):
        b.js(f"tl.to('#g1nd', {{rotation:{-72 + 36 * k}, duration:{d}, ease:'{ease}'}}, F({b.L(t)}));")
    needle_to(t_keras - 0.2, 4, 0.9)                    # seberapa keras → mentok
    needle_to(t_mikir + 0.4, 0, 0.6)
    needle_to(t_med - 0.3, 1, 0.6, 'back.out(1.6)')     # mulai dari medium
    b.lit('#g1sg1, #g1lb1', t_med - 0.05)
    b.el('<span class="ci">' + icon('flag', 24, 2) + '</span><span>Mulai dari sini</span>', 760, 790, cls='chip sm on', t=t_med, a='POP', o={'from': .6}, i='g1st')
    needle_to(t_naik - 0.05, 2, 0.45)                    # naikin
    needle_to(t_turun - 0.05, 0, 0.55)                   # turunin
    needle_to(t_sesuai + 0.1, 1, 0.5, 'back.out(1.6)')
    # high ke atas: jarang dibutuhin
    b.out('#g1st', t_high - 0.2)
    b.js(f"FADE('#g1rare', {b.L(t_high)}, .4);")
    b.lit('#g1sg2, #g1sg3, #g1sg4, #g1lb2, #g1lb3, #g1lb4', t_high, 'dim')
    b.el('High ke atas: <b style="color:#fff">jarang banget kamu butuhin</b>', 0, 800, 1920, cls='abs', t=t_jar - 0.2, o={'y': 14, 'blur': 6}, i='g1jr',
         style='text-align:center;font:400 32px Inter;color:rgba(255,255,255,.68)')
    # kecuali tugas berat
    b.out('#g1jr', t_kec - 0.15)
    b.unlit('#g1sg2, #g1lb2', t_kec)
    b.lit('#g1sg2, #g1lb2', t_berat - 0.1)
    b.unlit('#g1sg1', t_berat - 0.1)
    b.lit('#g1lb1', t_berat - 0.1, 'dim')
    needle_to(t_berat - 0.15, 2, 0.6, 'back.out(1.5)')
    hard = (f'<div class="row" style="gap:20px"><span class="tile on" style="width:72px;height:72px;border-radius:21px;flex:none">{icon("code", 38)}</span>'
            f'<div><div style="font:700 30px/1.2 Inter">Kecuali tugasnya kompleks &amp; berat</div>'
            f'<div id="g1hs" style="font:400 24px/1.3 Inter;color:rgba(255,255,255,.66);margin-top:6px">misalnya ngurai masalah di kode yang gede banget</div></div></div>')
    b.glass(510, 776, 900, 124, hard, t=t_kec - 0.05, cls='dark', o={'ry': 0, 'rx': 20, 'z': -150, 'y': 40}, i='g1hd', style='padding:0 28px')
    b.js(f"gsap.set('#g1hs', {{autoAlpha:0}}); IN('#g1hs', {b.L(t_mis - 0.1)}, {{y:10, blur:6}}); ON('#g1hd', {b.L(t_berat - 0.1)});")
    b.build()


# ═══════════════════════════ w1-effort ═══════════════════════════
def w1_effort():
    """Pola 5: plate ASLI docs model-config (tabel 'Choose an effort level'). Kiri: tugas ringan → medium cukup;
    kelewat tinggi → mikir kebanyakan (stabilo 'prone to overthinking'); kuota cepat habis; 'Sesuaikan effort sama tugasnya'."""
    t0, t1 = T('w1-effort')
    b = G('w1-effort', t0, t1)
    t_email, t_file, t_slide, t_med, t_cukup = at('email', 137.9), at('file', 138.8), at('slide', 139.8), at('medium', 140.2), at('cukup', 141)
    t_kem, t_tinggi, t_mikir, t_keb = at('Kemudian', 141.4), at('kelewat', 142.3), at('mikir', 144.1), at('kebanyakan', 144.3)
    t_has, t_bagus, t_kuota, t_abis = at('Hasilnya', 145.1), at('bagus', 146.1), at('kuotamu', 146.7), at('abis', 148.1)
    t_jadi, t_ses, t_tug = at('Jadi', 148.7), at('sesuaikan', 148.9), at('tugasnya', 150.3)
    w = b.window('p1-effort', 900, 140, 860, 690, t0 + 0.1, url='code.claude.com/docs/en/model-config', ry=-10, rx=3, view=(640, 440, 1.4))
    w.mark(t_med - 0.05, 'The default on the Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 models')
    w.focus(t_mikir - 0.4, 'max may show diminishing returns and is prone to overthinking', z=1.6, dx=-40)
    w.mark(t_mikir - 0.05, 'max may show diminishing returns and is prone to overthinking')
    w.cam(t_kuota - 0.45, 600, 330, 1.45, d=0.8)
    w.mark(t_kuota - 0.05, 'Each level trades token spend against capability.')
    b.srcpill('code.claude.com/docs · model-config', 930, 872, t0 + 0.6)
    # fase 1: tugas ringan → medium cukup
    b.el('<i></i>TUGAS RINGAN', 120, 210, cls='eyb', t=t0 + 0.2, o={'y': 14}, i='w1eb', out=t_kem - 0.1)
    tasks = [('mail', 'Nulis email', t_email - 0.15), ('folder', 'Ngerapiin file', t_file - 0.15), ('slides', 'Bikin slide', t_slide - 0.15)]
    for k, (ic, tx, tt) in enumerate(tasks):
        b.glass(120, 284 + k * 124, 560, 104, row_card(ic, tx, size=30), t=tt, cls='dark', o={'ry': 20, 'rx': 6, 'z': -180, 'x': -30, 'y': 0},
                style='padding:0 24px', i=f'w1t{k}', out=t_kem - 0.1)
    b.raw(f'<div class="abs x" id="w1md" style="left:120px;top:676px;display:flex;align-items:center;gap:18px">'
          f'<span class="w1pill" id="w1mp">MEDIUM</span><span style="font:700 34px Inter">udah cukup</span></div>')
    b.css.append('.w1pill{display:inline-flex;align-items:center;height:70px;padding:0 30px;border-radius:20px;font:700 30px Mono;letter-spacing:.06em;'
                 'background:#FF991C;color:#0A0A0A;box-shadow:0 0 36px rgba(255,153,28,.55)}')
    b.js(f"IN('#w1md', {b.L(t_med - 0.15)}, {{x:-20, y:0, blur:8}}); PULSE('#w1mp', {b.L(t_cukup - 0.1)}, 1.1); OUT('#w1md', {b.L(t_kem - 0.1)});")
    # fase 2: kelewat tinggi → mikir kebanyakan
    hi = (f'<div class="k" style="color:#FF8A80">EFFORT KELEWAT TINGGI</div>'
          f'<div class="row" style="gap:20px;margin-top:20px"><span class="tile bad" style="width:84px;height:84px;border-radius:24px;flex:none">{icon("brain", 44)}</span>'
          f'<div style="font:700 34px/1.2 Inter">Claude mikir<br>kebanyakan</div></div>')
    b.glass(120, 220, 600, None, hi, t=t_tinggi - 0.2, cls='dark pad', o={'ry': 20, 'rx': 6, 'z': -200, 'y': 40}, i='w1hi', style='padding:30px 36px')
    rows = (f'<div class="row" id="w1r1" style="gap:16px"><span class="xk">{icon("x", 22, 2.4)}</span><span style="font:700 29px Inter">Hasilnya gak lebih bagus</span></div>'
            f'<div id="w1r2" style="margin-top:26px"><div class="row" style="gap:16px"><span class="xk">{icon("x", 22, 2.4)}</span>'
            f'<span style="font:700 29px Inter">Kuota kamu lebih cepat habis</span></div>'
            f'<div class="w1bar"><i id="w1bi"></i></div></div>')
    b.glass(120, 470, 600, None, rows, t=t_has - 0.15, cls='dark pad', o={'ry': 20, 'rx': 6, 'z': -200, 'y': 40}, i='w1rs', style='padding:30px 36px')
    b.css.append('.w1bar{margin-top:20px;height:26px;border-radius:13px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.12);overflow:hidden}'
                 '.w1bar i{display:block;height:100%;width:100%;border-radius:13px;background:linear-gradient(90deg,#FF5A4E,#FF991C);transform-origin:0 50%}')
    b.js(f"gsap.set('#w1r2', {{autoAlpha:0}}); IN('#w1r2', {b.L(t_kuota - 0.2)}, {{y:12, blur:6}});"
         f"tl.fromTo('#w1bi', {{scaleX:1}}, {{scaleX:.08, duration:{max(0.8, t_abis - t_kuota):.2f}, ease:'power2.in', immediateRender:false}}, F({b.L(t_kuota)}));")
    # fase 3: sesuaikan effort sama tugasnya
    b.js(f"OUT3('#w1hi, #w1rs', {b.L(t_jadi - 0.15)}, {{ry:20, z:-200}});")
    b.bigt('Sesuaikan effort\nsama [tugasnya]', 120, 380, t_ses - 0.15, size=62, w=780)
    b.build()


ALL = [a1_hook, g1_lama, g1_cc, g1_39, g1_level, a1_gampang, g1_izin, g1_alur, g1_shift, w1_89, a1_celah, g1_effort, w1_effort]
