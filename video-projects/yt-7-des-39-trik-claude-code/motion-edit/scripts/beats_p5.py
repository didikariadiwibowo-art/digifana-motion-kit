#!/usr/bin/env python3
"""Agen 5 — trik 16–22 (k16 595,8 → k23 803,0). Kartu k16..k22, lv3, g0-awas punya koordinator.
Beat: a5-tanya, g5-telusur, g5-pelajaran, a5-sekali (T16) · g5-daftar, a5-nolak (T17) · g5-ribet, w5-artifact, a5-tim (T18) ·
g5-brief, g5-caption, a5-kamu (T19) · g5-meter, a5-standar, g5-lolos (T20) · g5-video, g5-edit (T21) · g5-review, w5-codex, g5-silang, a5-codex (T22).
Semua waktu absolut dari at() (detik take). Gaya ikut beats_p0 (pola Nate Herk, brand DIGIFANA)."""
import kit
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

SH = ('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.3) 25%,rgba(6,6,6,0) 36%,rgba(6,6,6,0) 66%,'
      'rgba(6,6,6,.4) 76%,rgba(6,6,6,.82) 100%)')
RC = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}          # kartu kanan (mode A)

CSS5 = '''
.g5tm{position:absolute;border-radius:22px;overflow:hidden;background:#0d0d0e;border:1.5px solid rgba(255,255,255,.16);
 box-shadow:0 40px 90px rgba(0,0,0,.7),0 0 70px rgba(255,153,28,.10)}
.g5tm .tb{height:44px;display:flex;align-items:center;gap:9px;padding:0 18px;background:linear-gradient(#1d1d1e,#161617);border-bottom:1px solid rgba(255,255,255,.08)}
.g5tm .tb i{width:13px;height:13px;border-radius:50%;background:#3b3b3e;flex:none}
.g5tm .tb span{margin-left:12px;font:400 16px Mono;letter-spacing:.1em;color:rgba(255,255,255,.5);text-transform:uppercase}
.g5tm .tc{padding:16px 28px;font:400 34px/1.4 Mono;color:#ececec;white-space:nowrap}
.g5tm .pr{color:#FF991C;margin-right:16px}
.g5cur{display:inline-block;width:.5em;height:1em;background:#FF991C;vertical-align:-.14em;margin-left:4px}
.g5bar{height:14px;border-radius:7px;background:rgba(255,255,255,.12)}
.g5tag{margin-left:auto;display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 14px 0 8px;border-radius:14px;
 background:rgba(255,153,28,.14);border:1.5px solid rgba(255,153,28,.75);font:700 19px Inter;color:#FFC27A;white-space:nowrap}
.g5tag svg{color:#FF991C}
.g5num{display:flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:15px;flex:none;
 background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.14);font:700 22px Unbounded}
.g5bub{display:flex;align-items:center;gap:14px;padding:14px 20px;border-radius:20px;font:400 22px Mono;color:#fff;
 background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.1);white-space:nowrap}
.g5bub.me{align-self:flex-end;background:#1f2a1f;border-color:rgba(120,200,120,.25)}
.g5bub svg{color:#FF5A4E;flex:none}
.g5mini{position:absolute;width:300px;height:360px;border-radius:24px;padding:28px 26px;
 background:linear-gradient(165deg,#1f1f1f,#121212);border:1.5px solid rgba(255,255,255,.14);box-shadow:0 24px 50px rgba(0,0,0,.55)}
.g5mini .g5bar{margin-bottom:18px}
.g5mini.best{border-color:rgba(255,170,70,.75)}
.g5mini.sepi{opacity:.55;filter:saturate(.3)}
.g5seg{position:absolute;top:0;height:120px;border-radius:14px;border:1.5px solid rgba(255,255,255,.12);
 background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04))}
.g5seg.bad{border-color:rgba(255,90,78,.95);background:linear-gradient(180deg,rgba(255,90,78,.45),rgba(150,30,20,.35));box-shadow:0 0 34px rgba(255,90,78,.5)}
.g5seg.on{border-color:rgba(255,190,110,.95);background:linear-gradient(180deg,rgba(255,153,28,.55),rgba(190,100,10,.35));box-shadow:0 0 34px rgba(255,153,28,.5)}
.g5q{font:700 30px/1.28 Inter;color:#fff}
'''


def G5(bid):
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.css.append(CSS5)
    return b, t0, t1


def F5(bid):
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    f.css.append(CSS5)
    f.shade(SH, t=t0 + 0.05)
    return f, t0, t1


def term(b, i, x, y, w, h, t, title='Claude Code', size=34, o=None):
    """jendela terminal gelap (karangan → wajib ILUSTRASI). Ketik ke #{i}t pakai b.type."""
    html = (f'<div class="tb"><i></i><i></i><i></i><span>{esc(title)}</span></div>'
            f'<div class="tc" style="font-size:{size}px"><span class="pr">&gt;</span><span id="{i}t"></span><span class="g5cur"></span></div>')
    b.el(html, x, y, w, h, cls='g5tm', t=t, a='IN3', o=o or {'ry': -18, 'rx': 8, 'z': -200, 'y': 30}, i=i)
    return f'#{i}t'


def kwc(b, i, parts, x, y, w, times, size=104, align='center'):
    """kata kinetik buat mode G: parts = [('teks', emas?)]"""
    spans = ''.join(f'<span class="{"goldtxt" if a else "chrome"}" style="display:inline-block;white-space:pre">{esc(tx)} </span>' for tx, a in parts)
    b.raw(f'<div id="{i}" class="abs x" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font:700 {size}px/1.08 Unbounded;letter-spacing:-.045em">{spans}</div>')
    b.js(f"WORDS('#{i} > span', [{', '.join(str(b.L(t)) for t in times)}], {{y:34, d:.45}});")
    return i


def claude_tile(b, x, y, size, t, i, cls='solid', a='POP'):
    return b.el(kit.claude(int(size * .62), int(size * .12)), x, y, size, size, cls=f'gl {cls}', t=t, a=a, o={'from': .5},
                style=f'border-radius:{round(size * .28)}px;display:flex;align-items:center;justify-content:center', i=i)


def svg(b, i, inner, defs=''):
    b.raw(f'<svg class="abs" id="{i}" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;overflow:visible">'
          f'<defs>{defs}</defs>{inner}</svg>')


ARROW = ('<marker id="{id}" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M1 1 L11 6 L1 11 Z" fill="#FF991C"/></marker>')


# ═══════════════════════════ T16 · kenapa gak ketemu ═══════════════════════════
def a5_tanya():
    """Muka. Kiri: 'Harusnya dia bisa temuin sendiri'. Kanan: kartu 'TANYA AJA' + pertanyaan diketik pas diucap."""
    f, t0, t1 = F5('a5-tanya')
    f.el('<i></i>CLAUDE NGELEWATIN SESUATU?', 64, 262, cls='eyb', t=t0 + 0.12, o={'y': 14})
    f.kw([('Harusnya', 0), ('dia', 0), ('bisa', 0), ('temuin', 1), ('sendiri', 1)], 64, 330,
         [at('harusnya', 600) - 0.1, at('dia', 600.4) - 0.1, at('bisa', 600.7) - 0.1, at('temuin', 600.9) - 0.1, at('sendiri', 601.3) - 0.1],
         w=500, size=64)
    t_ty, t_ken = at('Tanya', 601.5), at('kenapa', 602.5)
    card = (f'<div class="row" style="gap:16px"><span class="tile on" style="width:60px;height:60px;border-radius:18px">{icon("help", 32)}</span>'
            f'<div class="k">TANYA AJA</div></div>'
            f'<div class="g5q" style="margin-top:20px;font-size:33px;min-height:170px" id="a5tq"></div>')
    f.glass(1404, 300, 470, None, card, t=t_ty - 0.1, cls='dark pad', o=RC, i='a5tc')
    f.type('#a5tq', t_ken - 0.05, '“Kenapa kamu gak bisa nemuin itu tanpa saya?”', 19)
    f.build()


def g5_telusur():
    """Jalur 4 langkah: titik cahaya mundur (telusur ulang) → langkah 3 merah 'salah jalan' → terminal: 'Oke, update instruksi…'."""
    b, t0, t1 = G5('g5-telusur')
    t_nel, t_ul = at('nelusurin', 605.5), at('ulang', 606.2)
    t_mana, t_salah = at('di mana', 608), at('salah', 608.8)
    t_bil, t_oke = at('bilang', 610.8), at('oke', 611.3)
    hd = b.head('Claude [nelusurin ulang] langkahnya', t0 + 0.1, eyebrow='Habis kamu tanya', y=56, size=56,
                t_title=t_nel - 0.2, hl=t_ul - 0.05)
    xs, y = [330, 750, 1170, 1590], 430
    svg(b, 'g5tsv', f'<path id="g5tl" d="M{xs[0]} {y} L{xs[-1]} {y}" fill="none" stroke="rgba(255,255,255,.28)" stroke-width="4" stroke-linecap="round"/>'
                    f'<path id="g5tbk" d="M{xs[-1]} {y} L{xs[0]} {y}" fill="none" stroke="none"/>'
                    f'<path id="g5tr" d="M{xs[2]} {y} L{xs[3]} {y}" fill="none" stroke="#FF5A4E" stroke-width="5" stroke-dasharray="10 10" stroke-linecap="round"/>')
    b.js(f"DRAW('#g5tl', {b.L(t0 + 0.25)}, .8);")
    for k, x in enumerate(xs):
        b.el(f'<div style="font:700 44px Unbounded">{k + 1}</div>', x - 56, y - 56, 112, 112, cls='tile', t=t0 + 0.3 + k * 0.12, a='POP',
             o={'from': .5}, style='position:absolute;border-radius:32px', i=f'g5tn{k}')
        b.el(f'LANGKAH {k + 1}', x - 100, y + 74, 200, cls='lab', t=t0 + 0.4 + k * 0.12, a='FADE', style='text-align:center;font-size:17px')
    b.raw('<div class="pulse" id="g5tp"></div>')
    b.js(f"TRAVEL('#g5tp', '#g5tbk', {b.L(t_nel)}, 1.3);")
    for k in range(4):
        b.pulse(f'#g5tn{k}', t_nel + 0.05 + (3 - k) * 0.42, 1.14)
    b.js(f"tl.set('#g5tr', {{autoAlpha:0}}, 0);")
    b.js(f"DRAW('#g5tr', {b.L(t_salah - 0.1)}, .5);")
    b.lit('#g5tn2', t_salah - 0.1, 'bad')
    b.pulse('#g5tn2', t_salah - 0.05, 1.18)
    b.to('#g5tn3', t_salah, {'opacity': 0.35}, 0.4)
    b.chip('Di sini dia salah jalan', 1170 - 205, 560, t=t_mana - 0.05, ic='alert', cls='bad', a='POP', o={'from': .6}, i='g5tch')
    sfx(b, t_salah - 0.1, 'pop.mp3', -7)
    # fase 2: perintah lanjutan
    tt = term(b, 'g5tt', 330, 690, 1260, 120, t_bil - 0.25, title='Kamu', size=30)
    b.type(tt, t_oke - 0.05, 'Oke, update instruksi kamu biar ini gak kejadian lagi.', 22)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


def g5_pelajaran():
    """File CLAUDE.md: bagian khusus '## Pelajaran' nyala, 3 baris pendek masuk satu-satu; chip '1 baris = 1 pelajaran'."""
    b, t0, t1 = G5('g5-pelajaran')
    t_bag, t_md = at('bagian', 615.6), at('cloud.md', 616.5)
    t_bar, t_pen, t_tiap = at('baris', 617.7), at('pendek', 618), at('tiap', 618.6)
    b.head('Simpan pelajarannya di [CLAUDE.md]', t0 + 0.1, eyebrow='Biar gak kejadian lagi', y=52, size=54, t_title=t0 + 0.15, hl=t_md - 0.05)
    gray = ''.join(f'<div class="g5bar" style="width:{w}px;margin-top:16px"></div>' for w in (560, 470, 610))
    rows = ['Cek folder arsip dulu sebelum bilang file gak ada', 'Jalanin tes dulu sebelum bilang selesai',
            'Pakai format tanggal yang sama di semua laporan']
    les = ''.join(f'<div class="abs" id="g5pl{k}" style="position:relative;margin-top:16px;font:400 24px/1.3 Mono;color:#fff">'
                  f'<span style="color:#FF991C">- </span>{esc(r)}</div>' for k, r in enumerate(rows))
    inner = (f'<div class="row" style="gap:14px;padding-bottom:18px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
             f'<span class="tile" style="width:54px;height:54px;border-radius:16px">{icon("file", 28)}</span>'
             f'<div style="font:700 26px Mono">CLAUDE.md</div></div>{gray}'
             f'<div id="g5psec" style="margin-top:30px;padding:16px 22px 22px;border-radius:18px;border:1.5px solid rgba(255,255,255,.08)">'
             f'<div style="font:700 28px Mono;color:#FF991C">## Pelajaran</div>{les}</div>')
    b.glass(250, 230, 960, 640, inner, t=t0 + 0.2, cls='solid', o={'ry': -20, 'rx': 8, 'z': -240, 'y': 40}, style='padding:28px 36px', i='g5pf')
    b.js(f"tl.to('#g5psec', {{borderColor:'rgba(255,170,70,.9)', backgroundColor:'rgba(255,153,28,.08)', boxShadow:'0 0 40px rgba(255,153,28,.3)', duration:.4}}, F({b.L(t_bag)}));")
    for k, tk in enumerate((t_bar - 0.1, t_pen - 0.05, t_tiap - 0.05)):
        b.js(f"IN('#g5pl{k}', {b.L(tk)}, {{x:-24, y:0, blur:6}});")
    b.chip('1 baris = 1 pelajaran', 1290, 600, t=t_bar - 0.15, ic='rule', cls='on', o={'x': 30, 'y': 0})
    b.ilus('CONTOH', t0 + 0.4)
    b.build()


def a5_sekali():
    """Muka. Kiri: 'Satu kesalahan cukup sekali'. Kanan: kartu 'Langsung jadi aturan'."""
    f, t0, t1 = F5('a5-sekali')
    f.kw([('Satu', 0), ('kesalahan', 0), ('cukup', 0), ('sekali', 1)], 64, 320,
         [at('satu', 620) - 0.1, at('kesalahan', 620.2) - 0.1, at('cukup', 620.7) - 0.1, at('sekali', 621.5) - 0.1], w=500, size=66)
    t_ter, t_lang = at('terus', 622), at('langsung', 622.3)
    card = (f'<div class="row" style="gap:18px"><span class="tile on" id="a5st" style="width:72px;height:72px;border-radius:20px">{icon("rule", 38)}</span>'
            f'<div><div class="k">TERUS</div><div class="h" style="font-size:32px;margin-top:4px">Langsung jadi aturan</div></div></div>')
    f.glass(1404, 330, 470, None, card, t=t_ter - 0.15, cls='dark pad', o=RC, i='a5sc')
    f.js(f"PULSE('#a5st', {f.L(t_lang + 0.3)}, 1.15);")
    f.build()


# ═══════════════════════════ T17 · kerjain sendiri ═══════════════════════════
def g5_daftar():
    """Kartu daftar langkah dari Claude (install ini, buka pengaturan itu) → tag 'Bisa dia kerjain' → chat tanya balik."""
    b, t0, t1 = G5('g5-daftar')
    t_ser, t_daf = at('Sering', 627.2), at('daftar', 628.8)
    t_ins, t_buka = at('install', 630.3), at('buka', 631.4)
    t_pad, t_bisa, t_send = at('Padahal', 632.5), at('bisa', 633.8), at('sendiri', 634.7)
    t_jadi, t_bisa2 = at('Jadi tanya', 635.2), at('bisa kamu', 636.2)
    t_iya = at('Iya', 640.3)
    b.head('Claude sering ngasih kamu [daftar langkah]', t0 + 0.1, eyebrow='Masalahnya', y=52, size=52, t_title=t_ser - 0.05, hl=t_daf - 0.05)
    items = [('Install ini dulu', t_ins - 0.15), ('Buka pengaturan itu', t_buka - 0.15), (None, t_pad - 0.2), (None, t_pad - 0.05)]
    rows = ''
    for k, (tx, _) in enumerate(items):
        body = (f'<div style="font:700 28px Inter">{esc(tx)}</div>' if tx else
                f'<div class="g5bar" style="width:{220 - k * 30}px"></div>')
        rows += (f'<div class="row" id="g5dr{k}" style="gap:18px;margin-top:22px;height:58px"><span class="g5num">{k + 1}</span>{body}'
                 f'<span class="g5tag" id="g5dt{k}">{icon("bot", 24, 2)}Bisa dia kerjain</span></div>')
    inner = (f'<div class="row" style="gap:16px;padding-bottom:16px;border-bottom:1.5px solid rgba(255,255,255,.08)">{kit.claude(48, 9)}'
             f'<div style="font:700 26px Inter">Langkah yang perlu kamu lakukan:</div></div>{rows}')
    b.glass(130, 240, 790, None, inner, t=t_daf - 0.25, cls='solid', o={'ry': -20, 'rx': 8, 'z': -240, 'y': 40}, style='padding:28px 32px 34px', i='g5dl')
    for k, (_, tk) in enumerate(items):
        b.js(f"IN('#g5dr{k}', {b.L(tk)}, {{x:-24, y:0, blur:6}});")
        b.js(f"POP('#g5dt{k}', {b.L(t_bisa - 0.1 + k * 0.32)}, {{from:.6}});")
    b.pulse('#g5dt0, #g5dt1, #g5dt2, #g5dt3', t_send, 1.08)
    b.to('#g5dl', t_jadi, {'opacity': 0.42}, 0.45)
    b.chat([dict(who='me', text='Bisa kamu kerjain sendiri gak?', t=t_bisa2 - 0.2, type=True, cps=26),
            dict(who='ai', text='Iya, benar, saya bisa ngerjain itu sendiri.', t=t_iya - 0.2, type=True, cps=30)],
           x=1000, y=240, w=800, h=440, title='Claude', sub='Claude Code', t=t_jadi - 0.1)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


def a5_nolak():
    """Muka. Kiri: 'Biasain nolak dulu'. Kanan: lintasan — robot jalan sejauh mungkin, baru tangan kamu turun."""
    f, t0, t1 = F5('a5-nolak')
    f.kw([('Biasain', 0), ('nolak', 1), ('dulu', 0)], 64, 340,
         [at('Biasain', 642.2) - 0.1, at('nolak', 642.6) - 0.1, at('dulu', 643) - 0.1], w=500, size=76)
    t_lih, t_jal = at('Lihat', 643.2), at('jalan', 644.6)
    t_tur = at('turun', 646.2)
    trk = (f'<div class="k">LIHAT SEJAUH MANA DIA BISA JALAN</div>'
           f'<div style="position:relative;height:96px;margin-top:22px">'
           f'<div style="position:absolute;left:0;right:0;top:44px;height:8px;border-radius:4px;background:rgba(255,255,255,.1)"></div>'
           f'<div id="a5nf" style="position:absolute;left:0;width:330px;top:44px;height:8px;border-radius:4px;background:#FF991C;transform-origin:0 50%;transform:scaleX(0)"></div>'
           f'<span class="tile on" id="a5nb" style="position:absolute;left:0;top:16px;width:64px;height:64px;border-radius:18px">{icon("bot", 34)}</span>'
           f'<span class="tile" id="a5nh" style="position:absolute;right:0;top:16px;width:64px;height:64px;border-radius:18px">{icon("hand", 34)}</span></div>'
           f'<div class="p" id="a5np" style="margin-top:14px;font-size:26px">Baru kamu <b style="color:#fff">turun tangan</b></div>')
    f.glass(1404, 310, 470, None, trk, t=t_lih - 0.15, cls='dark pad', o=RC, i='a5nc')
    f.js(f"tl.to('#a5nb', {{x:276, duration:1.6, ease:'power1.inOut'}}, F({f.L(t_lih + 0.4)}));"
         f"tl.to('#a5nf', {{scaleX:1, duration:1.6, ease:'power1.inOut'}}, F({f.L(t_lih + 0.4)}));"
         f"IN('#a5np', {f.L(t_tur - 0.6)}, {{y:12, blur:6}}); ON('#a5nh', {f.L(t_tur - 0.2)}); PULSE('#a5nh', {f.L(t_tur - 0.2)}, 1.15);")
    f.js(f"tl.set('#a5np', {{autoAlpha:0}}, 0);")
    f.build()


# ═══════════════════════════ T18 · artifact ═══════════════════════════
def g5_ribet():
    """Fase 1: Claude → Google Docs + grup WhatsApp penuh file revisi (v1..v4 final banget). Fase 2: satu link artifact."""
    b, t0, t1 = G5('g5-ribet')
    t_has, t_cl, t_sal, t_gd = at('hasil', 650.5), at('Cloud', 651), at('salin', 651.6), at('Google', 652)
    t_kir, t_bol, t_wa, t_rev = at('kirim', 653.6), at('bolak-balik', 653.9), at('WhatsApp', 654.8), at('revisi', 655.6)
    t_skr, t_min, t_ner, t_hsl, t_art = at('sekarang', 656.3), at('minta', 657.2), at('nerbitin', 658), at('hasilnya', 658.5), at('Artifact', 659.8)
    hd = b.head('Cara lama: file [bolak-balik] tiap revisi', t0 + 0.1, eyebrow='Biasanya', y=52, size=52, t_title=t_has - 0.1, hl=t_bol - 0.05)
    claude_tile(b, 150, 440, 120, t_cl - 0.15, 'g5rc')
    w1 = b.wire('M290 500 L420 500', t_sal - 0.05, dur=.4)
    doc = (f'<div class="row" style="gap:14px"><span class="tile" style="width:60px;height:60px;border-radius:18px">{icon("file", 32)}</span>'
           f'<div style="font:700 28px Inter">Google Docs</div></div>'
           + ''.join(f'<div class="g5bar" style="width:{w}px;margin-top:20px"></div>' for w in (300, 250, 320, 210)))
    b.glass(440, 330, 400, 340, doc, t=t_gd - 0.2, cls='solid pad', o={'ry': -22, 'rx': 8, 'z': -200, 'y': 30}, i='g5rd')
    files = ['laporan_v1.pdf', 'laporan_v2_revisi.pdf', 'laporan_v3_final.pdf', 'laporan_v3_final_FIX.pdf', 'laporan_v4_final_banget.pdf']
    bub = ''.join(f'<div class="g5bub {"me" if k % 2 else ""}" id="g5rb{k}" style="{"align-self:flex-end" if k % 2 else "align-self:flex-start"}">'
                  f'{icon("pdf", 28, 2)}{esc(fn)}</div>' for k, fn in enumerate(files))
    wa = (f'<div class="row" style="gap:16px;padding-bottom:16px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
          f'<span class="tile" style="width:60px;height:60px;border-radius:18px">{icon("wa", 32)}</span>'
          f'<div><div style="font:700 28px Inter">Grup Tim</div><div style="font:400 19px Inter;color:rgba(255,255,255,.55);margin-top:2px">grup WhatsApp</div></div></div>'
          f'<div style="display:flex;flex-direction:column;gap:14px;margin-top:22px">{bub}</div>')
    b.glass(930, 230, 840, 620, wa, t=t_kir - 0.35, cls='solid', o={'ry': 22, 'rx': 8, 'z': -240, 'y': 40}, style='padding:26px 32px', i='g5rw')
    tb = [t_kir, t_bol + 0.05, t_wa - 0.15, t_wa + 0.3, t_rev - 0.05]
    for k, tk in enumerate(tb):
        b.js(f"IN('#g5rb{k}', {b.L(tk)}, {{x:{30 if k % 2 else -30}, y:0, blur:6, d:.35}});")
    b.ilus('ILUSTRASI', t0 + 0.4)
    # fase 2
    to = t_skr - 0.2
    b.js(f"OUT('#{hd}', {b.L(to)}); OUT('#g5rc', {b.L(to)}); FOUT('#{w1}', {b.L(to)}); OUT3('#g5rd', {b.L(to)}, {{ry:20, z:-260}}); OUT3('#g5rw', {b.L(to)}, {{ry:-20, z:-260}});")
    b.head('Sekarang: minta Claude [nerbitin] hasilnya', t_skr, eyebrow='Cara baru', y=52, size=52, t_title=t_skr + 0.1, hl=t_ner - 0.05)
    link = (f'<div class="row" style="gap:26px;height:100%;justify-content:center">{kit.claude(84, 16)}'
            f'<span class="tile on" id="g5rlt" style="width:84px;height:84px;border-radius:24px">{icon("link", 44)}</span>'
            f'<div style="font:400 38px Mono;color:#fff">claude.ai/code/artifact/…</div></div>')
    b.glass(330, 380, 1260, 170, link, t=t_min - 0.1, cls='solid', o={'ry': -18, 'rx': 10, 'z': -260, 'y': 40}, i='g5rl')
    b.lit('#g5rl', t_hsl - 0.1)
    b.pulse('#g5rlt', t_ner, 1.15)
    sfx(b, t_ner, 'pop.mp3', -7)
    kwc(b, 'g5ra', [('Artifact', 1)], 0, 610, 1920, [t_art - 0.12], size=120)
    b.build()


def w5_artifact():
    """Plate ASLI docs Artifacts: stabilo 'live, interactive web page' + 'private URL on claude.ai' → isi (dashboard dll.) → 'same URL'."""
    b, t0, t1 = G5('w5-artifact')
    t_hal, t_link, t_pri, t_ai = at('halaman', 661.4), at('link', 663), at('pribadi', 663.2), at('AI', 664.2)
    t_isi, t_dash, t_sl, t_tr, t_apa = at('isinya', 664.7), at('dashboard', 665.4), at('slide', 665.8), at('tracker', 666.8), at('apapun', 667.4)
    t_upd, t_ber = at('update', 668.3), at('berubah', 669.4)
    b.head('Artifact = halaman di [link pribadi]', t0 + 0.1, eyebrow='Apa itu artifact?', y=40, size=48, t_title=t0 + 0.15, hl=t_link - 0.05)
    w = b.window('p5-artifacts', 110, 190, 1000, 660, t0 + 0.15, url='code.claude.com/docs/en/artifacts', ry=9, rx=3, view=(492, 320, 1.0))
    w.mark(t_hal - 0.05, 'live, interactive web page')
    w.focus(t_link - 0.25, 'private URL on claude.ai', z=1.5)
    w.mark(t_link - 0.05, 'private URL on claude.ai')
    w.cam(t_dash - 0.35, 492, 1296, 1.0, d=1.0)
    w.mark(t_dash + 0.15, 'Render a dashboard from data the session already pulled', d=0.6)
    w.cam(t_upd - 0.35, 492, 3560, 1.0, d=1.0)
    w.mark(t_ber - 0.35, 'Claude publishes again to the same URL.', d=0.55)
    b.srcpill('code.claude.com · docs Artifacts', 130, 882, t0 + 0.8)
    lk = (f'<div class="row" style="gap:18px"><span class="tile on" style="width:64px;height:64px;border-radius:18px">{icon("lock", 34)}</span>'
          f'<div><div class="k">LINK PRIBADI</div><div class="h" style="font-size:30px;margin-top:4px">di claude.ai</div></div></div>')
    b.glass(1200, 200, 600, None, lk, t=t_pri - 0.15, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'x': 40, 'y': 0}, i='w5al')
    b.js(f"TO('#w5al', {b.L(t_isi)}, {{opacity:.5}}, .4);")
    b.el('<i></i>ISINYA BISA', 1200, 382, cls='eyb', t=t_isi - 0.1, o={'y': 14})
    for k, (tx, ic, tk) in enumerate((('Dashboard', 'dash', t_dash), ('Slide presentasi', 'slides', t_sl), ('Tracker', 'list', t_tr), ('Apa pun', 'sparkles', t_apa))):
        b.chip(tx, 1200, 446 + k * 74, t=tk - 0.15, ic=ic, cls='sm', o={'x': 30, 'y': 0}, i=f'w5ac{k}')
    b.chip('Tiap update, isi link-nya ikut berubah', 1200, 760, t=t_upd - 0.2, ic='refresh', cls='sm on', o={'x': 30, 'y': 0}, i='w5au')
    b.to('#w5ac0, #w5ac1, #w5ac2, #w5ac3', t_upd - 0.2, {'opacity': 0.5}, 0.4)
    b.build()


def a5_tim():
    """Muka. Kanan: kartu TIM KAMU (3 ikon user + satu link) → 'Semuanya udah versi terbaru'. Kiri: 'Klik link yang sama'."""
    f, t0, t1 = F5('a5-tim')
    t_tim, t_klik, t_link, t_yang, t_sama = at('tim', 670.3), at('klik', 671.3), at('link', 671.6), at('yang', 671.8), at('sama', 672)
    t_udah = at('udah', 673.2)
    f.kw([('Klik', 0), ('link', 0), ('yang', 0), ('sama', 1)], 64, 340,
         [t_klik - 0.1, t_link - 0.1, t_yang - 0.1, t_sama - 0.1], w=500, size=70)
    us = ''.join(f'<span class="tile" id="a5tu{k}" style="width:76px;height:76px;border-radius:22px">{icon("user", 38)}</span>' for k in range(3))
    card = (f'<div class="k">TIM KAMU</div><div class="row" style="gap:16px;margin-top:16px">{us}</div>'
            f'<div class="row" style="gap:14px;margin-top:20px;padding:12px 16px;border-radius:18px;background:rgba(0,0,0,.35);border:1.5px solid rgba(255,255,255,.12)">'
            f'<span style="color:#FF991C">{icon("link", 28, 2)}</span><div style="font:400 22px Mono;color:#fff">satu link yang sama</div></div>'
            f'<div class="row" id="a5tv" style="gap:14px;margin-top:20px"><span class="chk">{icon("check", 22, 2.6)}</span>'
            f'<div style="font:700 26px Inter">Semuanya udah versi terbaru</div></div>')
    f.glass(1404, 300, 470, None, card, t=t_tim - 0.2, cls='dark pad', o=RC, i='a5tc')
    f.js(f"tl.set('#a5tv', {{autoAlpha:0}}, 0); IN('#a5tv', {f.L(t_udah - 0.15)}, {{y:12, blur:6}}); ON('#a5tc', {f.L(t_udah - 0.15)});")
    for k in range(3):
        f.js(f"ON('#a5tu{k}', {f.L(t_klik + k * 0.12)}); PULSE('#a5tu{k}', {f.L(t_klik + k * 0.12)}, 1.12);")
    f.build()


# ═══════════════════════════ T19 · brief kayak ke karyawan baru ═══════════════════════════
def g5_brief():
    """Pola 2: tiga kartu bernomor flip — Tujuan kamu · Hasil bagus kayak apa · Contoh bagus & jelek."""
    b, t0, t1 = G5('g5-brief')
    t_tuj, t_jel, t_bag = at('tujuan', 690.5), at('jelasin', 691.4), at('bagus', 692.5)
    t_con, t_jelek = at('contohnya', 694.3), at('jelek', 695.7)
    b.head('Isi [brief] yang bagus', t0 + 0.1, eyebrow='Kayak ke karyawan baru', y=52, size=56, t_title=t0 + 0.15, hl=t0 + 0.6)
    b.numcards([dict(icon='target', label='Tujuan kamu', t=t_tuj - 0.25, on=t_tuj, off=t_jel),
                dict(icon='star', label='Hasil bagus<br>kayak apa', t=t_jel + 0.2, on=t_bag, off=t_con - 0.1),
                dict(icon='thumb', label='Contoh bagus<br>&amp; jelek', t=t_con - 0.15, on=t_jelek - 0.1)],
               cy=570, w=400, h=470, gap=60, flip=True, label_size=32)
    b.build()


def g5_caption():
    """10 caption terbaik (tumpukan emas + hitung 1→10) + beberapa yang sepi → Claude → kartu 'Panduan gaya nulis' (CONTOH)."""
    b, t0, t1 = G5('g5-caption')
    t_nul, t_gaya = at('nulis', 697), at('gaya', 698.2)
    t_10, t_bek, t_sepi = at('10', 699.8), at('beberapa', 701.2), at('sepi', 702.1)
    t_sur, t_pan, t_dar = at('suruh', 704), at('panduan', 704.9), at('dari situ', 705.8)
    b.head('Contoh: caption dengan [gaya kamu]', t0 + 0.1, eyebrow='Misalnya', y=52, size=52, t_title=t_nul - 0.15, hl=t_gaya - 0.05)
    bars = ''.join(f'<div class="g5bar" style="width:{w}px"></div>' for w in (230, 200, 240, 160))
    stA = ''.join(f'<div class="g5mini best x g5ca" style="left:{k * 7}px;top:{-k * 7}px;transform:rotate({(k - 5) * 1.2:.1f}deg)">{bars}'
                  f'<div style="position:absolute;left:26px;bottom:24px;color:#FF991C">{icon("heart", 36, 2)}</div></div>' for k in range(10))
    b.raw(f'<div class="abs" style="left:130px;top:330px;width:380px;height:380px">{stA}</div>')
    b.js(f"POP('.g5ca', {b.L(t_10 - 0.1)}, {{from:.7, st:.07, d:.3}});")
    b.raw(f'<div class="abs x" id="g5cl1" style="left:120px;top:742px;width:380px;text-align:center;font:700 30px Inter">'
          f'<span class="goldtxt" style="font:700 44px Unbounded" id="g5cn">0</span> caption terbaik</div>')
    b.js(f"IN('#g5cl1', {b.L(t_10 - 0.15)}, {{y:14, blur:6}});")
    b.count('#g5cn', t_10 - 0.1, 0, 10, 0.8, 'int')
    stB = ''.join(f'<div class="g5mini sepi x g5cb" style="left:{k * 7}px;top:{-k * 7}px;transform:rotate({(k - 1) * 2:.1f}deg)">{bars}'
                  f'<div style="position:absolute;left:26px;bottom:24px;color:rgba(255,255,255,.5)">{icon("heart", 36, 2)}</div></div>' for k in range(3))
    b.raw(f'<div class="abs" style="left:540px;top:330px;width:340px;height:380px">{stB}</div>')
    b.js(f"POP('.g5cb', {b.L(t_bek - 0.1)}, {{from:.7, st:.1, d:.3}});")
    b.el('yang sepi respons', 520, 742, 340, cls='abs', t=t_sepi - 0.15, o={'y': 14, 'blur': 6},
         style='text-align:center;font:700 30px Inter;color:rgba(255,255,255,.6)')
    claude_tile(b, 932, 448, 110, t_sur - 0.15, 'g5cc', cls='solid on')
    b.wire('M880 503 L926 503', t_sur - 0.1, dur=.3)
    b.wire('M1048 503 L1150 503', t_pan - 0.25, dur=.35)
    rows = ['Buka langsung ke masalah pembaca', 'Kalimat pendek, kayak ngobrol', 'Hindari kata yang kaku']
    rr = ''.join(f'<div class="row" id="g5cr{k}" style="gap:14px;margin-top:22px"><span class="chk">{icon("check", 20, 2.6)}</span>'
                 f'<div style="font:400 26px/1.3 Inter;color:#fff">{esc(r)}</div></div>' for k, r in enumerate(rows))
    doc = (f'<div class="row" style="gap:16px;padding-bottom:16px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
           f'<span class="tile on" style="width:62px;height:62px;border-radius:18px">{icon("book", 32)}</span>'
           f'<div><div class="k">DIBIKIN CLAUDE</div><div class="h" style="font-size:30px;margin-top:4px">Panduan gaya nulis</div></div></div>{rr}')
    b.glass(1160, 300, 640, None, doc, t=t_pan - 0.2, cls='solid pad', o={'ry': -22, 'rx': 8, 'z': -220, 'x': 40, 'y': 0}, i='g5cd')
    for k in range(3):
        b.js(f"tl.set('#g5cr{k}', {{autoAlpha:0}}, 0); IN('#g5cr{k}', {b.L(t_pan + 0.15 + k * 0.33)}, {{x:-20, y:0, blur:6}});")
    b.lit('#g5cd', t_dar - 0.1)
    b.ilus('CONTOH', t0 + 0.4)
    b.build()


def a5_kamu():
    """Muka. Kanan: kartu panduan gaya nulis. Kiri: 'Tulisannya kedengeran kayak kamu'."""
    f, t0, t1 = F5('a5-kamu')
    t_tiap, t_tul, t_ked, t_sep = at('tiap', 707), at('tulisannya', 708.2), at('kedengeran', 708.6), at('seperti', 709.4)
    card = (f'<div class="row" style="gap:18px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("book", 38)}</span>'
            f'<div><div class="k">PANDUAN GAYA NULIS</div><div class="h" style="font-size:28px;margin-top:4px;line-height:1.25">Siap dipakai tiap kali kamu butuh</div></div></div>')
    f.glass(1404, 320, 470, None, card, t=t_tiap - 0.2, cls='dark pad', o=RC, i='a5kc')
    f.kw([('Tulisannya', 0), ('kedengeran', 0), ('kayak', 0), ('kamu', 1)], 64, 320,
         [t_tul - 0.12, t_ked - 0.12, t_sep - 0.25, t_sep - 0.12], w=500, size=58)
    f.build()


# ═══════════════════════════ T20 · buktiin hasilnya ═══════════════════════════
def g5_meter():
    """Meteran 'jadi': 0 → 60% → 70% (hasil pertama) → putaran kamu (ngecek · kasih masukan · suruh ngulang) → 90%."""
    b, t0, t1 = G5('g5-meter')
    t_has, t_60, t_70 = at('Hasil', 713.4), at('60%', 715.8), at('70%', 716.9)
    t_nah, t_cek, t_mas, t_ul = at('Nah', 718.2), at('ngecek', 719.8), at('masukan', 720.8), at('nyuruh', 721.5)
    t_samp, t_90 = at('Sampai', 722.2), at('90%', 723.1)
    b.head('Hasil pertama dari AI', t0 + 0.1, eyebrow='Kenyataannya', y=52, size=56, t_title=t_has - 0.05)
    TW = 820
    ticks = ''.join(f'<div class="abs" style="left:{TW * p - 1:.0f}px;top:-14px;width:3px;height:68px;border-radius:2px;background:rgba(255,255,255,.25)"></div>'
                    f'<div class="abs" id="g5mk{p * 100:.0f}" style="left:{TW * p - 50:.0f}px;top:64px;width:100px;text-align:center;font:400 20px Mono;color:rgba(255,255,255,.55)">{p * 100:.0f}%</div>'
                    for p in (0.6, 0.7, 0.9))
    panel = (f'<div class="k" style="position:absolute;left:44px;top:30px">SEBERAPA JADI</div>'
             f'<div class="lab" style="left:auto;right:40px;top:32px;color:rgba(255,255,255,.4)">PERKIRAAN</div>'
             f'<div class="abs" style="left:40px;top:78px;font:700 128px/1 Unbounded;letter-spacing:-.05em"><span class="goldtxt"><span id="g5mv">0</span>%</span></div>'
             f'<div class="abs" style="left:480px;top:118px;width:{TW}px;height:40px">'
             f'<div class="abs" style="inset:0;border-radius:20px;background:rgba(0,0,0,.5);box-shadow:inset 0 2px 6px rgba(0,0,0,.8)"></div>'
             f'<div class="abs" id="g5mf" style="left:0;top:0;width:{TW}px;height:40px;border-radius:20px;background:linear-gradient(90deg,#B86A08,#FF991C);'
             f'box-shadow:0 0 30px rgba(255,153,28,.45);transform-origin:0 50%;transform:scaleX(0)"></div>{ticks}</div>')
    b.raw(f'<div class="abs p3" style="left:280px;top:240px;width:1360px;height:280px;transform:rotateX(14deg)">'
          f'<div class="gl solid x" id="g5mp" style="inset:0">{panel}</div></div>')
    b.js(f"IN3('#g5mp', {b.L(t_has)}, {{ry:-16, rx:20, z:-300, y:50, d:.7}});")
    b.count('#g5mv', t_60 - 0.1, 0, 60, 0.7, 'int')
    b.js(f"tl.to('#g5mf', {{scaleX:.6, duration:.7, ease:'power2.out'}}, F({b.L(t_60 - 0.1)}));")
    b.count('#g5mv', t_70 - 0.05, 60, 70, 0.4, 'int')
    b.js(f"tl.to('#g5mf', {{scaleX:.7, duration:.4, ease:'power2.out'}}, F({b.L(t_70 - 0.05)}));")
    b.lit('#g5mk60', t_60 - 0.1)
    b.lit('#g5mk70', t_70 - 0.05)
    b.css.append('#g5mk60.on,#g5mk70.on,#g5mk90.on{color:#FF991C;font-weight:700}')
    # putaran kamu
    b.el(f'{icon("user", 46)}', 280, 640, 100, 100, cls='tile', t=t_nah - 0.1, a='POP', o={'from': .5}, style='position:absolute;border-radius:28px', i='g5mu')
    b.el('KAMU', 280, 752, 100, cls='lab', t=t_nah, a='FADE', style='text-align:center')
    b.chip('Ngecek', 430, 653, t=t_cek - 0.15, ic='search', o={'x': -20, 'y': 0}, i='g5m1')
    b.wire('M680 690 L740 690', t_mas - 0.4, dur=.3)
    b.chip('Kasih masukan', 760, 653, t=t_mas - 0.35, ic='comment', o={'x': -20, 'y': 0}, i='g5m2')
    b.wire('M1110 690 L1170 690', t_ul - 0.25, dur=.3)
    b.chip('Suruh ngulang', 1190, 653, t=t_ul - 0.15, ic='refresh', o={'x': -20, 'y': 0}, i='g5m3')
    b.wire('M1540 690 C1640 690 1660 600 1600 530', t_samp - 0.1, dur=.45)
    b.count('#g5mv', t_90 - 0.1, 70, 90, 0.6, 'int')
    b.js(f"tl.to('#g5mf', {{scaleX:.9, duration:.6, ease:'power2.out'}}, F({b.L(t_90 - 0.1)}));")
    b.lit('#g5mk90', t_90 - 0.1)
    b.lit('#g5mp', t_90)
    b.pulse('#g5mv', t_90 + 0.5, 1.1)
    b.build()


def a5_standar():
    """Muka. Kiri: 'Tanya diri kamu sendiri'. Kanan: dua kartu pertanyaan — cara ngecek manual · standar apa."""
    f, t0, t1 = F5('a5-standar')
    f.kw([('Tanya', 0), ('diri', 0), ('kamu', 0), ('sendiri', 1)], 64, 330,
         [at('tanya', 724.8) - 0.1, at('diri', 725.2) - 0.1, at('kamu', 725.4) - 0.1, at('sendiri', 725.7) - 0.1], w=500, size=66)
    t_gim, t_std = at('Gimana', 725.9), at('Standar', 728.8)

    def q(i, ic, n, text, t):
        inner = (f'<div class="row" style="gap:14px"><span class="tile" id="{i}t" style="width:54px;height:54px;border-radius:16px">{icon(ic, 28)}</span>'
                 f'<div class="k">PERTANYAAN {n}</div></div><div class="g5q" style="margin-top:14px;font-size:28px">{esc(text)}</div>')
        f.glass(1430, 0, 450, None, inner, t=t, cls='dark pad', o=RC, i=i)
    q('a5q1', 'search', 1, 'Gimana cara saya ngecek kerjaan ini secara manual?', t_gim - 0.15)
    q('a5q2', 'rule', 2, 'Standar apa yang saya pakai?', t_std - 0.15)
    f.css.append('#a5q1{top:200px !important}#a5q2{top:452px !important}')
    f.js(f"ON('#a5q1, #a5q1t', {f.L(t_gim)}); OFF('#a5q1, #a5q1t', {f.L(t_std - 0.1)}); ON('#a5q2, #a5q2t', {f.L(t_std)});")
    f.build()


def g5_lolos():
    """Standar kamu → Claude (putaran: cek sendiri · ulang) → badge 'Lolos standar kamu'."""
    b, t0, t1 = G5('g5-lolos')
    t_kas, t_cl = at('Kasih', 730.5), at('cloud', 731.8)
    t_cek, t_ul = at('ngecek', 732.8), at('ulang', 734.4)
    t_lol = at('lolos', 735.7)
    b.head('Claude [ngecek sendiri] sampai lolos', t0 + 0.1, eyebrow='Kasih tahu standarnya', y=52, size=54, t_title=t0 + 0.15, hl=t_cek - 0.05)
    rows = ''.join(f'<div class="row" style="gap:14px;margin-top:20px"><span class="chk">{icon("check", 20, 2.6)}</span>'
                   f'<div style="font:400 26px/1.3 Inter;color:#fff">{tx}</div></div>' for tx in ('Cara ngecek manual', 'Standar yang dipakai'))
    std = (f'<div class="row" style="gap:16px"><span class="tile on" style="width:62px;height:62px;border-radius:18px">{icon("rule", 32)}</span>'
           f'<div class="h" style="font-size:30px">Standar kamu</div></div>{rows}')
    b.glass(130, 380, 470, None, std, t=t_kas - 0.1, cls='solid pad', o={'ry': -22, 'rx': 8, 'z': -220, 'y': 40}, i='g5ls')
    b.wire('M620 500 L770 500', t_cl - 0.2, dur=.4)
    cx, cy, r = 960, 500, 175
    circ = f'M{cx} {cy - r} A{r} {r} 0 1 1 {cx - 0.1} {cy - r}'
    svg(b, 'g5lsv', f'<path id="g5lcp" d="{circ}" fill="none" stroke="none"/>')
    b.raw(f'<div class="abs x" id="g5lrg" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;'
          f'border:3px dashed rgba(255,196,120,.55)"></div>')
    b.js(f"FADE('#g5lrg', {b.L(t_cl - 0.1)}, .4); SPIN('#g5lrg', T0, DUR, 20);")
    claude_tile(b, cx - 85, cy - 85, 170, t_cl - 0.15, 'g5lc', cls='solid on')
    b.raw('<div class="pulse" id="g5lp1"></div><div class="pulse" id="g5lp2"></div>')
    b.js(f"TRAVEL('#g5lp1', '#g5lcp', {b.L(t_cek)}, 1.2); TRAVEL('#g5lp2', '#g5lcp', {b.L(t_ul)}, 1.1);")
    b.chip('Cek sendiri', cx - 130, cy - r - 96, t=t_cek - 0.15, ic='search', cls='sm', a='POP', o={'from': .6}, i='g5l1')
    b.chip('Ulang', cx - 85, cy + r + 30, t=t_ul - 0.15, ic='refresh', cls='sm', a='POP', o={'from': .6}, i='g5l2')
    b.wire('M1150 500 L1290 500', t_lol - 0.4, dur=.35)
    ok = (f'<div class="row" style="gap:18px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("check", 40, 2.4)}</span>'
          f'<div class="h" style="font-size:32px">Lolos standar kamu</div></div>')
    b.glass(1300, 440, 500, None, ok, t=t_lol - 0.25, cls='solid pad', o={'ry': 22, 'rx': 8, 'z': -220, 'y': 40}, i='g5lk')
    b.lit('#g5lk', t_lol - 0.05)
    sfx(b, t_lol - 0.05, 'chime.mp3', -7)
    b.build()


# ═══════════════════════════ T21 · cara ngecek yang gak bisa dibaca ═══════════════════════════
def g5_video():
    """Kartu video (play dicoret: gak bisa nonton langsung) → 3 jalan: transkrip · kumpulan potongan gambar · model lain (Gemini)."""
    b, t0, t1 = G5('g5-video')
    t_cl, t_non = at('cloud', 741.3), at('nonton', 742)
    t_tapi, t_trans = at('tapi', 743.6), at('transkripnya', 744.9)
    t_kum, t_gam = at('kumpulan', 745.9), at('gambar', 746.9)
    t_nyam, t_mod, t_nv, t_gem = at('nyembongin', 749.8), at('model', 750.4), at('nonton video', 751.2), at('Gemini', 752.5)
    b.head('Claude [gak bisa nonton] video langsung', t0 + 0.1, eyebrow='Misalnya', y=52, size=52, t_title=t_cl - 0.1, hl=t_non - 0.05)
    holes = ''.join(f'<i style="left:{18 + k * 46}px"></i>' for k in range(9))
    vid = (f'<div class="g5fs" style="top:10px">{holes}</div><div class="g5fs" style="bottom:10px">{holes}</div>'
           f'<span class="tile" id="g5vp" style="position:absolute;left:142px;top:52px;width:116px;height:116px;border-radius:32px">{icon("play", 56)}</span>'
           f'<div class="strike" id="g5vk" style="left:118px;top:107px;width:164px;transform:rotate(-38deg)"></div>')
    b.css.append('.g5fs{position:absolute;left:0;right:0;height:22px}.g5fs i{position:absolute;top:0;width:26px;height:16px;border-radius:4px;background:rgba(255,255,255,.12)}')
    b.glass(760, 210, 400, 220, vid, t=t_cl - 0.2, cls='solid', o={'ry': 0, 'rx': 20, 'z': -200, 'y': 30}, i='g5vv')
    b.js(f"STRIKE('#g5vk', {b.L(t_non)}); ON('#g5vp', {b.L(t_non)}, 'bad');")
    cw, ch, gap = 470, 300, 80
    x0 = 960 - (3 * cw + 2 * gap) / 2
    lines = ''.join(f'<div class="g5bar" style="width:{w}px;margin-top:12px;height:11px"></div>' for w in (360, 300, 380, 250))
    grid = ''.join(f'<i style="left:{(k % 4) * 98}px;top:{(k // 4) * 58}px"></i>' for k in range(8))
    b.css.append('.g5grid{position:relative;height:110px;margin-top:14px}.g5grid i{position:absolute;width:90px;height:50px;border-radius:8px;'
                 'background:linear-gradient(160deg,rgba(255,255,255,.2),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.12)}')
    cards = [('BACA', 'Transkripnya', 'file', f'<div style="margin-top:6px">{lines}</div>', t_tapi + 0.1, t_trans - 0.1),
             ('LIHAT', 'Kumpulan potongan gambar', 'image', f'<div class="g5grid">{grid}</div>', t_kum - 0.2, t_gam - 0.1),
             ('SAMBUNGIN KE', 'Model lain yang bisa nonton video', 'eye',
              f'<div class="row" id="g5vg" style="gap:12px;margin-top:22px"><span class="chk">{icon("check", 20, 2.6)}</span>'
              f'<div style="font:700 26px Inter">misalnya <span class="am">Gemini</span></div></div>', t_mod - 0.2, t_nv)]
    for k, (kk, hh, ic, vis, tin, ton) in enumerate(cards):
        x = x0 + k * (cw + gap)
        inner = (f'<div class="row" style="gap:16px"><span class="tile" id="g5vt{k}" style="width:60px;height:60px;border-radius:18px">{icon(ic, 30)}</span>'
                 f'<div><div class="k">{kk}</div><div class="h" style="font-size:27px;margin-top:2px;line-height:1.18">{hh}</div></div></div>{vis}')
        b.glass(round(x), 560, cw, ch, inner, t=tin, cls='solid pad', o={'ry': (1 - k) * 18, 'rx': 10, 'z': -220, 'y': 50}, i=f'g5vc{k}')
        b.wire(f'M960 430 C960 500 {x + cw / 2:.0f} 490 {x + cw / 2:.0f} 556', tin - 0.1, dur=.45)
        b.lit(f'#g5vc{k}, #g5vt{k}', ton)
    b.js(f"tl.set('#g5vg', {{autoAlpha:0}}, 0); IN('#g5vg', {b.L(t_gem - 0.2)}, {{y:12, blur:6}});")
    b.unlit('#g5vc0, #g5vt0', t_kum - 0.2)
    b.unlit('#g5vc1, #g5vt1', t_nyam)
    b.build()


def g5_edit():
    """Lini masa editan: playhead nyapu (nonton ulang) → satu potongan merah 'bagian aneh' → dibenerin (emas)."""
    b, t0, t1 = G5('g5-edit')
    t_non, t_has = at('nonton', 754.2), at('hasil', 754.8)
    t_bag, t_ben = at('bagian', 756.2), at('terus', 757.2)
    b.head('Claude [nonton ulang] hasil editan', t0 + 0.1, eyebrow='Dengan cara ini', y=52, size=56, t_title=t0 + 0.15, hl=t_non - 0.05)
    n, sw, gp = 10, 128, 12
    segs = ''.join(f'<div class="g5seg" id="g5es{k}" style="left:{k * (sw + gp)}px;width:{sw}px"></div>' for k in range(n))
    bad = 6
    px_bad = bad * (sw + gp) + sw / 2
    panel = (f'<div class="k" style="position:absolute;left:44px;top:30px">HASIL EDITAN VIDEO</div>'
             f'<div class="abs" style="left:52px;top:190px;width:{n * (sw + gp)}px;height:120px">{segs}'
             f'<div class="abs" id="g5eph" style="left:-3px;top:-34px;width:6px;height:188px;border-radius:3px;background:#FF991C;box-shadow:0 0 18px rgba(255,153,28,.9)">'
             f'<i style="position:absolute;left:-9px;top:-14px;width:24px;height:24px;border-radius:50%;background:#FFD08A"></i></div></div>')
    b.raw(f'<div class="abs p3" style="left:210px;top:330px;width:1500px;height:400px;transform:rotateX(16deg)">'
          f'<div class="gl solid x" id="g5ep" style="inset:0">{panel}</div></div>')
    b.js(f"IN3('#g5ep', {b.L(t0 + 0.2)}, {{ry:-14, rx:22, z:-300, y:50, d:.7}});")
    b.js(f"tl.to('#g5eph', {{x:{px_bad:.0f}, duration:{t_bag - t_non:.2f}, ease:'none'}}, F({b.L(t_non)}));"
         f"tl.to('#g5eph', {{x:{n * (sw + gp) - 8}, duration:.6, ease:'power1.in'}}, F({b.L(t_ben + 0.15)}));")
    b.lit(f'#g5es{bad}', t_bag - 0.05, 'bad')
    b.pulse(f'#g5es{bad}', t_bag, 1.08)
    sfx(b, t_bag - 0.05, 'pop.mp3', -8)
    b.chip('Bagian aneh', 210 + 52 + bad * (sw + gp) - 70, 404, t=t_bag - 0.05, ic='alert', cls='sm bad', a='POP', o={'from': .6}, i='g5eb')
    b.out('#g5eb', t_ben - 0.1)
    b.lit(f'#g5es{bad}', t_ben)
    b.chip('Dibenerin sendiri', 210 + 52 + bad * (sw + gp) - 120, 404, t=t_ben, ic='check', cls='sm on', a='POP', o={'from': .6}, i='g5eo')
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


# ═══════════════════════════ T22 · /code-review + Codex ═══════════════════════════
def g5_review():
    """Terminal /code-review → agen baru cuma baca perubahan kode; percakapan kamu gak ikut dilihat → penilaian gak kepengaruh."""
    b, t0, t1 = G5('g5-review')
    t_per, t_ubah = at('perintah', 762), at('perubahan', 763)
    t_ag, t_ngg, t_perc = at('agent', 764.5), at('nggak ikut', 765.4), at('percakapan', 766.4)
    t_jadi, t_kep = at('Jadi', 768.3), at('kepengaruh', 769.3)
    tt = term(b, 'g5wt', 560, 64, 800, 130, t0 + 0.1, title='Claude Code', size=46, o={'ry': 0, 'rx': 16, 'z': -200, 'y': 30})
    b.type(tt, t_per - 0.1, '/code-review', 16)
    bub = ''.join(f'<div style="align-self:{"flex-end" if k % 2 else "flex-start"};width:{w}px;height:46px;border-radius:16px;'
                  f'background:{"#2a2a2c" if k % 2 else "rgba(255,255,255,.05)"};border:1.5px solid rgba(255,255,255,.1)"></div>'
                  for k, w in enumerate((300, 240, 330, 200)))
    chat = (f'<div class="k" style="color:rgba(255,255,255,.6)">PERCAKAPAN KAMU</div>'
            f'<div style="display:flex;flex-direction:column;gap:16px;margin-top:22px">{bub}</div>')
    b.glass(150, 300, 480, 400, chat, t=t_perc - 0.45, cls='dark pad', o={'ry': 20, 'rx': 8, 'z': -220, 'y': 40}, i='g5wc')
    lines = ''.join(f'<div class="row" style="gap:12px;margin-top:14px"><span style="font:700 24px Mono;color:{c};width:18px">{s}</span>'
                    f'<div class="g5bar" style="width:{w}px;background:{bg}"></div></div>'
                    for s, c, w, bg in (('+', '#FF991C', 230, 'rgba(255,153,28,.4)'), ('−', '#FF5A4E', 190, 'rgba(255,90,78,.35)'),
                                        ('+', '#FF991C', 260, 'rgba(255,153,28,.4)'), (' ', '#fff', 200, 'rgba(255,255,255,.12)'),
                                        ('+', '#FF991C', 170, 'rgba(255,153,28,.4)')))
    diff = (f'<div class="row" style="gap:14px"><span class="tile" style="width:56px;height:56px;border-radius:16px">{icon("code", 30)}</span>'
            f'<div class="k">PERUBAHAN KODE</div></div>{lines}')
    b.glass(720, 300, 420, 400, diff, t=t_ubah - 0.2, cls='solid pad', o={'ry': 0, 'rx': 12, 'z': -220, 'y': 40}, i='g5wd')
    ag = (f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;padding-top:30px">'
          f'<span class="tile on" style="width:130px;height:130px;border-radius:36px">{icon("bot", 70)}</span>'
          f'<div class="h" style="font-size:34px;text-align:center">Agen baru</div>'
          f'<div class="p" style="text-align:center;font-size:23px">cuma baca perubahan kodenya</div></div>')
    b.glass(1230, 300, 520, 400, ag, t=t_ag - 0.2, cls='solid', o={'ry': -20, 'rx': 8, 'z': -220, 'y': 40}, i='g5wa')
    svg(b, 'g5wsv', '<path id="g5wl" d="M1226 500 L1146 500" fill="none" stroke="#FF991C" stroke-width="4" stroke-linecap="round" stroke-dasharray="8 9"/>'
                    '<path id="g5wb" d="M676 300 L676 700" fill="none" stroke="#FF5A4E" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 10"/>')
    b.js(f"tl.set('#g5wl, #g5wb', {{autoAlpha:0}}, 0); DRAW('#g5wl', {b.L(t_ag + 0.3)}, .4); DRAW('#g5wb', {b.L(t_ngg)}, .5);")
    b.js(f"ON('#g5wc', {b.L(t_perc)}, 'dim');")
    b.chip('Agen baru gak lihat ini', 150, 730, t=t_perc - 0.1, ic='eye', cls='sm bad', a='POP', o={'from': .6}, i='g5wx')
    b.chip('Penilaiannya gak kepengaruh obrolan tadi', 0, 834, t=t_jadi - 0.1, ic='shield', cls='on', o={'y': 20}, i='g5wn')
    b.css.append('#g5wn{left:50% !important;margin-left:-330px}')
    b.pulse('#g5wn', t_kep, 1.05)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


def w5_codex():
    """Plate ASLI github openai/codex-plugin-cc: 'Use Codex from inside Claude Code for code reviews' → plugin install → /codex:review."""
    b, t0, t1 = G5('w5-codex')
    t_mau, t_ber = at('mau', 771.5), at('berbeda', 773.2)
    t_cx, t_ngecek = at('kodec', 774.4), at('ngecek', 775.4)
    t_agent, t_satu = at('agent', 777.6), at('satu sama', 779.9)
    t_plug, t_pas = at('Login', 781), at('pasang', 783.4)
    t_peri, t_slash, t_rev = at('perintah', 784.6), at('slash', 785), at('review', 786.2)
    b.head('Mau pendapat dari [model yang beda]?', t0 + 0.1, eyebrow='Selain /code-review', y=40, size=48, t_title=t_mau - 0.1, hl=t_ber - 0.1)
    w = b.window('p5-codex', 110, 190, 980, 650, t_cx - 0.3, url='github.com/openai/codex-plugin-cc', ry=9, rx=3)
    w.mark(t_ngecek - 0.1, 'Use Codex from inside Claude Code for code reviews', d=0.6)
    w.cam(t_plug + 0.4, 449, 700, 1.0, d=1.0)
    w.mark(t_pas - 0.1, '/plugin install codex@openai-codex', d=0.5)
    w.focus(t_peri, '/codex:review', z=1.6, dx=150)
    w.mark(t_slash, '/codex:review')
    w.mark(t_slash + 0.5, 'for a normal read-only Codex review', d=0.5)
    b.srcpill('github.com/openai · plugin resmi', 130, 878, t_cx + 0.5)
    # kolom kanan: Claude ⇄ Codex
    two = (f'<div class="row" style="gap:0;justify-content:space-between;align-items:flex-start">'
           f'<div style="width:200px;text-align:center">{kit.claude(96, 18)}<div style="font:700 28px Inter;margin-top:12px">Claude</div></div>'
           f'<div id="w5cx" style="padding-top:26px;color:#FF991C">{icon("refresh", 52, 2)}</div>'
           f'<div id="w5co" style="width:200px;text-align:center"><span class="tile" style="width:96px;height:96px;border-radius:28px;margin:0 auto">{icon("term", 50)}</span>'
           f'<div style="font:700 28px Inter;margin-top:12px">Codex</div><div style="font:400 19px/1.3 Inter;color:rgba(255,255,255,.6);margin-top:4px">agen coding buatan OpenAI</div></div></div>'
           f'<div id="w5cs" style="margin-top:16px;text-align:center;font:700 24px Inter;color:#FFC27A">Agen beda, saling review kode</div>')
    b.glass(1170, 200, 650, None, two, t=t_ber - 0.2, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'x': 40, 'y': 0}, i='w5c2')
    b.js(f"tl.set('#w5co, #w5cx, #w5cs', {{autoAlpha:0}}, 0); IN('#w5co', {b.L(t_cx - 0.15)}, {{x:20, y:0, blur:6}});"
         f"POP('#w5cx', {b.L(t_agent - 0.1)}, {{from:.4}}); IN('#w5cs', {b.L(t_agent + 0.2)}, {{y:12, blur:6}});")
    b.lit('#w5c2', t_satu)
    b.unlit('#w5c2', t_plug - 0.1)
    pl = (f'<div class="row" style="gap:18px"><span class="tile on" style="width:68px;height:68px;border-radius:20px">{icon("plug", 36)}</span>'
          f'<div><div class="k">PLUGIN</div><div style="font:700 26px/1.25 Inter;margin-top:4px">Tambahan fitur yang bisa kamu pasang</div></div></div>')
    b.glass(1170, 540, 650, None, pl, t=t_plug - 0.1, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -200, 'x': 40, 'y': 0}, i='w5cp')
    tt = term(b, 'w5ct', 1170, 714, 650, 120, t_peri - 0.25, title='Claude Code', size=36)
    b.type(tt, t_slash - 0.05, '/codex:review', 14)
    b.build()


def g5_silang():
    """Dua agen saling review: Codex → review kerjaan Claude, Claude → review kerjaan Codex; lalu contoh /codex:review."""
    b, t0, t1 = G5('g5-silang')
    t_kod, t_mer, t_cl = at('kodec', 787.8), at('mereview', 789), at('cloud', 789.9)
    t_beg, t_kad, t_cx2 = at('Begitu', 790.2), at('Kadang', 791.3), at('kodec', 794)
    t_kit, t_slash = at('Kita contohkan', 794.5), at('slash', 796.9)
    b.head('Codex dan Claude [saling review]', t0 + 0.1, eyebrow='Contoh saya', y=40, size=50, t_title=t0 + 0.15, hl=t_beg)
    cl = (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:18px">{kit.claude(120, 22)}'
          f'<div style="font:600 36px Unbounded">Claude</div></div>')
    cx = (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;gap:18px">'
          f'<span class="tile" id="g5xt" style="width:120px;height:120px;border-radius:34px">{icon("term", 62)}</span>'
          f'<div style="font:600 36px Unbounded">Codex</div></div>')
    b.glass(250, 290, 440, 320, cl, t=t0 + 0.2, cls='solid', o={'ry': 22, 'rx': 8, 'z': -220, 'y': 40}, i='g5xc')
    b.glass(1230, 290, 440, 320, cx, t=t_kod - 0.2, cls='solid', o={'ry': -22, 'rx': 8, 'z': -220, 'y': 40}, i='g5xx')
    svg(b, 'g5xsv',
        '<path id="g5xa1" d="M1250 300 C1120 150 800 150 670 300" fill="none" stroke="#FF991C" stroke-width="4" stroke-linecap="round" marker-end="url(#g5xm)"/>'
        '<path id="g5xa2" d="M670 600 C800 750 1120 750 1250 600" fill="none" stroke="#FF991C" stroke-width="4" stroke-linecap="round" marker-end="url(#g5xm)"/>',
        defs=ARROW.format(id='g5xm'))
    b.js(f"tl.set('#g5xa1, #g5xa2', {{autoAlpha:0}}, 0); DRAW('#g5xa1', {b.L(t_mer - 0.1)}, .6); DRAW('#g5xa2', {b.L(t_kad - 0.1)}, .6);")
    b.raw('<div class="pulse" id="g5xp1"></div><div class="pulse" id="g5xp2"></div><div class="pulse" id="g5xp3"></div>')
    b.js(f"TRAVEL('#g5xp1', '#g5xa1', {b.L(t_mer + 0.5)}, .9); TRAVEL('#g5xp2', '#g5xa2', {b.L(t_kad + 0.5)}, .9);"
         f"TRAVEL('#g5xp3', '#g5xa1', {b.L(t_slash + 0.3)}, .9);")
    b.chip('Codex review kerjaan Claude', 0, 186, t=t_mer, ic='eye', cls='sm', a='POP', o={'from': .6}, i='g5xl1')
    b.chip('Claude review kerjaan Codex', 0, 676, t=t_kad, ic='eye', cls='sm', a='POP', o={'from': .6}, i='g5xl2')
    b.css.append('#g5xl1,#g5xl2{left:50% !important;transform-origin:50% 50%}#g5xl1{margin-left:-190px}#g5xl2{margin-left:-190px}')
    b.pulse('#g5xc', t_cl, 1.05)
    b.pulse('#g5xx', t_cx2, 1.05)
    # fase 2: contoh dari Codex dulu
    b.to('#g5xa2, #g5xl2', t_kit, {'opacity': 0.25}, 0.4)
    b.lit('#g5xx, #g5xt', t_kit)
    b.lit('#g5xl1', t_kit)
    tt = term(b, 'g5xtm', 560, 780, 800, 120, t_kit + 0.4, title='Claude Code', size=40)
    b.type(tt, t_slash - 0.05, '/codex:review', 14)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


def a5_codex():
    """Muka. Kiri: 'Codex hampir selalu nemu yang kelewat'. Kanan: kartu hasil /codex:review."""
    f, t0, t1 = F5('a5-codex')
    f.kw([('Codex', 0), ('hampir', 0), ('selalu', 0), ('nemu', 0), ('yang', 0), ('kelewat', 1)], 64, 300,
         [at('Kodec', 797.9) - 0.1, at('hampir', 798.2) - 0.1, at('selalu', 798.6) - 0.1, at('nemu', 799) - 0.1, at('yang', 799.7) - 0.1,
          at('kelewat', 799.8) - 0.1], w=500, size=60)
    t_nemu, t_cl = at('nemu', 799), at('cloud', 800.8)
    card = (f'<div class="row" style="gap:16px"><span class="tile on" id="a5ct" style="width:60px;height:60px;border-radius:18px">{icon("term", 32)}</span>'
            f'<div class="k">HASIL /codex:review</div></div>'
            f'<div class="g5q" style="margin-top:16px;font-size:29px">Nemu sesuatu yang kelewat sama Claude</div>')
    f.glass(1430, 300, 450, None, card, t=t_nemu - 0.2, cls='dark pad', o=RC, i='a5cc')
    f.js(f"PULSE('#a5ct', {f.L(t_cl - 0.1)}, 1.15);")
    f.build()


ALL = [a5_tanya, g5_telusur, g5_pelajaran, a5_sekali, g5_daftar, a5_nolak, g5_ribet, w5_artifact, a5_tim,
       g5_brief, g5_caption, a5_kamu, g5_meter, a5_standar, g5_lolos, g5_video, g5_edit, g5_review, w5_codex, g5_silang, a5_codex]
