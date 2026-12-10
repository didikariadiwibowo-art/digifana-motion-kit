#!/usr/bin/env python3
"""Bagian 5 (koordinator): BONUS sopan ke Claude + PENUTUP 3 hal + CTA. a37, g38, a39, g40, a41, g42."""
from core import at, TOTAL
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

DMARK = ('<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M26 12H16V52H28A20 20 0 0 0 46.79 25.16" fill="none" stroke="#0a0a0a" '
         'stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="41.19" cy="13.16" r="5.5" fill="#fff"/></svg>')
CENSOR = '#@!%&amp;*'


def a37():
    """Muka. 'dia nge-treat Claude kayak manusia… cara minta tolong… nulis & ngomong sangat polite'."""
    t0, t1 = T('a37-human')
    f = Face('a37-human', t0, t1)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.72) 0%,rgba(6,6,6,.3) 26%,rgba(6,6,6,0) 40%)', t=t0 + 0.1)
    f.kw([('Ngobrol', 0), ('sama', 0), ('Claude', 1), ('kayak', 0), ('ke', 0), ('manusia', 1)], 64, 300,
         [at('nge-treat', 572), at('nge-treat', 572) + .25, at('Claude', 573), at('seperti', 573), at('seperti', 573) + .2, at('human', 574)], w=540, size=60)
    rows = [('hand', 'Minta tolong', at('tolong', 578)), ('pen', 'Cara nulis & ngomong', at('nulis', 580)), ('heart', 'Sopan banget', at('polite', 582))]
    for k, (ic, tx, tt) in enumerate(rows):
        f.chip(tx, 1380, 330 + k * 100, t=tt - .1, ic=ic, cls='on' if k == 2 else '', a='IN3', o={'ry': 30, 'z': -160, 'x': 40, 'y': 0}, i=f'a37c{k}')
    f.el('<i></i>CARA DIA KE CLAUDE', 1380, 262, cls='eyb', t=at('Bagaimana', 575) - .1, o={'y': 12})
    f.build()


def g38():
    """Chat (pola 7): perintah sopan HackerTube diketik baris demi baris PAS diucap (versi terjemahan Dika). Kutipan ini GAK ketemu di postingan
    asli Karpathy (cek sources.md 2l) -> label jujur 'versi yang beredar'. Kursor klik kirim di 'that's it'."""
    t0, t1 = T('g38-prompt')
    b = G('g38-prompt', t0, t1)
    b.fade_in = 0.5
    b.head('Perintah pertamanya, [kurang lebih] gini', t0 + 0.2, eyebrow='Waktu bikin HackerTube', y=46, size=50, hl=at('kurang', 586) + .1,
           t_title=at('Perintah', 586) - .2)
    lines = [('Hai Claude, selamat pagi. Apa kabar?', at('Hai', 588)), ('Saya baik, terima kasih.', at('baik,', 590) - .25),
             ('Tolong bikinin situs mirip YouTube,', at('tolong', 591)), ('tapi isinya cuma video yang berkali-kali', at('Tapi', 593)),
             ('direkomendasiin di Hacker News.', at('direkomendasikan', 595)), ('Tolong jangan bikin kesalahan.', at('Tolong', 597))]
    spans = ''.join(f'<div class="g38l"><span id="g38t{k}"></span></div>' for k in range(len(lines)))
    box = (f'<div class="g38hd">{claude(52, 10)}<div><div style="font:600 24px Unbounded">Claude</div>'
           f'<div style="font:400 17px Inter;color:rgba(255,255,255,.55);margin-top:3px">obrolan baru</div></div></div>'
           f'<div class="g38bub" id="g38bub">{spans}</div>'
           f'<div class="g38in"><span style="color:rgba(255,255,255,.4);font:400 22px Inter">Balas Claude…</span>'
           f'<span class="btn" id="g38send" style="margin-left:auto;height:52px">{icon("send", 22, 2.2)}Kirim</span></div>')
    b.glass(250, 170, 1160, 690, box, t=at('Perintah', 586) - .3, cls='solid g38box', o={'ry': -22, 'rx': 8, 'z': -240, 'y': 40}, i='g38w')
    b.anim('IN', '#g38bub', at('pertamanya', 586) + .2, {'y': 24, 's': .96, 'blur': 0, 'd': .4})
    for k, (tx, tt) in enumerate(lines):
        b.type(f'#g38t{k}', tt, tx, cps=max(24, len(tx) / 1.5))
    b.css.append('.g38box{overflow:hidden}.g38hd{position:absolute;left:0;right:0;top:0;height:92px;display:flex;align-items:center;gap:18px;padding:0 30px;'
                 'border-bottom:1.5px solid rgba(255,255,255,.08)}'
                 '.g38bub{position:absolute;right:34px;top:124px;width:880px;padding:22px 28px;border-radius:24px;background:#2a2a2c;'
                 'border:1.5px solid rgba(255,255,255,.12)}'
                 '.g38l{font:400 29px/1.45 Inter;min-height:42px}#g38t5{color:#FFC27A;font-weight:700}'
                 '.g38in{position:absolute;left:30px;right:30px;bottom:28px;height:76px;border-radius:20px;background:rgba(255,255,255,.04);'
                 'border:1.5px solid rgba(255,255,255,.12);display:flex;align-items:center;padding:0 12px 0 24px}')
    c = b.cursor(1520, 900, t=at('Tolong', 597) - .2)
    b.move(c, at('Tolong', 597), 1330, 805, d=.6)
    b.click(c, at('that\'s', 599) - .05, '#g38send')
    # label kejujuran sumber
    b.glass(1450, 300, 400, None,
            '<div class="k">CATATAN SUMBER</div><div class="p" style="margin-top:10px;font-size:22px">Ini versi yang beredar. Kalimat persisnya '
            'belum ketemu di postingan asli Karpathy.</div>', t=at('kurang', 586) + .3, cls='dark pad', o={'ry': -24, 'z': -200, 'y': 30})
    b.tile('star', 1450, 560, 92, t=at('Tolong', 597) + .1, cls='on')
    b.el('<div style="font:700 26px/1.3 Inter;width:300px">Bagian favorit:<br><span class="am">“jangan bikin kesalahan”</span></div>', 1562, 562,
         t=at('Tolong', 597) + .2)
    b.build()


def a39():
    """Muka. 'ngaruh atau nggak? … gak ada ruginya sopan … dia bakal bantu banyak kerjaan … (jujur) kadang kesel, kebun binatang keluar'."""
    t0, t1 = T('a39-ngaruh')
    f = Face('a39-ngaruh', t0, t1)
    t_ng = at('kalimat', 600)
    f.glass(1370, 300, 500, None,
            f'<div class="k">PERTANYAANNYA</div><div class="h" style="margin-top:10px;font-size:29px;line-height:1.3">“Jangan bikin kesalahan” '
            f'beneran ngaruh ke hasilnya?</div><div class="row" style="margin-top:16px"><span class="tile" style="width:52px;height:52px;border-radius:14px">'
            f'{icon("question", 28)}</div><span class="p">Belum tentu. Gak ada yang tahu pasti.</span></div>',
            t=t_ng - .1, cls='dark pad', out=at('Walaupun', 611) - .1, o={'ry': 26, 'z': -200, 'y': 30}, i='a39q')
    f.shade('linear-gradient(90deg,rgba(6,6,6,.72) 0%,rgba(6,6,6,.3) 26%,rgba(6,6,6,0) 40%)', t=at('tapi', 604) - .2)
    f.kw([('Gak', 0), ('ada', 0), ('ruginya', 0), ('sopan', 1), ('sama', 0), ('AI', 0)], 64, 300,
         [at('nggak', 605), at('ada', 605.9), at('ruginya', 606), at('sopan', 606.5), at('dengan', 607), at('AI', 607.5)], w=520, size=60,
         out=at('Walaupun', 611) - .1)
    f.chip('Dia yang bakal bantu kerjaan kita', 64, 520, t=at('bantu', 609) - .1, ic='users', cls='sm', out=at('Walaupun', 611) - .1)
    # bagian jujur: kesel → kebun binatang keluar (callback a04)
    tk = at('kebun', 616)
    f.glass(1370, 330, 470, None,
            f'<div class="k">JUJUR AJA</div><div class="p" style="margin-top:10px">Udah dijelasin berkali-kali, Claude-nya gak paham-paham…</div>'
            f'<div style="margin-top:16px;align-self:flex-end;padding:14px 22px;border-radius:20px;background:#2a2a2c;font:700 40px Unbounded;letter-spacing:.06em;'
            f'color:#FFC27A;display:inline-block">{CENSOR}</div>', t=at('udah', 612.5) - .1, cls='dark pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a39j')
    f.js(f"PULSE('#a39j', {f.L(tk + .1)}, 1.06);")
    f.chip('Saya juga pernah kesel', 1370, 640, t=tk - .2, ic='smile', cls='sm')
    f.build()


def g40():
    """Pola 2 callback: 3 kartu kaca bernomor flip = 3 hal yang bisa langsung ditiru (nyambung ke kebiasaan 3, 4, 6)."""
    t0, t1 = T('g40-tiga')
    b = G('g40-tiga', t0, t1)
    b.fade_in = 0.5
    b.head('[3 hal] yang bisa langsung kamu tiru', t0 + 0.2, eyebrow='Penutup', y=54, size=58, hl=at('3', 625) + .1, t_title=at('3', 621.5) - .2)
    t1_, t2_, t3_ = at('pertama', 628), at('Kedua', 633), at('Ketiga,', 637)
    b.numcards([
        {'icon': 'type', 'label': 'Perintah pendek & jelas', 'sub': 'jangan numpuk syarat yang tabrakan', 't': t1_, 't_in': at('rangkum', 624), 'on': t1_ + .1, 'off': t2_},
        {'icon': 'image', 'label': 'Minta gambar atau diagram', 'sub': 'kalau belum ngerti sesuatu', 't': t2_, 't_in': at('rangkum', 624) + .15, 'on': t2_ + .1, 'off': t3_},
        {'icon': 'wrench', 'label': 'Kesel? Suruh Claude bikin solusinya', 'sub': 'jangan cuma ngeluh', 't': t3_, 't_in': at('rangkum', 624) + .3, 'on': t3_ + .1},
    ], cy=560, w=430, h=500, gap=56, tilt=9, flip=True, label_size=30)
    for k, (n, tt) in enumerate(((3, t1_), (4, t2_), (6, t3_))):
        b.el(f'<span class="lab am" style="position:static">DARI KEBIASAAN {n}</span>', 259 + k * 486, 836, 430, t=tt + .35, a='FADE',
             style='text-align:center')
    b.build()


def a41():
    """Muka. Saran waktu mentok: jangan cuma ngeluh → suruh Claude cari solusinya → mulai lagi → cek percakapan sebelumnya → mungkin Claude belum nangkep."""
    t0, t1 = T('a41-mentok')
    f = Face('a41-mentok', t0, t1)
    f.el('<i></i>KALAU LAGI MENTOK', 1380, 250, cls='eyb', t=at('Misalkan', 640) - .1, o={'y': 12})
    rows = [('ban', 'Jangan cuma ngeluh', at('Jangan', 645)), ('chat', 'Suruh Claude cari solusinya', at('suruh', 646.5)),
            ('refresh', 'Mulai lagi dari awal', at('mulai', 651.5)), ('search', 'Teliti lagi percakapan sebelumnya', at('teliti', 653)),
            ('brain', 'Bisa jadi Claude belum nangkep maksud kamu', at('Takutnya', 656.5))]
    for k, (ic, tx, tt) in enumerate(rows):
        f.el(f'<span class="tile {"on" if k == 1 else ""}" style="width:52px;height:52px;border-radius:14px">{icon(ic, 26)}</span>'
             f'<span style="font:700 25px/1.25 Inter;white-space:normal">{tx}</span>', 1380, 316 + k * 112, 490, 96,
             cls='gl dark a41r', t=tt - .1, a='IN3', o={'ry': 26, 'z': -160, 'x': 30, 'y': 0}, i=f'a41r{k}')
    f.css.append('.a41r{display:flex;align-items:center;gap:16px;padding:0 20px;border-radius:22px}')
    f.build()


def g42():
    """End card: kotak komentar (ketik), tombol Subscribe diklik kursor, lalu lockup DIGIFANA. Hold ±4 dtk setelah suara habis."""
    t0, t1 = T('g42-cta')
    b = G('g42-cta', t0, t1)
    b.fade_in = 0.5
    b.head('Mau saya bedah cara kerja [siapa] lagi?', t0 + 0.15, eyebrow='Video berikutnya', y=70, size=56, hl=at('siapa', 666) - .05)
    # kotak komentar gaya YouTube (ILUSTRASI)
    b.glass(360, 270, 1200, 230,
            f'<div class="row" style="gap:20px;align-items:flex-start"><span class="tile" style="width:64px;height:64px;border-radius:50%">{icon("user", 30)}</span>'
            f'<div style="flex:1"><div class="k" style="color:rgba(255,255,255,.5)">TAMBAHKAN KOMENTAR</div>'
            f'<div style="margin-top:14px;padding-bottom:12px;border-bottom:2px solid rgba(255,255,255,.25);font:400 32px Inter;min-height:52px">'
            f'<span id="g42ty"></span><span class="g42cur"></span></div>'
            f'<div class="row" style="justify-content:flex-end;margin-top:18px;gap:14px"><span class="btn ghost" style="height:50px">Batal</span>'
            f'<span class="btn" id="g42kom" style="height:50px">Komentar</span></div></div></div>',
            t=at('tulis', 664.5) - .3, cls='solid pad', o={'ry': -18, 'rx': 8, 'z': -240, 'y': 40}, i='g42box')
    b.type('#g42ty', at('toko', 666) - .1, 'Bedah cara kerja … dong!', 16)
    b.css.append('.g42cur{display:inline-block;width:3px;height:36px;background:#FF991C;vertical-align:-6px;margin-left:4px}')
    b.el('ILUSTRASI', 1440, 512, cls='lab', t=at('tulis', 664.5), a='FADE', i='g42il')
    # tombol subscribe + kursor
    b.el(f'<span class="btn" id="g42sub" style="height:76px;padding:0 44px;font-size:30px;background:#FF991C">{icon("bell", 30, 2.2)}<span id="g42st">Subscribe</span></span>',
         790, 600, t=at('Jangan', 669.5) - .4, a='POP')
    b.el(f'<span class="btn ghost" style="height:76px;padding:0 40px;font-size:30px">{icon("bell", 30, 2.2)}Subscribed</span>', 790, 600,
         t=at('subscribe,', 670) + .35, a='FADE', i='g42done')
    c = b.cursor(1300, 890, t=at('Jangan', 669.5) - .3)
    b.move(c, at('Jangan', 669.5) - .2, 1010, 650, d=.55)
    b.click(c, at('subscribe,', 670) + .05, '#g42sub')
    b.out('#g42sub', at('subscribe,', 670) + .33)
    # lockup DIGIFANA (D-mark resmi, lockup E) + handle
    tl_ = at('sampai', 671)
    b.el(f'<span class="g42tile">{DMARK.format(s=96)}</span><span class="g42word">digifana</span>', 0, 290, 1920, cls='g42lock', t=tl_, a='IN',
         o={'y': 30, 'blur': 14, 'd': .6})
    b.el('<span class="lab" style="position:static;font-size:22px;color:rgba(255,255,255,.7)">@dikawbo · AI Automation Strategist</span>', 0, 470, 1920,
         t=tl_ + .3, a='FADE', style='text-align:center')
    b.out('#g42box,#g42il', tl_ - .2)
    b.out(f'#{c}', tl_ - .2)
    b.css.append('.g42lock{display:flex;align-items:center;justify-content:center;gap:26px}'
                 '.g42tile{display:flex;align-items:center;justify-content:center;width:140px;height:140px;border-radius:36px;background:#FF991C;'
                 'box-shadow:0 0 60px rgba(255,153,28,.45)}'
                 '.g42word{font:500 128px/1 Outfit;letter-spacing:-.035em;color:#fff}'
                 '@font-face{font-family:Outfit;src:url(assets/fonts/Outfit-500.woff2) format("woff2");font-weight:500}')
    b.auto_out = False          # kartu penutup ditahan sampai frame terakhir
    b.build()


ALL = [a37, g38, a39, g40, a41, g42]
