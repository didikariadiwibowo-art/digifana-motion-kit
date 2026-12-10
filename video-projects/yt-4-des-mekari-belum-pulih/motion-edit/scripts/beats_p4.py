#!/usr/bin/env python3
"""Agen 4 — beats_p4.py (308,2–399,5 dtk): dua pelajaran buat pemilik bisnis + penutup.
g43-pelajaran, a44-satujalan, g45-numpuk, g46-cadangan, a47-kabari, g48-hari1, a49-terbuka, g50-balik, a51-tanya, g52-komen.

BENANG MERAH yang dipakai di sini:
- label `n/2 PELAJARAN` (pel_tag) di g43 (dua slot), a44/g45/g46 (1/2), a47/g48/a49 (2/2);
- kata "maintenance" (a04) dipanggil ulang g48 lewat plate asli `pl-mt` + kata raksasa krom;
- dua kartu admin pembuka (admin_hr/admin_cs dari beats_p0, gaya sama persis g02/g03) dipanggil ulang di g50."""
from core import at
from kit import Face, esc
from nate import G, sfx
from timeline import T
from icons import icon
import gaya  # noqa: F401
from beats_p0 import split_giant, kamus, admin_hr, admin_cs, css


# ═══════════════════════════ helper ═══════════════════════════
def pel_tag(b, n, x, y, t, out=None, i=None, big=False):
    """Label benang merah `n/2 PELAJARAN` (pil eyebrow lib.css, angka di badge kuning keemasan)."""
    st = 'background:rgba(10,10,10,.82);border-color:rgba(255,255,255,.18);'
    if big:
        st += 'height:56px;font-size:21px;padding:0 26px 0 9px;'
    return b.el(f'<b>{n}/2</b>PELAJARAN', x, y, cls='eyebrow', t=t, a='IN', o={'x': -26, 'y': 0, 'blur': 8, 'd': .4},
                out=out, i=i, style=st)


# ═══════════════════════════ g43 ═══════════════════════════
def g43():
    """Kemudian terakhir, apa pelajaran yang dapat kita ambil bagi kita yang punya bisnis?"""
    t0, t1 = T('g43-pelajaran')
    b = G('g43-pelajaran', t0, t1)
    b.streak(t0 + .04)
    b.title3('terakhir', 'PELAJARAN', 'apa yang bisa kita ambil buat yang punya bisnis?', at('terakhir', t0) - .12,
             t2=at('pelajaran', t0) - .08, t3=at('dapat kita', t0) - .1, y=170, size=200, cls='goldtxt')
    # dua slot pelajaran (struktur: 1/2 → 2/2), muncul pas "bagi kita yang punya bisnis"
    tb = at('bagi kita', t0)
    b.el('<span class="eyebrow" id="g43p1" style="position:relative;height:68px;font-size:27px;padding:0 32px 0 12px">'
         '<b style="height:46px;font-size:22px;padding:0 16px">1/2</b>PELAJARAN</span>'
         '<span class="eyebrow" id="g43p2" style="position:relative;height:68px;font-size:27px;padding:0 32px 0 12px">'
         '<b style="height:46px;font-size:22px;padding:0 16px;background:rgba(255,255,255,.14);color:#fff">2/2</b>PELAJARAN</span>',
         0, 720, 1920, style='display:flex;justify-content:center;gap:28px')
    b.js(f"IN('#g43p1', {b.L(tb)}, {{y:18, blur:8, d:.36}}); IN('#g43p2', {b.L(tb + .16)}, {{y:18, blur:8, d:.36}});"
         f"tl.to('#g43p2', {{opacity:.5, duration:.3}}, F({b.L(tb + .6)}));")
    sfx(b, tb, 'tik-ui.wav', -13)
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a44 ═══════════════════════════
def a44():
    """Pelajaran pertama adalah jangan cuma punya satu jalan. Teman-teman harus sedia backup di saat penting. Memang cybersecurity
    ini masih belum banyak yang aware ya, terutama di teman-teman yang pengusaha atau bisnis UMKM."""
    t0, t1 = T('a44-satujalan')
    f = Face('a44-satujalan', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    pel_tag(f, 1, 96, 340, at('Pelajaran pertama', t0) - .05, big=True, i='a44tag')
    # fase 1: SATU | kepala | JALAN
    ts = at('satu jalan', t0)
    th = at('harus sedia', t0)
    split_giant(f, 'SATU', 'JALAN', ts - .08, at('jalan', ts) - .06, size=168, y=70, cls='chrome', gap=(735, 1205),
                out=th + .08, small='jangan cuma punya', small_t=at('jangan cuma', t0) - .05)
    # fase 2: sedia BACKUP (kiri, kata kunci kuning keemasan) + blok kanan "di saat penting"
    tm = at('Memang', t0)
    f.giant('BACKUP', 40, 70, at('backup', t0) - .1, size=132, cls='goldtxt', w=695, align='right', out=tm - .05,
            small='harus sedia', small_t=th + .12, small_dy=round(132 * 1.04))
    f.blok('di saat penting', 1500, 360, at('di saat penting', t0) - .05, size=38, out=tm - .05)
    # fase 3: kartu kamus kiri (cybersecurity = keamanan siber, belum banyak yang sadar) + UMKM kanan di ujung beat
    tc = at('cybersecurity', t0)
    kamus(f, 'CYBERSECURITY', '<b>Keamanan siber</b> — masih belum banyak yang <span id="a44k2">sadar</span>', 60, 430, 450, tc - .1,
          i='a44kms')
    f.js(f"tl.set('#a44k2', {{opacity:.2}}, 0); tl.to('#a44k2', {{opacity:1, color:'#FF991C', duration:.25}}, F({f.L(at('aware', t0) - .1)}));")
    tu = at('pengusaha', t0)
    f.giant('UMKM', 1215, 70, at('bisnis UMKM', t0) - .05, size=150, cls='goldtxt', letters=False, w=665, align='left',
            small='terutama pengusaha &', small_t=tu - .1, small_dy=round(150 * 1.04))
    f.auto_out = False            # UMKM diucap 0,7 dtk sebelum beat habis → potong keras pas masih penuh
    f.build()


# ═══════════════════════════ g45 ═══════════════════════════
G45CSS = ('.g45-box{border-radius:36px}.g45-box .g45-lb{position:absolute;left:0;right:0;bottom:30px;text-align:center;font:400 22px Mono;'
          'letter-spacing:.24em;color:#FF991C}.g45-box.bad .g45-lb{color:#FF8A80}')


def g45():
    """Kalau gaji, chat pelanggan, dan pembukuan kamu numpuk di satu sistem, satu gangguan aja bisa bikin bisnis kamu itu ikut berhenti."""
    t0, t1 = T('g45-numpuk')
    b = G('g45-numpuk', t0, t1)
    b.css.append(G45CSS)
    pel_tag(b, 1, 96, 56, t0 + .08, big=True)
    # kotak "SATU SISTEM" (di DOM duluan → di belakang ubin); muncul pas "numpuk"
    tn = at('numpuk', t0)
    b.el('<div class="g45-lb" id="g45lb">SATU SISTEM</div>', 540, 190, 840, 450, cls='gl g45-box', t=tn - .05, a='IN',
         o={'s': .86, 'y': 0, 'blur': 14, 'd': .45}, i='g45box')
    b.js(f"FADE('#g45lb', {b.L(at('satu sistem', t0) - .05)}, .25);")
    # tiga ubin: muncul pas tiap kata, lalu numpuk ke dalam kotak
    S, Y = 240, 290
    tiles = [('g45a', 'Gaji', 'coin', at('gaji', t0) - .05, 320, (710, 395, -4)),
             ('g45b', 'Chat pelanggan', 'chat', at('cat pelanggan', t0) - .05, 840, (960, 390, 0)),
             ('g45c', 'Pembukuan', 'book', at('pembukaan', t0) - .05, 1360, (1210, 395, 4))]
    for i, nm, ic, tt, x, _ in tiles:
        b.apptile(nm, x, Y, tt, size=S, ic=ic, i=i)
    b.js("gsap.set('#g45b', {zIndex:3}); gsap.set('#g45a,#g45c', {zIndex:2});")
    for k, (i, nm, ic, tt, x, (cx, cy, rot)) in enumerate(tiles):
        dx, dy = cx - (x + S / 2), cy - (Y + S / 2)
        b.js(f"tl.to('#{i}', {{x:{dx}, y:{dy}, rotation:{rot}, scale:.85, duration:.5, ease:'power3.inOut'}}, F({b.L(tn + .08 + k * .06)}));")
    sfx(b, tn + .08, 'whoosh-naik.wav', -12)
    # satu gangguan → glitch, semua merah
    tg = at('satu gangguan', t0)
    b.glitch(tg)
    b.chip(esc('satu gangguan aja'), 0, 64, t=tg, ic='alert', cls='bad', i='g45ch', o={'y': 16, 'blur': 8})
    b.js("gsap.set('#g45ch', {left:'50%', xPercent:-50});")
    b.lit('#g45box', tg + .05, 'bad')
    for k, (i, *_r) in enumerate(tiles):
        b.lit(f'#{i}', tg + .1 + k * .08, 'bad')
    b.js(f"tl.fromTo('#g45box', {{x:-12}}, {{x:0, duration:.4, ease:'elastic.out(1,0.3)', immediateRender:false}}, F({b.L(tg + .05)}));")
    # bisnis kamu ikut BERHENTI (diucap di ujung beat → utuh, tanpa auto-out)
    b.giant('BERHENTI', 0, 722, at('itu ikut', t0) - .04, size=170, cls='goldtxt', letters=False, w=1920, align='center',
            small='bisnis kamu ikut', small_t=at('bisnis kamu', t0) - .05)
    b.ilus()
    b.auto_out = False
    b.build()


# ═══════════════════════════ g46 ═══════════════════════════
G46CSS = ('.g46-cd{border-radius:30px;padding:30px 32px;background:linear-gradient(170deg,rgba(32,32,34,.93),rgba(14,14,15,.95));'
          'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
          '.g46-cd.on{border-color:rgba(255,170,70,.95);box-shadow:inset 0 1.5px 0 rgba(255,220,170,.4),0 0 0 1px rgba(255,153,28,.3),'
          '0 0 46px rgba(255,153,28,.3),0 40px 110px rgba(0,0,0,.75)}'
          '.g46-cd .g46-n{font:700 88px/1 Unbounded;letter-spacing:-.05em}'
          '.g46-cd .tile{position:absolute;right:30px;top:30px;width:96px;height:96px;border-radius:28px}'
          '.g46-cd .g46-l{font:400 17px Mono;letter-spacing:.18em;color:rgba(255,255,255,.5);margin-top:44px}'
          '.g46-cd .g46-t{font:600 38px/1.16 Unbounded;letter-spacing:-.03em;color:#fff;margin-top:12px}'
          '.g46-cd .g46-s{font:400 28px/1.35 Inter;color:rgba(255,255,255,.7);margin-top:16px}'
          '.g46-cd .g46-ok{position:absolute;left:32px;bottom:30px;display:flex;align-items:center;gap:14px;font:400 18px Mono;'
          'letter-spacing:.16em;color:#FF991C}.g46-cd .g46-ok .chk{width:50px;height:50px;border-radius:15px}')


def g46():
    """Siapin rencana cadangan dari sekarang. Misalnya, pastiin bagian keuangan bisa transfer gaji manual lewat internet banking.
    Terus ekspor daftar kontak pelanggan secara rutin dan siapin nomor WhatsApp cadangan buat ngabarin mereka."""
    t0, t1 = T('g46-cadangan')
    b = G('g46-cadangan', t0, t1)
    css(b)
    b.css.append(G46CSS)
    b.streak(t0 + .04)
    pel_tag(b, 1, 96, 56, t0 + .1, big=True)
    b.giant('RENCANA CADANGAN', 0, 120, at('rencana cadangan', t0) - .08, size=104, cls='chrome', w=1920, align='center',
            small='siapin', small_t=at('Siapin', t0) - .05)
    tds = at('dari sekarang', t0)
    b.blok('dari sekarang', 0, 252, tds - .05, size=38, i='g46ds')
    b.js("gsap.set('#g46ds', {left:'50%', xPercent:-50});")
    W, H, GAP, Y = 500, 470, 40, 360
    xs = [round(960 - (3 * W + 2 * GAP) / 2 + k * (W + GAP)) for k in range(3)]
    tm = at('Misalnya', t0)
    for k, x in enumerate(xs):          # 3 slot kosong: "misalnya" → penonton tahu bakal ada 3 langkah
        b.el('', x, Y, W, H, cls='slt', t=tm + k * .08, a='IN', o={'y': 20, 'blur': 8, 'd': .3})
    cards = [
        ('coin', 'BAGIAN KEUANGAN', 'Transfer gaji manual', 'lewat internet banking',
         at('keuangan', t0) - .1, at('internet banking', t0) - .1, at('banking', t0) + .3),
        ('download', 'DATA PELANGGAN', 'Ekspor daftar kontak pelanggan', 'secara rutin',
         at('ekspor', t0) - .1, at('secara rutin', t0) - .05, at('rutin', t0) + .25),
        ('phone', 'SALURAN CADANGAN', 'Nomor WhatsApp cadangan', 'buat ngabarin pelanggan',
         at('siapin nomor', t0) - .1, at('buat ngabarin', t0) - .05, at('mereka', t0 + 12) - .35),
    ]
    for k, (ic, lab, ttl, sub, tin, tsub, tok) in enumerate(cards):
        i = f'g46c{k + 1}'
        inner = (f'<div class="g46-n"><span class="goldtxt">{k + 1}</span></div><span class="tile">{icon(ic, 46, 2)}</span>'
                 f'<div class="g46-l">{esc(lab)}</div><div class="g46-t">{esc(ttl)}</div><div class="g46-s" id="{i}s">{esc(sub)}</div>'
                 f'<div class="g46-ok" id="{i}k"><span class="chk">{icon("check", 30, 2.8)}</span>SIAP</div>')
        b.el(inner, xs[k], Y, W, H, cls='g46-cd', t=tin, a='IN3', o={'ry': -22, 'z': -260, 'y': 40, 'd': .6}, i=i)
        sfx(b, tin, 'kartu-mendarat.wav', -11)
        b.js(f"IN('#{i}s', {b.L(tsub)}, {{y:14, blur:8, d:.32}});")
        b.js(f"POP('#{i}k', {b.L(tok)}, {{from:.4}});")
        b.lit(f'#{i}', tok, 'on')
        sfx(b, tok, 'tik-ui.wav', -13)
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a47 ═══════════════════════════
def a47():
    """Nah, pelajaran kedua adalah kalau misalkan ada masalah, kabari pelanggan lebih awal."""
    t0, t1 = T('a47-kabari')
    f = Face('a47-kabari', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    pel_tag(f, 2, 96, 340, at('pelajaran kedua', t0) - .05, big=True, i='a47tag')
    f.el(esc('kalau ada masalah,'), 96, 410, cls='gsm', t=at('kalau misalkan', t0) - .05, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
         style='font-size:44px', i='a47km')
    # KABARI (kiri, kuning keemasan) | kepala | LEBIH / AWAL (kanan, krom, dua baris)
    tk = at('kabari', t0)
    f.giant('KABARI', 40, 70, tk - .08, size=150, cls='goldtxt', w=695, align='right',
            small='pelanggan', small_t=at('pelanggan', tk) - .05, small_dy=round(150 * 1.04), small_size=46)
    tl_ = at('lebih awal', t0)
    f.giant('LEBIH', 1215, 56, tl_ - .3, size=128, cls='chrome', letters=False, w=665, align='left')
    f.giant('AWAL', 1215, 190, tl_ - .12, size=128, cls='chrome', letters=False, w=665, align='left', sfx=False)
    f.auto_out = False            # "lebih awal" diucap di 0,6 dtk terakhir → potong keras pas masih penuh
    f.build()


# ═══════════════════════════ g48 ═══════════════════════════
def g48():
    """Di hari pertama yang dilihat pengguna cuma tulisan maintenance, dan itu bikin banyak orang bingung dan kesel, makanya mereka
    akhirnya pada speak up di Twitter, X, ataupun di Instagram. Nah, untungnya di hari yang sama Mekari terbuka soal serangannya
    dan CEO-nya juga minta maaf langsung ke pengguna."""
    t0, t1 = T('g48-hari1')
    b = G('g48-hari1', t0, t1)
    css(b)
    pel_tag(b, 2, 96, 56, t0 + .08, big=True)
    tn = at('untungnya', t0) - .25          # pindah fase 3
    # ── fase 1: halaman maintenance asli + kata raksasa MAINTENANCE (callback a04)
    tw = at('yang dilihat', t0)
    w = b.window('pl-mt', 610, 296, 700, 540, tw - .1, view=(450, 400, 1.25), light=True)
    tm = at('maintenance', t0)
    b.giant('MAINTENANCE', 0, 112, tm - .12, size=150, cls='chrome', w=1920, align='center',
            small='yang dilihat pengguna cuma tulisan', small_t=at('cuma tulisan', t0) - .1, out=at('bingung', t0) - .5)
    w.rbox(tm + .25, 333, 557, 234, 27)
    b.chip(esc('hari pertama'), 1350, 330, t=at('hari pertama', t0) - .05, ic='calendar', cls='sm', out=at('bingung', t0) - .5)
    sp = b.srcpill('halaman maintenance mekari account', 640, 850, tw + .5)
    # ── fase 2: jendela geser ke kiri, komentar pengguna numpuk di kanan (ILUSTRASI)
    tb = at('bingung', t0)
    b.js(f"tl.to('#{w.id}s', {{x:-450, y:-50, duration:.6, ease:'power3.inOut'}}, F({b.L(tb - .45)}));"
         f"tl.to('#{sp}', {{x:-450, y:-50, duration:.6, ease:'power3.inOut'}}, F({b.L(tb - .45)}));")
    b.blok('bikin bingung dan kesel', 1000, 226, tb - .05, size=40, out=tn)
    cm = [('Pengguna X', 'Kok tulisannya maintenance terus ya?', tb, 'user'),
          ('Pengguna X', 'Gaji karyawan belum cair, kami harus jawab apa?', at('kesel', t0) - .05, 'user'),
          ('Pengguna X', 'Tolong kasih info yang jelas dong.', at('Tweet', t0) - .1, 'user'),
          ('Pengguna Instagram', 'Min, sebenarnya ada masalah apa?', at('Instagram', t0) - .1, 'insta')]
    for k, (nm, tx, tt, ic) in enumerate(cm):
        b.comment(nm, tx, 1000, 322 + k * 126, tt, ic=ic, w=820, out=tn + k * .04)
    b.chip(esc('speak up'), 1560, 226, t=at('speak up', t0) - .05, ic='comment', cls='sm', out=tn, i='g48su')
    il = b.ilus('ILUSTRASI KOMENTAR', t=tb)
    b.out(f'#{il}', tn)
    w.out(tn)
    b.out(f'#{sp}', tn)
    # ── fase 3: untungnya, di hari yang sama Mekari TERBUKA ✓ ✓
    b.el('<span id="g48u1">untungnya,</span> <span id="g48u2">di hari yang sama, Mekari</span>', 0, 168, 1920, cls='t3s',
         style='text-align:center')
    b.js(f"IN('#g48u1', {b.L(at('untungnya', t0) - .05)}, {{y:16, blur:10, d:.32}}); IN('#g48u2', {b.L(at('di hari yang sama', t0) - .05)}, {{y:16, blur:10, d:.32}});")
    b.giant('TERBUKA', 0, 250, at('terbuka', t0) - .1, size=210, cls='goldtxt', w=1920, align='center')
    c1 = f'<span class="chip on" id="g48c1" style="position:relative;height:84px;font-size:32px"><span class="ci" style="width:60px;height:60px">{icon("check", 32, 2.6)}</span><span>soal serangannya</span></span>'
    c2 = f'<span class="chip on" id="g48c2" style="position:relative;height:84px;font-size:32px"><span class="ci" style="width:60px;height:60px">{icon("check", 32, 2.6)}</span><span>CEO minta maaf langsung ke pengguna</span></span>'
    b.el(c1 + c2, 0, 548, 1920, style='display:flex;justify-content:center;gap:28px')
    b.js(f"IN('#g48c1', {b.L(at('soal serangannya', t0) - .05)}, {{y:20, blur:8, d:.36}}); IN('#g48c2', {b.L(at('CEO-nya', t0) - .05)}, {{y:20, blur:8, d:.36}});")
    sfx(b, at('soal serangannya', t0) - .05, 'tik-ui.wav', -13)
    sfx(b, at('CEO-nya', t0) - .05, 'tik-ui.wav', -13)
    b.el('<span id="g48sp" class="srcp" style="position:relative"><b>SUMBER</b>Inilah.com &amp; Katadata · 26 Nov 2026</span>', 0, 690, 1920,
         style='display:flex;justify-content:center')
    b.js(f"IN('#g48sp', {b.L(at('serangannya', t0) + .3)}, {{y:-14}});")
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a49 ═══════════════════════════
def a49():
    """Nah, menurut saya pelanggan biasanya bisa nerima kabar buruk. Yang bikin mereka marah itu biasanya nggak ada keterbukaan
    atau didiamkan."""
    t0, t1 = T('a49-terbuka')
    f = Face('a49-terbuka', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    pel_tag(f, 2, 96, 340, t0 + .1, big=True, i='a49tag')
    # fase 1: pelanggan bisa nerima | KABAR | kepala | BURUK
    ty = at('Yang bikin', t0)
    f.blok('pelanggan bisa nerima', 96, 470, at('bisa nerima', t0) - .1, size=40, out=ty - .1, i='a49bk')
    f.el(esc('menurut saya,'), 96, 470, cls='gsm', t=at('menurut', t0) - .05, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
         style='font-size:36px;color:rgba(255,255,255,.8)', out=ty - .1, i='a49ms')
    split_giant(f, 'KABAR', 'BURUK', at('kabar buruk', t0) - .08, at('buruk', t0 + 2) - .06, size=160, y=70, cls='chrome',
                gap=(735, 1225), out=at('marah', t0) - .05)
    # fase 2: yang bikin marah: ✕ gak ada keterbukaan · atau DIDIAMKAN (di atas kepala, diucap di ujung beat)
    f.el(esc('yang bikin mereka marah:'), 96, 410, cls='gsm', t=ty + .15, a='IN', o={'y': 16, 'blur': 10, 'd': .32}, style='font-size:44px',
         i='a49mr')
    f.chip(esc('gak ada keterbukaan'), 96, 486, t=at('keterbukaan', t0) - .25, ic='x', cls='bad', i='a49kt')
    f.css.append('#a49kt{height:94px;font-size:38px;gap:18px;padding:0 34px 0 14px;border-radius:28px}#a49kt .ci{width:64px;height:64px;border-radius:18px}#a49kt .ci svg{width:34px;height:34px}')
    f.giant('DIDIAMKAN', 60, -8, at('atau didiamkan', t0) + .05, size=132, cls='goldtxt', w=1800, align='center', letters=False)
    f.el(esc('atau'), 0, 508, cls='gsm', t=at('atau didiamkan', t0) - .05, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
         style='font-size:44px;color:rgba(255,255,255,.75)', i='a49at')
    f.js("gsap.set('#a49at', {left: document.querySelector('#a49kt').offsetWidth + 96 + 24});")
    f.auto_out = False            # "didiamkan" diucap 0,5 dtk sebelum beat habis → potong keras pas masih penuh
    f.build()


# ═══════════════════════════ g50 ═══════════════════════════
def g50():
    """Sekarang balik lagi ke admin HR dan admin CS di awal video tadi. Nah, masalah terbesar mereka itu bukan cuma aplikasinya mati.
    Masalahnya, mereka itu nggak punya rencana kalau aplikasinya mati."""
    t0, t1 = T('g50-balik')
    b = G('g50-balik', t0, t1)
    # ── fase 1 (sesudah beat A → langsung isi, tanpa streak): CALLBACK dua kartu admin persis gaya g02/g03 (ILUSTRASI)
    c = (f'<span class="chip sm" id="g50bk" style="position:relative"><span class="ci">{icon("undo", 24, 2.2)}</span>'
         f'<span>balik ke awal video</span></span>')
    # chip mulai besar di tengah ("Sekarang balik lagi…"), lalu naik mengecil ke atas pas kartu admin datang
    th = at('admin HR', t0)
    b.el(c, 0, 96, 1920, style='display:flex;justify-content:center', i='g50bkw')
    b.js(f"IN('#g50bk', {b.L(t0 + .06)}, {{y:-16, blur:8, d:.36}});"
         f"tl.set('#g50bkw', {{y:360, scale:1.7}}, 0); tl.to('#g50bkw', {{y:0, scale:1, duration:.55, ease:'power3.inOut'}}, F({b.L(th - .5)}));")
    sfx(b, t0 + .06, 'tik-ui.wav', -13)
    admin_hr(b, 140, 196, 760, t=th - .15, failed=th + .45, i='g50hr')
    tc = at('admin CS', t0)
    ts = [tc + .1 + k * .16 for k in range(4)]
    admin_cs(b, 1020, 196, 760, 560, t=tc - .15, t_msgs=ts, badge=(ts[0], 48, .7), blocked=at('awal video', t0), i='g50cs')
    il = b.ilus(t=th)
    # ── fase 2: kartu mundur ke atas & redup; "masalah terbesar mereka bukan cuma APLIKASINYA MATI" (dicoret)
    tm = at('masalah terbesar', t0)
    tp = at('mereka itu', at('Masalahnya', t0)) - .45      # fase 3 mulai pas "mereka itu" (sesudah "Masalahnya,")
    b.js(f"tl.to(['#g50hr', '#g50cs'], {{scale:.6, y:-90, opacity:.42, filter:'blur(2px)', transformOrigin:'50% 0%', duration:.6, "
         f"ease:'power3.inOut'}}, F({b.L(tm - .3)}));")
    b.out('#g50bk', tm - .3)
    b.el('<span id="g50m1">masalah terbesar mereka</span> <span id="g50m2">bukan cuma</span>', 0, 530, 1920, cls='t3s',
         style='text-align:center')
    b.js(f"IN('#g50m1', {b.L(tm - .05)}, {{y:16, blur:10, d:.32}}); IN('#g50m2', {b.L(at('bukan cuma', t0) - .05)}, {{y:16, blur:10, d:.32}});")
    ta = at('aplikasinya mati', t0)
    am = b.bigt('APLIKASINYA MATI', 0, 620, ta - .08, size=124, cls='chrome', w=1920, align='center')
    tk = at('mati', ta) + .12
    b.el('', 0, 690, 10, cls='strike', i='g50sk')
    b.css.append('#g50sk{height:12px;border-radius:6px}')
    b.js(f"{{const s=document.querySelector('#{am} span'); gsap.set('#g50sk', {{left:960 - s.offsetWidth/2 - 26, width:s.offsetWidth + 52, rotation:-1}});}}"
         f"STRIKE('#g50sk', {b.L(tk)}, .3); tl.to('#{am}', {{opacity:.5, duration:.3}}, F({b.L(tk)}));")
    sfx(b, tk, 'whoosh-turun.wav', -9)
    for sel in ('#g50hr', '#g50cs', '#g50m1', '#g50m2', f'#{am}', '#g50sk', f'#{il}'):
        b.out(sel, tp)
    # ── fase 3: masalahnya, mereka itu | GAK PUNYA | RENCANA | kalau aplikasinya mati
    b.el(esc('masalahnya, mereka itu'), 0, 180, 1920, cls='t3s', t=tp + .3, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
         style='text-align:center')
    b.giant('GAK PUNYA', 0, 262, at('nggak punya', t0) - .06, size=190, cls='goldtxt', w=1920, align='center')
    b.giant('RENCANA', 0, 470, at('rencana', t0) - .06, size=190, cls='goldtxt', w=1920, align='center', sfx=False)
    b.el(esc('kalau aplikasinya mati'), 0, 706, 1920, cls='t3i', t=at('kalau aplikasinya', t0) - .05, a='IN',
         o={'y': 22, 'blur': 12, 'd': .4}, style='text-align:center')
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a51 ═══════════════════════════
A51CSS = ('.a51-q{padding:26px 30px;border-radius:28px;background:linear-gradient(165deg,rgba(30,30,30,.9),rgba(12,12,12,.88));'
          'border:1.5px solid rgba(255,255,255,.14);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.14),0 30px 80px rgba(0,0,0,.6)}'
          '.a51-q .a51-l{display:flex;align-items:center;gap:12px;font:400 19px Mono;letter-spacing:.2em;color:#FF991C;margin-bottom:16px}'
          '.a51-q .a51-t{font:italic 400 36px/1.3 Inter;color:#fff}')
A51Q = 'Kalau aplikasi yang paling kita andalkan mati 3 hari, kira-kira kita bakal gimana?'


def a51():
    """Jadi, minggu ini coba tanya satu hal ke tim kamu. Kalau aplikasi yang paling kita andalkan mati 3 hari, kira-kira kita bakal gimana?"""
    t0, t1 = T('a51-tanya')
    f = Face('a51-tanya', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    f.css.append(A51CSS)
    tq = at('Kalau aplikasi', t0)
    t3 = at('3 hari', t0)
    # kiri: instruksi buat penonton
    f.el(esc('minggu ini, coba'), 96, 410, cls='gsm', t=at('minggu ini', t0) - .05, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
         style='font-size:44px', out=t3 - .35, i='a51mg')
    f.blok('tanya ke tim kamu', 96, 476, at('tanya', t0) - .05, size=44, out=t3 - .35, i='a51bk')
    # kanan: kartu pertanyaan, diketik pas Dika ngucapin pertanyaannya
    inner = (f'<div class="a51-l">{icon("users", 24, 2)}TANYA KE TIM</div><div class="a51-t">“<span id="a51tx"></span>”</div>')
    f.el(inner, 1440, 300, 440, 318, cls='a51-q', t=tq - .2, a='IN3', o={'ry': -20, 'z': -240, 'y': 30, 'd': .55}, i='a51q')
    sfx(f, tq - .2, 'kartu-mendarat.wav', -11)
    f.type('#a51tx', tq - .02, A51Q, 23)
    # giant 3 | HARI di belakang kepala pas "mati 3 hari"
    split_giant(f, '3', 'HARI', t3 - .08, at('hari', t3) - .06, size=190, y=50, cls='goldtxt', gap=(735, 1205))
    f.auto_out = False            # pertanyaan baru lengkap pas "gimana?" (0,3 dtk sebelum beat habis) → potong keras pas masih penuh
    f.build()


# ═══════════════════════════ g52 ═══════════════════════════
G52CSS = ('.g52-box{padding:34px 40px;border-radius:30px;background:linear-gradient(170deg,rgba(32,32,34,.92),rgba(14,14,15,.94));'
          'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
          '.g52-r1{display:flex;align-items:center;gap:26px}'
          '.g52-av{width:88px;height:88px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;'
          'background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.16);color:rgba(255,255,255,.75)}'
          '.g52-in{position:relative;flex:1;height:76px;display:flex;align-items:center;font:400 40px Inter;color:#fff;white-space:nowrap;'
          'border-bottom:2px solid rgba(255,255,255,.22)}'
          '.g52-in .g52-ph{position:absolute;left:0;color:rgba(255,255,255,.38)}'
          '.g52-in .g52-cr{display:inline-block;width:3px;height:46px;margin-left:3px;background:#fff;opacity:0}'
          '.g52-in .g52-ul{position:absolute;left:0;right:0;bottom:-2px;height:2px;background:#fff;transform:scaleX(0);transform-origin:50% 50%}'
          '.g52-r2{display:flex;justify-content:flex-end;gap:14px;margin-top:30px}'
          '.g52-bt{height:74px;padding:0 34px;border-radius:999px;display:flex;align-items:center;font:700 30px Inter;color:rgba(255,255,255,.78)}'
          '.g52-bt.g52-ok{background:rgba(255,255,255,.09);color:rgba(255,255,255,.4)}'
          '.g52-bt.g52-ok.on{background:#FF991C;color:#0A0A0A;box-shadow:0 0 36px rgba(255,153,28,.4)}')
G52A = 'Aplikasi yang paling bikin bisnis saya lumpuh: …'


def g52():
    """Tulis di kolom komentar aplikasi apa yang paling bikin bisnis kamu lumpuh kalau besoknya mati."""
    t0, t1 = T('g52-komen')
    b = G('g52-komen', t0, t1)
    b.css.append(G52CSS)
    tk = at('komentar', t0)
    b.giant('KOMENTAR', 0, 104, tk - .08, size=150, cls='chrome', w=1920, align='center',
            small='tulis di kolom', small_t=at('Tulis', t0) - .1, small_size=42)
    # pertanyaan persis ucapan Dika
    tq = at('aplikasi apa', t0)
    b.el(esc('Aplikasi apa yang paling bikin bisnis kamu lumpuh kalau besoknya mati?'), 0, 296, 1920, cls='t3i', t=tq - .05, a='IN',
         o={'y': 22, 'blur': 12, 'd': .4}, style='text-align:center;font-size:46px')
    # kolom komentar generik (ILUSTRASI, tanpa logo platform)
    inner = (f'<div class="g52-r1"><div class="g52-av">{icon("user", 44, 2)}</div>'
             f'<div class="g52-in"><span class="g52-ph" id="g52ph">Tambahkan komentar…</span><span id="g52tx"></span>'
             f'<i class="g52-cr" id="g52cr"></i><i class="g52-ul" id="g52ul"></i></div></div>'
             f'<div class="g52-r2"><span class="g52-bt">Batal</span><span class="g52-bt g52-ok" id="g52ok">Komentar</span></div>')
    b.el(inner, 310, 430, 1300, cls='g52-box', t=at('kolom', t0) - .1, a='IN3', o={'rx': 14, 'z': -260, 'y': 40, 'd': .6}, i='g52bx')
    sfx(b, at('kolom', t0) - .1, 'kartu-mendarat.wav', -11)
    ta = tq + .15                                   # mulai ngetik jawaban contoh
    b.js(f"tl.set('#g52ph', {{opacity:1}}, 0); tl.set('#g52ph', {{opacity:0}}, F({b.L(ta)}));"
         f"tl.set('#g52cr', {{opacity:0}}, 0); tl.set('#g52cr', {{opacity:1}}, F({b.L(ta)}));"
         f"tl.set('#g52ul', {{scaleX:0}}, 0); tl.to('#g52ul', {{scaleX:1, duration:.3, ease:'power2.out'}}, F({b.L(ta - .1)}));")
    d = b.type('#g52tx', ta, G52A, 24)
    b.lit('#g52ok', ta + .1)
    tc = ta + d + .05                               # orb mendarat di tombol "Komentar"
    b.orb(1760, 880, 1468, 619, tc - .45, d=.45)
    b.pulse('#g52ok', tc, 1.1)
    b.ilus('ILUSTRASI', t=at('kolom', t0))
    b.build()


ALL = [g43, a44, g45, g46, a47, g48, a49, g50, a51, g52]
