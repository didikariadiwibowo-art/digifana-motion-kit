#!/usr/bin/env python3
"""Agen 4 — project 4 lanjutan + project 5 (489,1–666,1 dtk): g31-lead, g32-meeting, g33-konten, g34-konversi, a35-besar,
g36-dokumen, g37-jebakan, a39-kebablasan, g40-tips.
Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya ikut beats_p0 + acuan 15 NOV / 2 DES (pola Nate Herk, brand DIGIFANA).
Contoh bisnis karangan = toko online (e-book 'Panduan Jualan Online'), semua UI karangan berlabel ILUSTRASI / DATA CONTOH.
w38-xml (di antara g37 dan a39) punya koordinator: g37 berakhir bersih (G→G potong), a39 = muka."""
import json
import re

from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx, _zfix
from timeline import T

# bayangan tipis kiri-kanan buat beat muka (tengah = muka, bersih)
SHADE_LR = ('linear-gradient(90deg,rgba(6,6,6,.74) 0%,rgba(6,6,6,.3) 21%,rgba(6,6,6,0) 30%,rgba(6,6,6,0) 70%,'
            'rgba(6,6,6,.34) 76%,rgba(6,6,6,.78) 100%)')
SHADE_R = 'linear-gradient(90deg,rgba(6,6,6,0) 0%,rgba(6,6,6,0) 70%,rgba(6,6,6,.4) 76%,rgba(6,6,6,.8) 100%)'
ARROW_R = ('<svg width="{w}" height="{h}" viewBox="0 0 56 40"><path d="M3 20 H49 M36 7 L50 20 L36 33" stroke="currentColor" stroke-width="4" '
           'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
SWAP = ('<svg width="64" height="48" viewBox="0 0 64 48" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" '
        'stroke-linejoin="round"><path d="M6 15h50M44 4l12 11-12 11"/><path d="M58 33H8M20 22 8 33l12 11"/></svg>')

# ═══════════════════════════ CSS bersama file ini (prefix p4) ═══════════════════════════
P4CSS = (
    '.p4bar{height:46px;display:flex;align-items:center;gap:14px;padding:0 18px;background:linear-gradient(#1f1f21,#17171a);'
    'border-bottom:1px solid rgba(255,255,255,.08)}'
    '.p4dots{display:flex;gap:8px}.p4dots i{width:12px;height:12px;border-radius:50%;background:#3b3b3e}'
    '.p4url{display:flex;align-items:center;gap:8px;height:28px;padding:0 12px;border-radius:8px;background:rgba(255,255,255,.06);'
    'font:400 15px Mono;color:rgba(255,255,255,.55)}'
    '.p4lb{font:400 15px Mono;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.5)}'
    '.p4il{font:400 14px Mono;letter-spacing:.16em;color:rgba(255,255,255,.42);text-transform:uppercase}'
    '.p4kt{font:700 50px/1.1 Unbounded;letter-spacing:-.035em;margin-top:8px;color:#fff}'
    '.p4kd{font:400 30px/1.42 Inter;color:rgba(255,255,255,.8);margin-top:14px}'
    '.p4mini{display:flex;align-items:center;gap:14px;font:700 26px Inter;color:#fff;white-space:nowrap}'
    '.p4mini .tile{width:64px;height:64px;border-radius:18px}'
    '.p4sw{display:flex;align-items:center;gap:26px;margin-top:24px}.p4sw>svg{color:#FF991C;flex:none}'
    '.kw .r{color:#FF6B5E}'
)


def css(b):
    if P4CSS not in b.css:
        b.css.append(P4CSS)


def _hl(text, pre):
    """'teks [kunci]' -> html dengan span stabilo HLW (id {pre}h1..), balikin (html, jumlah)"""
    k = [0]

    def rep(m):
        k[0] += 1
        return f'<span class="hlw" id="{pre}h{k[0]}"><i></i><b>{esc(m.group(1))}</b></span>'
    return re.sub(r'\[(.+?)\]', rep, esc(text)), k[0]


def kamus(b, x, y, w, term, defn, t, t_term, t_def, hl=None, i=None, extra='', o=None):
    """kartu kaca 'kamus' (benang merah): label mono ARTINYA + istilah + definisi. '[kata]' di definisi -> stabilo pas hl.
    Id: {i} (kartu), {i}t (istilah), {i}d (definisi), {i}h1.. (stabilo)."""
    i = i or b.nid('km')
    dh, k = _hl(defn, i)
    inner = (f'<div class="k">ARTINYA</div><div class="p4kt" id="{i}t">{esc(term)}</div>'
             f'<div class="p4kd" id="{i}d">{dh}</div>{extra}')
    b.glass(x, y, w, None, inner, t=t, cls='solid pad', o=o or {'ry': -20, 'rx': 7, 'z': -220, 'y': 36}, i=i, style='padding:30px 38px')
    b.js(f"IN('#{i}t', {b.L(t_term)}, {{y:18, blur:10}}); IN('#{i}d', {b.L(t_def)}, {{y:16, blur:8}});")
    hl = hl if isinstance(hl, (list, tuple)) else [hl] * k
    for n in range(k):
        if hl[n] is not None:
            b.js(f"HLW('#{i}h{n + 1}', {b.L(hl[n])});")
    return i


def cchip(b, text, y, t, ic=None, cls='', i=None, out=None, x=0, w=1920):
    """chip di tengah baris (lebar w mulai x). Id chip-nya {i}c (buat lit/pulse)."""
    i = i or b.nid('cc')
    ci = f'<span class="ci">{icon(ic, 28 if "sm" not in cls else 22, 2)}</span>' if ic else ''
    pad = '' if ic else 'style="padding-left:18px"'
    inner = f'<div class="chip {cls}" id="{i}c" style="position:relative">{ci}<span {pad}>{text}</span></div>'
    return b.el(inner, x, y, w, None, cls='abs', t=t, a='IN', o={'y': 20}, out=out, i=i, style='display:flex;justify-content:center')


def kwc(f, parts, x, y, times, w=400, size=56, i=None):
    """kata kinetik muka dengan warna per kata: parts = [(teks, ''|'a'|'r')] (a = emas, r = merah)"""
    i = i or f.nid('k')
    spans = ''.join(f'<span class="{c}">{esc(tx)} </span>' for tx, c in parts)
    f.body.append(f'<div id="{i}" class="kw x" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px">{spans}</div>')
    f.js(f"WORDS('#{i} span', {json.dumps([f.L(t) for t in times])});")
    return i


def draw_ease(b, sel, t, d, ease='power2.in'):
    """garis SVG tergambar dengan ease bebas (DRAW bawaan = power2.inOut)"""
    b.js(f"(function(){{const el=$('{sel}'); const L=el.getTotalLength(); el.style.strokeDasharray=L; el.style.strokeDashoffset=L;"
         f"tl.set(el,{{autoAlpha:0}},0); tl.set(el,{{autoAlpha:1}},F({b.L(t)}));"
         f"tl.to(el,{{strokeDashoffset:0, duration:{d:.2f}, ease:'{ease}'}},F({b.L(t)}));}})();")


# ═══════════════════════════ g31-lead ═══════════════════════════
G31CSS = (
    '.g31cv{flex:none;width:146px;height:196px;border-radius:8px 18px 18px 8px;background:linear-gradient(160deg,#FFD08A,#FF991C 55%,#D9780A);'
    'color:#0A0A0A;padding:16px 14px;display:flex;flex-direction:column;justify-content:space-between;'
    'box-shadow:inset 7px 0 0 rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.5)}'
    '.g31cv b{font:700 18px/1.18 Unbounded;letter-spacing:-.02em}'
    '.g31fr{display:inline-flex;height:32px;align-items:center;padding:0 12px;border-radius:8px;background:rgba(255,153,28,.16);'
    'border:1.5px solid rgba(255,153,28,.6);font:700 15px Inter;letter-spacing:.14em;color:#FF991C}'
    '.g31tt{margin-top:12px;font:700 27px/1.25 Inter;color:#fff}'
    '.g31in{margin-top:20px;height:62px;border-radius:14px;background:rgba(0,0,0,.35);border:1.5px solid rgba(255,255,255,.12);'
    'display:flex;align-items:center;gap:12px;padding:0 18px}'
    '.g31in span{font:400 14px Mono;letter-spacing:.1em;color:rgba(255,255,255,.45);width:132px;flex:none;text-transform:uppercase}'
    '.g31in b{font:400 24px Mono;color:#fff;letter-spacing:.02em;white-space:nowrap}'
    '.g31bt{position:relative;margin-top:22px;height:64px;border-radius:999px;background:#FF991C;color:#0A0A0A;font:700 24px Inter;'
    'box-shadow:0 0 30px rgba(255,153,28,.45)}'
    '.g31bt>span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:10px}'
    '.g31bt.done{background:#3DDC84;box-shadow:0 0 30px rgba(61,220,132,.4)}'
    '.g31crl{margin-top:12px;text-align:center;font:600 34px Unbounded}'
    '.g31crs{text-align:center;font:400 20px Inter;color:rgba(255,255,255,.6);margin-top:4px}'
    '.g31bd{display:flex;align-items:center;justify-content:center;width:58px;height:58px;border-radius:50%;background:#FF991C;color:#0A0A0A;'
    'font:700 21px Unbounded;box-shadow:0 0 0 4px #0A0A0A,0 0 24px rgba(255,153,28,.7)}'
    '.g31kc{display:flex;align-items:center;gap:14px;padding:12px 22px 12px 12px;border-radius:20px;background:linear-gradient(165deg,#262626,#141414);'
    'border:1.5px solid rgba(255,170,70,.85);box-shadow:0 0 30px rgba(255,153,28,.3),0 20px 40px rgba(0,0,0,.6);white-space:nowrap}'
    '.g31kc .tile{width:52px;height:52px;border-radius:15px}'
    '.g31kc b{display:block;font:700 22px Inter;color:#fff}.g31kc i{display:block;font:400 15px Mono;font-style:normal;color:rgba(255,255,255,.55);margin-top:3px}'
    '.g31slot{position:relative;margin-top:16px}.g31sk{position:absolute;inset:0;border-radius:18px;border:1.5px dashed rgba(255,255,255,.14)}'
    '.g31rr{position:relative;display:flex;align-items:center;gap:18px;padding:14px 18px;border-radius:18px;background:rgba(255,255,255,.04);'
    'border:1.5px solid rgba(255,255,255,.09)}'
    '.g31rr .tile{width:60px;height:60px;border-radius:17px}'
    '.g31rv{font:700 27px/1.25 Inter;color:#fff;margin-top:4px}'
    '.g31ph{position:absolute;inset:0;border-radius:56px;background:#050505;border:2px solid rgba(255,255,255,.22);'
    'box-shadow:inset 0 0 0 9px #151517,0 40px 100px rgba(0,0,0,.8),0 0 60px rgba(255,153,28,.14);overflow:hidden}'
    '.g31sc{position:absolute;inset:11px;border-radius:46px;background:radial-gradient(ellipse at 50% 0%,rgba(255,153,28,.2),rgba(18,18,20,1) 62%)}'
    '.g31nt{position:absolute;left:50%;top:22px;width:108px;height:30px;margin-left:-54px;border-radius:16px;background:#000}'
    '.g31who{position:absolute;left:0;right:0;top:84px;display:flex;flex-direction:column;align-items:center;gap:10px}'
    '.g31who b{font:600 30px Unbounded;color:#fff}'
    '.g31no{position:absolute;left:30px;right:30px;top:262px;padding:18px;border-radius:24px;background:rgba(44,44,46,.94);'
    'border:1.5px solid rgba(255,255,255,.14);box-shadow:0 20px 40px rgba(0,0,0,.5)}'
    '.g31ap{width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;flex:none;'
    'background:rgba(61,220,132,.16);color:#3DDC84;border:1px solid rgba(61,220,132,.5)}'
    '.g31nh{margin-top:12px;font:700 24px Inter;color:#fff}'
    '.g31nb{margin-top:6px;font:400 21px/1.38 Inter;color:rgba(255,255,255,.8)}'
    '.g31fu{position:absolute;left:30px;right:30px;top:560px;height:62px;border-radius:999px;background:#FF991C;color:#0A0A0A;'
    'display:flex;align-items:center;justify-content:center;gap:10px;font:700 23px Inter;box-shadow:0 0 30px rgba(255,153,28,.45)}'
)


def g31():
    """Alur lead magnet (DATA CONTOH): halaman e-book gratis + form → klik Download → kartu kamus LEAD MAGNET → kontak terbang ke CRM
    → kartu 'Ringkasan AI' 3 baris tepat kata → kartu geser kiri, ponsel sales nerima notifikasi WhatsApp → 2 chip 'sales udah tahu'."""
    t0, t1 = T('g31-lead')
    b = G('g31-lead', t0, t1)
    css(b)
    b.css.append(G31CSS)
    t_mis, t_ada, t_down = at('Misalkan contohnya', 489), at('Ada orang', 490.5), at('download e-book', 491)
    t_ebook, t_bisa, t_lead = at('e-book gratis ini', 493), at('bisa disebut', 494.3), at('lead magnet', 495)
    t_yaitu, t_tukar, t_data = at('yaitu barang', 496), at('ditukar', 497), at('data kontak', 497.8)
    t_beg, t_didl, t_datanya, t_crm = at('Begitu dia', 499), at('didownload', 499.5), at('datanya kan', 500), at('CRM', 500.9)
    t_ai, t_ring = at('AI bikin', 502), at('ringkasan', 502.4)
    t_iklan, t_klik, t_dl2 = at('iklan mana', 504), at('klik apa', 505), at('download apa', 506)
    t_ring2, t_kirim, t_sales = at('ringkasan itu', 506.9), at('dikirim', 507.7), at('sales', 508.5)
    t_follow, t_udah, t_tahu2 = at('nge-follow', 509.4), at('udah tahu', 510.4), at('Tahu sumber', 512)

    b.el('<i></i>MISALNYA', 110, 84, cls='eyb', t=t_mis - 0.05, o={'y': 14}, i='g31eb', out=t_ring2 - 0.25)
    b.ilus('ILUSTRASI · DATA CONTOH', t=t_mis + 0.4)
    # ── fase 1: halaman e-book gratis (website karangan)
    LX, LY, LW = 110, 170, 540
    form = (f'<div class="p4bar"><span class="p4dots"><i></i><i></i><i></i></span><span class="p4url">{icon("globe", 15, 2)}Website kamu</span></div>'
            f'<div style="padding:24px 28px 26px">'
            f'<div class="row" style="gap:22px;align-items:center">'
            f'<div class="g31cv" id="g31cv"><span>{icon("book", 40, 2)}</span><b>Panduan<br>Jualan<br>Online</b></div>'
            f'<div><div class="g31fr" id="g31fr">GRATIS</div><div class="g31tt">E-book<br>Panduan Jualan Online</div></div></div>'
            f'<div class="g31in"><span>Email</span><b id="g31ty1"></b></div>'
            f'<div class="g31in"><span>No. WhatsApp</span><b id="g31ty2"></b></div>'
            f'<div class="g31bt" id="g31bt"><span id="g31b1">{icon("download", 24, 2.2)}Download gratis</span>'
            f'<span id="g31b2">{icon("check", 24, 2.6)}Berhasil diunduh</span></div></div>')
    b.raw(f'<div class="abs p3" style="left:{LX}px;top:{LY}px;width:{LW}px;transform:rotateY(7deg) rotateX(3deg)">'
          f'<div class="gl solid x" id="g31lp" style="position:relative;overflow:hidden;padding:0">{form}</div></div>')
    b.js(f"IN3('#g31lp', {b.L(t_mis + 0.05)}, {{ry:28, rx:9, z:-300, y:50, d:.75}});")
    sfx(b, t_mis + 0.05, 'whoosh-short.mp3', -9)
    b.js(f"TYPE('#g31ty1', {b.L(t_ada - 0.4)}, '•••••••@•••••', 34); TYPE('#g31ty2', {b.L(t_ada + 0.02)}, '08•• •••• ••••', 34);"
         f"gsap.set('#g31b2', {{autoAlpha:0}});")
    # kursor diangkat translateZ biar gak ketutup tepi bawah kartu 3D yang condong maju; posisi dikompensasi (_zfix)
    cid = b.cursor(*_zfix(700, 860), t=t_ada - 0.3)
    b.js(f"gsap.set('#{cid}, #{cid}r', {{z:90}});")
    b.move(cid, t_ada - 0.1, *_zfix(404, 652), d=0.6)
    b.click(cid, t_down - 0.04, '#g31bt')
    b.js(f"tl.to('#g31b1', {{autoAlpha:0, duration:.15}}, F({b.L(t_down + 0.12)})); tl.to('#g31b2', {{autoAlpha:1, duration:.2}}, F({b.L(t_down + 0.18)}));"
         f"ON('#g31bt', {b.L(t_down + 0.12)}, 'done'); FOUT('#{cid}', {b.L(t_down + 0.9)}, .25);"
         f"PULSE('#g31cv', {b.L(t_ebook - 0.05)}, 1.08); PULSE('#g31fr', {b.L(t_ebook + 0.3)}, 1.15);")
    # kamus LEAD MAGNET
    swap = (f'<div class="p4sw" id="g31sw"><span class="p4mini"><span class="tile" id="g31sw1">{icon("gift", 32)}</span>E-book gratis</span>{SWAP}'
            f'<span class="p4mini"><span class="tile" id="g31sw2">{icon("user", 32)}</span>Data kontak</span></div>')
    km = kamus(b, 730, 236, 1080, 'Lead magnet', 'Barang gratis yang ditukar sama [data kontak calon pembeli]', t_bisa - 0.1, t_lead - 0.12,
               t_yaitu - 0.12, hl=t_data - 0.05, i='g31km', extra=swap)
    b.js(f"IN('#g31sw', {b.L(t_tukar - 0.15)}, {{y:14, blur:8}}); ON('#g31sw1', {b.L(t_tukar)}); ON('#g31sw2', {b.L(t_data)});"
         f"PULSE('#g31sw2', {b.L(t_data)}, 1.12);")
    b.out(f'#{km}', t_beg - 0.25)
    # ── fase 2: kontak masuk CRM → AI bikin ringkasan
    w1 = b.wire('M652 470 L776 470', t_didl - 0.15, dur=0.4)
    kc = f'<div class="g31kc"><span class="tile on">{icon("user", 28)}</span><div><b>Calon pembeli baru</b><i>EMAIL · NO. WA</i></div></div>'
    b.el(kc, 420, 430, cls='abs', t=t_didl - 0.15, a='POP', o={'from': .6}, i='g31kt')
    b.js(f"tl.to('#g31kt', {{x:395, y:0, scale:.3, autoAlpha:0, duration:.5, ease:'power2.in'}}, F({b.L(t_datanya + 0.25)}));")
    crm = (f'<div class="tile" id="g31crt" style="width:150px;height:150px;border-radius:40px;margin:0 auto">{icon("users", 72)}</div>'
           f'<div class="g31crl">CRM</div><div class="g31crs">data pelanggan</div>')
    b.el(crm, 776, 395, 190, None, cls='abs', t=t_datanya - 0.25, a='POP', o={'from': .5}, i='g31crm')
    b.el('+1', 912, 372, cls='g31bd', t=t_crm - 0.02, a='POP', o={'from': .3}, i='g31bd')
    b.js(f"ON('#g31crt', {b.L(t_crm - 0.05)}); PULSE('#g31crt', {b.L(t_crm - 0.05)}, 1.12);")
    sfx(b, t_crm, 'pop.mp3', -8)
    w2 = b.wire('M968 470 L1078 470', t_ai - 0.35, dur=0.35)
    b.raw('<div class="pulse" id="g31p1"></div><div class="pulse" id="g31p2"></div>')
    b.js(f"TRAVEL('#g31p1', '#{w2}', {b.L(t_ring - 0.1)}, .5);")
    rows = [('target', 'Dari iklan', 'Instagram · promo Desember', t_iklan - 0.15),
            ('cursor', 'Yang diklik', 'Halaman harga, testimoni', t_klik - 0.15),
            ('download', 'Yang di-download', 'Panduan Jualan Online', t_dl2 - 0.15)]
    rh = ''.join(f'<div class="g31slot"><div class="g31sk"></div><div class="g31rr" id="g31r{k}"><span class="tile" id="g31rt{k}">{icon(ic, 30)}</span>'
                 f'<div><div class="p4lb">{lb}</div><div class="g31rv">{v}</div></div></div></div>' for k, (ic, lb, v, _) in enumerate(rows))
    card = (f'<div class="row" style="gap:18px"><span class="tile on" id="g31rkt" style="width:74px;height:74px;border-radius:21px">{icon("sparkles", 38)}</span>'
            f'<div><div style="font:600 34px Unbounded;letter-spacing:-.02em">Ringkasan AI</div>'
            f'<div class="p4il" style="margin-top:6px">calon pembeli baru · data contoh</div></div></div>{rh}')
    b.raw(f'<div class="abs p3" id="g31rw" style="left:1080px;top:186px;width:740px">'
          f'<div class="gl solid x" id="g31rk" style="position:relative;padding:28px 30px 30px">{card}</div></div>')
    b.js("gsap.set('#g31rw', {rotationY:-6, rotationX:3});")
    b.js(f"IN3('#g31rk', {b.L(t_ai - 0.15)}, {{ry:-26, rx:8, z:-260, y:40, d:.7}}); PULSE('#g31rkt', {b.L(t_ring)}, 1.12);")
    sfx(b, t_ai - 0.15, 'whoosh-short.mp3', -10)
    for k, (_, _, _, tt) in enumerate(rows):
        b.js(f"IN('#g31r{k}', {b.L(tt)}, {{x:30, y:0, blur:8, d:.4}}); ON('#g31rt{k}', {b.L(tt + 0.1)}); PULSE('#g31rt{k}', {b.L(tt + 0.1)}, 1.12);")
    # ── fase 3: ringkasan dikirim ke ponsel sales
    tx = t_ring2 - 0.2
    b.js(f"OUT3('#g31lp', {b.L(tx)}, {{ry:-24, z:-260}}); OUT('#g31crm, #g31bd, #g31kt', {b.L(tx)}); FOUT('#{w1}, #{w2}', {b.L(tx)}, .25);"
         f"tl.to('#g31rw', {{x:-800, rotationY:6, duration:.8, ease:'power3.inOut'}}, F({b.L(tx + 0.05)}));")
    phone = (f'<div class="g31ph"><div class="g31sc"></div><div class="g31nt"></div>'
             f'<div class="g31who"><span class="tile" style="width:80px;height:80px;border-radius:24px">{icon("user", 40)}</span>'
             f'<b>Sales</b><span class="p4il">ponsel sales</span></div>'
             f'<div class="g31no" id="g31no"><div class="row" style="gap:10px"><span class="g31ap">{icon("wa", 20, 2)}</span>'
             f'<span class="p4lb" style="font-size:14px">WhatsApp</span><span class="p4il" style="margin-left:auto;font-size:13px">sekarang</span></div>'
             f'<div class="g31nh">Calon pembeli baru</div>'
             f'<div class="g31nb">Dari iklan Instagram · klik halaman harga &amp; testimoni · download Panduan Jualan Online</div></div>'
             f'<div class="g31fu" id="g31fu">{icon("chat", 24, 2.2)}Follow-up</div></div>')
    b.raw(f'<div class="abs p3" style="left:1250px;top:150px;width:360px;height:690px;transform:rotateY(-8deg) rotateX(3deg)">'
          f'<div class="abs x" id="g31phw" style="inset:0">{phone}</div></div>')
    b.js(f"IN3('#g31phw', {b.L(t_ring2 + 0.15)}, {{ry:-30, rx:8, z:-300, y:60, d:.7}});")
    sfx(b, t_ring2 + 0.15, 'whoosh-short.mp3', -10)
    w3 = b.wire('M1034 430 L1236 430', t_kirim - 0.3, dur=0.35)
    b.js(f"TRAVEL('#g31p2', '#{w3}', {b.L(t_kirim - 0.05)}, .45); IN('#g31no', {b.L(t_kirim + 0.32)}, {{y:-30, s:.9, blur:8, d:.45}});"
         f"PULSE('#g31phw', {b.L(t_sales - 0.1)}, 1.03); POP('#g31fu', {b.L(t_follow - 0.1)}, {{from:.6}}); PULSE('#g31fu', {b.L(t_udah)}, 1.06);")
    sfx(b, t_follow - 0.1, 'pop.mp3', -10)
    sfx(b, t_kirim + 0.32, 'chime.mp3', -12)
    b.chip('Sales udah tahu harus ngomong apa', 280, 700, t=t_udah - 0.15, ic='chat', cls='on', i='g31c1')
    b.chip('Tahu sumber datanya dari mana', 280, 792, t=t_tahu2 - 0.12, ic='target', i='g31c2')
    b.build()


# ═══════════════════════════ g32-meeting ═══════════════════════════
def g32():
    """Judul 'Banyak bisnis jualannya lewat meeting atau telepon' → hub tengah (meet + phone), pil negosiasi / presentasi penawaran
    → chip 'banyak langkah yang bisa diotomasi' → 3 satelit nyala tepat kata (jadwal · bahan · rangkum obrolan)."""
    t0, t1 = T('g32-meeting')
    b = G('g32-meeting', t0, t1)
    css(b)
    t_ban, t_meet, t_tel = at('Banyak juga bisnis', 513.8), at('meeting', 515.6), at('telpon', 516.2)
    t_nego, t_pres = at('negosiasi', 517.1), at('presentasi penawaran', 518.4)
    t_sek, t_lang, t_oto = at('Di sekitar', 519.5), at('langkah', 520.9), at('diotomasi', 521.6)
    t_jad, t_bah, t_rang = at('ngatur jadwal', 522.8), at('nyiapin bahan', 523.7), at('ngerangkum', 524.8)
    b.head('Banyak bisnis jualannya lewat [meeting] atau [telepon]', t_ban - 0.05, y=58, size=52, hl=[t_meet - 0.05, t_tel - 0.05])
    ctr = (f'<div class="row" style="gap:14px"><span class="tile on" id="g32t1" style="width:90px;height:90px;border-radius:26px">{icon("meet", 46)}</span>'
           f'<span class="tile on" id="g32t2" style="width:90px;height:90px;border-radius:26px">{icon("phone", 44)}</span></div>'
           f'<div style="font:700 29px/1.18 Unbounded;text-align:center;margin-top:16px;letter-spacing:-.01em">Meeting /<br>telepon</div>')
    oto = '<span style="font:400 15px Mono;letter-spacing:.16em;color:#FF991C">OTOMATIS</span>'
    sats = [dict(icon='calendar', label='Ngatur jadwal', t=t_jad - 0.35, ang=180, on=t_jad + 0.05, pulse=t_jad - 0.3, sub=oto),
            dict(icon='slides', label='Nyiapin bahan', t=t_bah - 0.35, ang=90, on=t_bah + 0.05, pulse=t_bah - 0.3, sub=oto),
            dict(icon='list', label='Rangkum obrolan', t=t_rang - 0.35, ang=0, on=t_rang + 0.05, pulse=t_rang - 0.3, sub=oto)]
    sid = b.hub({'html': ctr, 't': t_meet - 0.25}, sats, cx=960, cy=520, rx=620, ry=260, csize=320, ssize=124, lbl=30)
    b.pulse('#g32t2', t_tel - 0.05, 1.15)
    sfx(b, t_meet - 0.2, 'pop.mp3', -8)
    # fase 1: dua contoh jualan lewat meeting / telepon
    b.chip('Negosiasi harga', 380, 483, t=t_nego - 0.12, ic='coin', i='g32p1', out=t_sek - 0.15)
    b.chip('Presentasi penawaran', 1140, 483, t=t_pres - 0.12, ic='slides', i='g32p2', out=t_sek - 0.15)
    # fase 2: langkah di sekitarnya bisa diotomasi
    b.pulse(f'#{sid}cc', t_sek, 1.05)
    cchip(b, 'Banyak langkah yang bisa diotomasi', 250, t_lang - 0.15, ic='zap', i='g32ch')
    b.lit('#g32chc', t_oto - 0.05)
    b.pulse('#g32chc', t_oto - 0.05, 1.06)
    b.build()


# ═══════════════════════════ g33-konten ═══════════════════════════
G33CSS = (
    '.g33h{font:600 32px/1.15 Unbounded;letter-spacing:-.025em;color:#fff}'
    '.g33posts{display:flex;gap:16px;margin-top:26px}'
    '.g33p{position:relative;width:236px;height:282px;border-radius:18px;background:#121214;border:1.5px solid rgba(255,255,255,.1);padding:12px;'
    'box-shadow:0 18px 40px rgba(0,0,0,.45)}'
    '.g33pa{display:flex;align-items:center;gap:10px}.g33pa i{width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.16)}'
    '.g33pa b{width:96px;height:10px;border-radius:5px;background:rgba(255,255,255,.18)}'
    '.g33pi{margin-top:12px;height:150px;border-radius:12px;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.55)}'
    '.g33pl{margin-top:14px;height:10px;border-radius:5px;background:rgba(255,255,255,.14)}.g33pl.s{width:60%;margin-top:9px}'
    '.g33st{position:absolute;left:24px;top:112px;padding:8px 12px;border-radius:10px;border:2.5px solid #FF5A4E;background:rgba(40,8,6,.85);'
    'color:#FF8A80;font:700 17px Inter;letter-spacing:.12em;white-space:nowrap;transform:rotate(-10deg);box-shadow:0 0 24px rgba(255,90,78,.4)}'
    '.g33slot{position:relative;margin-top:16px}.g33slot2{position:relative;margin-top:26px}'
    '.g33sk{position:absolute;inset:0;border-radius:20px;border:1.5px dashed rgba(255,255,255,.13)}'
    '.g33rw{position:relative;display:flex;align-items:center;gap:16px;height:68px;padding:0 20px 0 10px;border-radius:20px;'
    'background:rgba(255,255,255,.04);border:1.5px solid rgba(255,255,255,.10);font:700 26px Inter;color:#fff;white-space:nowrap}'
    '.g33rw .ic{display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:14px;flex:none}'
    '.g33rw.ok .ic{background:rgba(61,220,132,.14);border:1.5px solid rgba(61,220,132,.55);color:#3DDC84}'
    '.g33rw.bad{border-color:rgba(255,90,78,.75);background:rgba(255,90,78,.08)}'
    '.g33rw.bad .ic{background:rgba(255,90,78,.16);border:1.5px solid rgba(255,90,78,.6);color:#FF5A4E}'
    '.g33rr{position:relative;display:flex;align-items:center;gap:24px;padding:22px 24px;border-radius:22px;background:rgba(255,255,255,.04);'
    'border:1.5px solid rgba(255,255,255,.10)}'
    '.g33sw{flex:none;width:104px;height:104px;border-radius:30px;display:flex;align-items:center;justify-content:center;color:#fff;'
    'background:radial-gradient(circle at 50% 22%,rgba(255,255,255,.18),rgba(255,255,255,.04) 70%);border:1.5px solid rgba(255,255,255,.18)}'
    '.g33tx{font:700 29px/1.35 Inter;color:#fff}'
    '.g33trk{position:relative;height:64px;margin-top:20px;width:600px}'
    '.g33ln{position:absolute;left:0;top:22px;width:600px;height:5px;border-radius:3px;background:rgba(255,255,255,.22);transform-origin:0 50%}'
    '.g33trk i{position:absolute;top:12px;width:26px;height:26px;margin-left:-13px;border-radius:50%;background:#2a2a2a;border:2px solid rgba(255,255,255,.45)}'
    '.g33trk i.e{background:#FF991C;border-color:#FFD08A;box-shadow:0 0 18px rgba(255,153,28,.7)}'
    '.g33trk em{position:absolute;top:44px;font:400 14px Mono;letter-spacing:.14em;font-style:normal;color:rgba(255,255,255,.5);white-space:nowrap;'
    'transform:translateX(-50%)}'
)
POSTBG = ['linear-gradient(135deg,#3a2d22,#1c1a19)', 'linear-gradient(135deg,#22303a,#181a1c)', 'linear-gradient(135deg,#33262f,#1b1a1b)']


def g33():
    """Dua kolom: KIRI 'Bikin konten pakai AI' (3 postingan sosmed generik → stempel 'kelihatan AI' + 'paling susah dibikin bagus');
    pas 'sebaliknya' kolom kiri geser & redup, KANAN 'Otomasi di belakang layar' nyala emas: stopwatch 'lebih cepat' + garis proses jualan memendek."""
    t0, t1 = T('g33-konten')
    b = G('g33-konten', t0, t1)
    css(b)
    b.css.append(G33CSS)
    t_dan, t_pakai, t_post, t_sos, t_kon = at('Dan yang paling sering', 526.2), at('pakai AI buat', 528), at('posting', 528.8), at('sosmed', 529.1), at('konten', 529.9)
    t_bisa, t_sus, t_bag = at('AI memang bisa', 530.4), at('susah dibikin', 533.2), at('bagus', 534.1)
    t_kel, t_seai = at('kelihatan banget', 535.5), at('seperti AI', 536.3)
    t_seb, t_oto, t_lay = at('sebaliknya', 537.2), at('otomasi di belakang', 537.9), at('layar', 538.8)
    t_calon, t_bal, t_cep = at('charlote pembeli', 539.5), at('balasan', 540.9), at('cepat', 542.6)
    t_pros, t_lebih = at('proses jualannya', 543.2), at('lebih singkat', 544.4)
    b.el('<i></i>YANG PALING SERING KEPIKIRAN', 110, 52, cls='eyb', t=t_dan - 0.05, o={'y': 14}, i='g33eb')
    b.ilus('ILUSTRASI', t=t_pakai)
    # ── kolom kiri (mulai di tengah)
    posts = ''.join(f'<div class="g33p" id="g33p{k}"><div class="g33pa"><i></i><b></b></div>'
                    f'<div class="g33pi" style="background:{POSTBG[k]}">{icon("image", 50, 1.6)}</div><div class="g33pl"></div><div class="g33pl s"></div>'
                    f'<div class="g33st" id="g33s{k}">KELIHATAN AI</div></div>' for k in range(3))
    left = (f'<div class="row" style="gap:18px"><span class="tile" id="g33Lt" style="width:74px;height:74px;border-radius:21px">{icon("image", 38)}</span>'
            f'<div><div class="g33h">Bikin konten pakai AI</div><div class="p4lb" style="margin-top:8px">posting di sosmed</div></div></div>'
            f'<div class="g33posts">{posts}</div>'
            f'<div class="g33slot"><div class="g33sk"></div><div class="g33rw ok" id="g33ok"><span class="ic">{icon("check", 28, 2.4)}</span>AI memang bisa ngerjain</div></div>'
            f'<div class="g33slot"><div class="g33sk"></div><div class="g33rw bad" id="g33bad"><span class="ic">{icon("alert", 28, 2.2)}</span>Paling susah dibikin bagus</div></div>')
    b.raw(f'<div class="abs p3" id="g33Lw" style="left:550px;top:150px;width:820px">'
          f'<div class="gl solid x" id="g33L" style="position:relative;padding:30px">{left}</div></div>')
    b.js(f"IN3('#g33L', {b.L(t_pakai - 0.2)}, {{ry:-26, rx:8, z:-260, y:40, d:.7}});")
    sfx(b, t_pakai - 0.2, 'whoosh-short.mp3', -10)
    for k, tt in enumerate([t_post, t_sos, t_kon]):
        b.js(f"POP('#g33p{k}', {b.L(tt - 0.12)}, {{from:.6}});")
        sfx(b, tt - 0.1, 'pop.mp3', -11)
    b.js(f"ON('#g33Lt', {b.L(t_pakai)}); IN('#g33ok', {b.L(t_bisa - 0.1)}, {{x:-24, y:0, blur:8}});"
         f"IN('#g33bad', {b.L(t_sus - 0.15)}, {{x:-24, y:0, blur:8}}); PULSE('#g33bad', {b.L(t_bag - 0.05)}, 1.05);")
    for k in range(3):
        b.js(f"POP('#g33s{k}', {b.L(t_kel - 0.1 + k * 0.22)}, {{from:1.8, d:.32, ease:'power3.out'}});")
    sfx(b, t_kel - 0.08, 'click-soft.mp3', -8)
    b.pulse('#g33s0, #g33s1, #g33s2', t_seai, 1.1)
    # ── 'sebaliknya': kiri geser ke kiri + redup, kanan masuk nyala emas
    b.js(f"tl.to('#g33Lw', {{x:-450, rotationY:6, duration:.7, ease:'power3.inOut'}}, F({b.L(t_seb - 0.15)}));"
         f"TO('#g33L', {b.L(t_seb + 0.1)}, {{opacity:.42}}, .5); OFF('#g33Lt', {b.L(t_seb)});")
    dots = ''.join(f'<i id="g33d{k}" class="{"e" if k == 4 else ""}" style="left:{k * 150}px"></i>' for k in range(5))
    right = (f'<div class="row" style="gap:18px"><span class="tile" id="g33Rt" style="width:74px;height:74px;border-radius:21px">{icon("zap", 38)}</span>'
             f'<div><div class="g33h">Otomasi di belakang layar</div><div class="p4lb" style="margin-top:8px">proses jualan</div></div></div>'
             f'<div class="g33slot2"><div class="g33sk" style="border-radius:22px"></div><div class="g33rr" id="g33r1"><div class="g33sw" id="g33swt"><svg width="78" height="78" viewBox="0 0 96 96">'
             f'<circle cx="48" cy="54" r="34" fill="none" stroke="currentColor" stroke-width="5"/>'
             f'<path d="M40 8h16M48 8v12" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>'
             f'<path id="g33hand" d="M48 54V30" stroke="#FF991C" stroke-width="6" stroke-linecap="round"/><circle cx="48" cy="54" r="5" fill="#FF991C"/></svg></div>'
             f'<div class="g33tx">Calon pembeli dapat balasan &amp; informasi <span class="hlw" id="g33h1"><i></i><b>lebih cepat</b></span></div></div></div>'
             f'<div class="g33slot2"><div class="g33sk" style="border-radius:22px"></div><div class="g33rr" id="g33r2" style="display:block"><div class="g33tx">Proses jualan <span class="hlw" id="g33h2"><i></i><b>lebih singkat</b></span></div>'
             f'<div class="g33trk"><div class="g33ln" id="g33ln"></div>{dots}<em style="left:0">TANYA</em><em id="g33eB" style="left:600px">BELI</em></div></div></div>')
    b.raw(f'<div class="abs p3" style="left:1000px;top:150px;width:820px;transform:rotateY(-6deg) rotateX(3deg)">'
          f'<div class="gl solid x" id="g33R" style="position:relative;padding:30px">{right}</div></div>')
    b.js(f"IN3('#g33R', {b.L(t_seb - 0.05)}, {{ry:-30, rx:8, z:-300, y:40, d:.7}}); ON('#g33R', {b.L(t_oto - 0.05)}); ON('#g33Rt', {b.L(t_oto - 0.05)});"
         f"PULSE('#g33Rt', {b.L(t_lay - 0.05)}, 1.12);")
    sfx(b, t_seb - 0.05, 'whoosh-short.mp3', -9)
    # baris 1: balasan lebih cepat (jarum stopwatch muter cepat)
    b.js(f"IN('#g33r1', {b.L(t_calon - 0.15)}, {{y:20, blur:8}}); gsap.set('#g33hand', {{svgOrigin:'48 54'}});"
         f"tl.to('#g33hand', {{rotation:1080, duration:1.6, ease:'power2.inOut'}}, F({b.L(t_bal - 0.1)}));"
         f"ON('#g33swt', {b.L(t_bal - 0.1)}); HLW('#g33h1', {b.L(t_cep - 0.12)});")
    # baris 2: garis proses jualan memendek (5 titik → 3)
    tp = t_pros + 0.2
    b.js(f"IN('#g33r2', {b.L(t_pros - 0.2)}, {{y:20, blur:8}});"
         f"tl.to('#g33d1, #g33d3', {{scale:0, autoAlpha:0, duration:.35, ease:'power2.in'}}, F({b.L(tp)}));"
         f"tl.to('#g33d2', {{x:-120, duration:.6, ease:'power3.inOut'}}, F({b.L(tp + 0.2)}));"
         f"tl.to('#g33d4', {{x:-240, duration:.6, ease:'power3.inOut'}}, F({b.L(tp + 0.2)})); tl.to('#g33eB', {{left:360, duration:.6, ease:'power3.inOut'}}, F({b.L(tp + 0.2)}));"
         f"tl.to('#g33ln', {{scaleX:.6, duration:.6, ease:'power3.inOut'}}, F({b.L(tp + 0.2)}));"
         f"PULSE('#g33d4', {b.L(tp + 0.8)}, 1.3); HLW('#g33h2', {b.L(t_lebih - 0.1)});")
    b.build()


# ═══════════════════════════ g34-konversi ═══════════════════════════
G34CSS = (
    '.g34c{display:flex;flex-direction:column;height:100%}'
    '.g34v{font:700 64px/1 Unbounded;letter-spacing:-.045em;color:#fff;white-space:nowrap;margin-top:20px;display:flex;align-items:center;gap:14px}'
    '.g34s{font:400 24px/1.35 Inter;color:rgba(255,255,255,.66);margin-top:auto}'
    '.g34m{font:400 17px Mono;letter-spacing:.06em;color:#FF991C;margin-top:10px}'
    '.g34ar{color:rgba(255,255,255,.55);display:inline-flex}'
    '.g34r{font:700 68px/1 Unbounded;letter-spacing:-.045em;white-space:nowrap;margin-top:16px}'
    '.g34sf{font:700 30px Inter;color:rgba(255,255,255,.75);margin-left:14px;letter-spacing:0}'
    '.g34eq{font:400 18px Mono;letter-spacing:.06em;color:rgba(255,255,255,.6)}'
    '.g34fl{display:flex;align-items:center;gap:22px;margin-top:26px}'
)


def g34():
    """Judul 'Ujungnya, conversion rate naik' + grafik naik → kamus CONVERSION RATE (calon pembeli → beneran beli)
    → hitungan bertahap tepat kata: 1.000 daftar · 20 → 25 beli · +5 orang · ×Rp5 juta → +Rp25 juta/bulan → +Rp300 juta/tahun → chip 1 tahap."""
    t0, t1 = T('g34-konversi')
    b = G('g34-konversi', t0, t1)
    b.fade_out = 0.5                     # sesudahnya a35 (muka)
    css(b)
    b.css.append(G34CSS)
    t_ujung, t_conv, t_naik = at('Ujungnya', 545.3), at('conversion ratenya', 547.3), at('naik', 548.6)
    t_conv2, t_pers, t_calon, t_benar = at('conversion rate itu', 549.4), at('presentasi calon', 550.4), at('calon pembeli', 550.8), at('beneran', 551.9)
    t_mis, t_tiap, t_1000, t_daftar = at('Misalnya seperti', 553), at('tiap bulan', 553.6), at('1000', 554.5), at('daftar', 555.1)
    t_beli, t_20, t_25 = at('yang beli naik', 555.8), at('20 orang', 556.7), at('25 orang', 557.9)
    t_kel, t_kecil, t_5 = at('Kelihatannya', 559), at('kecil', 559.5), at('5 orang', 561)
    t_harga, t_5jt = at('harga produknya', 562.3), at('5 juta', 563)
    t_tamb, t_25jt, t_bulan = at('tambahan', 564.5), at('25 juta', 565.4), at('tiap bulan', 566.2)
    t_300, t_tahun = at('300 juta', 567.4), at('tahun', 568.9)
    t_pada, t_diben, t_1tah = at('Padahal', 569.3), at('dibenerin', 570.1), at('1 tahap', 571.1)
    b.ilus('ILUSTRASI', t=t_ujung + 0.3)
    # ── fase 1: conversion rate naik
    tx1 = t_mis - 0.25
    hd = b.head('Ujungnya, [conversion rate] naik', t_ujung - 0.05, y=62, size=56, hl=t_conv - 0.05)
    bars = ''.join(f'<rect id="g34b{k}" x="{60 + k * 120}" y="{300 - hh}" width="74" height="{hh}" rx="10" '
                   f'fill="{"#FF991C" if k == 3 else "rgba(255,255,255,.16)"}"/>' for k, hh in enumerate([70, 110, 160, 230]))
    chart = (f'<svg width="800" height="471" viewBox="0 0 560 330">{bars}'
             f'<path id="g34tr" d="M70 250 L190 200 L310 150 L440 62" fill="none" stroke="#FFD08A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path id="g34ah" d="M402 56 L446 58 L438 100" fill="none" stroke="#FFD08A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
             f'<div class="p4lb" style="text-align:center;margin-top:10px">conversion rate</div>')
    b.el(chart, 560, 250, 800, None, cls='abs', t=t_conv - 0.1, a='FADE', i='g34ch', out=t_conv2 - 0.35)
    b.js(f"gsap.set('#g34ch rect', {{transformOrigin:'50% 100%'}}); tl.fromTo('#g34ch rect', {{scaleY:0}}, {{scaleY:1, duration:.5, ease:'power3.out', stagger:.1, immediateRender:true}}, F({b.L(t_conv - 0.05)}));"
         f"DRAW('#g34tr', {b.L(t_naik - 0.35)}, .55); DRAW('#g34ah', {b.L(t_naik + 0.15)}, .25);")
    flow = (f'<div class="g34fl" id="g34fl"><span class="p4mini"><span class="tile" id="g34f1">{icon("users", 32)}</span>Calon pembeli</span>'
            f'<span style="color:#FF991C">{ARROW_R.format(w=56, h=40)}</span>'
            f'<span class="p4mini"><span class="tile" id="g34f2">{icon("check", 32, 2.4)}</span>Beneran beli</span></div>')
    km = kamus(b, 410, 280, 1100, 'Conversion rate', 'Persentase calon pembeli yang akhirnya [beneran beli]', t_conv2 - 0.2, t_conv2 - 0.05,
               t_pers - 0.12, hl=t_benar - 0.05, i='g34km', extra=flow)
    b.js(f"IN('#g34fl', {b.L(t_calon - 0.1)}, {{y:14, blur:8}}); ON('#g34f2', {b.L(t_benar)}); PULSE('#g34f2', {b.L(t_benar)}, 1.15);")
    b.out(f'#{hd}, #{km}', tx1)
    # ── fase 2: hitungan per bulan (4 kartu)
    b.el('<i></i>MISALNYA · TIAP BULAN', 126, 104, cls='eyb', t=t_mis - 0.05, o={'y': 14}, i='g34eb')
    CW, GAP, CY, CH = 390, 36, 180, 262
    xs = [126 + k * (CW + GAP) for k in range(4)]
    cards = [
        ('YANG DAFTAR', '<span id="g34n1">0</span>', 'orang', t_tiap - 0.1),
        ('YANG BELI', f'<span id="g34v20">20</span><span class="g34ar" id="g34ar">{ARROW_R.format(w=46, h=34)}</span>'
                      f'<span id="g34v25w"><span class="goldtxt">25</span></span>', 'orang', t_beli - 0.15),
        ('TAMBAHANNYA', '<span id="g34v5" style="color:rgba(255,255,255,.55)">+5</span>', 'orang · kelihatannya kecil', t_kel - 0.15),
        ('HARGA PRODUK', '<span id="g34vp" style="font-size:52px">×Rp5 juta</span>', 'per pembeli', t_harga - 0.15),
    ]
    for k, (lb, val, sub, tt) in enumerate(cards):
        extra = '<div class="g34m" id="g34cr">conversion rate 2% → 2,5%</div>' if k == 1 else ''
        inner = (f'<div class="g34c"><div class="p4lb">{lb}</div><div class="g34v">{val}</div>{extra}'
                 f'<div class="g34s" id="g34s{k}">{sub}</div></div>')
        b.glass(xs[k], CY, CW, CH, inner, t=tt, cls='solid pad', o={'ry': -22, 'rx': 7, 'z': -220, 'y': 40}, i=f'g34c{k}')
    b.count('#g34n1', t_1000 - 0.15, 0, 1000, 0.7, 'id')
    b.js(f"IN('#g34s0', {b.L(t_daftar - 0.1)}, {{y:10, blur:6}});"
         f"gsap.set('#g34v20, #g34ar, #g34v25w, #g34cr', {{autoAlpha:0}}); POP('#g34v20', {b.L(t_20 - 0.12)}, {{from:.5}});"
         f"FADE('#g34ar', {b.L(t_25 - 0.3)}, .2); POP('#g34v25w', {b.L(t_25 - 0.1)}, {{from:.4}}); IN('#g34cr', {b.L(t_25 + 0.35)}, {{y:8, blur:6}});"
         f"ON('#g34c1', {b.L(t_25 - 0.05)}); OFF('#g34c1', {b.L(t_kel - 0.15)});"
         f"gsap.set('#g34v5', {{autoAlpha:0}}); POP('#g34v5', {b.L(t_5 - 0.15)}, {{from:.5}}); PULSE('#g34s2', {b.L(t_kecil - 0.05)}, 1.06);"
         f"gsap.set('#g34vp', {{autoAlpha:0}}); POP('#g34vp', {b.L(t_5jt - 0.15)}, {{from:.5}}); ON('#g34c3', {b.L(t_5jt - 0.05)});")
    for tt in (t_1000, t_25, t_5, t_5jt):
        sfx(b, tt - 0.1, 'pop.mp3', -9)
    # ── fase 3: hasil per bulan & per tahun
    RY, RH = 500, 196
    res = (f'<div class="g34eq">5 orang × Rp5 juta =</div>'
           f'<div class="g34r"><span class="goldtxt" id="g34n25">+Rp0 juta</span><span class="g34sf" id="g34bl">/ bulan</span></div>')
    b.glass(126, RY, 816, RH, res, t=t_tamb - 0.15, cls='solid pad on', o={'ry': -20, 'rx': 7, 'z': -240, 'y': 40}, i='g34res',
            style='padding:30px 36px')
    b.js(f"OFF('#g34c3', {b.L(t_tamb - 0.1)}); gsap.set('#g34bl', {{autoAlpha:0}}); FADE('#g34bl', {b.L(t_bulan - 0.1)}, .3);")
    b.count('#g34n25', t_25jt - 0.2, 0, 25, 0.6, "v=>'+Rp'+Math.round(v)+' juta'")
    sfx(b, t_25jt - 0.1, 'impact-bass.mp3', -10)
    yr = (f'<div class="g34eq">Dalam 1 tahun</div>'
          f'<div class="g34r"><span class="goldtxt" id="g34n300">+Rp0 juta</span><span class="g34sf">/ tahun</span></div>')
    b.glass(978, RY, 816, RH, yr, t=t_300 - 0.25, cls='solid pad on', o={'ry': 20, 'rx': 7, 'z': -240, 'y': 40, 's': .9}, i='g34yr',
            style='padding:30px 36px')
    b.count('#g34n300', t_300 - 0.12, 0, 300, 0.65, "v=>'+Rp'+Math.round(v)+' juta'")
    b.js(f"OFF('#g34res', {b.L(t_300 - 0.1)}); PULSE('#g34yr', {b.L(t_tahun - 0.1)}, 1.04);")
    sfx(b, t_300 - 0.1, 'impact-bass.mp3', -7)
    # ── fase 4: padahal cuma 1 tahap
    cchip(b, 'Padahal yang dibenerin cuma 1 tahap penjualan', 756, t_diben - 0.25, ic='target', i='g34fin')
    b.lit('#g34finc', t_1tah - 0.1)
    b.pulse('#g34finc', t_1tah - 0.1, 1.06)
    b.build()


# ═══════════════════════════ a35-besar (muka) ═══════════════════════════
def a35():
    """Muka 3 dtk. Kanan: kartu kaca 'Bisnis lebih besar' + 3 batang tumbuh + 'Angkanya bisa jauh lebih gede' (stabilo pas 'gede')."""
    t0, t1 = T('a35-besar')
    f = Face('a35-besar', t0, t1)
    css(f)
    f.shade(SHADE_R, t=t0 + 0.05, out=t1 - 0.5)
    t_bis, t_besar, t_angka, t_gede = at('bisnis yang lebih besar', 573.4), at('besar', 574.2), at('akannya', 574.5), at('gede', 575.4)
    bars = ''.join(f'<i id="a35b{k}" style="height:{hh}px"></i>' for k, hh in enumerate([46, 86, 150]))
    card = (f'<div class="row" style="gap:16px"><span class="tile on" id="a35t" style="width:62px;height:62px;border-radius:18px">{icon("graph", 32)}</span>'
            f'<div class="k" style="color:#FF991C">BISNIS LEBIH BESAR</div></div>'
            f'<div class="a35bars">{bars}</div>'
            f'<div class="h" id="a35l" style="font-size:31px;line-height:1.3;margin-top:18px">Angkanya bisa <span class="hlw" id="a35h"><i></i><b>jauh lebih gede</b></span></div>')
    f.glass(1466, 250, 408, None, card, t=t_bis - 0.2, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a35c')
    f.css.append('.a35bars{display:flex;align-items:flex-end;gap:16px;height:160px;margin-top:20px;padding-left:6px}'
                 '.a35bars i{width:70px;border-radius:12px 12px 4px 4px;background:rgba(255,255,255,.18);transform-origin:50% 100%}'
                 '.a35bars i:last-child{background:linear-gradient(180deg,#FFD08A,#FF991C);box-shadow:0 0 30px rgba(255,153,28,.5)}')
    f.js(f"tl.fromTo('#a35b0, #a35b1, #a35b2', {{scaleY:0}}, {{scaleY:1, duration:.55, ease:'power3.out', stagger:.14, immediateRender:true}}, F({f.L(t_besar - 0.2)}));"
         f"IN('#a35l', {f.L(t_angka - 0.12)}, {{y:14, blur:8}}); HLW('#a35h', {f.L(t_gede - 0.12)}); PULSE('#a35t', {f.L(t_gede - 0.1)}, 1.12);")
    f.build()


# ═══════════════════════════ g36-dokumen ═══════════════════════════
G36CSS = (
    '.g36vb{display:flex;align-items:center;gap:22px;height:100%;padding:0 30px}'
    '.g36vb b{font:700 58px/1 Unbounded;letter-spacing:-.04em;color:#fff}'
    '.g36ft{display:flex;flex-direction:column;align-items:center}'
    '.g36ft .tile{width:150px;height:150px;border-radius:40px}'
    '.g36ft b{margin-top:16px;font:600 34px Unbounded;letter-spacing:-.02em}'
    '.p4sh{position:absolute;inset:0;border-radius:20px;background:linear-gradient(165deg,#242424,#151515);border:1.5px solid rgba(255,255,255,.10);'
    'box-shadow:0 20px 50px rgba(0,0,0,.5)}'
    '.g36sf{position:absolute;inset:0;border-radius:20px;padding:26px 26px;overflow:hidden}'
    '.g36st{display:flex;align-items:center;gap:16px}.g36st .tile{width:64px;height:64px;border-radius:18px}'
    '.g36st b{font:600 29px/1.15 Unbounded;letter-spacing:-.02em;color:#fff}'
    '.g36l{height:11px;border-radius:6px;background:rgba(255,255,255,.13);margin-top:16px}'
    '.g36sub{position:absolute;left:-10px;right:-10px;top:462px;text-align:center;font:700 26px/1.3 Inter;color:rgba(255,255,255,.78)}'
    '.g36sig{position:absolute;left:26px;right:26px;bottom:28px}'
    '.g36sig em{display:block;border-top:2px dashed rgba(255,255,255,.3);margin-top:4px;padding-top:8px;font:400 14px Mono;font-style:normal;'
    'letter-spacing:.14em;color:rgba(255,255,255,.45)}'
    '.g36stp{position:absolute;padding:10px 16px;border-radius:12px;border:3px solid #FF991C;color:#FF991C;font:700 22px/1.2 Inter;'
    'letter-spacing:.1em;text-align:center;background:rgba(10,10,10,.82);box-shadow:0 0 30px rgba(255,153,28,.4);white-space:nowrap}'
    '.g36tpl{position:absolute;left:26px;right:26px;bottom:26px;height:110px;border-radius:14px;border:2px dashed rgba(255,170,70,.55);'
    'display:flex;align-items:center;gap:14px;padding:0 16px;color:#FF991C;font:400 15px Mono;letter-spacing:.14em}'
)


def _stack(b, sid, x, y, ic, title, extra, sub, w=360, h=440):
    """tumpukan kertas 3D (2 lembar belakang digeser 2D, aman walau kena blur). Id: {sid} (pembungkus .x), {sid}w (wrapper luar),
    {sid}f (lembar depan .gl), {sid}t (tile), {sid}s (sub)."""
    sheets = (f'<div class="p4sh" style="transform:translate(34px,-30px);opacity:.55"></div>'
              f'<div class="p4sh" style="transform:translate(17px,-15px);opacity:.8"></div>')
    lines = ''.join(f'<div class="g36l" style="width:{wd}%"></div>' for wd in (92, 100, 78, 88))
    front = (f'<div class="gl solid" id="{sid}f" style="inset:0;border-radius:20px"><div class="g36sf">'
             f'<div class="g36st"><span class="tile" id="{sid}t">{icon(ic, 32)}</span><b>{title}</b></div>'
             f'<div style="margin-top:12px">{lines}</div>{extra}</div></div>')
    b.raw(f'<div class="abs p3" id="{sid}w" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
          f'<div class="abs x" id="{sid}" style="inset:0">{sheets}{front}<div class="g36sub" id="{sid}s">{sub}</div></div></div>')
    return sid


def g36():
    """Fase 1: 3 kata kerja Bikin · Ngecek · Ngolah tepat kata + ubin file Word & PDF. Fase 2: 'Bisnis pasti ngurus banyak dokumen' +
    3 tumpukan kertas (Kontrak → tanda tangan tergambar · Pengajuan → stempel DISETUJUI · Dokumen standar → template).
    Fase 3: tumpukan ke-3 maju ke kiri, chip 'diawasi aturan ketat' + Keuangan · Kesehatan · Farmasi + stempel 'format & cara udah ditentukan'."""
    t0, t1 = T('g36-dokumen')
    b = G('g36-dokumen', t0, t1)
    css(b)
    b.css.append(G36CSS)
    t_jadi, t_berh = at('Jadi isinya', 579.9), at('berhubungan', 581)
    t_buat, t_cek, t_kelola, t_dok1 = at('pembuatan', 581.6), at('ngecek', 582.2), at('pengelolaan', 583.1), at('dokumen', 583.6)
    t_file, t_word, t_pdf = at('file word', 585.4), at('word', 585.6), at('PDF', 586.4)
    t_tapi, t_banyak = at('tapi bisnis', 587), at('banyak dokumen', 588.3)
    t_kontrak, t_kirim, t_ttd = at('kontrak', 589.4), at('dikirim', 590), at('ditanda tengani', 590.5)
    t_peng, t_setuju, t_atasan = at('pengajuan', 591.7), at('disetujui', 592.6), at('atasan', 593.1)
    t_dok3, t_wajib, t_standar = at('dokumen yang wajib', 594), at('wajib', 594.5), at('standar tertentu', 595.2)
    t_terakhir, t_diawasi = at('terakhir', 597), at('diawasi', 599.3)
    t_mis, t_keu, t_kes, t_far = at('misalnya keuangan', 600.6), at('keuangan', 601), at('kesehatan', 601.5), at('farmasi', 602.5)
    t_semua, t_dicatat, t_format, t_tentu = at('semua dokumen harus', 604.3), at('dicatat', 605.1), at('format dan cara', 606.2), at('ditentukan', 607.2)
    # ── fase 1: bikin · ngecek · ngolah + Word / PDF
    tx1 = t_tapi - 0.2
    hd1 = b.head('Isinya semua yang berhubungan dengan [dokumen]', t_jadi - 0.05, y=60, size=50, hl=t_dok1 - 0.05)
    b.out(f'#{hd1}', tx1)
    verbs = [('pen', 'Bikin', t_buat), ('search', 'Ngecek', t_cek), ('sliders', 'Ngolah', t_kelola)]
    VW, VG = 500, 50
    vx0 = 960 - (3 * VW + 2 * VG) / 2
    for k, (ic, word, tt) in enumerate(verbs):
        inner = f'<div class="g36vb"><span class="tile" id="g36vt{k}" style="width:104px;height:104px;border-radius:30px">{icon(ic, 52)}</span><b>{word}</b></div>'
        b.glass(vx0 + k * (VW + VG), 220, VW, 190, inner, t=tt - 0.15, cls='solid', o={'ry': -24, 'rx': 7, 'z': -220, 'y': 40}, i=f'g36v{k}', out=tx1)
        b.lit(f'#g36vt{k}', tt - 0.05)
        sfx(b, tt - 0.1, 'pop.mp3', -10)
        if k:
            b.unlit(f'#g36vt{k - 1}', tt - 0.05)
    b.pulse('#g36v0, #g36v1, #g36v2', t_dok1 - 0.05, 1.04)
    b.el('BIASANYA BERUPA FILE', 0, 470, 1920, cls='lab am', t=t_file - 0.15, out=tx1, i='g36lb', style='text-align:center')
    b.el(f'<div class="g36ft"><span class="tile" id="g36wt">{icon("file", 72)}</span><b>Word</b></div>', 690, 530, 240, None, cls='abs',
         t=t_word - 0.15, a='POP', o={'from': .5}, out=tx1, i='g36w')
    b.el(f'<div class="g36ft"><span class="tile" id="g36pt">{icon("pdf", 72)}</span><b>PDF</b></div>', 990, 530, 240, None, cls='abs',
         t=t_pdf - 0.15, a='POP', o={'from': .5}, out=tx1, i='g36p')
    b.lit('#g36wt', t_word - 0.05)
    b.lit('#g36pt', t_pdf - 0.05)
    # ── fase 2: tiga tumpukan dokumen
    tx2 = t_terakhir - 0.3
    hd = b.head('Bisnis pasti ngurus [banyak dokumen]', t_tapi - 0.05, y=56, size=54, hl=t_banyak - 0.05)
    b.ilus('ILUSTRASI', t=t_kontrak)
    sig = ('<div class="g36sig"><svg width="300" height="70" viewBox="0 0 300 70"><path id="g36sg" d="M8 50 C 30 10, 48 10, 52 40 S 70 70, 88 34 '
           'S 112 6, 120 40 C 126 62, 150 50, 168 30 S 196 20, 206 44 L 280 30" fill="none" stroke="#FF991C" stroke-width="4" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg><em>TANDA TANGAN</em></div>')
    apv = f'<div class="g36stp" id="g36ap" style="left:70px;bottom:46px;transform:rotate(-9deg)">{icon("check", 22, 2.6)} DISETUJUI</div>'
    tpl = f'<div class="g36tpl" id="g36tp">{icon("rule", 34, 2)}<span>TEMPLATE STANDAR</span></div>'
    stamp = '<div class="g36stp" id="g36fs" style="left:36px;top:250px;transform:rotate(-8deg)">FORMAT &amp; CARA<br>UDAH DITENTUKAN</div>'
    SX = [240, 780, 1320]
    for k, x in enumerate(SX):                     # slot putus-putus pas 'banyak dokumen', diisi tumpukan satu-satu
        b.el('', x, 250, 360, 440, cls='abs', t=t_banyak - 0.1 + k * 0.08, a='FADE', i=f'g36ph{k}', out=t_terakhir - 0.3,
             style='border-radius:20px;border:2px dashed rgba(255,255,255,.14)')
    _stack(b, 'g36k', SX[0], 250, 'pen', 'Kontrak', sig, 'dikirim &amp; ditandatangani')
    _stack(b, 'g36a', SX[1], 250, 'check', 'Pengajuan', apv, 'disetujui atasan')
    _stack(b, 'g36d', SX[2], 250, 'rule', 'Dokumen<br>standar', tpl + stamp, 'wajib ikut standar tertentu')
    for sid, tt, ts in (('g36k', t_kontrak, t_kirim), ('g36a', t_peng, t_setuju), ('g36d', t_dok3, t_wajib)):
        b.js(f"IN3('#{sid}', {b.L(tt - 0.15)}, {{ry:-26, rx:9, z:-300, y:60, d:.7}}); ON('#{sid}t', {b.L(tt)});"
             f"IN('#{sid}s', {b.L(ts - 0.1)}, {{y:12, blur:6}});")
        sfx(b, tt - 0.15, 'whoosh-short.mp3', -11)
    b.js(f"DRAW('#g36sg', {b.L(t_ttd - 0.05)}, .8); OFF('#g36kt', {b.L(t_peng)});"
         f"gsap.set('#g36ap', {{autoAlpha:0}}); POP('#g36ap', {b.L(t_atasan - 0.08)}, {{from:1.8, d:.3, ease:'power3.out'}}); OFF('#g36at', {b.L(t_dok3)});"
         f"gsap.set('#g36tp', {{autoAlpha:0}}); IN('#g36tp', {b.L(t_standar - 0.15)}, {{y:12, blur:6}}); gsap.set('#g36fs', {{autoAlpha:0}});")
    sfx(b, t_atasan - 0.05, 'click-soft.mp3', -8)
    # ── fase 3: dokumen standar di bisnis yang diawasi aturan ketat
    b.out(f'#{hd}', tx2)
    b.js(f"OUT3('#g36k, #g36a', {b.L(tx2)}, {{ry:24, z:-260}});"
         f"tl.to('#g36dw', {{x:-900, scale:1.06, duration:.75, ease:'power3.inOut'}}, F({b.L(tx2 + 0.05)}));"
         f"ON('#g36df', {b.L(t_terakhir)}); PULSE('#g36dt', {b.L(t_terakhir + 0.2)}, 1.12);")
    RX = 1000
    b.chip('Bisnis yang diawasi aturan ketat', RX, 236, t=t_diawasi - 0.15, ic='eye', cls='on', i='g36c0')
    b.el('MISALNYA', RX + 6, 356, cls='lab', t=t_mis - 0.1, a='FADE', i='g36lm')
    for k, (ic, name, tt) in enumerate([('coin', 'Keuangan', t_keu), ('shield', 'Kesehatan', t_kes), ('box', 'Farmasi', t_far)]):
        b.chip(name, RX, 392 + k * 92, t=tt - 0.12, ic=ic, i=f'g36b{k}')
        sfx(b, tt - 0.1, 'pop.mp3', -11)
    b.chip('Semua dokumen harus dicatat', RX, 700, t=t_semua - 0.15, ic='list', i='g36c1')
    b.js(f"POP('#g36fs', {b.L(t_format - 0.12)}, {{from:1.8, d:.32, ease:'power3.out'}}); PULSE('#g36fs', {b.L(t_tentu - 0.05)}, 1.06);")
    sfx(b, t_format - 0.08, 'impact-bass.mp3', -10)
    b.pulse('#g36c1', t_dicatat - 0.05, 1.05)
    b.build()


# ═══════════════════════════ g37-jebakan ═══════════════════════════
def g37():
    """'Ada satu jebakan' + grafik masalah vs jumlah dokumen: garis hijau datar 'beberapa contoh: lancar' → garis merah melonjak
    pas 'makin banyak' → 3 chip merah Ukuran · Format · Panjang beda-beda tepat kata. G→w38 (koordinator) = potong."""
    t0, t1 = T('g37-jebakan')
    b = G('g37-jebakan', t0, t1)
    css(b)
    t_tapi, t_jeb = at('tapi ada satu', 608), at('jebakan', 608.8)
    t_waktu, t_mulai, t_contoh, t_lancar = at('waktu kamu mulai', 610.3), at('mulai dari', 610.8), at('contoh dokumen', 611.9), at('lancar', 613.5)
    t_masalah, t_muncul, t_makin = at('masalahnya', 614.2), at('muncul', 615.5), at('makin banyak', 617)
    t_karena, t_ukuran, t_format, t_panjang, t_beda = (at('karena ukurannya', 617.8), at('ukurannya', 618), at('format, dan', 619),
                                                        at('panjangnya', 619.8), at('berbeda-beda', 620.3))
    b.head('Ada satu [jebakan]', t_tapi - 0.05, eyebrow='Project pengolahan dokumen', y=44, size=60, hl=t_jeb - 0.05)
    b.ilus('ILUSTRASI', t=t_waktu)
    PX, PY, PW, PH = 110, 236, 1170, 640
    svg = (f'<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}" style="position:absolute;left:0;top:0">'
           f'<path d="M110 560 L1110 560" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-linecap="round"/>'
           f'<path d="M1094 548 L1112 560 L1094 572" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M110 560 L110 70" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-linecap="round"/>'
           f'<path d="M98 86 L110 68 L122 86" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path id="g37ok" d="M112 520 L540 514" fill="none" stroke="#3DDC84" stroke-width="7" stroke-linecap="round" style="filter:drop-shadow(0 0 10px rgba(61,220,132,.6))"/>'
           f'<path id="g37bad" d="M540 514 C 760 508, 900 420, 1080 96" fill="none" stroke="#FF5A4E" stroke-width="8" stroke-linecap="round" '
           f'style="filter:drop-shadow(0 0 12px rgba(255,90,78,.7))"/>'
           f'<circle id="g37dot" cx="330" cy="517" r="13" fill="#3DDC84"/></svg>')
    labs = ('<div class="p4lb abs" style="left:110px;top:582px">sedikit</div>'
            '<div class="p4lb abs" id="g37many" style="left:990px;top:582px">banyak</div>'
            '<div class="p4lb abs" style="left:430px;top:582px;color:rgba(255,255,255,.7)">jumlah dokumen →</div>'
            '<div class="p4lb abs" style="left:132px;top:58px;color:rgba(255,255,255,.7)">↑ masalah</div>')
    okp = (f'<div class="pill ok" id="g37okp" style="left:150px;top:390px">{icon("check", 24, 2.6)}Beberapa contoh dokumen: lancar</div>')
    badp = f'<div class="pill bad" id="g37bp" style="left:650px;top:150px">{icon("alert", 24, 2.4)}Masalahnya baru muncul</div>'
    b.el(svg + labs + okp + badp, PX, PY, PW, PH, cls='gl dark', t=t_waktu - 0.3, a='IN3', o={'ry': -16, 'rx': 7, 'z': -240, 'y': 40}, i='g37pn')
    sfx(b, t_waktu - 0.3, 'whoosh-short.mp3', -10)
    b.css.append('#g37pn .pill{position:absolute}')
    b.js(f"DRAW('#g37ok', {b.L(t_mulai - 0.1)}, 1.3); gsap.set('#g37dot, #g37okp, #g37bp', {{autoAlpha:0}});"
         f"gsap.set('#g37dot', {{transformOrigin:'50% 50%'}}); POP('#g37dot', {b.L(t_contoh - 0.1)}, {{from:.2}}); IN('#g37okp', {b.L(t_lancar - 0.15)}, {{y:16, blur:8}});")
    draw_ease(b, '#g37bad', t_masalah - 0.05, (t_makin + 0.35) - (t_masalah - 0.05), 'power2.in')
    b.js(f"IN('#g37bp', {b.L(t_muncul - 0.15)}, {{y:16, blur:8}}); TO('#g37okp', {b.L(t_muncul)}, {{opacity:.5}}, .4);"
         f"tl.to('#g37many', {{color:'#FF8A80', duration:.3}}, F({b.L(t_makin - 0.1)})); PULSE('#g37many', {b.L(t_makin)}, 1.3);")
    sfx(b, t_makin - 0.05, 'impact-bass.mp3', -10)
    RX = 1340
    b.el('KARENA TIAP DOKUMEN BEDA', RX + 4, 316, cls='lab am', t=t_karena - 0.1, a='FADE', i='g37lb')
    for k, (ic, name, tt) in enumerate([('layers', 'Ukurannya beda', t_ukuran), ('file', 'Formatnya beda', t_format), ('list', 'Panjangnya beda', t_panjang)]):
        b.chip(name, RX, 356 + k * 96, t=tt - 0.12, ic=ic, cls='bad', i=f'g37c{k}')
        sfx(b, tt - 0.1, 'pop.mp3', -11)
    b.pulse('#g37c0, #g37c1, #g37c2', t_beda - 0.1, 1.07)
    b.build()


# ═══════════════════════════ a39-kebablasan (muka) ═══════════════════════════
def a39():
    """Muka. Fase 1 kiri: kata kinetik 'Gampang dimulai' (emas) lalu 'Gampang kebablasan janji ke klien' (merah).
    Fase 2 kanan: kartu 'Di depan klien' 3 dokumen ✓ → 'Kamu bilang: BISA'. Fase 3 kiri: 'Ratusan dokumen' + tanda seru merah bermunculan."""
    t0, t1 = T('a39-kebablasan')
    f = Face('a39-kebablasan', t0, t1)
    css(f)
    f.shade(SHADE_LR, t=t0 + 0.05, out=t1 - 0.5)
    t_g1, t_dim = at('gampang dimulai', 644.4), at('dimulai', 644.8)
    t_tapi, t_g2, t_keb, t_janji, t_klien = at('Tapi juga gampang', 645.3), at('gampang bikin', 645.7), at('kebebasan', 646.4), at('janjiin', 647.1), at('ke klien', 647.9)
    t_depan, t_tes, t_beb, t_dok = at('Di depan klien', 648.8), at('tes pakai', 650.2), at('beberapa dokumen', 650.7), at('dokumen dulu', 651)
    t_jalan, t_bilang, t_bisa = at('Semuanya jalan', 651.9), at('bilang bisa', 653.1), at('bisa', 653.4)
    t_begitu, t_ratus, t_mas, t_kecil, t_muncul = at('Begitu dibuat', 653.8), at('ratusan', 654.6), at('masalah-masalah', 655.7), at('kecil mulai', 656.3), at('bermunculan', 657)
    tx1 = t_depan - 0.25
    k1 = kwc(f, [('Gampang', ''), ('dimulai', 'a')], 58, 250, [t_g1 - 0.12, t_dim - 0.1], w=390, size=56)
    k2 = kwc(f, [('Tapi', ''), ('gampang', ''), ('kebablasan', 'r'), ('janji', 'r'), ('ke', ''), ('klien', '')], 58, 420,
             [t_tapi - 0.1, t_g2 - 0.1, t_keb - 0.12, t_janji - 0.1, t_klien - 0.12, t_klien], w=400, size=52)
    f.out(f'#{k1}, #{k2}', tx1)
    sfx(f, t_keb - 0.1, 'click-soft.mp3', -9)
    # ── fase 2: kanan — tes di depan klien
    docs = ''.join(f'<span class="a39ph"><span class="a39d" id="a39d{k}"><span class="tile" id="a39dt{k}">{icon("file", 34)}</span>'
                   f'<span class="a39ck" id="a39ck{k}">{icon("check", 18, 3)}</span></span></span>' for k in range(3))
    card = (f'<div class="k">DI DEPAN KLIEN</div>'
            f'<div class="a39row">{docs}</div>'
            f'<div class="p" id="a39cap" style="font-size:23px;margin-top:14px">Tes pakai beberapa dokumen</div>'
            f'<div class="a39ok" id="a39ok">{icon("check", 22, 2.6)}Semuanya jalan</div>'
            f'<div class="a39bisa" id="a39bisa">Kamu bilang: <b>BISA</b></div>')
    f.glass(1466, 196, 408, None, card, t=t_depan - 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a39c')
    f.css.append('.a39row{display:flex;gap:18px;margin-top:18px}'
                 '.a39ph{position:relative;width:96px;height:96px;border-radius:26px;border:1.5px dashed rgba(255,255,255,.18)}'
                 '.a39d{position:absolute;left:-1.5px;top:-1.5px}.a39d .tile{width:96px;height:96px;border-radius:26px}'
                 '.a39ck{position:absolute;right:-8px;top:-8px;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
                 'background:#3DDC84;color:#0A0A0A;box-shadow:0 0 0 3px #111,0 0 16px rgba(61,220,132,.6)}'
                 '.a39ok{display:flex;align-items:center;gap:10px;margin-top:12px;font:700 24px Inter;color:#B5F5D1}'
                 '.a39bisa{display:inline-flex;align-items:center;gap:10px;margin-top:18px;height:58px;padding:0 22px;border-radius:999px;background:#FF991C;'
                 'color:#0A0A0A;font:700 25px Inter;box-shadow:0 0 30px rgba(255,153,28,.5)}.a39bisa b{font:700 25px Unbounded}'
                 '.a39g{display:grid;grid-template-columns:repeat(6,46px);gap:10px;margin-top:18px}'
                 '.a39g>span{position:relative;display:flex;align-items:center;justify-content:center;width:46px;height:56px;border-radius:10px;'
                 'background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.16);color:rgba(255,255,255,.7)}'
                 '.a39g .a39x{position:absolute;right:-9px;top:-9px;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
                 'background:#FF5A4E;color:#fff;font:700 18px Unbounded;box-shadow:0 0 0 3px #111,0 0 18px rgba(255,90,78,.8)}'
                 '.a39m{margin-top:16px;font:700 24px/1.3 Inter;color:#FF8A80}')
    f.js(f"gsap.set('#a39d0, #a39d1, #a39d2, #a39cap, #a39ok, #a39bisa, #a39ck0, #a39ck1, #a39ck2', {{autoAlpha:0}});"
         f"POP('#a39d0', {f.L(t_tes - 0.1)}, {{from:.5}}); POP('#a39d1', {f.L(t_beb - 0.1)}, {{from:.5}}); POP('#a39d2', {f.L(t_dok - 0.05)}, {{from:.5}});"
         f"IN('#a39cap', {f.L(t_tes)}, {{y:10, blur:6}});")
    for k in range(3):
        f.js(f"POP('#a39ck{k}', {f.L(t_jalan - 0.1 + k * 0.12)}, {{from:.3}}); ON('#a39dt{k}', {f.L(t_jalan - 0.1 + k * 0.12)});")
    f.js(f"IN('#a39ok', {f.L(t_jalan)}, {{y:10, blur:6}}); POP('#a39bisa', {f.L(t_bilang - 0.1)}, {{from:.5}});"
         f"TO('#a39c', {f.L(t_begitu + 0.1)}, {{opacity:.45}}, .4);")
    sfx(f, t_jalan, 'chime.mp3', -13)
    sfx(f, t_bilang - 0.05, 'pop.mp3', -8)
    # ── fase 3: kiri — ratusan dokumen, masalah kecil bermunculan
    cells = ''.join(f'<span id="a39g{k}">{icon("file", 26, 1.8)}</span>' for k in range(24))
    bad = [4, 13, 23, 7]
    card2 = (f'<div class="k" style="color:rgba(255,255,255,.6)">BEGITU DIPAKAI BUAT</div>'
             f'<div style="font:700 36px/1.1 Unbounded;letter-spacing:-.03em;margin-top:8px">Ratusan dokumen</div>'
             f'<div class="a39g">{cells}</div><div class="a39m" id="a39m">Masalah kecil mulai bermunculan</div>')
    f.glass(46, 230, 396, None, card2, t=t_begitu - 0.1, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a39r')
    order = [5, 11, 0, 17, 22, 7, 13, 2, 19, 9, 15, 4, 21, 1, 12, 18, 6, 23, 10, 3, 16, 8, 20, 14]
    f.js("gsap.set('#a39r .a39g>span', {autoAlpha:0}); gsap.set('#a39m', {autoAlpha:0});")
    for j, k in enumerate(order):
        f.js(f"POP('#a39g{k}', {f.L(t_ratus - 0.15 + j * 0.03)}, {{from:.3, d:.28}});")
    for j, (k, tt) in enumerate(zip(bad, [t_mas - 0.05, t_kecil - 0.1, t_kecil + 0.25, t_muncul - 0.1])):
        f.raw(f'<span class="a39x x" id="a39x{j}">!</span>')
        f.js(f"(function(){{const c=$('#a39g{k}'), x=$('#a39x{j}'); c.appendChild(x); }})(); POP('#a39x{j}', {f.L(tt)}, {{from:.2}});"
             f"tl.to('#a39g{k}', {{borderColor:'rgba(255,90,78,.8)', color:'#FF8A80', duration:.2}}, F({f.L(tt)}));")
        sfx(f, tt, 'click-soft.mp3', -12)
    f.js(f"IN('#a39m', {f.L(t_mas)}, {{y:10, blur:6}});")
    f.build()


# ═══════════════════════════ g40-tips ═══════════════════════════
def g40():
    """Kartu saran besar (bintang, 'SARAN SAYA'): 'Sebelum pasang harga, tes dulu pakai dokumen yang paling panjang & paling ribet'
    + 3 langkah nyala tepat kata: 3 Pasang harga (pas 'pasang harga', nanti) · 1 Minta dokumen paling ribet · 2 Tes duluan."""
    t0, t1 = T('g40-tips')
    b = G('g40-tips', t0, t1)
    b.fade_in = 0.5                      # sebelumnya a39 (muka)
    css(b)
    t_saran, t_seb, t_pasang = at('saran', 658), at('sebelum kamu', 659.2), at('pasang harga', 659.7)
    t_minta, t_pp, t_ribet, t_klien = at('minta contoh', 660.3), at('paling panjang', 661.7), at('ribet', 662.8), at('dari klien', 663.1)
    t_terus, t_tes, t_duluan = at('Terus tes', 663.9), at('tes pakai', 664.3), at('duluan', 665.5)
    head = (f'<div class="row" style="gap:18px"><span class="tile on" id="g40st" style="width:74px;height:74px;border-radius:21px">{icon("star", 38)}</span>'
            f'<span class="k" style="font-size:18px">SARAN SAYA</span></div>'
            f'<div class="g40t" id="g40t">Sebelum pasang harga, tes dulu pakai dokumen yang '
            f'<span class="hlw" id="g40h1"><i></i><b>paling panjang</b></span> &amp; <span class="hlw" id="g40h2"><i></i><b>paling ribet</b></span></div>')
    b.glass(230, 110, 1460, None, head, t=t_saran - 0.1, cls='solid on', o={'ry': -16, 'rx': 8, 'z': -260, 'y': 40}, i='g40c',
            style='padding:34px 44px 40px;overflow:hidden')
    # kartu mulai = cuma kepala (bintang + SARAN SAYA), tumbuh pas kalimatnya mulai (tinggi diukur waktu build, font udah dimuat)
    b.js(f"(function(){{const el=$('#g40c'), H2=el.offsetHeight, H1=$('#g40t').offsetTop + 14; gsap.set(el,{{height:H1}});"
         f"tl.fromTo(el,{{height:H1}},{{height:H2, duration:.45, ease:'power3.out', immediateRender:false}},F({b.L(t_seb - 0.3)}));}})();")
    b.css.append('.g40t{margin-top:20px;font:700 46px/1.28 Unbounded;letter-spacing:-.035em;color:#fff}'
                 '.g40s{display:flex;align-items:center;gap:20px;height:100%;padding:0 26px}'
                 '.g40n{flex:none;display:flex;align-items:center;justify-content:center;width:58px;height:58px;border-radius:17px;'
                 'background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16);font:700 24px Unbounded;color:#fff}'
                 '.g40s .tile{width:64px;height:64px;border-radius:18px}'
                 '.g40s b{font:700 26px/1.3 Inter;color:#fff}'
                 '.g40s em{display:block;font:400 14px Mono;font-style:normal;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-top:4px}'
                 '.gl.on .g40n{background:#FF991C;border-color:#FFD08A;color:#0A0A0A}')
    b.js(f"IN('#g40t', {b.L(t_seb - 0.12)}, {{y:20, blur:10}}); HLW('#g40h1', {b.L(t_pp - 0.08)}); HLW('#g40h2', {b.L(t_ribet - 0.15)});"
         f"PULSE('#g40st', {b.L(t_saran)}, 1.15);")
    sfx(b, t_saran - 0.1, 'chime.mp3', -12)
    SW, SG, SY, SH = 470, 75, 560, 156
    sx0 = 960 - (3 * SW + 2 * SG) / 2
    steps = [('download', 'Minta dokumen paling panjang &amp; ribet dari klien', '', t_minta - 0.1),
             ('check', 'Tes pakai dokumen itu duluan', '', t_terus - 0.1),
             ('tag', 'Baru pasang harga', 'SETELAH DITES', t_pasang - 0.1)]
    for k, (ic, lb, em, tt) in enumerate(steps):
        sub = f'<em>{em}</em>' if em else ''
        inner = (f'<div class="g40s"><span class="g40n">{k + 1}</span><span class="tile" id="g40i{k}">{icon(ic, 32)}</span>'
                 f'<div><b>{lb}</b>{sub}</div></div>')
        b.glass(sx0 + k * (SW + SG), SY, SW, SH, inner, t=tt, cls='dark', o={'ry': -22, 'rx': 7, 'z': -220, 'y': 40}, i=f'g40s{k}')
        sfx(b, tt, 'pop.mp3', -11)
        if k < 2:
            b.el(f'<span style="color:rgba(255,255,255,.45)">{ARROW_R.format(w=50, h=36)}</span>', sx0 + k * (SW + SG) + SW + 12, SY + SH / 2 - 18,
                 cls='abs', t=t_terus - 0.1 + k * 0.2, a='FADE', i=f'g40a{k}')
    b.js(f"ON('#g40s2', {b.L(t_pasang)}); ON('#g40i2', {b.L(t_pasang)});"
         f"OFF('#g40s2', {b.L(t_minta)}); OFF('#g40i2', {b.L(t_minta)}); ON('#g40s0', {b.L(t_minta)}); ON('#g40i0', {b.L(t_minta)});"
         f"PULSE('#g40i0', {b.L(t_klien)}, 1.12);"
         f"OFF('#g40s0', {b.L(t_tes - 0.05)}); OFF('#g40i0', {b.L(t_tes - 0.05)}); ON('#g40s1', {b.L(t_tes - 0.05)}); ON('#g40i1', {b.L(t_tes - 0.05)});"
         f"PULSE('#g40s1', {b.L(t_duluan - 0.15)}, 1.05);")
    b.build()


ALL = [g31, g32, g33, g34, a35, g36, g37, a39, g40]
