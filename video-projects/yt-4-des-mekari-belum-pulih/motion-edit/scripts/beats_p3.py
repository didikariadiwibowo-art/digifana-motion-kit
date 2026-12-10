#!/usr/bin/env python3
"""Agen 3 — 4 DES VID 1 YT (insiden siber Mekari · gaya edit premium), rentang 206,8–308,2 dtk:
a32-lama, g33-alasan1, g34-alasan2, g35-alasan3, g36-tanya, a37-hoaks, g38-3hal, g39-langkah1, g40-langkah2, a41-penipuan, g42-panduan.

BENANG MERAH yang dipegang modul ini:
- kartu nomor ALASAN 1/3 · 2/3 · 3/3 (`nomor()`), posisi & gaya sama di g33/g34/g35;
- 3 pertanyaan BELUM DIJAWAB (g36) = 3 kartu kaca + stempel kuning keemasan;
- checklist 3 langkah (`ceklis()`): besar di g38, versi kecil kiri atas di g39/g40/g42 (langkah aktif nyala, yang lewat dicentang).
"""
from core import at
from kit import Face, esc
from nate import G, sfx
from timeline import T
from icons import icon
import gaya  # noqa: F401  (pasang komponen gaya ke Beat)
from beats_p0 import split_giant, kamus, app_card, css as p0css

SRC_CEO = 'mekari.com/announcement · Update CEO 30 Nov 2026'
SRC_STATUS = 'mekari.com/announcement · 3 Des 2026'
SRC_PANDUAN = 'mekari.com/announcement · Panduan Keamanan 3 Des 2026'
SRC_CNBC = 'CNBC Indonesia · 3 Des 2026'

LANGKAH = ['Hapus cache & ganti password', 'Cek ulang transaksi', 'Hati-hati sama penipuan']

P3CSS = (
    # kartu nomor alasan (1/3 · 2/3 · 3/3)
    '.p3n{display:flex;align-items:center;gap:28px;padding:16px 38px 16px 28px;border-radius:28px;white-space:nowrap;'
    'background:linear-gradient(165deg,rgba(32,32,34,.9),rgba(14,14,15,.92));border:1.5px solid rgba(255,255,255,.13);'
    'box-shadow:inset 0 1.5px 0 rgba(255,255,255,.14),0 30px 80px rgba(0,0,0,.6)}'
    '.p3n>.nn{display:flex;align-items:baseline;font:700 118px/1 Unbounded;letter-spacing:-.06em}'
    '.p3n>.nn>i{font:700 46px Unbounded;font-style:normal;color:rgba(255,255,255,.4);margin-left:8px;letter-spacing:-.02em}'
    '.p3n .nk{font:400 17px Mono;letter-spacing:.2em;color:rgba(255,255,255,.55)}'
    '.p3n .nh{font:700 46px/1.1 Unbounded;letter-spacing:-.035em;color:#fff;margin-top:10px}'
    # checklist 3 langkah
    '.p3ck{padding:26px 30px;border-radius:30px;background:linear-gradient(165deg,rgba(32,32,34,.9),rgba(14,14,15,.92));'
    'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.14),0 30px 80px rgba(0,0,0,.6)}'
    '.p3ck>.ckh{font:400 17px Mono;letter-spacing:.2em;color:rgba(255,255,255,.55);margin:0 0 16px 6px}'
    '.p3ck .ckr{position:relative;display:flex;align-items:center;gap:22px;height:96px;padding:0 26px 0 18px;margin-top:14px;border-radius:22px;'
    'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.09);white-space:nowrap}'
    '.p3ck .ckn{width:60px;height:60px;border-radius:17px;display:flex;align-items:center;justify-content:center;flex:none;'
    'font:700 28px Unbounded;color:rgba(255,255,255,.75);background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16)}'
    '.p3ck .ckt{font:700 38px Inter;color:#fff;letter-spacing:-.01em}'
    '.p3ck .ckc{margin-left:auto;width:52px;height:52px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;'
    'border:2px dashed rgba(255,255,255,.22);color:transparent}'
    '.p3ck .ckr.on{border-color:rgba(255,170,70,.95);background:rgba(255,153,28,.07);box-shadow:0 0 34px rgba(255,153,28,.28)}'
    '.p3ck .ckr.on .ckn{background:#FF991C;color:#0A0A0A;border-color:#FFD08A}'
    '.p3ck .ckr.done .ckt{color:rgba(255,255,255,.55)}'
    '.p3ck .ckr.done .ckc{border:2px solid rgba(255,255,255,.5);background:rgba(255,255,255,.1);color:#fff}'
    '.p3ck .ckr .ckc>b{position:absolute;width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
    'background:#FF991C;color:#0A0A0A;opacity:0}'
    '.p3ck.sm{padding:16px 18px;border-radius:22px}.p3ck.sm>.ckh{font-size:14px;margin:0 0 6px 4px}'
    '.p3ck.sm .ckr{height:56px;margin-top:8px;gap:14px;padding:0 14px 0 10px;border-radius:15px}'
    '.p3ck.sm .ckn{width:36px;height:36px;border-radius:11px;font-size:17px}.p3ck.sm .ckt{font-size:23px}'
    '.p3ck.sm .ckc,.p3ck.sm .ckr .ckc>b{width:32px;height:32px}'
    # pil kecil centang / ubin generik bernama
    '.p3ok{position:absolute;width:46px;height:46px;border-radius:50%;background:#FF991C;color:#0A0A0A;display:flex;align-items:center;'
    'justify-content:center;box-shadow:0 0 0 4px #0A0A0A,0 0 24px rgba(255,153,28,.7);z-index:5}'
    '.p3lbl{font:400 18px Mono;letter-spacing:.18em;color:rgba(255,255,255,.55);white-space:nowrap;text-transform:uppercase}'
    '.p3it{font:italic 400 60px/1.2 Inter;color:rgba(255,255,255,.92);white-space:nowrap}'
)


def css(b):
    p0css(b)
    if P3CSS not in b.css:
        b.css.append(P3CSS)


def nomor(b, n, judul, t, t_judul=None, x=80, y=50, i=None):
    """Kartu nomor ALASAN n/3 (BENANG MERAH g33–g35): angka kuning keemasan besar + judul alasan."""
    css(b)
    i = i or f'{b.bid[:3]}nm'
    inner = (f'<div class="nn"><span class="goldtxt">{n}</span><i>/3</i></div>'
             f'<div><div class="nk">ALASAN {["PERTAMA", "KEDUA", "KETIGA"][n - 1]}</div><div class="nh" id="{i}h">{esc(judul)}</div></div>')
    b.el(inner, x, y, cls='p3n', t=t, a='IN3', o={'ry': 26, 'rx': 6, 'z': -260, 'y': 30, 'd': .6}, i=i)
    b.js(f"IN('#{i}h', {b.L(t_judul if t_judul is not None else t + .3)}, {{y:16, blur:10, d:.36}});")
    sfx(b, t, 'kartu-mendarat.wav', -9)
    return i


def ceklis(b, x, y, w, t, aktif=None, selesai=(), small=True, t_rows=None, t_done=None, t_on=None, head='3 LANGKAH BUAT KAMU', i=None):
    """Checklist 3 langkah (BENANG MERAH g38/g39/g40/g42). aktif = nomor langkah yang nyala (1..3), selesai = langkah yang sudah dicentang.
    t_rows = detik tiap baris masuk (default ikut kartu). t_on = detik langkah aktif nyala. t_done = detik langkah aktif dicentang (akhir beat)."""
    css(b)
    i = i or f'{b.bid[:3]}ck'
    rows = ''
    for k, txt in enumerate(LANGKAH):
        st = 'done' if (k + 1) in selesai else ''
        rows += (f'<div class="ckr {st}" id="{i}r{k}"><div class="ckn">{k + 1}</div><div class="ckt">{esc(txt)}</div>'
                 f'<div class="ckc">{icon("check", 30 if not small else 20, 3)}<b id="{i}c{k}">{icon("check", 30 if not small else 20, 3)}</b></div></div>')
    b.el(f'<div class="ckh">{esc(head)}</div>{rows}', x, y, w, cls=f'p3ck {"sm" if small else ""}', t=t, a='IN3',
         o={'ry': 22, 'rx': 6, 'z': -240, 'y': 30, 'd': .55}, i=i)
    if t_rows:
        for k, tr in enumerate(t_rows):
            b.js(f"IN('#{i}r{k}', {b.L(tr)}, {{x:-30, y:0, blur:8, d:.32}});")
            sfx(b, tr, 'tik-ui.wav', -14)
    if aktif:
        b.lit(f'#{i}r{aktif - 1}', t_on if t_on is not None else t + .35, 'on')
        b.pulse(f'#{i}r{aktif - 1}', t_on if t_on is not None else t + .35, 1.04)
        if t_done is not None:
            b.js(f"tl.set('#{i}c{aktif - 1}', {{opacity:0}}, 0); tl.fromTo('#{i}c{aktif - 1}', {{opacity:0, scale:.3}}, "
                 f"{{opacity:1, scale:1, duration:.32, ease:'back.out(3)', immediateRender:false}}, F({b.L(t_done)}));")
            sfx(b, t_done, 'beep-ui.wav', -12)
    return i


def split2(f, left, right, t, t2, size, y=84, cls='chrome', cls2=None, gap=(735, 1205), small=None, small_t=None, small_size=None, out=None,
           small_dy=None):
    """Sama dengan beats_p0.split_giant (kiri rata kanan s/d gap[0], kanan mulai gap[1]) + ukuran & posisi kata kecil bisa diatur
    (small_dy None = di bawah kata kiri; angka negatif = di atasnya)."""
    a = f.giant(left, 40, y, t, size=size, cls=cls, w=gap[0] - 40, align='right', out=out, small=small, small_t=small_t,
                small_dy=round(size * 1.02) if small_dy is None else small_dy, small_size=small_size)
    b_ = f.giant(right, gap[1], y, t2, size=size, cls=cls2 or cls, w=1880 - gap[1], align='left', out=out, sfx=False)
    return a, b_


def okbadge(b, x, y, t, i, size=46):
    """Bulatan centang kuning keemasan (teks hitam)."""
    css(b)
    b.el(icon('check', round(size * .55), 3.2), x, y, size, size, cls='p3ok', t=t, a='POP', o={'from': .3, 'ease': 'back.out(3)'}, i=i)
    return i


# ═══════════════════════════ a32 · kenapa lama ═══════════════════════════
def a32():
    """Terus kenapa kok ini lama banget? Dari semua data yang saya kumpulin ada 3 alasannya."""
    t0, t1 = T('a32-lama')
    f = Face('a32-lama', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    # kepala x ±738–1205 (headbox) → KENAPA berakhir di 735, LAMA? mulai 1205
    split2(f, 'KENAPA', 'LAMA?', at('kenapa', t0), at('lama banget', t0), size=132, y=84, cls='chrome', gap=(735, 1205),
                small='dari semua data yang saya kumpulin', small_t=at('Dari semua data', t0), small_size=32)
    # kata kunci di ujung beat: blok masuk sebelum "3", beat dipotong keras ke g33 (tanpa auto-out)
    f.blok('ada 3 alasan', 96, 420, at('ada 3', t0) - .12, size=52)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g33 · alasan 1: bangun ulang dari nol ═══════════════════════════
def g33():
    """Pertama, Mekari gak benerin sistem lama tapi bangun ulang dari nol. Gila kan? Tapi layanan baru dinyalain setelah lolos
    evaluasi keamanan bareng ahli keamanan siber independen."""
    t0, t1 = T('g33-alasan1')
    b = G('g33-alasan1', t0, t1)
    css(b)
    b.streak(t0 + .04)
    nomor(b, 1, 'Bangun ulang dari nol', at('Pertama', t0) - .1, t_judul=at('bangun ulang', t0) - .1)

    # fase 1 — dua jalan: benerin sistem lama (dicoret) vs bangun ulang dari nol (nyala)
    tb, tl_ = at('benerin', t0), at('tapi bangun', t0)
    tn, tg = at('nol', t0), at('Gila', t0)
    t2 = at('Tapi layanan', t0)
    b.css.append('.g33-c{display:flex;flex-direction:column;align-items:center;gap:22px;padding:40px 30px 36px;text-align:center}'
                 '.g33-c .tile{width:132px;height:132px;border-radius:36px}'
                 '.g33-c .ct{font:700 38px/1.15 Unbounded;letter-spacing:-.035em;color:#fff;white-space:nowrap}'
                 '.g33-c .cs{font:400 19px Mono;letter-spacing:.16em;color:rgba(255,255,255,.5);text-transform:uppercase}')
    b.glass(200, 330, 640, None, f'<div class="tile" id="g33t1">{icon("wrench", 64, 1.9)}</div><div class="ct">Benerin sistem lama</div>'
            f'<div class="cs">yang biasanya dilakuin</div>', t=tb - .15, cls='solid g33-c', i='g33c1',
            o={'ry': 24, 'rx': 6, 'z': -240, 'y': 30, 'd': .55})
    sk = b.strike(232, 546, 576, at('lama', tb), rot=-3)
    b.to('#g33c1', at('tapi', tb), {'opacity': .38, 'filter': 'grayscale(1)'}, .35)
    b.glass(1080, 330, 640, None, f'<div class="tile" id="g33t2">{icon("layers", 64, 1.9)}</div><div class="ct">Bangun ulang</div>'
            f'<div class="cs">dari nol</div>', t=tl_ + .2, cls='solid g33-c', i='g33c2',
            o={'ry': -24, 'rx': 6, 'z': -240, 'y': 30, 'd': .55})
    b.lit('#g33c2', tn - .05, 'on')
    b.lit('#g33t2', tn - .05, 'on')
    b.pulse('#g33c2', tn - .05, 1.05)
    ar = b.el('<svg width="120" height="60" viewBox="0 0 120 60"><path d="M6 30 H104 M86 12 L106 30 L86 48" fill="none" stroke="rgba(255,255,255,.5)" '
         'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>', 900, 480, 120, 60, t=tl_, a='IN', o={'x': -30, 'y': 0, 'blur': 6})
    b.el('Gila, kan?', 0, 760, 1920, cls='p3it', t=tg - .1, a='IN', o={'y': 22, 'blur': 12, 'd': .4}, style='text-align:center', i='g33gk')
    b.out(f'#g33c1, #g33c2, #g33gk, #{sk}, #{ar}', t2 - .25)

    # fase 2 — layanan antre lewat gerbang evaluasi keamanan, nyala satu-satu pas "lolos"
    tly = at('layanan baru', t0)
    tlo = at('lolos', t0)
    hd = b.head('Layanan baru dinyalain setelah [lolos evaluasi keamanan]', tly - .1, y=262, size=44, hl=tlo)
    gx = 980
    b.el('', gx - 2, 470, 4, 300, cls='g33-gl', t=tly + .1, a='FADE')
    b.css.append('.g33-gl{background:linear-gradient(180deg,rgba(255,153,28,0),rgba(255,153,28,.9) 30%,rgba(255,153,28,.9) 70%,rgba(255,153,28,0));'
                 'box-shadow:0 0 30px rgba(255,153,28,.6)}'
                 '.g33-q{position:absolute;border-radius:20px;overflow:visible}.g33-q img{display:block;width:100%;height:100%;border-radius:20px;'
                 'box-shadow:0 24px 60px rgba(0,0,0,.6),0 0 0 1.5px rgba(255,255,255,.12)}'
                 '.g33-q .p3ok{right:-14px;top:-14px;opacity:0}')
    b.tile('shield', gx - 56, 380, 112, t=tly + .15, i='g33sh')
    b.el('evaluasi keamanan', gx - 200, 724, 400, cls='p3lbl', t=tly + .3, a='FADE', style='text-align:center')
    keys = ['talenta', 'qontak', 'jurnal', 'sign']
    W, H = 170, 199
    xs0 = [720, 530, 340, 150]          # antrean (kiri gerbang), yang terdepan paling dekat gerbang
    xs1 = [1100, 1290, 1480, 1670]      # setelah lolos (kanan gerbang)
    for k, key in enumerate(keys):
        b.media.append(f'plates/app-{key}.png')
        i = f'g33q{k}'
        b.raw(f'<div class="g33-q x" id="{i}" style="left:{xs0[k]}px;top:500px;width:{W}px;height:{H}px">'
              f'<img src="assets/media/plates/app-{key}.png"><div class="p3ok" id="{i}ok">{icon("check", 25, 3.2)}</div></div>')
        ti = tly + .25 + k * .08
        tp = tlo + k * .32
        b.js(f"tl.set('#{i}', {{autoAlpha:0}}, 0);"
             f"tl.fromTo('#{i}', {{autoAlpha:0, y:40, filter:'grayscale(1) brightness(.45) blur(8px)'}}, "
             f"{{autoAlpha:1, y:0, filter:'grayscale(1) brightness(.45) blur(0px)', duration:.45, ease:'power3.out', immediateRender:false}}, F({b.L(ti)}));"
             f"tl.to('#{i}', {{x:{xs1[k] - xs0[k]}, duration:.55, ease:'power3.inOut'}}, F({b.L(tp)}));"
             f"tl.to('#{i}', {{filter:'grayscale(0) brightness(1) blur(0px)', duration:.2}}, F({b.L(tp + .28)}));"
             f"tl.fromTo('#{i}ok', {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(tp + .5)}));")
        sfx(b, tp + .5, 'tik-ui.wav', -14)
    sfx(b, tlo, 'whoosh-naik.wav', -12)
    tb3 = at('Bareng ahli', t0)
    b.out(f'#g33sh, .g33-gl, .p3lbl, .g33-q, #{hd}', tb3 - .3)

    # fase 3 — bukti: surat CEO, pakar keamanan siber independen
    w = b.window('pl-ceo-infra', 300, 270, 1320, 600, tb3 - .15, view=(940, 470, 1.9), ry=-6, rx=3, light=True)
    w.mark(at('ahli keamanan', t0), 'pakar keamanan siber independen')
    b.srcpill(SRC_CEO, 300, 222, tb3 + .1)
    b.build()


# ═══════════════════════════ g34 · alasan 2: semua saling nyambung ═══════════════════════════
def g34():
    """Kedua, produk Mekari saling nyambung dan nyambung juga ke sistem di luar Mekari, misalnya Direktorat Jenderal Pajak, WhatsApp
    sampai ke marketplace. Setiap sambungan itu harus dipasang ulang dan dicek satu per satu."""
    t0, t1 = T('g34-alasan2')
    b = G('g34-alasan2', t0, t1)
    css(b)
    b.streak(t0 + .04)
    nomor(b, 2, 'Semua saling nyambung', at('kedua', t0) - .12, t_judul=at('saling nyambung', t0) - .1)
    b.css.append('.g34-sv{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}'
                 '.g34-sv path{fill:none;stroke:#FF991C;stroke-width:4;stroke-linecap:round;filter:drop-shadow(0 0 8px rgba(255,153,28,.55))}'
                 '.g34-fr{border-radius:34px;border:2px dashed rgba(255,255,255,.16);background:rgba(255,255,255,.015)}'
                 '.g34-ok{position:absolute;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:#FF991C;color:#0A0A0A;'
                 'display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px #0A0A0A,0 0 18px rgba(255,153,28,.7);z-index:6}')
    # simpul produk Mekari (kartu ASLI + Klikpajak ubin generik)
    W, H = 156, 183
    cols, rows = [130, 380, 630], [286, 556]
    keys = ['talenta', 'qontak', 'jurnal', 'sign', 'flex', 'klikpajak']
    cen = {}
    tp = at('produk Mekari', t0)
    tsl = at('saling nyambung', t0)
    tdl = at('di luar Mekari', t0)
    b.el('', 96, 250, 726, 540, cls='g34-fr', t=tp - .1, a='FADE', i='g34fr')
    b.el('PRODUK MEKARI', 122, 266, cls='p3lbl', t=tp, a='FADE')
    for k, key in enumerate(keys):
        x, y = cols[k % 3], rows[k // 3] + 26
        cen[key] = (x + W / 2, y + H / 2)
        if key == 'klikpajak':
            b.apptile('Klikpajak', x, y + 4, tp + k * .08, size=W, ic='file', i='g34kp')
        else:
            app_card(b, key, x, y, W, t=tp + k * .08, i=f'g34a{k}', o={'ry': -20, 'z': -200, 'y': 30, 'd': .5})
    mesh = [('talenta', 'qontak'), ('qontak', 'jurnal'), ('sign', 'flex'), ('flex', 'klikpajak'),
            ('talenta', 'sign'), ('qontak', 'flex'), ('jurnal', 'klikpajak')]
    paths, mids = [], []
    for k, (a_, c_) in enumerate(mesh):
        (x0, y0), (x1, y1) = cen[a_], cen[c_]
        paths.append((f'g34m{k}', f'M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}'))
        mids.append(((x0 + x1) / 2, (y0 + y1) / 2))
    # sistem di luar Mekari: kerangka (slot putus-putus) dulu, isi pas namanya diucap
    ext = [('DJP', 'file', 'pajak', at('Direktural', t0) - .1, 236),
           ('WhatsApp', 'chat', 'chat', at('Whatsapp', t0) - .15, 468),
           ('Marketplace', 'box', 'toko online', at('marketing place', t0) - .15, 700)]
    EX = 1580
    b.el('SISTEM DI LUAR MEKARI', 1500, 196, cls='p3lbl', t=tdl - .1, a='FADE')
    for k, (nm, ic, sub, te, ey) in enumerate(ext):
        b.el('', EX, ey, 160, 206, cls='slt', t=tdl + k * .08, a='IN', o={'y': 16, 'blur': 8, 'd': .3}, i=f'g34sl{k}')
        b.apptile(nm, EX, ey, te, size=160, ic=ic, sub=sub, i=f'g34e{k}')
        yc = ey + 80
        x0, y0, x3 = 826, 540, EX - 12
        paths.append((f'g34x{k}', f'M{x0} {y0} C 1110 {y0} 1290 {yc} {x3} {yc}'))
        mids.append((.125 * x0 + .375 * 1110 + .375 * 1290 + .125 * x3, (y0 + yc) / 2))     # titik tengah kurva bezier
    b.body.insert(0, '<svg class="g34-sv x" viewBox="0 0 1920 1080">' + ''.join(f'<path id="{i}" d="{d}"/>' for i, d in paths) + '</svg>')
    b.js(''.join(f"DRAW('#g34m{k}', {b.L(tsl + k * .06)}, .4);" for k in range(len(mesh))))
    sfx(b, tsl, 'whoosh-naik.wav', -13)
    for k, (nm, ic, sub, te, ey) in enumerate(ext):
        b.js(f"DRAW('#g34x{k}', {b.L(te + .05)}, .5);")
    # bukti kecil: Klikpajak tersambung ke sistem DJP
    tdj = at('Direktural', t0)
    w = b.window('pl-st-klikpajak', 880, 610, 640, 290, tdj - .05, view=(1010, 470, 2.6), ry=-5, rx=3, light=True)
    w.mark(tdj + .5, 'Direktorat Jenderal Pajak (DJP)')
    sp = b.srcpill(SRC_STATUS, 1040, 556, tdj + .3)
    w.out(at('Whatsapp', t0) - .35)
    b.out(f'#{sp}', at('Whatsapp', t0) - .35)
    # tiap sambungan putus → dipasang ulang & dicek satu per satu
    tsb = at('Setiap sambungan', t0)
    tdu = at('dipasang ulang', t0)
    ids = ', '.join('#' + i for i, _ in paths)
    b.js(f"tl.to('{ids}', {{stroke:'#FF5A4E', opacity:.28, duration:.22}}, F({b.L(tsb + .15)}));")
    b.js(f"tl.fromTo('#g34fr', {{x:0}}, {{x:6, duration:.05, yoyo:true, repeat:3, ease:'none', immediateRender:false}}, F({b.L(tsb + .15)}));")
    sfx(b, tsb + .15, 'glitch-negatif.wav', -16)
    order = list(range(len(paths)))
    for n, k in enumerate(order):
        pid = paths[k][0]
        tk = tdu + n * .175
        b.js(f"(function(){{const el=$('#{pid}'); const L=el.getTotalLength();"
             f"tl.set(el, {{strokeDashoffset:L, stroke:'#FF991C', opacity:1}}, F({b.L(tk)}));"
             f"tl.to(el, {{strokeDashoffset:0, duration:.22, ease:'power2.out'}}, F({b.L(tk)}));}})();")
        mx, my = mids[k]
        b.el(icon('check', 20, 3.4), round(mx), round(my), cls='g34-ok', t=tk + .2, a='POP', o={'from': .3, 'ease': 'back.out(3)'}, i=f'g34ok{k}')
        if n % 2 == 0:
            sfx(b, tk + .2, 'tik-ui.wav', -15)
    b.auto_out = False          # jaringan yang sudah dicek semua ditahan sampai potong ke g35
    b.build()


# ═══════════════════════════ g35 · alasan 3: forensik belum selesai ═══════════════════════════
def g35():
    """Ketiga, investigasi forensiknya belum selesai. Forensik digital itu kerjanya seperti detektif tapi di dunia digital. Tujuannya nyari tahu
    penyerang masuk dari mana, ngapain aja, dan data apa aja yang sempat disentuh. Kalau selama itu belum jelas, membuka semua layanan sekaligus
    akan berisiko."""
    t0, t1 = T('g35-alasan3')
    b = G('g35-alasan3', t0, t1)
    css(b)
    b.streak(t0 + .04)
    tsel = at('belum selesai', t0)
    nomor(b, 3, 'Forensik belum selesai', at('Ketiga', t0) - .12, t_judul=tsel - .15)
    b.css.append(
        '.g35-pg{padding:28px 34px 32px;border-radius:28px;background:linear-gradient(165deg,rgba(32,32,34,.92),rgba(14,14,15,.94));'
        'border:1.5px solid rgba(255,255,255,.13);box-shadow:0 30px 80px rgba(0,0,0,.6)}'
        '.g35-pg>.pk{display:flex;align-items:center;gap:14px;font:700 34px Inter;color:#fff;white-space:nowrap}'
        '.g35-pg>.pk>.tile{width:64px;height:64px;border-radius:18px}'
        '.g35-pg>.pr{position:relative;height:30px;margin-top:22px;font:400 20px Mono;letter-spacing:.12em;color:rgba(255,255,255,.6);'
        'text-transform:uppercase;white-space:nowrap}'
        '.g35-pg>.pr>b{position:absolute;right:0;top:-8px;display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;'
        'border:1.5px solid rgba(255,255,255,.4);color:#fff;font:400 18px Mono;letter-spacing:.12em;opacity:0}'
        '.g35-pg>.pbar{height:16px;border-radius:999px;background:rgba(255,255,255,.08);margin-top:14px;overflow:hidden}'
        '.g35-pg>.pbar>i{display:block;height:100%;width:100%;transform-origin:0 50%;transform:scaleX(0);background:#FF991C;border-radius:999px;'
        'box-shadow:0 0 18px rgba(255,153,28,.6)}'
        '.g35-km{padding:40px 52px 46px;border-radius:32px;background:linear-gradient(170deg,rgba(30,30,32,.92),rgba(14,14,15,.94));'
        'border:1.5px solid rgba(255,153,28,.45);box-shadow:0 0 0 1px rgba(255,153,28,.12),0 40px 100px rgba(0,0,0,.65)}'
        '.g35-km>.k{font:400 22px Mono;letter-spacing:.22em;color:#FF991C}'
        '.g35-km>.p{font:700 56px/1.22 Inter;color:#fff;margin-top:18px;letter-spacing:-.015em}'
        '.g35-km>.p>em{font-style:normal;color:rgba(255,255,255,.62)}'
        '.g35-lens{filter:drop-shadow(0 0 24px rgba(255,255,255,.35)) drop-shadow(0 20px 40px rgba(0,0,0,.7));color:#fff;z-index:9}'
        '.g35-q{display:flex;align-items:center;gap:30px;height:132px;padding:0 40px 0 26px;border-radius:28px;white-space:nowrap;'
        'background:linear-gradient(165deg,rgba(32,32,34,.92),rgba(14,14,15,.94));border:1.5px solid rgba(255,255,255,.13);'
        'box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 30px 80px rgba(0,0,0,.6)}'
        '.g35-q>.tile{width:84px;height:84px;border-radius:24px}'
        '.g35-q>.n{font:400 20px Mono;letter-spacing:.16em;color:rgba(255,255,255,.45)}'
        '.g35-q>.t{font:700 50px Inter;color:#fff;letter-spacing:-.015em}'
        '.g35-ap{position:absolute;border-radius:24px}.g35-ap img{display:block;width:100%;height:100%;border-radius:24px;'
        'box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1.5px rgba(255,255,255,.12)}'
        '.g35-ap.bad img{box-shadow:0 0 0 4px #FF5A4E,0 0 46px rgba(255,90,78,.7),0 30px 80px rgba(0,0,0,.6)}')

    # fase 1 — progress investigasi macet + bukti CNBC (laporan lanjutan setelah investigasi forensik selesai)
    ti = at('investigasi forensiknya', t0)
    b.el(f'<div class="pk"><span class="tile">{icon("search", 36, 2)}</span>Investigasi forensik</div>'
         f'<div class="pr"><span>sedang berjalan…</span><b id="g35pb">{icon("clock", 20, 2)}BELUM SELESAI</b></div>'
         f'<div class="pbar"><i id="g35pf"></i></div>', 80, 330, 760, cls='g35-pg', t=ti - .2, a='IN3',
         o={'ry': 20, 'rx': 6, 'z': -220, 'y': 30, 'd': .55}, i='g35pg')
    b.js(f"tl.to('#g35pf', {{scaleX:.62, duration:1.1, ease:'power2.out'}}, F({b.L(ti + .2)}));"
         f"tl.to('#g35pf', {{opacity:.45, duration:.35, yoyo:true, repeat:3, ease:'sine.inOut'}}, F({b.L(ti + 1.35)}));"
         f"tl.fromTo('#g35pb', {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(tsel)}));")
    sfx(b, tsel, 'tik-ganda.wav', -13)
    w = b.window('pl-cnbc3', 900, 300, 880, 470, ti - .05, view=(770, 420, 2.4), ry=-7, rx=3, light=True)
    w.mark(at('forensiknya', t0) + .1, 'setelah proses pemulihan layanan dan investigasi forensik selesai dilaksanakan')
    sp = b.srcpill(SRC_CNBC, 920, 236, ti + .25)
    tj = at('Jadi forensik', t0)
    w.out(tj - .2)
    b.out(f'#g35pg, #{sp}', tj - .2)

    # fase 2 — kamus: forensik digital = kerja detektif di dunia digital (kaca pembesar menyapu)
    tf = at('forensik digital', tj)
    ts = at('seperti detektif', t0)
    b.el(f'<div class="k">FORENSIK DIGITAL</div><div class="p"><span id="g35k1">Kerjanya </span><span id="g35k2">seperti detektif,</span><br>'
         f'<em id="g35k3">tapi di dunia digital.</em></div>',
         300, 330, 1320, cls='g35-km', t=tf - .05, a='IN3', o={'ry': -18, 'rx': 6, 'z': -240, 'y': 30, 'd': .55}, i='g35km')
    for sid, tw in (('g35k1', at('kerjaannya', tf)), ('g35k2', ts), ('g35k3', at('tapi di dunia', ts))):
        b.js(f"tl.set('#{sid}', {{autoAlpha:0}}, 0); tl.fromTo('#{sid}', {{autoAlpha:0, filter:'blur(10px)'}}, "
             f"{{autoAlpha:1, filter:'blur(0px)', duration:.35, ease:'power3.out', immediateRender:false}}, F({b.L(tw - .1)}));")
    td = at('detektif', ts)
    b.el(icon('search', 230, 1.5), 0, 0, 230, 230, cls='g35-lens', i='g35ln')
    b.js(f"tl.set('#g35ln', {{autoAlpha:0, x:240, y:360}}, 0);"
         f"tl.to('#g35ln', {{autoAlpha:1, duration:.15}}, F({b.L(td - .1)}));"
         f"tl.to('#g35ln', {{x:1380, duration:1.25, ease:'power1.inOut'}}, F({b.L(td - .1)}));"
         f"tl.to('#g35ln', {{y:440, duration:.62, ease:'sine.inOut', yoyo:true, repeat:1}}, F({b.L(td - .1)}));"
         f"tl.to('#g35ln', {{autoAlpha:0, duration:.2}}, F({b.L(td + 1.15)}));")
    sfx(b, td - .1, 'whoosh-udara.wav', -12)
    b.pixels(1500, 600, at('dunia digital', ts), d=.8, n=4, spread=160)
    tt = at('Tujuannya', t0)
    b.out('#g35km', tt - .15)

    # fase 3 — tiga pertanyaan detektif muncul pas diucap
    b.el('Tujuannya nyari tahu:', 0, 256, 1920, cls='p3it', t=tt, a='IN', o={'y': 18, 'blur': 10, 'd': .36}, style='text-align:center;font-size:48px',
         i='g35tj')
    qs = [('pin', 'Penyerang masuk dari mana?', at('masuk dari mana', tt) - .15),
          ('pulse', 'Ngapain aja?', at('ngapain', tt) - .15),
          ('db', 'Data apa aja yang sempat disentuh?', at('data apa aja', tt) - .15)]
    for k in range(3):      # kerangka: 3 slot kosong dulu, diisi pas tiap pertanyaan diucap
        b.el('', 300, 370 + k * 156, 1320, 132, cls='slt', t=tt + .15 + k * .08, a='IN', o={'y': 16, 'blur': 8, 'd': .3}, i=f'g35s{k}')
    for k, (ic, txt, tq) in enumerate(qs):
        b.el(f'<span class="tile">{icon(ic, 44, 2)}</span><span class="n">0{k + 1}</span><span class="t">{esc(txt)}</span>',
             300, 370 + k * 156, 1320, cls='g35-q', t=tq, a='IN3', o={'ry': 0, 'rx': 18, 'z': -200, 'y': 40, 'd': .45}, i=f'g35q{k}')
        sfx(b, tq, 'kartu-mendarat.wav', -11)
    tk = at('Kalau selama', t0)
    b.out('#g35tj, #g35q0, #g35q1, #g35q2, #g35s0, #g35s1, #g35s2', tk - .2)

    # fase 4 — semua layanan dibuka sekaligus padahal belum jelas → berisiko
    b.el('Kalau investigasinya belum jelas…', 0, 256, 1920, cls='p3it', t=tk, a='IN', o={'y': 18, 'blur': 10, 'd': .36},
         style='text-align:center;font-size:48px', i='g35kb')
    tm = at('membuka semua', tk)
    tsk = at('sekaligus', tm)
    keys = ['talenta', 'qontak', 'jurnal', 'sign', 'flex']
    AW, AH, GAP = 228, 268, 36
    x0 = round(960 - (5 * AW + 4 * GAP) / 2)
    for k, key in enumerate(keys):
        b.media.append(f'plates/app-{key}.png')
        i = f'g35a{k}'
        b.raw(f'<div class="g35-ap x" id="{i}" style="left:{x0 + k * (AW + GAP)}px;top:400px;width:{AW}px;height:{AH}px">'
              f'<img src="assets/media/plates/app-{key}.png"></div>')
        ta = tk + .25 + k * .07
        b.js(f"tl.set('#{i}', {{autoAlpha:0}}, 0);"
             f"tl.fromTo('#{i}', {{autoAlpha:0, y:40, filter:'grayscale(1) brightness(.4) blur(8px)'}}, "
             f"{{autoAlpha:1, y:0, filter:'grayscale(1) brightness(.4) blur(0px)', duration:.45, ease:'power3.out', immediateRender:false}}, F({b.L(ta)}));"
             f"tl.to('#{i}', {{filter:'grayscale(0) brightness(1) blur(0px)', duration:.16}}, F({b.L(tsk - .05)}));"
             f"tl.fromTo('#{i}', {{scale:1}}, {{scale:1.06, duration:.14, yoyo:true, repeat:1, immediateRender:false}}, F({b.L(tsk - .05)}));")
    b.out('#g35kb', tm - .1)
    b.el('Buka semua layanan sekaligus', 0, 256, 1920, cls='p3it', t=tm + .05, a='IN', o={'y': 18, 'blur': 10, 'd': .36},
         style='text-align:center;font-size:48px', i='g35bs')
    sfx(b, tsk - .05, 'whoosh-naik.wav', -9)
    tr = at('beresiko', tsk)
    b.lit('.g35-ap', tr - .2, 'bad')
    b.stamp('BERISIKO', 700, 700, tr - .2, rot=-6, size=96)
    b.auto_out = False          # cap BERISIKO di 0,5 dtk terakhir → ditahan sampai potong ke g36
    b.build()


# ═══════════════════════════ g36 · 3 pertanyaan yang belum dijawab ═══════════════════════════
def g36():
    """Makanya ada 3 pertanyaan yang sampai sekarang masih belum dijawab. Ada data pelanggan yang bocor atau enggak? Malware jenis apa yang
    dipakai? Siapa pihak ketiga yang ikut kena?"""
    t0, t1 = T('g36-tanya')
    b = G('g36-tanya', t0, t1)
    css(b)
    b.streak(t0 + .04)
    tm, tbd = at('Makanya', t0), at('belum dijawab', t0)
    b.head('3 pertanyaan yang sampai sekarang [belum dijawab]', tm - .1, y=82, size=52, hl=tbd)
    b.css.append('.g36-k{padding:36px 36px 30px}'
                 '.g36-k .kh{display:flex;align-items:center;gap:20px}'
                 '.g36-k .tile{position:relative;width:100px;height:100px;border-radius:28px;flex:none}'
                 '.g36-k .kn{font:400 20px Mono;letter-spacing:.18em;color:rgba(255,255,255,.55);text-transform:uppercase}'
                 '.g36-k .kq{font:700 48px/1.16 Inter;color:#fff;margin-top:40px;letter-spacing:-.015em}')
    W, H, X, Y = 520, 560, [120, 700, 1280], 262
    t3 = at('3 pertanyaan', t0)
    for k in range(3):      # kerangka 3 slot kosong pas "3 pertanyaan", diisi satu-satu
        b.el(f'<div class="p3lbl" style="position:absolute;left:36px;top:36px">PERTANYAAN {k + 1}</div>', X[k], Y, W, H, cls='slt',
             t=t3 + k * .12, a='IN', o={'y': 20, 'blur': 8, 'd': .32}, i=f'g36s{k}')
    qs = [('db', 'Data pelanggan', 'Ada data pelanggan yang bocor atau gak?', at('Ada data', t0), at('atau enggak', t0) + .25),
          ('alert', 'Malware', 'Malware jenis apa yang dipakai?', at('Malware', t0), at('dipakai', t0) + .3),
          ('server', 'Pihak ketiga', 'Siapa pihak ketiga yang ikut kena?', at('Siapa', t0), at('ikut kena', t0))]
    for k, (ic, lbl, q, tq, tst) in enumerate(qs):
        b.glass(X[k], Y, W, H, f'<div class="kh"><div class="tile">{icon(ic, 46, 1.9)}</div><div class="kn">{k + 1} · {esc(lbl)}</div></div>'
                f'<div class="kq">{esc(q)}</div>', t=tq - .15, cls='solid g36-k', i=f'g36k{k}',
                o={'ry': [18, 0, -18][k], 'rx': 6, 'z': -240, 'y': 30, 'd': .5})
        b.js(f"tl.to('#g36s{k}', {{autoAlpha:0, duration:.2}}, F({b.L(tq + .05)}));")
        b.stamp('BELUM DIJAWAB', X[k] + 48, Y + H - 132, tst, rot=-6, cls='on', size=34, i=f'g36st{k}')
    b.flash_out()            # sesudahnya a37 (muka)
    b.auto_out = False
    b.build()


# ═══════════════════════════ a37 · jangan nyebar ═══════════════════════════
def a37():
    """Jadi kalau misalkan belum ada pengumuman resminya, tolong jangan ikut nyebar kabar berita soal data bocor."""
    t0, t1 = T('a37-hoaks')
    f = Face('a37-hoaks', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    # kepala x ±740–1196 (headbox) → JANGAN berakhir di 735, NYEBAR mulai 1205; kalimat kecil di atas JANGAN
    split2(f, 'JANGAN', 'NYEBAR', at('jangan ikut', t0), at('nyebar', t0), size=132, y=96, cls='goldtxt', gap=(735, 1205),
           small='kalau belum ada pengumuman resmi', small_t=at('belum ada', t0) - .1, small_size=32, small_dy=-50)
    f.blok('kabar soal data bocor', 1250, 296, at('kabar', t0) - .12, size=52)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g38 · 3 hal yang perlu kamu lakukan ═══════════════════════════
def g38():
    """Kalau misalkan kamu atau kantor kamu pakai Mekari, ada 3 hal yang perlu kamu lakukan sekarang."""
    t0, t1 = T('g38-3hal')
    b = G('g38-3hal', t0, t1)
    css(b)
    b.streak(t0 + .04)
    t3, ty = at('3 hal', t0), at('yang perlu', t0)
    tid = b.title3('kalau kamu atau kantor kamu pakai Mekari', '3 HAL', 'yang perlu kamu lakukan sekarang', at('Kalau', t0) - .1,
                   t2=t3 - .05, t3=ty, y=300, size=200, cls='chrome')
    tc = ty + .22             # judul naik + mengecil, checklist naik dari bawah
    b.to(f'#{tid}', tc, {'y': -236, 'scale': .74}, .5, 'power3.inOut')
    ceklis(b, 410, 418, 1100, tc + .02, small=False, t_rows=[tc + .14, tc + .26, tc + .38])
    b.auto_out = False        # checklist baru lengkap di detik terakhir → potong keras ke g39 (checklist kecil di kiri atas)
    b.build()


# ═══════════════════════════ g39 · langkah 1: hapus cache & ganti password ═══════════════════════════
def g39():
    """Pertama, hapus cache browser kamu, terus ganti password. Cache itu file sementara yang disimpan di browser. Setelah itu login cuma
    lewat aplikasi atau situs resminya Mekari."""
    t0, t1 = T('g39-langkah1')
    b = G('g39-langkah1', t0, t1)
    css(b)
    tp = at('Pertama', t0)
    ceklis(b, 60, 48, 560, t0 + .02, aktif=1, t_on=tp, t_done=at('resminya Mekari', t0) - .1)

    # fase A — ILUSTRASI pengaturan browser: tombol "Hapus cache" diklik, password baru diketik
    th, tt, tg = at('hapus', t0), at('Terus', t0), at('ganti password', t0)
    tc = at('chancel', t0)
    b.css.append('.g39-w{padding:0;overflow:hidden}'
                 '.g39-bar{height:66px;display:flex;align-items:center;gap:10px;padding:0 26px;border-bottom:1.5px solid rgba(255,255,255,.08)}'
                 '.g39-bar i{width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.2)}'
                 '.g39-bar span{margin-left:18px;font:400 20px Mono;color:rgba(255,255,255,.6);padding:8px 18px;border-radius:999px;background:rgba(255,255,255,.05)}'
                 '.g39-row{position:absolute;left:36px;right:36px;height:164px;display:flex;align-items:center;gap:28px;padding:0 28px;border-radius:24px;'
                 'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.09)}'
                 '.g39-row .tile{position:relative;width:96px;height:96px;border-radius:26px}'
                 '.g39-row .rt{font:700 40px Inter;color:#fff;white-space:nowrap}.g39-row .rs{font:400 26px Inter;color:rgba(255,255,255,.55);margin-top:6px}'
                 '.g39-btn{margin-left:auto;height:78px;padding:0 34px;border-radius:999px;display:flex;align-items:center;gap:12px;font:700 30px Inter;'
                 'color:#fff;border:2px solid rgba(255,255,255,.3);white-space:nowrap}'
                 '.g39-btn>svg{display:none}.g39-btn.on>svg,.g39-btn.dn>svg{display:block}'
                 '.g39-btn.on{background:#FF991C;color:#0A0A0A;border-color:#FF991C;box-shadow:0 0 34px rgba(255,153,28,.5)}'
                 '.g39-btn.dn{color:rgba(255,255,255,.7);border-color:rgba(255,255,255,.2);background:rgba(255,255,255,.06)}'
                 '.g39-fd{margin-top:10px;width:440px;height:58px;border-radius:14px;background:rgba(0,0,0,.35);border:1.5px solid rgba(255,255,255,.2);'
                 'display:flex;align-items:center;padding:0 18px;font:700 30px Inter;letter-spacing:.18em;color:#fff}')
    WX, WY, WW = 700, 150, 1140
    win = (f'<div class="g39-bar"><i></i><i></i><i></i><span>pengaturan browser · privasi</span></div>'
           f'<div class="g39-row" style="top:96px"><div class="tile">{icon("trash", 44, 1.9)}</div>'
           f'<div><div class="rt">Hapus data browser</div><div class="rs">file sementara (cache)</div></div>'
           f'<div class="g39-btn" id="g39b1">{icon("check", 30, 3)}<span>Hapus cache</span></div></div>'
           f'<div class="g39-row" id="g39r2" style="top:282px"><div class="tile">{icon("key", 44, 1.9)}</div>'
           f'<div><div class="rt">Ganti password</div><div class="g39-fd"><span id="g39pw">•</span></div></div>'
           f'<div class="g39-btn" id="g39b2">{icon("check", 30, 3)}<span>Simpan</span></div></div>')
    b.glass(WX, WY, WW, 482, win, t=tp - .1, cls='solid g39-w', i='g39w', o={'ry': -20, 'rx': 6, 'z': -240, 'y': 30, 'd': .55})
    il = b.ilus('ILUSTRASI', t=tp + .1)
    # tombol "Hapus cache": kanan baris 1 (≈ x 1654, y 330)
    b.orb(1240, 900, 1654, 330, th - .05, d=.6)
    b.lit('#g39b1', th + .55, 'on')
    b.lit('#g39b1', tt - .05, 'dn')
    b.js(f"IN('#g39r2', {b.L(tt)}, {{y:24, blur:8, d:.35}});")
    b.type('#g39pw', tg + .05, '••••••••••', cps=16)
    b.lit('#g39b2', tc - .2, 'on')
    sfx(b, tc - .2, 'tik-ui.wav', -13)
    b.out(f'#g39w, #{il}', tc + .05)

    # fase B — bukti + kamus: pengumuman Mekari "clear cache browser dan lakukan reset password", CACHE = file sementara
    w = b.window('pl-st-reset', WX, 168, WW, 440, tc - .05, view=(950, 445, 2.5), ry=-6, rx=3, light=True)
    w.mark(tc + .35, 'clear cache browser dan lakukan reset password')
    sp = b.srcpill(SRC_STATUS, WX, 108, tc + .2)
    km = kamus(b, 'CACHE', '<b>File sementara</b> yang disimpan di browser kamu.', WX + 60, 640, WW - 120, at('file sementara', t0) - .2)
    tl2 = at('setelah itu', t0)
    w.out(tl2 - .15)
    b.out(f'#{sp}, #{km}', tl2 - .15)

    # fase C — login cuma lewat yang resmi
    ta, ts = at('aplikasi', tl2), at('situs', tl2)
    b.head('Setelah itu, login cuma lewat yang resmi', tl2 - .05, y=150, size=46, x=680, w=1180)
    b.css.append('.g39-c{display:flex;flex-direction:column;align-items:center;gap:22px;padding:44px 30px 40px;text-align:center}'
                 '.g39-c .tile{position:relative;width:140px;height:140px;border-radius:38px}'
                 '.g39-c .ct{font:700 46px/1.1 Unbounded;letter-spacing:-.035em;color:#fff;white-space:nowrap}'
                 '.g39-c .cs{font:400 22px Mono;letter-spacing:.18em;color:rgba(255,255,255,.55)}'
                 '.g39-c .p3ok{right:24px;top:24px;opacity:0;width:58px;height:58px}')
    for k, (ic, txt, tk) in enumerate((('phone', 'Aplikasi', ta), ('globe', 'Situs', ts))):
        x = 740 + k * 580
        b.glass(x, 300, 520, None, f'<div class="tile">{icon(ic, 66, 1.9)}</div><div class="ct">{txt} resmi</div><div class="cs">MEKARI</div>'
                f'<div class="p3ok" id="g39ok{k}">{icon("check", 32, 3.2)}</div>', t=tk - .2, cls='solid g39-c', i=f'g39c{k}',
                o={'ry': [18, -18][k], 'rx': 6, 'z': -240, 'y': 30, 'd': .5})
        b.js(f"tl.fromTo('#g39ok{k}', {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(tk + .3)}));")
        sfx(b, tk + .3, 'tik-ui.wav', -13)
    b.auto_out = False
    b.build()


# ═══════════════════════════ g40 · langkah 2: cek ulang transaksi ═══════════════════════════
def g40():
    """Kedua, coba kamu cek ulang semua transaksi selama gangguan. Jangan ulang bayar atau ulang cairin gaji sebelum statusnya jelas, biar
    nggak kebayar dua kali."""
    t0, t1 = T('g40-langkah2')
    b = G('g40-langkah2', t0, t1)
    css(b)
    tk = at('kedua', t0)
    ceklis(b, 60, 48, 560, t0 + .02, selesai=(1,), aktif=2, t_on=tk)
    b.css.append('.g40-l{padding:24px 24px 26px}'
                 '.g40-l .lh{display:flex;justify-content:space-between;align-items:center;height:38px;padding:0 6px 10px}'
                 '.g40-r{position:relative;display:flex;align-items:center;gap:22px;height:100px;margin-top:12px;padding:0 20px 0 16px;border-radius:22px;'
                 'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.09)}'
                 '.g40-r .tile{position:relative;width:68px;height:68px;border-radius:20px}'
                 '.g40-r .rn{font:700 32px Inter;color:#fff;white-space:nowrap}.g40-r .ra{font:400 24px Mono;color:rgba(255,255,255,.55);margin-top:4px}'
                 '.g40-st{margin-left:auto;display:flex;align-items:center;gap:10px;height:50px;padding:0 18px;border-radius:999px;font:700 24px Inter;'
                 'white-space:nowrap;color:rgba(255,255,255,.85);background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.22)}'
                 '.g40-bt{width:206px;height:64px;border-radius:999px;display:flex;align-items:center;justify-content:center;font:700 26px Inter;color:#fff;'
                 'border:2px solid rgba(255,255,255,.3);white-space:nowrap;flex:none}.g40-bt.gh{visibility:hidden}'
                 '.g40-r.sc{border-color:rgba(255,255,255,.55);background:rgba(255,255,255,.08)}'
                 '.g40-lens{color:#fff;filter:drop-shadow(0 10px 30px rgba(0,0,0,.6))}'
                 '.g40-sk{padding:26px 30px}.g40-sk .k{font:400 20px Mono;letter-spacing:.18em;color:rgba(255,255,255,.55)}'
                 '.g40-sk .n{font:700 32px Inter;color:#fff;margin-top:14px}.g40-sk .v{font:700 44px Unbounded;letter-spacing:-.03em;color:#fff;margin-top:8px}'
                 '.g40-sk .s{display:flex;align-items:center;gap:10px;font:700 24px Inter;color:rgba(255,255,255,.75);margin-top:14px}')

    # fase A — daftar transaksi (DATA CONTOH), kaca pembesar menyapu pas "cek ulang semua transaksi"
    LX, LY, LW = 700, 130, 1140
    rows = [('coin', 'Pembayaran ke vendor', 'Rp 2.500.000', 'belum jelas', 'Bayar lagi'),
            ('users', 'Pencairan gaji karyawan', 'Rp 48.000.000', 'belum jelas', 'Cairkan lagi'),
            ('file', 'Tagihan langganan', 'Rp 750.000', 'berhasil', None)]
    html = ('<div class="lh"><span class="p3lbl">TRANSAKSI SELAMA GANGGUAN</span><span class="p3lbl">DATA CONTOH</span></div>')
    for k, (ic, n, a, st, bt) in enumerate(rows):
        sic = 'clock' if st != 'berhasil' else 'check'
        html += (f'<div class="g40-r" id="g40r{k}"><div class="tile">{icon(ic, 32, 1.9)}</div><div><div class="rn">{n}</div><div class="ra">{a}</div></div>'
                 f'<div class="g40-st {"q" if st != "berhasil" else ""}" id="g40s{k}">{icon(sic, 22, 2.4)}{st}</div>'
                 f'<div class="g40-bt {"" if bt else "gh"}" id="g40b{k}">{bt or ""}</div></div>')
    b.glass(LX, LY, LW, None, html, t=tk - .05, cls='solid g40-l', i='g40l', o={'ry': -20, 'rx': 6, 'z': -240, 'y': 30, 'd': .55})
    tc = at('cek ulang', t0)
    # kaca pembesar: turun menyusuri 3 baris (pusat baris ≈ y 254 / 366 / 478)
    b.el(icon('search', 150, 1.6), 1180, 170, 150, 150, cls='g40-lens', t=tc - .2, a='FADE', i='g40ln')
    b.js(f"tl.to('#g40ln', {{y:224, duration:1.3, ease:'power1.inOut'}}, F({b.L(tc)}));"
         f"tl.to('#g40ln', {{autoAlpha:0, duration:.25}}, F({b.L(tc + 1.4)}));")
    for k in range(3):
        b.lit(f'#g40r{k}', tc + .1 + k * .45, 'sc')
    b.lit('#g40r0, #g40r1, #g40r2', tc + 1.55, '')
    sfx(b, tc, 'whoosh-naik.wav', -13)

    # bukti: pengumuman Mekari (strip plate di bawah daftar)
    w = b.window('pl-st-cek', LX, 650, LW, 220, tc - .3, view=(905, 458, 3.0), ry=-4, rx=2, light=True)
    w.mark(tc + .25, 'Periksa kembali data dan transaksi Anda.')
    sp = b.srcpill(SRC_STATUS, LX, 592, tc)

    # fase B — jangan ulang bayar / ulang cairin: tombol dicoret, stempel TAHAN DULU
    tjb, tjc, tsb = at('ulang bayar', t0), at('ulang cairin', t0), at('sebelum statusnya', t0)
    w.mark(tjb, 'Hindari pengulangan transaksi atau pembayaran tanpa konfirmasi.')
    bx = LX + LW - 24 - 20 - 206           # x kiri tombol
    s1 = b.strike(bx - 8, 266, 222, tjb + .1, rot=-5)
    s2 = b.strike(bx - 8, 378, 222, tjc + .1, rot=-5)
    b.to('#g40b0', tjb + .1, {'opacity': .45}, .3)
    b.to('#g40b1', tjc + .1, {'opacity': .45}, .3)
    st = b.stamp('TAHAN DULU', 1540, 296, tsb - .05, rot=-8, cls='on', size=36)
    b.pulse('#g40s0, #g40s1', at('statusnya jelas', t0), 1.08)

    # fase C — kebayar dua kali: 2 struk kembar (DATA CONTOH) + stempel merah
    tkb = at('kebayar', t0)
    b.to('#g40l', tkb - .45, {'opacity': .22, 'filter': 'blur(3px)'}, .3)
    b.out(f'#{s1}, #{s2}, #{st}', tkb - .45)
    sk = ('<div class="k">STRUK · DATA CONTOH</div><div class="n">Pembayaran ke vendor</div><div class="v">Rp 2.500.000</div>'
          f'<div class="s">{icon("check", 24, 2.6)}berhasil</div>')
    b.glass(790, 170, 470, None, sk, t=tkb - .35, cls='solid g40-sk', i='g40k0', o={'ry': 20, 'rx': 4, 'z': -200, 'y': 30, 'd': .4},
            style='transform:rotate(-4deg)')
    b.glass(1330, 196, 470, None, sk, t=tkb - .05, cls='bad g40-sk', i='g40k1', o={'ry': -20, 'rx': 4, 'z': -200, 'y': 30, 'd': .4},
            style='transform:rotate(3deg)')
    b.stamp('KEBAYAR DUA KALI', 1000, 468, at('dua kali', t0) - .05, rot=-6, cls='bad', size=46)
    b.glitch(t1 - .17)       # sesudahnya a41 (muka)
    b.auto_out = False
    b.build()


# ═══════════════════════════ a41 · penipuan ═══════════════════════════
def a41():
    """Kemudian yang ketiga, ini yang paling penting, hati-hati sama penipuan. Penipu itu suka numpang di momen seperti ini."""
    t0, t1 = T('a41-penipuan')
    f = Face('a41-penipuan', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    tp = at('penipuan', t0)
    # kiri kepala (x 60..700): kalimat kecil dulu, lalu 2 blok
    sm = f.el('yang ketiga, ini yang<br>paling penting', 70, 330, 640, cls='gsm', t=at('ketiga', t0) - .12, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
              style='font-size:46px;line-height:1.2')
    f.out(f'#{sm}', tp + .3)
    # PENIPUAN raksasa di belakang kepala (pas "penipuan") + kilat siluet
    f.giant('PENIPUAN', 60, -14, tp - .04, size=176, cls='goldtxt', w=1800, align='center')
    f.silhouette(tp)
    f.blok('penipu suka numpang', 70, 380, at('suka numpang', t0) - .12, size=46)
    f.blok('di momen seperti ini', 70, 462, at('momen seperti', t0) - .12, size=46)
    f.auto_out = False        # blok terakhir masuk ±1 dtk sebelum ujung beat → ditahan sampai potong ke g42
    f.build()


# ═══════════════════════════ g42 · langkah 3: Mekari gak pernah minta ═══════════════════════════
def g42():
    """Mekari udah nyatain mereka nggak pernah minta password, kode OTP, data gaji, atau pembayaran lewat WhatsApp, telepon ataupun DM."""
    t0, t1 = T('g42-panduan')
    b = G('g42-panduan', t0, t1)
    css(b)
    ceklis(b, 60, 48, 560, t0 + .02, selesai=(1, 2), aktif=3, t_on=t0 + .25, t_done=at('DM', t0) - .15)
    X, W = 700, 1140

    # fase A — bukti: panduan keamanan Mekari "Pihak Mekari tidak pernah memberikan atau meminta data Anda"
    tn = at('nyatain', t0)
    w1 = b.window('pl-pk-penipuan', X, 160, 1100, 420, at('Mekari', t0) - .1, view=(880, 448, 3.0), ry=-5, rx=3, light=True)
    w1.mark(tn, 'Pihak Mekari tidak pernah memberikan atau meminta data Anda')
    b.srcpill(SRC_PANDUAN, X, 100, tn - .1)
    tg = at('nggak pernah', t0)
    w1.out(tg - .3)

    # fase B — kartu "Mekari gak pernah minta:" + 4 pil merah pas tiap kata
    b.css.append('.g42-k{padding:34px 38px 32px}.g42-k .kt{font:700 46px/1.1 Unbounded;letter-spacing:-.035em;color:#fff;white-space:nowrap}'
                 '.g42-k .kp{display:flex;gap:22px;height:74px;margin-top:30px}.g42-k .kp .chip{position:relative}'
                 '.g42-k .chip{border-color:rgba(255,90,78,.75);box-shadow:0 0 26px rgba(255,90,78,.22),0 18px 50px rgba(0,0,0,.55)}'
                 '.g42-k .kn{display:flex;align-items:baseline;gap:16px;margin-top:26px;font:400 26px Inter;color:rgba(255,255,255,.7)}'
                 '.g42-k .kn b{font:400 20px Mono;letter-spacing:.18em;color:#FF991C}'
                 '.g42-x{position:absolute;right:-12px;top:-12px;width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
                 'background:#ff5a5a;color:#fff;box-shadow:0 0 0 4px #0A0A0A,0 0 24px rgba(255,90,78,.7);z-index:5}')
    pills = [('key', 'Password', at('password', tg), 0), ('lock', 'Kode OTP', at('kode OTP', tg), 236),
             ('file', 'Data gaji', at('data gaji', tg), 492), ('coin', 'Pembayaran', at('pembayaran', tg), 738)]
    ph = ''.join(f'<div class="chip bad" id="g42p{k}"><span class="ci">{icon(ic, 28, 2)}</span><span>{txt}</span></div>'
                 for k, (ic, txt, _, px) in enumerate(pills))
    b.glass(X, 160, W, None, f'<div class="kt">Mekari gak pernah minta:</div><div class="kp">{ph}</div>'
            f'<div class="kn" id="g42kn"><b>OTP</b><span>= kode sekali pakai buat masuk ke akun</span></div>',
            t=tg - .2, cls='solid g42-k', i='g42k', o={'ry': -20, 'rx': 6, 'z': -240, 'y': 30, 'd': .5})
    for k, (_, _, tw, _) in enumerate(pills):
        b.js(f"IN('#g42p{k}', {b.L(tw - .12)}, {{y:18, blur:8, d:.3}});")
        sfx(b, tw - .12, 'tik-ui.wav', -13)
    b.js(f"IN('#g42kn', {b.L(at('OTP', tg) + .35)}, {{y:14, blur:8, d:.35}});")
    # bukti kedua: strip plate "kata sandi, kode OTP, data payroll, dan informasi rekening"
    tpw = at('password', tg)
    w2 = b.window('pl-pk-penipuan', X, 520, W, 200, tpw - .1, view=(1036, 788, 3.4), ry=-4, rx=2, light=True)
    w2.mark(at('OTP', tg) + .1, 'kata sandi, kode OTP, data payroll, dan informasi rekening')
    tl_ = at('lewat', tg)
    w2.out(tl_ - .2)

    # fase C — lewat: WhatsApp · Telepon · DM (ubin generik + nama, tanda silang merah)
    b.el('LEWAT', X + 20, 590, cls='p3lbl', t=tl_ - .1, a='FADE', style='font-size:22px')
    for k, (ic, nm, tw) in enumerate((('chat', 'WhatsApp', at('WhatsApp', tl_)), ('phone', 'Telepon', at('telepon', tl_)),
                                      ('send', 'DM', at('DM', tl_) - .05))):
        x = X + 200 + k * 250
        tid = b.apptile(nm, x, 520, tw - .12, size=200, ic=ic, i=f'g42a{k}')
        b.el(icon('x', 26, 3.2), x + 200 - 36, 520 - 12, 48, 48, cls='g42-x', t=tw + .12, a='POP', o={'from': .3, 'ease': 'back.out(3)'})
    b.auto_out = False
    b.build()


ALL = [a32, g33, g34, g35, g36, a37, g38, g39, g40, a41, g42]
