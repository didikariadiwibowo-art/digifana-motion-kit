#!/usr/bin/env python3
"""Agen 1 — pembuka + benang merah (10,6–111 dtk): g02-boring, a03-viral, g04-posisi, g05-peta6, g06-integrasi, g07-copas, a08-masalah.
Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya ikut beats_p0 + acuan 2 DES (pola Nate Herk, brand DIGIFANA).
Benang merah (PLAN): adegan copy-paste = 3 jendela Chat pesanan (WhatsApp) → Excel → Aplikasi pembukuan + panah merah putus-putus
"copy-paste" (g07; dipanggil ulang g52). Enam jenis project, urutan & nama & ikon TETAP (PROJ6)."""
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

# ═══════════════════════════ konstanta bersama ═══════════════════════════
PROJ6 = [('bot', 'Agen CS'), ('dash', 'Portal data'), ('zap', 'Pusat otomasi'), ('target', 'Marketing &amp; sales'),
         ('file', 'Pengolahan dokumen'), ('app', 'Ganti satu aplikasi')]

# bayangan tipis kiri-kanan buat beat muka (tengah = muka, bersih)
SHADE = ('linear-gradient(90deg,rgba(6,6,6,.74) 0%,rgba(6,6,6,.3) 21%,rgba(6,6,6,0) 30%,rgba(6,6,6,0) 70%,'
         'rgba(6,6,6,.34) 76%,rgba(6,6,6,.78) 100%)')

ARROW_RED = ('<svg width="{w}" height="40" viewBox="0 0 {w} 40" style="position:absolute;left:0;top:{top}px;overflow:visible;'
             'filter:drop-shadow(0 0 8px rgba(255,90,78,.7))"><path d="M6 20 H{l}" stroke="#FF5A4E" stroke-width="4" stroke-dasharray="9 8" '
             'stroke-linecap="round" fill="none"/><path d="M{h0} 9 L{h1} 20 L{h0} 31" stroke="#FF5A4E" stroke-width="4" fill="none" '
             'stroke-linecap="round" stroke-linejoin="round"/></svg>')

P1CSS = (
    '.p1il{font:400 15px Mono;letter-spacing:.14em;color:rgba(255,255,255,.42);text-transform:uppercase}'
    '.p1fc{backface-visibility:hidden;-webkit-backface-visibility:hidden}'
    '.p1row{position:absolute;left:0;width:1920px;display:flex;justify-content:center;align-items:center;gap:26px}'
    '.p1row .chip{position:relative}'
    # kartu besar g02
    '.p1big{padding:34px 40px}'
    '.p1big .k{font:400 16px Mono;letter-spacing:.16em;color:var(--am)}'
    '.p1big .h{font:600 40px/1.15 Unbounded;letter-spacing:-.03em;margin-top:10px}'
    '.p1kp{flex:1;border-radius:16px;background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.09);padding:14px 16px;min-width:0}'
    '.p1kp .kl{font:400 15px Mono;letter-spacing:.1em;color:rgba(255,255,255,.52);white-space:nowrap}'
    '.p1kp .kv{font:700 34px/1.1 Unbounded;letter-spacing:-.04em;margin-top:8px;white-space:nowrap;color:#fff}'
    '.p1bars{display:flex;align-items:flex-end;gap:14px;height:150px;margin-top:18px;padding:12px 16px 0;border-radius:16px;'
    'background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.07)}'
    '.p1bars i{flex:1;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#FFC067,#FF991C);transform-origin:50% 100%;'
    'box-shadow:0 0 18px rgba(255,153,28,.35)}'
    '.p1ln{position:absolute;height:6px;border-radius:3px;background:linear-gradient(90deg,rgba(255,153,28,.35),#FF991C,rgba(255,153,28,.35));'
    'box-shadow:0 0 20px rgba(255,153,28,.8)}'
    '.p1dot{position:absolute;width:18px;height:18px;border-radius:50%;background:#FFE2B0;box-shadow:0 0 16px 5px rgba(255,153,28,.9)}'
    # jendela aplikasi karangan (g07)
    '.p1aw{position:absolute;inset:0;border-radius:24px;overflow:hidden;background:linear-gradient(170deg,#1a1a1b,#101011);'
    'border:1.5px solid rgba(255,255,255,.14);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 100px rgba(0,0,0,.7)}'
    '.p1aw.on{border-color:rgba(255,170,70,.95);box-shadow:inset 0 1.5px 0 rgba(255,220,170,.4),0 0 0 1px rgba(255,153,28,.35),'
    '0 0 50px rgba(255,153,28,.42),0 40px 100px rgba(0,0,0,.7)}'
    '.p1awh{display:flex;align-items:center;gap:14px;height:86px;padding:0 22px;border-bottom:1.5px solid rgba(255,255,255,.08);'
    'background:rgba(255,255,255,.03)}'
    '.p1awh .tile{width:52px;height:52px;border-radius:15px}'
    '.p1awt{font:700 26px Inter;color:#fff;white-space:nowrap}'
    '.p1awg{font:400 15px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-top:3px;text-transform:uppercase;white-space:nowrap}'
    '.p1awb{position:absolute;left:0;right:0;top:86px;bottom:0;padding:18px 22px}'
    '.p1who{font:400 15px Mono;letter-spacing:.12em;color:rgba(255,255,255,.45);text-transform:uppercase}'
    '.p1bb{max-width:92%;padding:12px 16px;border-radius:18px 18px 18px 6px;background:rgba(255,255,255,.075);border:1.5px solid rgba(255,255,255,.11);'
    'font:400 24px/1.36 Inter;color:#fff;margin-top:10px}'
    '.p1tbl{display:grid;grid-template-columns:42px 1.6fr .6fr 1.25fr;border:1.5px solid rgba(255,255,255,.1);border-radius:10px;overflow:hidden}'
    '.p1tbl>div{position:relative;height:60px;display:flex;align-items:center;padding:0 12px;border-right:1px solid rgba(255,255,255,.08);'
    'border-bottom:1px solid rgba(255,255,255,.08);font:400 22px Inter;color:rgba(255,255,255,.86);white-space:nowrap;overflow:hidden}'
    '.p1tbl>div.hd{font:400 15px Mono;letter-spacing:.1em;color:rgba(255,255,255,.45);background:rgba(255,255,255,.045);height:40px}'
    '.p1tbl>div.n{justify-content:center;padding:0;font:400 15px Mono;color:rgba(255,255,255,.4);background:rgba(255,255,255,.025)}'
    '.p1tbl>div.nw{background:rgba(255,153,28,.09);color:#fff}'
    '.p1ty{position:absolute;inset:4px;border-radius:7px;display:flex;align-items:center;padding:0 6px;background:rgba(120,20,15,.92);'
    'border:1.5px solid rgba(255,90,78,.95);color:#FFD0CB;font:700 22px Inter;box-shadow:0 0 18px rgba(255,90,78,.55)}'
    '.p1jr{position:relative;display:flex;align-items:center;gap:12px;height:68px;padding:0 14px;margin-bottom:10px;border-radius:14px;'
    'background:rgba(255,255,255,.045);border:1.5px solid rgba(255,255,255,.08);white-space:nowrap}'
    '.p1jr .d b{display:block;font:700 22px Inter;color:#fff}.p1jr .d s{display:block;text-decoration:none;font:400 15px Mono;letter-spacing:.12em;'
    'color:rgba(255,255,255,.45);margin-top:2px}'
    '.p1jr .a{margin-left:auto;font:700 22px Inter;color:rgba(255,255,255,.78)}'
    '.p1jr .ji{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:rgba(255,153,28,.14);'
    'border:1px solid rgba(255,153,28,.5);color:#FF991C;flex:none}'
    '.p1jr.nw{border-color:rgba(255,170,70,.7);background:rgba(255,153,28,.08)}'
    '.p1gone{position:absolute;inset:-1.5px;border-radius:14px;border:2px dashed rgba(255,90,78,.9);background:#220b09;display:flex;'
    'align-items:center;justify-content:center;gap:10px;font:700 22px Inter;color:#FF8A80}'
    '.p1cp{position:absolute;width:130px;height:72px}'
    '.p1cp b{position:absolute;left:-10px;right:-10px;top:0;text-align:center;font:400 16px Mono;letter-spacing:.06em;color:#FF7A6E;font-weight:400}'
    '.p1foot{position:absolute;left:22px;right:22px;bottom:14px;font:400 15px Mono;letter-spacing:.14em;color:rgba(255,255,255,.34);text-transform:uppercase}'
    # kartu kamus
    '.p1kam .k{font:400 16px Mono;letter-spacing:.18em;color:var(--am)}'
    '.p1kam .p{font:400 29px/1.38 Inter;color:rgba(255,255,255,.85);margin-top:10px}'
    '.p1kam .p b{color:#fff}'
)


def css(b):
    if P1CSS not in b.css:
        b.css.append(P1CSS)


def _shade(f, i, t):
    """bayangan sisi beat muka, didorong ke belakang (translateZ) biar kartu 3D miring gak ketutup bayangan (port acuan 2 DES)."""
    f.body.insert(0, f'<div id="{i}" class="shade" style="background:{SHADE};transform-origin:650px 480px;transform:translateZ(-700px) scale(1.42)"></div>')
    f.js(f"FADE('#{i}', {f.L(t)}, 0.5); FOUT('#{i}', {round(f.dur - 0.4, 3)}, 0.35);")


def flipcard(b, sid, x, y, w, h, n, ic, label, t_in, t_flip, sub=None, t_sub=None, ry=0.0, z=0, label_size=30, icon_size=58):
    """kartu kaca bernomor: masuk tertutup (punggung = angka chrome), dibalik pas kata diucap (port acuan 2 DES, gsap.set buat state awal).
    Id: {sid} (pembungkus), {sid}f (flip), {sid}c (muka .gl), {sid}i (tile), {sid}s (sub)."""
    tile = 124
    ty = round(h * .17)
    ly = ty + tile + 28
    sub_html = (f'<div class="abs" id="{sid}s" style="left:24px;right:24px;top:{ly + 100}px;text-align:center;font:400 23px/1.36 Inter;'
                f'color:rgba(255,255,255,.72)">{sub}</div>' if sub else '')
    front = (f'<div class="gl solid p1fc" id="{sid}c" style="inset:0">'
             f'<div class="abs" style="left:28px;top:22px;font:700 60px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{n}</span></div>'
             f'<div class="tile abs" id="{sid}i" style="left:{(w - tile) / 2:.0f}px;top:{ty}px;width:{tile}px;height:{tile}px;border-radius:34px">{icon(ic, icon_size)}</div>'
             f'<div class="abs" style="left:18px;right:18px;top:{ly}px;text-align:center;font:600 {label_size}px/1.18 Unbounded;letter-spacing:-.025em">{label}</div>{sub_html}</div>')
    back = (f'<div class="gl p1fc" style="inset:0;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center">'
            f'<div style="font:700 170px/1 Unbounded;transform:skewX(-9deg)"><span class="chrome" style="opacity:.6">{n}</span></div></div>')
    b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;transform:translateZ({z}px) rotateY({ry}deg)">'
          f'<div class="abs x" id="{sid}" style="inset:0"><div class="abs p3" id="{sid}f" style="inset:0">{front}{back}</div></div></div>')
    b.js(f"IN('#{sid}', {b.L(t_in)}, {{y:60, s:.85, blur:12, d:.55}}); gsap.set('#{sid}f', {{rotationY:180, transformPerspective:1600}});")
    if t_flip is not None:
        b.js(f"tl.to('#{sid}f', {{rotationY:0, duration:.75, ease:'back.out(1.25)'}}, F({b.L(t_flip)}));")
        sfx(b, t_flip + 0.05, 'pop.mp3', -7)
    if sub and t_sub is not None:
        b.js(f"IN('#{sid}s', {b.L(t_sub)}, {{y:14, blur:6}});")
    return sid


def chiprow(b, y, items):
    """baris chip rata tengah (flex). items = [dict(i, text, t, ic?, cls?, out?)]. Chip masuk sendiri-sendiri tepat waktunya."""
    html = ''
    for it in items:
        ic = it.get('ic')
        cls = it.get('cls', '')
        inner = (f'<span class="ci">{icon(ic, 28 if "sm" not in cls else 22, 2)}</span><span>{it["text"]}</span>' if ic
                 else f'<span style="padding-left:18px">{it["text"]}</span>')
        html += f'<div id="{it["i"]}" class="chip {cls} x">{inner}</div>'
        b.js(f"IN('#{it['i']}', {b.L(it['t'])}, {{y:20}});")
        if it.get('out') is not None:
            b.js(f"OUT('#{it['i']}', {b.L(it['out'])});")
    b.raw(f'<div class="p1row" style="top:{y}px">{html}</div>')


def kamus(b, i, x, y, w, text, t, out=None, k='ARTINYA'):
    """kartu kaca 'kamus': label mono + kalimat definisi"""
    inner = f'<div class="k">{esc(k)}</div><div class="p">{text}</div>'
    return b.glass(x, y, w, None, inner, t=t, cls='solid pad p1kam', o={'ry': -18, 'rx': 8, 'z': -220, 'y': 30}, out=out, i=i,
                   style='padding:26px 34px')


# ═══════════════════════════ g02-boring ═══════════════════════════
def g02():
    """Dua kartu kaca besar: kiri 'Nyambungin aplikasi' (2 ubin + garis cahaya tergambar + titik data jalan) pas 'nyambungin … aplikasi lain';
    kanan 'Halaman data bisnis' (mini dashboard 3 angka + grafik batang, DATA CONTOH) pas 'halaman sederhana … lihat data bisnis'."""
    t0, t1 = T('g02-boring')
    b = G('g02-boring', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_mis = at('Misalkan', 10.5)
    t_nya, t_apl1, t_ke, t_apl2, t_lain = at('nyambungin', 11), at('aplikasi', 12), at('ke aplikasi', 12.5), at('aplikasi lain', 12.5), at('lain', 13.3)
    t_hal, t_sed, t_lihat, t_data = at('halaman', 14.3), at('sederhana', 14.7), at('lihat', 15.6), at('data bisnis', 15.9)
    b.head('Misalnya seperti ini', t_mis - 0.12, eyebrow='Kedengarannya ngebosenin', y=58, size=52, t_title=t_mis)
    W, H, Y = 760, 470, 276
    # ── kiri: nyambungin aplikasi
    TS = 150
    lx0, lx1, ty = 80, W - 80 - TS, 196
    left = (f'<div class="k">CONTOH 1</div><div class="h">Nyambungin aplikasi</div>'
            f'<div class="abs" id="g02a" style="left:{lx0 - 45}px;top:{ty}px;width:{TS + 90}px;text-align:center">'
            f'<span class="tile" id="g02at" style="margin:0 auto;width:{TS}px;height:{TS}px;border-radius:42px">{icon("chat", 70)}</span>'
            f'<div style="margin-top:16px;font:700 24px Inter">Aplikasi chat</div></div>'
            f'<div class="abs" id="g02b" style="left:{lx1 - 45}px;top:{ty}px;width:{TS + 90}px;text-align:center">'
            f'<span class="tile" id="g02bt" style="margin:0 auto;width:{TS}px;height:{TS}px;border-radius:42px">{icon("graph", 70)}</span>'
            f'<div style="margin-top:16px;font:700 24px Inter">Spreadsheet</div></div>'
            f'<div class="p1ln" id="g02ln" style="left:{lx0 + TS + 14}px;width:{lx1 - lx0 - TS - 28}px;top:{ty + TS / 2 - 3:.0f}px"></div>'
            f'<div class="p1dot" id="g02dt" style="left:{lx0 + TS + 10}px;top:{ty + TS / 2 - 9:.0f}px"></div>')
    b.raw(f'<div class="abs p3" style="left:150px;top:{Y}px;width:{W}px;height:{H}px;transform:rotateY(7deg) rotateX(3deg)">'
          f'<div class="gl solid p1big x" id="g02L" style="inset:0">{left}</div></div>')
    b.js(f"IN3('#g02L', {b.L(t_nya - 0.25)}, {{ry:-26, rx:8, z:-260, y:40}});")
    sfx(b, t_nya - 0.25, 'whoosh-short.mp3', -9)
    b.js(f"POP('#g02a', {b.L(t_apl1 - 0.12)}, {{from:.5}}); POP('#g02b', {b.L(t_apl2 - 0.12)}, {{from:.5}});"
         f"STRIKE('#g02ln', {b.L(t_ke - 0.1)}, .55);"
         f"tl.set('#g02dt', {{autoAlpha:0}}, 0);"
         f"tl.fromTo('#g02dt', {{autoAlpha:1, x:0}}, {{autoAlpha:1, x:{lx1 - lx0 - TS - 38}, duration:.6, ease:'power1.inOut', immediateRender:false}}, F({b.L(t_lain - 0.15)}));"
         f"tl.to('#g02dt', {{autoAlpha:0, duration:.12}}, F({b.L(t_lain + 0.47)}));"
         f"ON('#g02at, #g02bt', {b.L(t_lain + 0.4)}); PULSE('#g02bt', {b.L(t_lain + 0.4)}, 1.1);")
    sfx(b, t_apl1 - 0.1, 'pop.mp3', -10)
    # ── kanan: halaman data bisnis (mini dashboard, DATA CONTOH)
    kp = [('PESANAN', 48), ('PELANGGAN BARU', 12), ('STOK MENIPIS', 3)]
    kps = ''.join(f'<div class="p1kp"><div class="kl">{l}</div><div class="kv" id="g02v{k}">0</div></div>' for k, (l, _) in enumerate(kp))
    bars = ''.join(f'<i id="g02br{k}" style="height:{hh}%"></i>' for k, hh in enumerate([38, 52, 44, 66, 58, 80, 92]))
    right = (f'<div class="row" style="justify-content:space-between"><span class="k">CONTOH 2</span><span class="p1il">DATA CONTOH</span></div>'
             f'<div class="h">Halaman data bisnis</div>'
             f'<div class="row" style="gap:14px;margin-top:26px">{kps}</div><div class="p1bars">{bars}</div>')
    b.raw(f'<div class="abs p3" style="left:1010px;top:{Y}px;width:{W}px;height:{H}px;transform:rotateY(-7deg) rotateX(3deg)">'
          f'<div class="gl solid p1big x" id="g02R" style="inset:0">{right}<div class="ring" id="g02Rr"></div></div></div>')
    b.js(f"IN3('#g02R', {b.L(t_hal - 0.28)}, {{ry:26, rx:8, z:-260, y:40}});")
    sfx(b, t_hal - 0.28, 'whoosh-short.mp3', -9)
    for k, (_, v) in enumerate(kp):
        b.count(f'#g02v{k}', t_sed - 0.2 + k * 0.08, 0, v, 0.9, 'int')
    b.js(f"gsap.set('#g02R .p1bars i', {{scaleY:0}});"
         f"tl.to('#g02R .p1bars i', {{scaleY:1, duration:.45, ease:'back.out(1.4)', stagger:.05}}, F({b.L(t_sed + 0.3)}));"
         f"tl.to('#g02Rr', {{autoAlpha:1, duration:.25}}, F({b.L(t_lihat - 0.1)})); PULSE('#g02R', {b.L(t_data - 0.15)}, 1.025);")
    b.ilus('ILUSTRASI', t=t_nya)
    b.build()


# ═══════════════════════════ a03-viral (muka) ═══════════════════════════
def a03():
    """Muka. Kiri: kartu 'Jarang banget viral' (hati redup, angka suka 12, ILUSTRASI). Kanan: kartu emas 'Tapi bisnis mau bayar [mahal]' (koin)."""
    t0, t1 = T('a03-viral')
    f = Face('a03-viral', t0, t1)
    css(f)
    _shade(f, 'a03sh', t0 + 0.05)
    t_jar, t_vir = at('jarang', 17.5), at('viral', 18.2)
    t_tapi, t_bay, t_mah = at('Tapi bisnis', 18.6), at('bayar', 19.4), at('mahal', 19.6)
    left = (f'<div class="k">PROJECT KAYAK GINI</div>'
            f'<div class="row" style="gap:18px;margin-top:20px"><span class="tile" id="a03ht" style="width:84px;height:84px;border-radius:24px;'
            f'color:rgba(255,255,255,.55)">{icon("heart", 42)}</span>'
            f'<div><div id="a03n" style="font:700 52px/1 Unbounded;letter-spacing:-.04em;color:rgba(255,255,255,.8)">0</div>'
            f'<div style="font:400 15px Mono;letter-spacing:.12em;color:rgba(255,255,255,.45);margin-top:6px">SUKA</div></div></div>'
            f'<div class="h" style="font-size:31px;margin-top:20px">Jarang banget viral</div>'
            f'<div class="p1il" style="margin-top:14px">ILUSTRASI</div>')
    f.glass(48, 300, 380, None, left, t=t_jar - 0.3, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a03L')
    f.count('#a03n', t_jar - 0.05, 0, 12, 0.8, 'int')
    f.js(f"ON('#a03ht', {f.L(t_vir)}, 'dim'); PULSE('#a03L', {f.L(t_vir)}, 1.03);")
    right = (f'<div class="row" style="gap:16px"><span class="tile on" id="a03ct" style="width:76px;height:76px;border-radius:22px">{icon("coin", 40)}</span>'
             f'<span class="k">TAPI BISNIS</span></div>'
             f'<div style="margin-top:22px;font:600 42px/1.16 Unbounded;letter-spacing:-.035em">Mau bayar <span class="hlw" id="a03h"><i></i><b>mahal</b></span></div>')
    f.glass(1470, 250, 400, None, right, t=t_tapi - 0.12, cls='solid pad on', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a03R')
    f.js(f"PULSE('#a03ct', {f.L(t_bay - 0.05)}, 1.14); HLW('#a03h', {f.L(t_mah - 0.08)});")
    sfx(f, t_mah - 0.05, 'chime.mp3', -12)
    f.build()


# ═══════════════════════════ g04-posisi ═══════════════════════════
def g04():
    """Judul 'Kalau kamu ada di salah satu dari [3 posisi] ini' + 3 kartu bernomor flip tepat 'pertama/kedua/ketiga', sub masuk pas kata kunci.
    Kartu sebelumnya redup (ring mati) pas kartu berikut nyala."""
    t0, t1 = T('g04-posisi')
    b = G('g04-posisi', t0, t1)
    b.fade_in = 0.5
    css(b)
    t_vid, t_kal, t_tiga, t_pos = at('video ini penting', 20.5), at('kalau kamu', 22), at('tiga posisi', 23.5), at('posisi ini', 23.8)
    t1_, t_bel, t_fok = at('pertama', 24.8), at('belajar', 26.5), at('fokus', 28.3)
    t2_, t_free, t_jasa = at('Kedua', 30.6), at('freelancer', 32.8), at('jasa apa', 34.3)
    t3_, t_pem, t_bag, t_dib = at('Ketiga', 36), at('pemilik', 37.2), at('bagaimana', 39), at('dibantu', 41)
    b.head('Kalau kamu ada di salah satu dari [3 posisi] ini', t_vid - 0.1, eyebrow='Video ini penting buat kamu', y=56, size=50,
           t_title=t_kal - 0.1, hl=t_tiga - 0.05)
    cards = [('compass', 'Bingung mulai<br>belajar AI', 'Mau fokus ke kemampuan<br>yang beneran dicari', t1_, t_fok - 0.15, t_bel),
             ('rocket', 'Mau jual jasa AI<br>sebagai freelancer', 'Jasa apa yang paling<br>gampang laku?', t2_, t_jasa - 0.15, t_free),
             ('box', 'Pemilik<br>bisnis', 'Bagian mana di bisnis kamu<br>yang bisa dibantu AI?', t3_, t_bag - 0.15, t_pem)]
    w, h, gap = 460, 500, 40
    x0 = 960 - (3 * w + 2 * gap) / 2
    for k, (ic, lb, sub, tf, ts, tp) in enumerate(cards):
        kk = k - 1
        flipcard(b, f'g04c{k}', x0 + k * (w + gap), 296, w, h, k + 1, ic, lb, t_pos + 0.15 + k * 0.12, tf - 0.2, sub=sub, t_sub=ts,
                 ry=-kk * 6, z=-abs(kk) * 30, label_size=29, icon_size=58)
        b.lit(f'#g04c{k}c', tf + 0.35)
        b.lit(f'#g04c{k}i', tf + 0.35)
        b.pulse(f'#g04c{k}c', tf + 0.35, 1.04)
        b.pulse(f'#g04c{k}i', tp - 0.05, 1.14)
        if k:
            b.unlit(f'#g04c{k - 1}c', tf + 0.2)
            b.unlit(f'#g04c{k - 1}i', tf + 0.2)
    b.pulse('#g04c2i', t_dib - 0.05, 1.14)
    b.build()


# ═══════════════════════════ g05-peta6 ═══════════════════════════
def g05():
    """Grid 6 ubin project (nama/ikon tetap) masuk beruntun pas '6 jenis proyek'; kartu ke-7 '?' di kanan pas 'bagian akhir … ke mana arah'
    + chip '1 tahun ke depan'; grid redup pas 'Ada salah satu jenis'; kartu '?' nyala emas pas 'sebentar lagi bakal banyak dicari'."""
    t0, t1 = T('g05-peta6')
    b = G('g05-peta6', t0, t1)
    css(b)
    t_di, t_bah, t_6 = at('Di video ini', 42), at('bahas', 43), at('6 jenis', 43.4)
    t_ban, t_bag, t_kem, t_arah = at('banyak dicari bisnis', 44.8), at('bagian akhir', 46.8), at('kemana', 48.5), at('arah', 49)
    t_1th, t_ada, t_bel, t_seb, t_dic = at('1 tahun', 50.6), at('Ada salah satu', 51.7), at('belum banyak', 53.4), at('sebentar', 55.9), at('dicari', 57.3)
    b.head('Saya bahas [6 jenis project AI]', t_di - 0.12, eyebrow='Di video ini', y=56, size=54, t_title=t_bah - 0.2, hl=t_6 - 0.05)
    CW, CH = 352, 214
    xs, ys = [96, 474, 852], [282, 522]
    for k, (ic, nm) in enumerate(PROJ6):
        x, y = xs[k % 3], ys[k // 3]
        inner = (f'<div class="row" style="gap:18px;height:100%;padding:0 22px">'
                 f'<span class="tile" id="g05t{k}" style="width:96px;height:96px;border-radius:28px">{icon(ic, 48)}</span>'
                 f'<div><div style="font:700 32px/1 Unbounded;transform:skewX(-9deg);display:inline-block"><span class="goldtxt">{k + 1}</span></div>'
                 f'<div style="margin-top:10px;font:700 27px/1.18 Inter;max-width:190px">{nm}</div></div></div>')
        b.glass(x, y, CW, CH, inner, t=t_6 - 0.08 + k * 0.1, cls='solid', o={'ry': -24, 'rx': 8, 'z': -220, 'y': 40, 'd': .55}, i=f'g05g{k}')
    sfx(b, t_6 - 0.05, 'whoosh-short.mp3', -9)
    b.js(f"PULSE('[id^=g05t]', {b.L(t_ban - 0.05)}, 1.1);")
    b.chip('Lagi banyak dicari bisnis', 96, 782, t=t_ban - 0.15, ic='search', i='g05cb')
    # kartu ke-7: arah ke depan
    q = (f'<div class="row" style="justify-content:space-between"><span class="k" style="font:400 16px Mono;letter-spacing:.16em;color:#FF991C">'
         f'BAGIAN AKHIR VIDEO</span></div>'
         f'<div class="abs" id="g05q" style="left:0;right:0;top:54px;text-align:center;font:700 150px/1 Unbounded">'
         f'<span class="chrome" id="g05qc">?</span><span class="goldtxt abs" id="g05qg" style="left:0;right:0;top:0">?</span></div>'
         f'<div class="abs" id="g05x1" style="left:30px;right:30px;top:240px;text-align:center;font:700 30px/1.3 Inter">'
         f'Ke mana arah project<br>kayak gini</div>'
         f'<div class="abs" id="g05x2" style="left:26px;right:26px;top:228px;text-align:center;font:400 27px/1.34 Inter;color:rgba(255,255,255,.78)">'
         f'Satu jenis project yang <b style="color:#fff">belum banyak diminta klien…</b></div>'
         f'<div class="abs" id="g05x3" style="left:20px;right:20px;top:334px;text-align:center;font:600 33px/1.2 Unbounded;letter-spacing:-.02em">'
         f'<span class="hlw" id="g05h"><i></i><b>sebentar lagi dicari</b></span></div>')
    b.glass(1260, 282, 560, 454, q, t=t_bag - 0.15, cls='solid pad', o={'ry': 26, 'rx': 8, 'z': -260, 'y': 40}, i='g05Q')
    sfx(b, t_bag - 0.15, 'whoosh-short.mp3', -9)
    b.js(f"POP('#g05qc', {b.L(t_kem - 0.12)}, {{from:.4}}); tl.set('#g05qg', {{autoAlpha:0}}, 0);"
         f"IN('#g05x1', {b.L(t_arah - 0.1)}, {{y:14, blur:6}}); OUT('#g05x1', {b.L(t_ada - 0.05)});")
    b.chip('1 tahun ke depan', 1260 + 280 - 150, 782, t=t_1th - 0.12, ic='compass', i='g05c1')
    # 'Ada salah satu jenis …': grid redup, fokus ke kartu ke-7
    b.js(f"tl.to('[id^=g05g], #g05cb', {{opacity:.32, duration:.45}}, F({b.L(t_ada)})); PULSE('#g05Q', {b.L(t_ada + 0.2)}, 1.04);"
         f"IN('#g05x2', {b.L(t_bel - 0.12)}, {{y:14, blur:6}});"
         f"IN('#g05x3', {b.L(t_seb - 0.15)}, {{y:14, blur:6}}); HLW('#g05h', {b.L(t_seb + 0.25)});"
         f"ON('#g05Q', {b.L(t_seb)}); FOUT('#g05qc', {b.L(t_seb)}, .3); FADE('#g05qg', {b.L(t_seb)}, .3); PULSE('#g05q', {b.L(t_seb + 0.05)}, 1.12);"
         f"PULSE('#g05c1', {b.L(t_dic - 0.3)}, 1.06);")
    sfx(b, t_seb, 'chime.mp3', -12)
    b.build()


# ═══════════════════════════ g06-integrasi ═══════════════════════════
def g06():
    """Fase 1 'satu benang merah': judul + benang emas tergambar → kata besar INTEGRASI duduk di atas benang.
    Fase 2 'artinya': kartu kamus + 4 ubin aplikasi terpisah & miring ('jalan sendiri-sendiri') → garis cahaya nyambung + titik data jalan ('ngalir otomatis').
    Fase 3 'hampir semua project': 6 ubin project berserakan → ketarik ke satu garis ('ujung-ujungnya') + chip emas 'soal integrasi'."""
    t0, t1 = T('g06-integrasi')
    b = G('g06-integrasi', t0, t1)
    css(b)
    t_seb, t_ada, t_ben = at('Sebelum', 57.9), at('ada satu benang', 59), at('benang', 59.5)
    t_int = at('integrasi', 62)
    t_int2, t_art, t_nya, t_apl = at('Integrasi itu', 63), at('artinya', 63.8), at('nyambungin', 64.3), at('aplikasi', 64.8)
    t_jal, t_sen = at('jalan sendiri-sendiri', 66), at('sendiri-sendiri', 66.4)
    t_sup, t_nga, t_oto, t_satu = at('Supaya', 67.2), at('ngalir', 68), at('otomatis', 68.4), at('satu tempat', 69.2)
    t_ham, t_sem, t_uju, t_int3 = at('hampir', 71), at('semua project', 71.5), at('ujung-ujungnya', 72.8), at('integrasi', 74)
    # ── fase 1: benang merah
    hd = b.head('Ada satu [benang merah] yang perlu kamu pegang', t_seb - 0.1, eyebrow='Sebelum masuk ke daftarnya', y=236, size=56,
                t_title=t_ada - 0.1, hl=t_ben - 0.05)
    th = b.wire('M110 610 C 420 520, 640 700, 960 610 S 1500 520, 1810 610', t_ben - 0.05, dur=1.0)
    b.wires.append('<path id="g06thp" d="M110 610 C 420 520, 640 700, 960 610 S 1500 520, 1810 610" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g06pu"></div>')
    b.out(f'#{hd}', t_int - 0.35)
    bt = b.bigt('INTEGRASI', 0, 402, t_int - 0.12, size=150, w=1920, align='center')
    b.js(f"TRAVEL('#g06pu', '#g06thp', {b.L(t_int)}, 1.0);")
    sfx(b, t_int - 0.1, 'impact-bass.mp3', -9)
    # ── fase 2: artinya + 4 aplikasi jalan sendiri-sendiri → nyambung
    b.js(f"tl.to('#{bt}', {{y:-338, scale:.52, duration:.6, ease:'power3.inOut'}}, F({b.L(t_int2 - 0.1)})); FOUT('#{th}', {b.L(t_int2 - 0.1)}, .35);")
    kamus(b, 'g06km', 520, 214, 880, 'Nyambungin aplikasi yang jalan sendiri-sendiri, supaya <b>datanya ngalir otomatis</b>',
          t_art - 0.15, out=t_ham - 0.3)
    apps = [('chat', 'Chat', 330, 612, -9), ('graph', 'Spreadsheet', 790, 712, 7), ('book', 'Pembukuan', 1150, 600, -6), ('mail', 'Email', 1600, 700, 10)]
    TS = 124
    for k, (ic, nm, cx, cy, rot) in enumerate(apps):
        b.raw(f'<div class="abs x" id="g06a{k}" style="left:{cx - 110}px;top:{cy - TS / 2:.0f}px;width:220px;text-align:center">'
              f'<span class="tile" id="g06at{k}" style="margin:0 auto;width:{TS}px;height:{TS}px;border-radius:34px">{icon(ic, 60)}</span>'
              f'<div style="margin-top:14px;font:700 25px Inter">{nm}</div></div>')
        b.js(f"gsap.set('#g06a{k}', {{rotation:{rot}}}); POP('#g06a{k}', {b.L(t_apl - 0.1 + k * 0.14)}, {{from:.5}});"
             f"tl.to('#g06a{k}', {{rotation:{-rot * 0.5}, duration:.35, ease:'sine.inOut', yoyo:true, repeat:1}}, F({b.L(t_sen - 0.1 + k * 0.08)}));"
             f"tl.to('#g06a{k}', {{rotation:0, duration:.5, ease:'back.out(1.6)'}}, F({b.L(t_nga - 0.2)}));")
        b.out(f'#g06a{k}', t_ham - 0.3)
    sfx(b, t_apl - 0.1, 'pop.mp3', -10)
    b.ilus('ILUSTRASI', t=t_apl)
    # garis nyambungin (antar pusat ubin), tergambar pas 'ngalir'
    for k in range(3):
        (_, _, xa, ya, _), (_, _, xb, yb, _) = apps[k], apps[k + 1]
        xa2, xb2 = xa + TS / 2 + 8, xb - TS / 2 - 8
        mx = (xa2 + xb2) / 2
        wid = b.wire(f'M{xa2:.0f} {ya} C{mx:.0f} {ya} {mx:.0f} {yb} {xb2:.0f} {yb}', t_nga - 0.1 + k * 0.12, dur=.5)
        b.raw(f'<div class="pulse x" id="g06p{k}"></div>')
        b.js(f"TRAVEL('#g06p{k}', '#{wid}', {b.L(t_oto + k * 0.25)}, .6); TRAVEL('#g06p{k}', '#{wid}', {b.L(t_satu + k * 0.25)}, .6);")
        b.out(f'#{wid}', t_ham - 0.3)
    b.lit('[id^=g06at]', t_nga + 0.2)
    b.pulse('[id^=g06at]', t_oto, 1.1)
    sfx(b, t_nga, 'chime.mp3', -13)
    chiprow(b, 840, [dict(i='g06c1', text='Jalan sendiri-sendiri', ic='x', cls='sm bad', t=t_jal - 0.1, out=t_sup - 0.1),
                     dict(i='g06c2', text='Datanya ngalir otomatis', ic='zap', cls='sm on', t=t_nga + 0.1, out=t_ham - 0.3)])
    # ── fase 3: hampir semua project → ujung-ujungnya integrasi
    LY = 560
    offs = [(-80, -7), (70, 6), (-50, -4), (90, 8), (-70, -6), (50, 5)]
    for k, (ic, nm) in enumerate(PROJ6):
        cx = 960 + (k - 2.5) * 270
        dy, rot = offs[k]
        b.raw(f'<div class="abs x" id="g06q{k}" style="left:{cx - 120:.0f}px;top:{LY - 56}px;width:240px;text-align:center">'
              f'<span class="tile" id="g06qt{k}" style="margin:0 auto;width:112px;height:112px;border-radius:32px">{icon(ic, 54)}</span>'
              f'<div style="margin-top:14px;font:700 22px/1.2 Inter"><span class="goldtxt" style="font-family:Unbounded">{k + 1}</span> {nm}</div></div>')
        b.js(f"gsap.set('#g06q{k}', {{y:{dy}, rotation:{rot}}}); POP('#g06q{k}', {b.L(t_sem - 0.15 + k * 0.08)}, {{from:.5}});"
             f"tl.to('#g06q{k}', {{y:0, rotation:0, duration:.6, ease:'back.out(1.3)'}}, F({b.L(t_uju - 0.1 + abs(k - 2.5) * 0.04)}));")
    b.wires.append(f'<path id="g06lnp" d="M200 {LY} L1720 {LY}" style="stroke:none"/>')
    ln = b.wire(f'M200 {LY} L1720 {LY}', t_uju + 0.35, dur=.7)
    b.raw('<div class="pulse x" id="g06pl"></div>')
    b.js(f"TRAVEL('#g06pl', '#g06lnp', {b.L(t_int3 - 0.9)}, .8); ON('[id^=g06qt]', {b.L(t_int3 - 0.15)});"
         f"tl.fromTo('#{bt}', {{scale:.52}}, {{scale:.58, duration:.16, ease:'power2.out', yoyo:true, repeat:1, immediateRender:false}}, F({b.L(t_int3)}));")
    chiprow(b, 760, [dict(i='g06c3', text='Ujung-ujungnya soal integrasi', ic='link', cls='on', t=t_int3 - 0.2)])
    sfx(b, t_int3 - 0.15, 'chime.mp3', -12)
    _ = ln
    b.build()


# ═══════════════════════════ g07-copas (BENANG MERAH) ═══════════════════════════
def _appwin(p, ic, title, tag, body, foot=''):
    return (f'<div class="p1aw" id="{p}"><div class="p1awh"><span class="tile" id="{p}t">{icon(ic, 26, 2)}</span>'
            f'<div><div class="p1awt">{esc(title)}</div><div class="p1awg">{esc(tag)}</div></div></div>'
            f'<div class="p1awb">{body}</div>{foot}</div>')


def g07():
    """ADEGAN BENANG MERAH: Chat pesanan (WhatsApp) → Excel → Aplikasi pembukuan, panah merah putus-putus 'copy-paste' tergambar tepat kata.
    'nanya status' → gelembung pelanggan; 'buka tiga aplikasi' → kursor loncat 3 jendela; 'gak saling nyambung' → tanda × di panah;
    'berantakan' → jendela miring acak; chip merah Data hilang (baris pembukuan hilang) · Data salah (sel Excel merah) · Waktu habis."""
    t0, t1 = T('g07-copas')
    b = G('g07-copas', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_coba, t_pes, t_mas, t_wa = at('coba lihat', 75.5), at('pesanan masuk', 77), at('masuk', 77.6), at('WhatsApp', 78)
    t_adm, t_nya, t_dat, t_exc = at('admin', 78.8), at('nyalain', 79), at('datanya', 79.5), at('Excel', 80.2)
    t_sama, t_dik, t_ul, t_apl, t_buku = at('data yang sama', 81.5), at('diketik', 82.3), at('ulang', 82.9), at('aplikasi pembukuan', 83.3), at('pembukuan', 83.8)
    t_plg, t_sts = at('pelangganannya', 84.7), at('status', 85.3)
    t_buka, t_tiga, t_aplk, t_dulu, t_nyari, t_jaw = (at('buka', 86.6), at('tiga', 86.9), at('aplikasi', 87.2), at('dulu', 87.7),
                                                     at('nyari', 88.3), at('jawabannya', 88.6))
    t_itu, t_sal, t_nyam, t_sin = at('itu yang terjadi', 89.3), at('saling', 91.2), at('nyambung', 91.4), at('sinkronis', 92.4)
    t_pro, t_ber = at('prosesnya', 93.5), at('berantakan', 94.4)
    t_hil, t_sah = at('hilang', 95.8), at('salah', 96.7)
    t_wak, t_hab, t_seb, t_jln = at('waktu orang', 97.4), at('habis', 98), at('sebenarnya', 99.2), at('jalan sendiri', 100)

    b.el('<div class="eyebrow" style="display:inline-flex">Coba lihat bisnis di sekitar kamu</div>', 0, 104, 1920, t=t_coba - 0.1, a='IN',
         o={'y': 18}, i='g07eb1', out=t_pro - 0.3, style='text-align:center')
    b.el('<div class="eyebrow" style="display:inline-flex;border-color:rgba(255,90,78,.5);color:#FFB3AC">Prosesnya jadi berantakan</div>', 0, 104, 1920,
         t=t_ber - 0.25, a='IN', o={'y': 18}, i='g07eb2', style='text-align:center')
    b.ilus('ILUSTRASI · DATA CONTOH', t=t_pes)

    WX, WY, WW, WH = [110, 726, 1342], 168, 468, 480
    RY = [5, 0, -5]
    # jendela 1: chat pesanan
    chat = (f'<div class="p1who">PELANGGAN</div>'
            f'<div class="p1bb" id="g07m0">Kak, pesan 2 kemeja ukuran L, kirim ke Bandung ya</div>'
            f'<div class="p1bb" id="g07m1" style="margin-top:14px">Pesanan saya udah dikirim belum?</div>')
    # jendela 2: Excel
    rows = [('1', 'Kaos M', '3', 'Bekasi'), ('2', 'Celana 30', '1', 'Depok')]
    cells = ''.join(f'<div class="{c}">{v}</div>' for c, v in (('hd n', ''), ('hd', 'PRODUK'), ('hd', 'JML'), ('hd', 'KOTA')))
    for r in rows:
        cells += f'<div class="n">{r[0]}</div><div>{r[1]}</div><div>{r[2]}</div><div>{r[3]}</div>'
    cells += ('<div class="n nw">3</div><div class="nw"><span id="g07e1"></span></div><div class="nw"><span id="g07e2"></span></div>'
              '<div class="nw"><span id="g07e3"></span><span class="p1ty" id="g07ty">Bandug</span></div>')
    xls = f'<div class="p1tbl">{cells}</div>'
    # jendela 3: pembukuan
    jr = [('3 kaos M', 'Rp225.000'), ('1 celana', 'Rp189.000')]
    jrs = ''
    for k, (d, a) in enumerate(jr):
        gone = (f'<div class="p1gone" id="g07gone">{icon("question", 22, 2.2)}Datanya hilang</div>' if k == 1 else '')
        jrs += (f'<div class="p1jr" id="g07j{k}"><span class="ji">{icon("coin", 18, 2)}</span><div class="d"><b>{d}</b><s>PENJUALAN</s></div>'
                f'<span class="a">{a}</span>{gone}</div>')
    jrs += (f'<div class="p1jr nw" id="g07j2"><span class="ji">{icon("coin", 18, 2)}</span><div class="d"><b id="g07jd"></b><s>PENJUALAN</s></div>'
            f'<span class="a" id="g07ja">Rp298.000</span></div>')
    foot = '<div class="p1foot">DATA CONTOH</div>'
    wins = [('wa', 'Chat pesanan', 'WhatsApp', chat, ''), ('graph', 'Data pesanan', 'Excel', xls, foot),
            ('book', 'Pembukuan', 'Aplikasi pembukuan', jrs, foot)]
    t_win = [t_pes - 0.2, t_exc - 0.35, t_apl - 0.3]
    for k, (ic, tt, tg, body, ft) in enumerate(wins):
        b.raw(f'<div class="abs p3" style="left:{WX[k]}px;top:{WY}px;width:{WW}px;height:{WH}px;transform:rotateY({RY[k]}deg) rotateX(3deg)">'
              f'<div class="abs x" id="g07w{k}" style="inset:0">{_appwin(f"g07a{k}", ic, tt, tg, body, ft)}</div></div>')
        b.js(f"IN3('#g07w{k}', {b.L(t_win[k])}, {{ry:{-22 if k < 2 else 22}, rx:9, z:-300, y:50, d:.7}});")
        sfx(b, t_win[k], 'whoosh-short.mp3', -10)
    # chat: pesanan masuk
    b.js(f"IN('#g07m0', {b.L(t_mas - 0.05)}, {{y:20, s:.92, blur:8, d:.35}}); ON('#g07a0t', {b.L(t_wa - 0.1)}); PULSE('#g07a0t', {b.L(t_wa - 0.1)}, 1.15);")
    sfx(b, t_mas, 'pop.mp3', -10)
    # admin (bawah tengah)
    # admin (+ nanti 'buka 3 aplikasi') bawah tengah
    chiprow(b, 712, [dict(i='g07ad', text='Admin', ic='user', t=t_adm - 0.15, out=t_itu - 0.2),
                     dict(i='g07c3', text='Buka 3 aplikasi dulu', ic='app', t=t_tiga - 0.15, out=t_itu - 0.2)])
    # panah copy-paste
    AW = 118
    arrows = []
    for k, (xa, tdraw) in enumerate([(WX[0] + WW + 9, t_nya), (WX[1] + WW + 9, t_dik - 0.05)]):
        aid = f'g07cp{k}'
        arrows.append(aid)
        svg = ARROW_RED.format(w=AW, top=24, l=AW - 16, h0=AW - 26, h1=AW - 8)
        b.raw(f'<div class="p1cp x" id="{aid}" style="left:{xa}px;top:{WY + WH / 2 - 44:.0f}px"><b>copy-paste</b>{svg}</div>')
        b.js(f"tl.set('#{aid}', {{autoAlpha:0}}, 0);"
             f"tl.fromTo('#{aid}', {{autoAlpha:1, clipPath:'inset(0 100% 0 0)'}}, {{autoAlpha:1, clipPath:'inset(0 0% 0 0)', duration:.5, ease:'power2.out', immediateRender:false}}, F({b.L(tdraw)}));")
    b.js(f"PULSE('#g07m0', {b.L(t_nya - 0.05)}, 1.04); PULSE('#g07ad', {b.L(t_nya)}, 1.06);")
    # Excel: baris baru diketik
    d1 = b.type('#g07e1', t_exc + 0.05, 'Kemeja L', 18)
    d2 = b.type('#g07e2', t_exc + 0.1 + d1, '2', 18)
    b.type('#g07e3', t_exc + 0.15 + d1 + d2, 'Bandung', 18)
    b.js(f"tl.set('#g07ty', {{autoAlpha:0}}, 0); ON('#g07a1t', {b.L(t_exc)}); PULSE('#g07a1t', {b.L(t_exc)}, 1.15);"
         f"PULSE('#g07w1', {b.L(t_sama - 0.05)}, 1.03);")
    sfx(b, t_exc + 0.05, 'click-soft.mp3', -12)
    # pembukuan: data yang sama diketik ulang
    b.js(f"IN('#g07j2', {b.L(t_buku - 0.2)}, {{x:-24, y:0, blur:8, d:.35}}); tl.set('#g07ja', {{autoAlpha:0}}, 0);"
         f"FADE('#g07ja', {b.L(t_buku + 0.55)}, .3); ON('#g07a2t', {b.L(t_buku)}); PULSE('#g07a2t', {b.L(t_buku)}, 1.15);")
    b.type('#g07jd', t_buku - 0.05, '2 kemeja L', 20)
    # pelanggan nanya status
    b.js(f"IN('#g07m1', {b.L(t_plg - 0.05)}, {{y:20, s:.92, blur:8, d:.35}}); OFF('#g07a0t, #g07a1t, #g07a2t', {b.L(t_plg - 0.05)});")
    sfx(b, t_plg, 'pop.mp3', -9)
    # admin buka tiga aplikasi: kursor loncat
    cid = b.cursor(860, 760, t=t_buka - 0.4)
    hops = [(0, t_buka), (1, t_aplk - 0.05), (2, t_dulu - 0.05), (1, t_nyari), (0, t_jaw + 0.05)]
    for j, (k, th) in enumerate(hops):
        cx = WX[k] + WW / 2 + 30
        b.move(cid, th - 0.3, round(cx), 300, d=0.3)
        b.lit(f'#g07a{k}', th)
        if j + 1 < len(hops):
            b.unlit(f'#g07a{k}', hops[j + 1][1] - 0.02)
        if j < 3:
            b.click(cid, th - 0.02, f'#g07w{k}')
    b.unlit('#g07a0', t_itu - 0.1)
    b.js(f"FOUT('#{cid}', {b.L(t_itu - 0.2)}, .25);")
    # gak saling nyambung
    for k, aid in enumerate(arrows):
        bx = WX[k] + WW + 9 + AW / 2 - 22
        b.el(icon('x', 24, 3), bx, WY + WH / 2 - 22, 44, 44, cls='badge x', t=t_sal - 0.1, a='POP', i=f'g07bx{k}', style='position:absolute')
    b.js(f"PULSE('#g07cp0, #g07cp1', {b.L(t_sin - 0.1)}, 1.12);")
    sfx(b, t_sal - 0.05, 'impact-bass.mp3', -12)
    chiprow(b, 712, [dict(i='g07c4', text='Aplikasinya gak saling nyambung', ic='link', cls='bad', t=t_nyam - 0.3, out=t_ber - 0.3)])
    # berantakan: jendela miring acak
    for k, (rot, dy) in enumerate([(-4, 18), (3, -12), (-2.5, 22)]):
        b.js(f"tl.to('#g07w{k}', {{rotation:{rot}, y:{dy}, duration:.5, ease:'back.out(2)'}}, F({b.L(t_ber - 0.05 + k * 0.06)}));")
    # data hilang / salah / waktu habis
    b.js(f"tl.set('#g07gone', {{autoAlpha:0}}, 0); POP('#g07gone', {b.L(t_hil - 0.05)}, {{from:.8}});"
         f"POP('#g07ty', {b.L(t_sah - 0.05)}, {{from:.7}}); PULSE('#g07w1', {b.L(t_sah)}, 1.03);")
    chiprow(b, 712, [dict(i='g07c5', text='Data hilang', ic='question', cls='bad', t=t_hil - 0.15),
                     dict(i='g07c6', text='Data salah', ic='alert', cls='bad', t=t_sah - 0.15),
                     dict(i='g07c7', text='Waktu habis', ic='clock', cls='bad', t=t_hab - 0.15)])
    chiprow(b, 812, [dict(i='g07c8', text='Padahal kerjaannya bisa jalan sendiri', ic='zap', cls='on', t=t_seb - 0.1)])
    sfx(b, t_hil - 0.1, 'pop.mp3', -9)
    sfx(b, t_sah - 0.1, 'pop.mp3', -9)
    sfx(b, t_hab - 0.1, 'pop.mp3', -9)
    b.js(f"PULSE('#g07c8', {b.L(t_jln - 0.05)}, 1.05);")
    b.build()


# ═══════════════════════════ a08-masalah (muka) ═══════════════════════════
def a08():
    """Muka. Kiri: kata kinetik 'Masalah paling besar' + chip 'di urusan teknologi bisnis'.
    Kanan: kartu 'Sambil nonton, perhatiin bagian mana dari tiap project yang ngilangin kerjaan [copy-paste]' + mini benang merah
    (3 ubin + panah merah) yang panahnya hilang pas 'ngilangin'."""
    t0, t1 = T('a08-masalah')
    f = Face('a08-masalah', t0, t1)
    css(f)
    _shade(f, 'a08sh', t0 + 0.05)
    t_mas, t_pal, t_bes = at('masalah', 102), at('paling', 102.6), at('besar', 102.9)
    t_uru, t_tek = at('urusan', 103.3), at('teknologi', 103.7)
    t_coba, t_per, t_set, t_ngi, t_ker, t_copy = (at('coba perhatiin', 106.3), at('perhatiin', 106.6), at('setiap', 108), at('ngilangin', 108.9),
                                                 at('kerjaan', 109.4), at('copy', 110))
    f.kw([('Masalah', 0), ('paling', 0), ('besar', 1)], 56, 300, [t_mas - 0.12, t_pal - 0.12, t_bes - 0.12], w=390, size=60)
    f.chip('Di urusan teknologi bisnis', 56, 540, t=t_uru - 0.1, cls='sm', i='a08ch', o={'y': 16})
    f.js(f"PULSE('#a08ch', {f.L(t_tek)}, 1.05);")
    arr = ARROW_RED.format(w=54, top=0, l=40, h0=34, h1=48)
    mini = ''
    for k, ic in enumerate(['wa', 'graph', 'book']):
        mini += f'<span class="tile" id="a08t{k}" style="width:66px;height:66px;border-radius:20px">{icon(ic, 32)}</span>'
        if k < 2:
            mini += f'<span id="a08ar{k}" style="position:relative;display:inline-block;width:54px;height:40px">{arr}</span>'
    card = (f'<div class="row" style="gap:14px"><span class="tile on" id="a08eye" style="width:62px;height:62px;border-radius:18px">{icon("eye", 32)}</span>'
            f'<span class="k">SAMBIL NONTON</span></div>'
            f'<div id="a08tx" style="margin-top:18px;font:700 28px/1.34 Inter">Perhatiin bagian mana dari tiap project yang ngilangin kerjaan '
            f'<span class="hlw" id="a08h"><i></i><b>copy-paste</b></span></div>'
            f'<div class="row" id="a08mini" style="gap:6px;margin-top:22px;justify-content:center">{mini}</div>')
    f.glass(1470, 220, 404, None, card, t=t_coba - 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a08R')
    f.js(f"PULSE('#a08eye', {f.L(t_per)}, 1.14); IN('#a08mini', {f.L(t_set - 0.1)}, {{y:16, blur:6}});"
         f"tl.to('#a08ar0, #a08ar1', {{autoAlpha:0, scaleX:.2, duration:.35, ease:'power2.in'}}, F({f.L(t_ngi + 0.05)}));"
         f"ON('#a08t0, #a08t1, #a08t2', {f.L(t_ker - 0.1)}); HLW('#a08h', {f.L(t_copy - 0.15)});")
    sfx(f, t_ngi + 0.05, 'whoosh-short.mp3', -12)
    f.build()


ALL = [g02, a03, g04, g05, g06, g07, a08]
