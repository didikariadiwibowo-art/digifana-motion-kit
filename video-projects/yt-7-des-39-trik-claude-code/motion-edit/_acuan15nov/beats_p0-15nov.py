#!/usr/bin/env python3
"""Beat ACUAN (dibikin duluan, jadi patokan gaya bagian lain): semua kartu bab, a01 hook, g05 profil (hub), w08 plate X Anthropic."""
from core import at
from kit import Face, esc
from icons import icon
from nate import G, chapter8
from timeline import T

CHAPTERS = {
    1: ('Alatnya simpel,\nkerjanya [cuma ngobrol]', ('soal alat', 94)),
    2: ('Minta penjelasan pakai\n[bahasa sederhana]', ('minta AI ngejelasin', 143)),
    3: ('Perintahnya\n[pendek banget]', ('paling bikin gue kaget', 187)),
    4: ('Minta [gambar],\nbukan tulisan panjang', ('keempatnya', 262)),
    5: ('Gak gampang percaya\nsama [benchmark]', ('gak gampang percaya', 296)),
    6: ('Kesel sama sesuatu?\n[Bikin solusinya]', ('bikin dia kesel', 444)),
    7: ('[Saring dulu],\nbaru kirim ke AI', ('paling penting buat biaya', 474)),
    8: ('Yang dibagi [datanya],\nbukan aplikasinya', ('agak berbeda', 528)),
    '+': ('Dia [sopan banget]\nsama Claude', ('bagian favorit', 567)),
}
SUBS = {7: 'Penting banget kalau kamu mikirin biaya.', '+': 'Bagian favorit saya.'}


def chapters():
    for n, (title, (ph, af)) in CHAPTERS.items():
        bid = 'n9-bonus' if n == '+' else f'n{n}'
        t0, t1 = T(bid)
        tt = max(t0 + 0.45, min(at(ph, af) - 0.1, t1 - 1.4))
        chapter8(bid, t0, t1, n, title, t_title=tt, sub=SUBS.get(n), label='BONUS' if n == '+' else 'KEBIASAAN')


def a01():
    """Muka penuh. Kata kinetik di sisi kiri (gorden gelap), pertanyaan di kartu kaca kanan."""
    t0, t1 = T('a01-hook')
    f = Face('a01-hook', t0, t1)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.35) 26%,rgba(6,6,6,0) 40%)', t=0.15)
    f.el('<i></i>PERNAH KEPIKIRAN?', 64, 250, cls='eyb', t=at('pernah', 0), o={'y': 14})
    f.kw([('Orang', 0), ('paling', 0), ('jago', 1), ('AI', 1), ('di', 0), ('dunia', 0)], 64, 320,
         [at('orang', 2), at('paling', 2), at('jago', 2), at('AI', 3), at('di', 3.8), at('dunia', 3.8)], w=560, size=66)
    f.glass(1370, 640, 500, None,
            f'<div class="row" style="gap:18px"><span class="tile on" style="width:64px;height:64px;border-radius:18px">{icon("question", 34)}</span>'
            f'<div><div class="k">PERTANYAANNYA</div><div class="h" style="font-size:30px;margin-top:6px">Pakai AI-nya kayak gimana?</div></div></div>',
            t=at('pakai', 5.8), cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30})
    f.build()


def g05():
    """Profil Karpathy = hub (pola 3). Satelit nyala pas diucap: pendiri OpenAI, kepala AI Tesla. Dua satelit '?' nunggu beat berikutnya."""
    t0, t1 = T('g05-profil')
    b = G('g05-profil', t0, t1)
    b.fade_in = 0.5
    b.head('Andrej Karpathy', t0 + 0.3, eyebrow='Orang yang saya maksud', y=56, size=66, t_title=at('Andrej', 38) - 0.1)
    b.hub({'html': '<div style="font:700 74px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt">AK</span></div>'
                   '<div style="font:700 15px Inter;letter-spacing:.2em;color:rgba(255,255,255,.6)">KARPATHY</div>', 't': at('Andrej', 38) + 0.2},
          [{'icon': 'spark', 'label': 'Pendiri OpenAI', 'sub': 'perusahaan pembuat ChatGPT', 't': at('salah satu pendiri', 41), 'on': at('pendiri', 42),
            'ang': 200, 'pulse': at('perusahaan', 43)},
           {'icon': 'car', 'label': 'Kepala tim AI Tesla', 'sub': 'mobil yang bisa nyetir sendiri', 't': at('kepala tim', 47), 'on': at('Tesla', 49),
            'ang': 340, 'pulse': at('Tesla', 49)},
           {'icon': 'question', 'label': '…', 't': at('Andrej', 38) + 0.9, 'ang': 125, 'cls': 'dim'},
           {'icon': 'question', 'label': '…', 't': at('Andrej', 38) + 1.0, 'ang': 55, 'cls': 'dim'}],
          cx=960, cy=560, rx=600, ry=250, csize=250, ssize=104, lbl=24)
    b.build()


def w08():
    """Plate ASLI: postingan X Karpathy 19 Mei 2026 (pola 5: jendela 3D + punch-in + stabilo) → kartu kaca 'wajib disimak'."""
    t0, t1 = T('w08-anthropic')
    b = G('w08-anthropic', t0, t1)
    b.head('Sejak Mei 2026, dia kerja di [Anthropic]', t0 + 0.2, eyebrow='Sekarang', y=48, size=50, hl=at('antropik', 74))
    w = b.window('x-anthropic', 300, 200, 940, 660, t0 + 0.25, url='x.com/karpathy', ry=10, rx=3)
    w.mark(at('Mei', 72) + 0.1, 'May 19, 2026')
    w.mark(at('antropik', 74) - 0.05, 'joined Anthropic')
    b.srcpill('x.com/karpathy · 19 Mei 2026', 320, 890, t0 + 0.9)
    tw = at('wajib', 79)
    b.glass(1300, 300, 520, None,
            f'<div class="k">MAKANYA</div><div class="h" style="margin-top:12px;font-size:34px;line-height:1.25">Orang sekelas dia cerita cara pakai AI</div>'
            f'<div class="p" style="margin-top:16px">Menurut saya, ini <b>wajib kita simak</b>.</div>',
            t=at('sekelas', 75) - 0.1, cls='solid pad', o={'ry': -28, 'rx': 8, 'z': -240, 'y': 40}, i='w08k')
    b.lit('#w08k', tw)
    b.tile('play', 1300, 640, 96, t=at('video', 81.5), cls='on')
    b.el('<span style="font:700 26px Inter">Di video ini: <span class="am">8 kebiasaan</span></span>', 1420, 668, t=at('video', 81.5) + 0.1)
    b.build()


ALL = [chapters, a01, g05, w08]
