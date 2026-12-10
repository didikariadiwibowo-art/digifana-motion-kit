#!/usr/bin/env python3
"""Agen 4 — trik 11–15 (level 2, lv2 ±446,9 → k16 ±595,8).
g4-docs · a4-pasangin · g4-95 · a4-nemuin · w4-grill · g4-rencana · a4-ambisius · g4-lengkap · a4-serahin · w4-owner · w4-75 · a4-milik
Bukti: p4-docs (code.claude.com/docs/en/overview), p4-grill + p4-grill2 (github.com/mattpocock/skills),
p4-fable (platform.claude.com … prompting-claude-fable-5-2: kalimat owner, <10% → ±75%, token output +70–80%).
Semua waktu = at(...) dari take (otoritas = transcript-l3 / w.py). Ucapan 'gua' → layar 'saya'."""
from core import at
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

FACE_R = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}      # kartu kaca sisi kanan muka
FACE_L = {'ry': -26, 'rx': 6, 'z': -200, 'y': 30}     # kartu kaca sisi kiri muka
SIDE_R = {'ry': -26, 'rx': 6, 'z': -220, 'y': 40}     # kartu kaca kanan di grafis
SHADE_L = 'linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)'
SHADE_R = 'linear-gradient(270deg,rgba(6,6,6,.62) 0%,rgba(6,6,6,.25) 22%,rgba(6,6,6,0) 33%)'

CSS = (
    '.p4k{font:400 16px Mono;letter-spacing:.16em;text-transform:uppercase;color:#FF991C}'
    '.p4mut{color:rgba(255,255,255,.62)}'
    '.p4bar{position:relative;height:22px;border-radius:11px;background:rgba(255,255,255,.08);overflow:hidden}'
    '.p4bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:11px;background:linear-gradient(90deg,#E07A00,#FF991C,#FFD08A);'
    'transform-origin:0 50%;box-shadow:0 0 18px rgba(255,153,28,.6)}'
    '.p4bar i.gry{background:rgba(255,255,255,.42);box-shadow:none}'
    '.p4dot{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:14px;font:700 20px Unbounded;'
    'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.16);color:rgba(255,255,255,.7)}'
    '.p4dot.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 22px rgba(255,153,28,.55)}'
    '.p4bub{display:inline-block;padding:16px 22px;border-radius:20px 20px 6px 20px;background:#2a2a2c;border:1.5px solid rgba(255,255,255,.12);'
    'font:700 25px/1.4 Inter;color:#fff}'
)


# ═══════════════════════════ helper lokal ═══════════════════════════
def setup(b):
    b.css.append(CSS)


def mark_xy(w, t, rects, d=0.45, step=0.18, pad=2):
    """stabilo di koordinat plate bebas (d bisa panjang = nyapu sinkron sama bacaan)."""
    ids = []
    for j, (x, y, ww, hh) in enumerate(rects):
        i = w.b.nid('m')
        w.ann.append(f'<div id="{i}" class="mk {"mul" if w.light else ""}" style="left:{x - pad}px;top:{y - 1}px;width:{ww + 2 * pad}px;height:{hh + 2}px"></div>')
        dd = d[j] if isinstance(d, (list, tuple)) else d
        tt = t[j] if isinstance(t, (list, tuple)) else t + j * step
        w.b.js(f"MARK('#{i}', {w.b.L(tt)}, {dd});")
        ids.append(i)
    return ids


def wmove(b, w, t, x=0, y=0, s=1.0, d=0.7):
    b.js(f"tl.to('#{w.id}s', {{x:{x}, y:{y}, scale:{s}, duration:{d}, ease:'power3.inOut'}}, F({b.L(t)}));")


def custom_out(b, lead=0.24, d=0.17):
    """ganti auto-out bawaan biar kata yang diucap mepet akhir beat sempat kebaca."""
    b.auto_out = False
    b.js(f"OUT('.x', {max(b.dur - lead, 0):.3f}, {{y:-14, d:{d}}});")


def done(b):
    b.media = list(dict.fromkeys(b.media))      # plate sama 2x di satu beat → os.link dobel
    b.build()


def card_row(ic, k, h, ic_cls='', hs=32, tid=None, hid=None):
    tid = f' id="{tid}"' if tid else ''
    hid = f' id="{hid}"' if hid else ''
    return (f'<div class="row" style="gap:20px;align-items:center"><span class="tile {ic_cls}"{tid} style="width:72px;height:72px;border-radius:20px;flex:none">'
            f'{icon(ic, 36)}</span><div><div class="p4k">{k}</div><div class="h"{hid} style="margin-top:8px;font-size:{hs}px;line-height:1.2">{h}</div></div></div>')


# ═══════════════════════════ T11 g4-docs — kasih dokumentasi ke Claude ═══════════════════════════
def g4_docs():
    bid = 'g4-docs'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tNgasih, tDok = at('ngasih', 456), at('dokumentasinya', 457)
    tKeC = at('ke cloud terus', 457.5)
    tMinta, tJel = at('terus minta', 458), at('jelasin ke kamu', 459)
    tDok2, tBuku, tPand, tRes, tPemb = at('dokumentasi itu', 460), at('buku', 460.5), at('panduan resmi', 461), at('resmi', 461.4), at('pembuat', 462)
    b.head('Kasih [dokumentasinya] ke Claude', t0 + 0.1, eyebrow='Cara paling gampang ngerti Claude Code', y=52, size=56,
           t_title=tNgasih - 0.12, hl=tDok)
    w = b.window('p4-docs', 110, 236, 940, 600, tDok - 0.25, url='code.claude.com/docs', ry=9, rx=3)
    w.rbox(tDok2 - 0.1, 363, 186, 166, 38, pad=8)   # judul 'Overview' (koordinat plate)
    b.srcpill('code.claude.com/docs · dokumentasi resmi', 140, 878, tDok + 0.2)
    # dokumentasi → Claude
    RX = 1250
    b.glass(RX, 250, 560, None,
            f'<div class="row" style="gap:22px;align-items:center">{claude(80, 15)}<div><div class="p4k">DIBACA CLAUDE</div>'
            f'<div class="h" style="margin-top:8px;font-size:34px">Claude</div></div></div>',
            t=tKeC - 0.15, cls='solid pad', o=SIDE_R, i='g4dc')
    wid = b.wire('M1066 520 C1150 520 1160 330 1244 330', tKeC - 0.25, dur=0.45)
    b.body.append('<div class="pulse" id="g4dp"></div>')
    b.js(f"TRAVEL('#g4dp', '#{wid}', {b.L(tKeC + 0.1)}, .6);")
    # minta jelasin
    b.el(f'<div class="p4k" style="margin-bottom:12px">KAMU MINTA</div><div class="p4bub"><span id="g4dq"></span></div>',
         RX + 20, 432, 540, cls='', t=tJel - 0.3, o={'y': 20, 'blur': 8})
    b.type('#g4dq', tJel - 0.25, 'Jelasin ini ke saya.', 30)
    # buku panduan resmi
    b.glass(RX, 600, 560, None,
            card_row('book', 'DOKUMENTASI', 'Buku panduan resmi dari pembuat Claude Code', tid='g4dbt', hs=29),
            t=tDok2 - 0.12, cls='solid pad', o=SIDE_R, i='g4db')
    b.lit('#g4dbt', tPand - 0.05)
    b.lit('#g4db', tPemb - 0.05)
    b.sfx(tPand - 0.05, 'pop.mp3', -8)
    done(b)


# ═══════════════════════════ T11 a4-pasangin (muka) ═══════════════════════════
def a4_pasangin():
    bid = 'a4-pasangin'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    setup(f)
    tTrik, tBerg, tTapi, tBelum, tNgerti = at('ada trik', 463.5), at('berguna', 465), at('tapi kamu', 466), at('belum ngerti', 466.5), at('ngerti', 466.9)
    tMinta, tClaude, tMas, tBuat = at('minta aja', 467), at('cloud yang', 467.8), at('masangin', 468), at('buat kamu', 468.9)
    f.shade(SHADE_L, t=t0 + 0.05)
    f.kw([('Ada', 0), ('trik', 0), ('yang', 0), ('berguna,', 1), ('tapi', 0), ('belum', 0), ('ngerti?', 0)], 64, 300,
         [tTrik - 0.15, tTrik, tBerg - 0.3, tBerg - 0.1, tTapi - 0.1, tBelum - 0.1, tNgerti], w=500, size=60)
    f.shade(SHADE_R, t=tMinta - 0.3)
    f.glass(1410, 330, 460, None,
            f'<div class="row" style="gap:18px;align-items:center">{claude(64, 12)}<div class="p4k">MINTA AJA</div></div>'
            f'<div class="h" id="a4ph" style="margin-top:18px;font-size:34px;line-height:1.22">Claude yang <span class="hlw" id="a4phl"><i></i><b>masangin</b></span> buat kamu</div>',
            t=tMinta - 0.15, cls='dark pad', o=FACE_R, i='a4pc')
    f.js(f"HLW('#a4phl', {f.L(tMas)});")
    f.lit('#a4pc', tMas)
    f.build()


# ═══════════════════════════ T12 g4-95 — kalimat di akhir prompt ═══════════════════════════
def g4_95():
    bid = 'g4-95'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tTaruh, tAkhir, tPrompt, tBegini = at('taruh', 472.5), at('akhir', 473), at('semua prom', 473.5), at('begini', 474.7)
    tTanya, tKamu, t95, tYakin, tDan, tMaks = at('tanya gua', 475), at('sampai kamu', 476.3), at('95%', 477), at('yakin', 478), at('dan paham', 478.8), at('maksudkan', 480.5)
    b.head('Taruh di [akhir] semua prompt', t0 + 0.1, eyebrow='Satu kalimat', y=52, size=56, t_title=tTaruh - 0.1, hl=tAkhir - 0.05)
    b.css.append('.g495p{width:1400px}.g495p .dm{color:rgba(255,255,255,.38)}.g495p .ln{display:block;margin-top:16px;font:700 42px/1.4 Inter;color:#fff}'
                 '.g495p .n{color:#FF991C}')
    b.el('<span class="pr">&gt;</span> <span class="dm">Bikinin landing page buat produk baru saya. …</span>'
         '<span class="ln"><span id="g495a"></span><span class="n" id="g495b"></span><span id="g495c"></span><span class="cur" id="g495cur"></span></span>',
         260, 240, cls='prompt g495p', t=tPrompt - 0.2, o={'y': 30, 'blur': 10})
    b.ilus('CONTOH PROMPT', t=tPrompt)
    b.type('#g495a', tTanya - 0.05, 'Tanya saya terus sampai kamu ', 22)
    b.type('#g495b', t95 - 0.1, '95% yakin ', 14)
    b.type('#g495c', tDan - 0.05, 'dan paham konteks yang saya maksud.', 19)
    b.js(f"tl.set('#g495cur', {{autoAlpha:0}}, 0); tl.set('#g495cur', {{autoAlpha:1}}, F({b.L(tBegini)}));"
         f"tl.to('#g495cur', {{autoAlpha:0, duration:.01, repeat:{int((t1 - tBegini) / 0.45)}, yoyo:true, repeatDelay:.44}}, F({b.L(tBegini + 0.45)}));")
    # meteran yakin 0 → 95%
    b.glass(480, 600, 960, None,
            '<div class="row" style="justify-content:space-between;align-items:flex-end"><div class="p4k">CLAUDE YAKIN PAHAM MAKSUD KAMU</div>'
            '<div style="font:700 72px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt" id="g495n">0%</span></div></div>'
            '<div class="p4bar" style="margin-top:20px"><i id="g495f"></i></div>'
            '<div class="row p4mut" style="justify-content:space-between;margin-top:12px;font:400 20px Mono"><span>0%</span><span>100%</span></div>',
            t=t95 - 0.35, cls='solid pad', o={'ry': 0, 'rx': 14, 'z': -220, 'y': 40}, i='g495m')
    b.js(f"tl.set('#g495f', {{scaleX:0}}, 0); BARTO('#g495f', {b.L(t95 - 0.05)}, .95, 1.0, 'power2.out');")
    b.count('#g495n', t95 - 0.05, 0, 95, 1.0, 'pct')
    b.lit('#g495m', tYakin - 0.05)
    b.sfx(t95, 'impact-bass.mp3', -9)
    done(b)


# ═══════════════════════════ T12 a4-nemuin (muka) ═══════════════════════════
def a4_nemuin():
    bid = 'a4-nemuin'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    setup(f)
    tNem, tBag, tBelum, tPik = at('nemuin', 482.5), at('bagian', 483), at('belum kamu', 483.8), at('pikirkan', 484.3)
    tSeb, tDia, tMul, tBik, tApa = at('sebelum', 485), at('dia memulai', 485.6), at('memulai', 486), at('bikin apapun', 486.3), at('apapun', 486.7)
    f.shade(SHADE_R, t=t0 + 0.05)
    qs = ''.join(f'<span class="tile" id="a4nq{k}" style="width:66px;height:66px;border-radius:18px">{icon("question", 32)}</span>' for k in range(3))
    f.glass(1410, 300, 460, None,
            f'<div class="row" style="gap:18px;align-items:center">{claude(64, 12)}<div class="p4k">CLAUDE NEMUIN</div></div>'
            f'<div class="h" style="margin-top:18px;font-size:33px;line-height:1.22">Bagian yang <span class="hlw" id="a4nhl"><i></i><b>belum kamu pikirin</b></span></div>'
            f'<div class="row" style="gap:14px;margin-top:22px">{qs}</div>',
            t=tNem - 0.2, cls='dark pad', o=FACE_R, i='a4nc')
    f.js(f"HLW('#a4nhl', {f.L(tBelum)});"
         f"POP('#a4nq0,#a4nq1,#a4nq2', {f.L(tBag)}, {{from:.5, st:.22}});"
         f"ON('#a4nq0,#a4nq1,#a4nq2', {f.L(tPik)});")
    f.shade(SHADE_L, t=tSeb - 0.3)
    f.kw([('Sebelum', 0), ('dia', 0), ('mulai', 0), ('bikin', 1), ('apa pun.', 1)], 64, 360,
         [tSeb - 0.1, tDia - 0.1, tMul - 0.1, tBik - 0.1, tApa - 0.1], w=500, size=64)
    custom_out(f, lead=0.2)
    f.build()


# ═══════════════════════════ T12 w4-grill — plate github mattpocock/skills ═══════════════════════════
def w4_grill():
    bid = 'w4-grill'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tGede, tSkill, tNama, tGrill = at('lebih gede', 487.9), at('ada skill', 488.5), at('namanya Grill', 489), at('Grill Me', 489.5)
    tNanya, tSatu, tSamp, tJelas = at('nanya kamu', 490.8), at('satu persatu', 491.8), at('sampai semuanya', 492.5), at('jelas', 493.8)
    tAda, tVersi, tNyim, tKep, tFile, tNama2 = at('Ada juga', 494.3), at('versi yang', 494.9), at('nyimpen', 495.4), at('keputusan', 495.9), at('file catatan', 496.8), at('namanya adalah', 497.5)
    h1 = b.head('Skill [Grill Me]', t0 + 0.1, eyebrow='Buat project yang lebih gede', y=52, size=58, t_title=tNama - 0.1, hl=tGrill)
    b.out('#' + h1, tAda - 0.1)
    b.head('Skill [Grill With Docs]', tAda + 0.1, eyebrow='Ada juga versi yang nyimpen keputusan', y=52, size=58, t_title=tVersi, hl=tNama2)
    # plate 1: /grill-me + "ask you detailed questions"
    w = b.window('p4-grill', 140, 230, 980, 600, tSkill - 0.2, url='github.com/mattpocock/skills', ry=9, rx=3, view=(560, 345, 1.18))
    w.focus(tGrill - 0.4, '/grill-me - for non-code uses', z=1.9, dx=160, d=0.7)
    w.mark(tGrill - 0.05, '/grill-me - for non-code uses')
    w.focus(tNanya - 0.45, "getting the agent to ask you detailed questions about what you're building", z=1.75, dx=-60, d=0.7)
    w.mark(tNanya - 0.1, "getting the agent to ask you detailed questions about what you're building")
    w.focus(tVersi - 0.4, '/grill-with-docs - same as /grill-me, but adds more goodies (see below)', z=1.8, dx=0, d=0.6)
    w.mark(tVersi - 0.05, '/grill-with-docs - same as /grill-me, but adds more goodies (see below)', idx=[0, 1, 2])
    w.out(tNyim - 0.15)
    # plate 2: grill-with-docs nyatet keputusan (ADR)
    w2 = b.window('p4-grill2', 140, 230, 980, 600, tNyim - 0.05, url='github.com/mattpocock/skills', ry=9, rx=3, view=(560, 330, 1.25))
    w2.focus(tNyim + 0.5, "document hard-to-explain decisions in ADR's", z=1.75, dx=150, dy=-12, d=0.7)
    w2.mark(tKep - 0.05, "document hard-to-explain decisions in ADR's")
    w2.mark(tNama2, 'This is built into /grill-with-docs.', idx=[0, 1])
    b.srcpill('github.com/mattpocock/skills', 170, 872, tSkill + 0.3)
    # kanan: kartu Grill Me → kartu Grill With Docs
    RX = 1200
    dots = ''.join(f'<span class="p4dot" id="g4gd{k}">{k + 1}</span>' for k in range(4))
    b.glass(RX, 250, 610, None,
            card_row('question', 'GRILL ME', 'Nanya kamu satu per satu', ic_cls='on', hs=32) +
            f'<div class="row" style="gap:12px;margin-top:24px;padding-left:92px">{dots}'
            f'<span class="chk" id="g4gck" style="width:46px;height:46px;border-radius:14px;margin-left:6px">{icon("check", 28, 2.6)}</span></div>'
            f'<div class="p p4mut" id="g4gs" style="margin-top:16px;padding-left:92px;font-size:24px">sampai semua detailnya jelas</div>',
            t=tNanya - 0.2, cls='solid pad', o=SIDE_R, i='g4g1', out=tAda - 0.1)
    b.js(f"tl.set('#g4gs,#g4gck', {{autoAlpha:0}}, 0); IN('#g4gs', {b.L(tSamp - 0.1)}, {{y:12}}); POP('#g4gck', {b.L(tJelas - 0.1)});")
    for k in range(4):
        b.lit(f'#g4gd{k}', tSatu - 0.1 + k * 0.32)
    b.glass(RX, 300, 610, None,
            card_row('file', 'GRILL WITH DOCS', 'Nyimpen keputusan kamu ke file catatan', tid='g4g2t', hs=31),
            t=tNyim - 0.1, cls='solid pad', o=SIDE_R, i='g4g2')
    b.lit('#g4g2t', tFile - 0.05)
    b.lit('#g4g2', tFile - 0.05)
    b.sfx(tFile - 0.05, 'pop.mp3', -8)
    custom_out(b, lead=0.2)
    done(b)


# ═══════════════════════════ T13 g4-rencana — beberapa rencana ═══════════════════════════
def g4_rencana():
    bid = 'g4-rencana'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tSatu, tAwal, tTerus, tLain, tSudut, tBeda = at('satu rencana', 503.5), at('awal', 504.2), at('Terus bikin', 504.5), at('rencana lain', 505.3), at('sudut pandang', 506), at('berbeda', 506.9)
    tTanya, tMana, tPaling, tBerh, tKen = at('tanya dia', 508.3), at('rencana mana', 509), at('paling mungkin', 510), at('berhasil', 510.4), at('kenapa', 511.3)
    tKamu, tTiap, tOrang = at('Kamu juga bisa', 511.7), at('tiap rencana', 513), at('orang tertentu', 515)
    tPem, tPel, tInv = at('pemilik bisnis', 516.3), at('pelanggan', 517.2), at('ataupun investor', 517.8)
    # fase 1: tiga rencana
    h1 = b.head('Bikin [beberapa rencana]', t0 + 0.1, eyebrow='Suruh Claude', y=52, size=56, t_title=tSatu - 0.1, hl=tLain)
    b.out('#' + h1, tTanya - 0.1)
    h2 = b.head('Mana yang [paling mungkin berhasil]?', tTanya, y=70, size=56, t_title=tMana - 0.1, hl=tPaling)
    b.out('#' + h2, tKamu - 0.15)
    sid = b.numcards([dict(icon='list', label='Rencana awal', sub='versi pertama', t=tAwal - 0.1, t_in=tSatu - 0.2, dim=tPaling, back='1'),
                      dict(icon='compass', label='Rencana lain', sub='sudut pandang beda', t=tLain - 0.1, t_in=tTerus, on=tPaling, back='2'),
                      dict(icon='map', label='Rencana lain', sub='sudut pandang beda', t=tBeda - 0.1, t_in=tSudut - 0.3, dim=tPaling, back='3')],
                     cy=560, w=360, h=420, gap=50, flip=True, label_size=30)
    b.chip('Dan kenapa?', 815, 800, t=tKen - 0.15, ic='question', cls='on', out=tKamu - 0.15)
    b.js(f"OUT('[id^={sid}f]', {b.L(tKamu - 0.15)}, {{y:-20}});")
    # fase 2: tiap rencana ambil sudut pandang orang tertentu
    b.head('Tiap rencana, [sudut pandang] orang tertentu', tKamu, y=70, size=52, t_title=tTiap - 0.1, hl=tOrang - 0.3)
    who = [('flag', 'Pemilik bisnis', tPem), ('user', 'Pelanggan', tPel), ('graph', 'Investor', tInv)]
    b.css.append('.g4r-c{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px}'
                 '.g4r-ph{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px}'
                 '.g4r-ph .tile{border-style:dashed;opacity:.6}')
    CW, GAP = 400, 60
    x0 = 960 - (3 * CW + 2 * GAP) / 2
    for k, (ic, lab, tt) in enumerate(who):
        x = x0 + k * (CW + GAP)
        b.glass(x, 330, CW, 400,
                f'<div class="abs" style="left:28px;top:22px;font:700 54px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{k + 1}</span></div>'
                f'<div class="g4r-ph" id="g4rp{k}"><span class="tile" style="width:128px;height:128px;border-radius:34px">{icon("question", 60)}</span>'
                f'<div class="p p4mut" style="font-size:25px">sudut pandang…</div></div>'
                f'<div class="g4r-ph" id="g4rr{k}"><span class="tile on" style="width:128px;height:128px;border-radius:34px">{icon(ic, 60)}</span>'
                f'<div style="font:600 32px Unbounded;letter-spacing:-.025em">{lab}</div></div>',
                t=tTiap - 0.1 + k * 0.15, cls='solid', o={'ry': -16 + 16 * k, 'rx': 8, 'z': -220, 'y': 60}, i=f'g4rc{k}')
        b.js(f"tl.set('#g4rr{k}', {{autoAlpha:0}}, 0); OUT('#g4rp{k}', {b.L(tt - 0.12)}, {{y:-14, d:.2}});"
             f"IN('#g4rr{k}', {b.L(tt - 0.05)}, {{y:20, s:.85, blur:8, d:.32}});")
        b.lit(f'#g4rc{k}', tt - 0.05)
        b.sfx(tt - 0.05, 'pop.mp3', -9)
    custom_out(b, lead=0.2)
    done(b)


# ═══════════════════════════ T14 a4-ambisius (muka) ═══════════════════════════
def a4_ambisius():
    bid = 'a4-ambisius'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    setup(f)
    tMinta, tCl, tKerja, tLebih, tAmb = at('minta cloud kerja', 522.5), at('cloud kerja', 523), at('kerja lebih', 523.3), at('lebih ambisius', 523.7), at('ambisius', 524)
    tSoal, tVersi, tSed, tPent, tJalan = at('Soalnya', 524.5), at('versi paling', 526), at('sederhana', 526.7), at('Yang penting', 527.3), at('jalan', 528.3)
    f.shade(SHADE_L, t=t0 + 0.05)
    f.el('<i></i>BE AMBITIOUS, ARTINYA', 64, 250, cls='eyb', t=t0 + 0.15, o={'y': 14})
    f.kw([('Minta', 0), ('Claude', 0), ('kerja', 0), ('lebih', 0), ('ambisius', 1)], 64, 320,
         [tMinta - 0.1, tCl - 0.1, tKerja - 0.1, tLebih - 0.1, tAmb - 0.1], w=500, size=66)
    f.shade(SHADE_R, t=tSoal - 0.3)
    f.glass(1410, 330, 460, None,
            f'<div class="row" style="gap:18px;align-items:center">{claude(60, 11)}<div class="p4k">SOALNYA CLAUDE CENDERUNG</div></div>'
            f'<div class="h" style="margin-top:18px;font-size:33px;line-height:1.22">Bikin versi <span class="hlw" id="a4ahl"><i></i><b>paling sederhana</b></span></div>'
            f'<div class="row" id="a4aj" style="gap:14px;margin-top:20px"><span class="chk">{icon("check", 22, 2.6)}</span>'
            f'<span style="font:400 26px Inter;color:rgba(255,255,255,.75)">yang penting jalan</span></div>',
            t=tSoal - 0.1, cls='dark pad', o=FACE_R, i='a4ac')
    f.js(f"HLW('#a4ahl', {f.L(tSed - 0.1)}); tl.set('#a4aj', {{autoAlpha:0}}, 0); IN('#a4aj', {f.L(tPent - 0.1)}, {{y:14}});")
    f.build()


# ═══════════════════════════ T14 g4-lengkap — halaman pengaturan minimal → lengkap ═══════════════════════════
def g4_lengkap():
    bid = 'g4-lengkap'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tNyuruh, tHal, tTamb, tBe, tJel, tLeng = at('nyuruh bikinin', 529.8), at('halaman pengaturan', 530.6), at('Tambahin', 531.8), at('be ambitious', 532.8), at('Terus jalanin', 534), at('lengkapnya', 535)
    tMis, tKos, tPesan, tErr, tTombol, tSimpan, tNyimpan = (at('Misalnya,', 536.2), at('kosong', 538.2), at('pesan waktu', 538.8), at('error', 539.8),
                                                         at('tombol simpan', 540.3), at('simpan', 540.8), at('nyimpan', 541.7))
    b.head('Tambahin [be ambitious]', t0 + 0.1, eyebrow='Contoh: halaman pengaturan', y=52, size=56, t_title=tTamb - 0.1, hl=tBe)
    b.ilus('ILUSTRASI', t=tHal)
    # kiri: prompt + daftar hasil lengkap
    b.css.append('.g4l-p{width:760px}.g4l-p .am2{color:#FF991C;font-weight:700}'
                 '.g4l-r{display:flex;align-items:center;gap:16px;margin-top:18px;font:700 26px/1.3 Inter;color:#fff}')
    b.el('<span class="pr">&gt;</span> <span id="g4lp1"></span><span class="am2" id="g4lp2"></span>', 110, 220, cls='prompt g4l-p', t=tNyuruh - 0.2, o={'y': 30, 'blur': 10})
    b.type('#g4lp1', tHal - 0.3, 'Bikinin halaman pengaturan.', 26)
    b.type('#g4lp2', tBe - 0.1, ' Be ambitious.', 16)
    tTamp = at('tampilan', 536.8)
    rows = [('g4lr0', 'Tampilan waktu datanya masih kosong', tTamp - 0.1), ('g4lr1', 'Pesan waktu ada error', tPesan - 0.1),
            ('g4lr2', 'Tombol simpan yang beneran nyimpan', tTombol - 0.1)]
    b.css.append('.g4l-r{opacity:.28}.g4l-r .chk{background:rgba(255,255,255,.14);color:rgba(255,255,255,.5)}'
                 '.g4l-r.on{opacity:1}.g4l-r.on .chk{background:#FF991C;color:#0A0A0A}')
    inner = '<div class="p4k">JELASIN HASIL LENGKAPNYA</div>' + ''.join(
        f'<div class="g4l-r" id="{i}"><span class="chk">{icon("check", 22, 2.6)}</span>{tx}</div>' for i, tx, _ in rows)
    b.glass(110, 400, 760, None, inner, t=tJel - 0.15, cls='solid pad', o={'ry': 16, 'rx': 6, 'z': -220, 'y': 40}, i='g4ll')
    for i, _, tt in rows:
        b.lit(f'#{i}', tt)
        b.pulse(f'#{i}', tt, 1.04)
    # kanan: mockup halaman pengaturan
    b.css.append('.g4m{position:absolute;inset:0;padding:30px 34px}'
                 '.g4m .g4lb{font:400 18px Mono;letter-spacing:.08em;color:rgba(255,255,255,.5);margin-top:16px}'
                 '.g4m .g4fd{height:50px;border-radius:12px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.12);margin-top:8px}'
                 '.g4m .g4bt{display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 28px;border-radius:999px;'
                 'background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.18);font:700 24px Inter;color:#fff}'
                 '.g4m .g4bt.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 30px rgba(255,153,28,.5)}'
                 '.g4row{display:flex;align-items:center;margin-top:26px}'
                 '.g4tag{position:absolute;right:24px;top:62px;height:40px;padding:0 16px;border-radius:999px;display:flex;align-items:center;'
                 'font:700 15px Inter;letter-spacing:.14em;z-index:5}'
                 '.g4emp{position:absolute;left:34px;right:34px;top:128px;height:250px;border-radius:18px;border:2px dashed rgba(255,255,255,.24);'
                 'background:rgba(13,13,14,.97);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;font:700 26px Inter;z-index:3}'
                 '.g4emp .p4mut{font:400 21px Inter}'
                 '.g4err{position:absolute;left:34px;right:34px;top:84px;height:64px;border-radius:14px;display:flex;align-items:center;gap:14px;padding:0 18px;'
                 'background:rgba(60,14,10,.96);border:1.5px solid rgba(255,90,78,.75);font:700 23px Inter;color:#FFB4AC;z-index:4}'
                 '.g4ok{display:inline-flex;align-items:center;gap:10px;margin-left:18px;font:700 23px Inter;color:#FF991C}')
    mock = ('<div class="g4m"><div style="font:600 30px Unbounded;letter-spacing:-.02em">Pengaturan</div>'
            '<div class="g4lb">NAMA TOKO</div><div class="g4fd"></div><div class="g4lb">EMAIL NOTIFIKASI</div><div class="g4fd"></div>'
            '<div class="g4lb">ZONA WAKTU</div><div class="g4fd"></div>'
            f'<div class="g4row"><span class="g4bt" id="g4mb">Simpan</span><span class="g4ok" id="g4mok">{icon("check", 24, 2.6)}Tersimpan</span></div></div>'
            f'<div class="g4emp" id="g4me"><span class="tile" style="width:72px;height:72px;border-radius:20px">{icon("box", 36)}</span>Belum ada data'
            f'<span class="p4mut">Tambahin data pertamamu di sini</span></div>'
            f'<div class="g4err" id="g4mr">{icon("alert", 26, 2.2)}Gagal nyimpan. Coba lagi.</div>')
    b.raw('<div class="abs p3" style="left:1000px;top:200px;width:800px;height:600px;transform:rotateY(-10deg) rotateX(4deg)">'
          '<div class="wwin x" id="g4lw" style="inset:0"><div class="wtb"><i></i><i></i><i></i><div class="url">aplikasi-kamu / pengaturan</div></div>'
          f'<div class="wbody">{mock}</div>'
          '<div class="g4tag x" id="g4t1" style="background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.2);color:rgba(255,255,255,.7)">VERSI MINIMAL</div>'
          '<div class="g4tag x" id="g4t2" style="background:#FF991C;color:#0A0A0A">VERSI LENGKAP</div>'
          '<div class="glare"></div></div></div>')
    b.js(f"IN3('#g4lw', {b.L(tHal - 0.2)}, {{ry:-30, rx:10, z:-320, y:60, d:.75}});"
         f"tl.set('#g4t2,#g4me,#g4mr,#g4mok', {{autoAlpha:0}}, 0); FADE('#g4t1', {b.L(tHal + 0.3)});"
         f"OUT('#g4t1', {b.L(tBe - 0.05)}, {{y:0, d:.2}}); POP('#g4t2', {b.L(tBe + 0.1)}, {{from:.6}});"
         f"IN('#g4me', {b.L(tTamp - 0.1)}, {{y:16, s:.92}}); OUT('#g4me', {b.L(tPesan - 0.2)}, {{y:0, d:.25}});"
         f"IN('#g4mr', {b.L(tPesan - 0.1)}, {{y:-16}}); OUT('#g4mr', {b.L(tTombol - 0.2)}, {{y:-10, d:.25}});"
         f"ON('#g4mb', {b.L(tSimpan - 0.05)}); PULSE('#g4mb', {b.L(tSimpan)}, 1.08); IN('#g4mok', {b.L(tNyimpan - 0.1)}, {{x:-14, y:0}});")
    b.sfx(tBe, 'pop.mp3', -8)
    b.sfx(tNyimpan - 0.1, 'click-soft.mp3', -7)
    done(b)


# ═══════════════════════════ T14 a4-serahin (muka) ═══════════════════════════
def a4_serahin():
    bid = 'a4-serahin'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    setup(f)
    tBukan, tCara, tNgom = at('bukan cuma', 543.2), at('cara ngomong', 544.2), at('ngomong', 544.4)
    tSoal, tKerj, tYang, tSer, tAI = at('soal kerjaan', 545.4), at('kerjaan apa', 545.8), at('yang kamu serahkan', 546.7), at('serahkan', 547), at('ke AI Mulai', 547.4)
    tMulai, tNyer, tBanyak, tKeAI = at('Mulai biasain', 548), at('nyerahin', 548.9), at('lebih banyak', 549.4), at('ke AI asal', 550.4)
    tAsal, tHasil, tBagus = at('asal kamu', 551.3), at('hasil yang bagus', 552.5), at('bagus', 553.1)
    f.shade(SHADE_L, t=t0 + 0.05)
    k1 = f.kw([('Bukan', 0), ('cuma', 0), ('soal', 0), ('cara', 0), ('ngomong', 0)], 64, 330,
              [tBukan - 0.1, tBukan + 0.15, tCara - 0.3, tCara - 0.1, tNgom - 0.05], w=500, size=58, out=tSoal - 0.35)
    f.js(f"tl.to('#{k1}', {{opacity:.4, duration:.3}}, F({f.L(tNgom + 0.35)}));")
    f.el('<i></i>TAPI SOAL', 64, 262, cls='eyb', t=tSoal - 0.15, o={'y': 14})
    f.kw([('Kerjaan', 0), ('apa', 0), ('aja', 0), ('yang', 0), ('kamu', 0), ('serahin', 1), ('ke', 1), ('AI', 1)], 64, 330,
         [tKerj - 0.1, tKerj + 0.3, tKerj + 0.5, tYang - 0.1, tYang + 0.1, tSer - 0.1, tAI - 0.1, tAI + 0.05], w=500, size=58)
    f.shade(SHADE_R, t=tMulai - 0.3)
    f.glass(1410, 300, 460, None,
            f'{card_row("hand", "MULAI BIASAIN", "Serahin lebih banyak kerjaan ke AI", tid="a4st", hs=29)}'
            f'<div id="a4sa" style="margin-top:22px;padding-top:20px;border-top:1.5px solid rgba(255,255,255,.1);font:400 26px/1.4 Inter;color:rgba(255,255,255,.78)">'
            f'Asal kamu jelasin <span class="hlw" id="a4shl"><i></i><b>hasil yang bagus</b></span> itu kayak apa.</div>',
            t=tMulai - 0.1, cls='dark pad', o=FACE_R, i='a4sc')
    f.lit('#a4st', tBanyak - 0.05)
    f.js(f"tl.set('#a4sa', {{autoAlpha:0}}, 0); IN('#a4sa', {f.L(tAsal - 0.1)}, {{y:14}}); HLW('#a4shl', {f.L(tHasil)});")
    f.lit('#a4sc', tBagus)
    f.build()


# ═══════════════════════════ T15 w4-owner — kalimat owner/maintainer (plate panduan Fable 5.2) ═══════════════════════════
def w4_owner():
    bid = 'w4-owner'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tKal, tYou, tOwner, tMaint, tCode, tAnd, tUp = (at('Kalimatnya itu', 558), at('You are', 559), at('owner', 559.8), at('maintainer', 561),
                                                     at('code base', 562), at('And its', 563), at('up to you', 564.5))
    tArti, tPem, tPen, tJangka, tDan, tDes, tNent = (at('Artinya,', 565.3), at('pemilik', 566), at('penanggung', 566.8), at('jangka panjang', 567.4),
                                                    at('Dan desainnya', 569.2), at('desainnya', 569.5), at('nentuin', 570.5))
    b.head('Kalimat dari [panduan prompt resmi]', t0 + 0.1, eyebrow='Anthropic · panduan prompting Fable 5.2', y=46, size=50, t_title=t0 + 0.2, hl=tKal)
    w = b.window('p4-fable', 330, 196, 1260, 650, t0 + 0.15, url='platform.claude.com/docs/…/prompting-claude-fable-5-2', ry=-4, rx=3,
                 view=(640, 330, 1.0))
    # baca kalimatnya: punch-in, stabilo nyapu sinkron sama bacaan (baris 1: You … up to · baris 2: you.)
    w.focus(tYou - 0.5, 'You are the owner and long-term maintainer of this codebase, and its design is up to you.', z=1.55, d=0.8)
    mark_xy(w, [tYou - 0.05, tUp + 0.25], [(313, 322.6, 663, 16), (313, 341.6, 31.2, 16)], d=[tUp + 0.2 - tYou, 0.3])
    b.srcpill('platform.claude.com · panduan prompting Fable 5.2', 360, 880, t0 + 0.6)
    # terjemahan: jendela geser kiri, kartu kanan
    wmove(b, w, tArti - 0.25, x=-310, y=20, s=0.7, d=0.8)
    w.cam(tArti - 0.25, 600, 400, 1.2, d=0.8)
    b.js(f"tl.to('.srcp', {{x:-200, y:-40, duration:.8, ease:'power3.inOut'}}, F({b.L(tArti - 0.25)}));")
    b.glass(1180, 300, 650, None,
            '<div class="p4k">ARTINYA</div>'
            f'<div id="g4o1" style="margin-top:18px;font:700 33px/1.35 Inter;color:#fff">Kamu <span class="hlw" id="g4ohl"><i></i><b>pemilik</b></span> dan penanggung jawab jangka panjang kode ini,</div>'
            f'<div id="g4o2" style="margin-top:14px;font:700 33px/1.35 Inter;color:#fff">dan desainnya kamu yang nentuin.</div>',
            t=tArti - 0.1, cls='solid pad', o=SIDE_R, i='g4oc')
    b.js(f"tl.set('#g4o1,#g4o2', {{autoAlpha:0}}, 0); IN('#g4o1', {b.L(tPem - 0.25)}, {{y:14}}); HLW('#g4ohl', {b.L(tPem)});"
         f"IN('#g4o2', {b.L(tDan - 0.1)}, {{y:14}});")
    b.lit('#g4oc', tNent - 0.1)
    done(b)


# ═══════════════════════════ T15 w4-75 — uji coba Anthropic: <10% → ±75%, token +70–80% ═══════════════════════════
def w4_75():
    bid = 'w4-75'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    setup(b)
    tUji, tFable, tRajin, tDobel = at('Di uji', 571.2), at('Fable', 573.4), at('rajin', 574.4), at('double', 576)
    tTadi, tBawah, t10, tNaik, t75 = at('Tadinya', 576.3), at('bawah', 577.3), at('10%', 577.6), at('naik jadi', 579), at('75%', 580.4)
    tTapi, tToken, tNaik2, t70 = at('Tapi token', 581.5), at('token yang', 581.8), at('naik sekitar', 582.7), at('70-80%', 583.5)
    tDia, tUbah, tMinta = at('Dan dia bisa', 585.5), at('ngubah', 586.3), at('minta.', 587.8)
    b.head('Fable jauh lebih rajin [rapiin kode dobel]', t0 + 0.1, eyebrow='Uji coba Anthropic', y=46, size=50, t_title=tFable - 0.3, hl=tRajin)
    w = b.window('p4-fable', 100, 200, 960, 640, t0 + 0.2, url='platform.claude.com/docs/…/prompting-claude-fable-5-2', ry=9, rx=3,
                 view=(620, 420, 1.3))
    w.mark(t10 - 0.1, 'in under 10 percent of runs without the sentence')
    w.mark(t75 - 0.3, 'in about 75 percent of runs with it')
    w.cam(tToken - 0.3, 620, 470, 1.3, d=0.7)
    w.mark(t70 - 0.4, 'output tokens rose by about 70 to 80 percent')
    w.mark(tUbah - 0.1, 'the model made changes nobody had asked for')
    b.srcpill('platform.claude.com · panduan prompting Fable 5.2', 130, 884, t0 + 0.7)
    RX, RW = 1130, 690
    # banding: tanpa kalimat vs pakai kalimat
    b.glass(RX, 210, RW, None,
            '<div class="p4k">GABUNGIN KODE DOBEL · PER PERCOBAAN</div>'
            '<div class="row" style="justify-content:space-between;margin-top:22px;font:700 25px Inter"><span class="p4mut">Tanpa kalimat</span>'
            '<span id="g475a" style="font:700 34px Unbounded;color:rgba(255,255,255,.85)">&lt; 10%</span></div>'
            '<div class="p4bar" style="margin-top:10px"><i class="gry" id="g475fa"></i></div>'
            '<div class="row" style="justify-content:space-between;margin-top:26px;font:700 25px Inter"><span>Pakai kalimat</span>'
            '<span style="font:700 52px/1 Unbounded;letter-spacing:-.04em"><span id="g475v"><span class="goldtxt">±</span><span class="goldtxt" id="g475n">0%</span></span></span></div>'
            '<div class="p4bar" style="margin-top:10px"><i id="g475fb"></i></div>',
            t=tTadi - 0.2, cls='solid pad', o=SIDE_R, i='g475c')
    b.js(f"tl.set('#g475fa,#g475fb', {{scaleX:0}}, 0); tl.set('#g475a,#g475v', {{autoAlpha:0}}, 0);"
         f"BARTO('#g475fa', {b.L(t10 - 0.1)}, .09, .6); FADE('#g475a', {b.L(t10 - 0.05)}, .25);"
         f"BARTO('#g475fb', {b.L(t75 - 0.5)}, .75, 1.0, 'power2.out'); FADE('#g475v', {b.L(t75 - 0.5)}, .2);")
    b.count('#g475n', t75 - 0.5, 0, 75, 1.0, 'pct')
    b.lit('#g475c', t75 + 0.1)
    b.sfx(t75 - 0.1, 'impact-bass.mp3', -9)
    # tapi: token output naik + bisa ngubah yang gak diminta
    b.glass(RX, 560, RW, None,
            card_row('zap', 'TAPI TOKEN OUTPUT NAIK', '<span style="font:700 46px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt">±70–80%</span></span>', hs=46),
            t=tToken - 0.15, cls='solid pad', o=SIDE_R, i='g475t')
    b.unlit('#g475c', tToken - 0.15)
    b.chip('Bisa ngubah hal yang gak kamu minta', RX, 760, t=tUbah - 0.25, ic='alert', cls='bad')
    custom_out(b, lead=0.24)
    done(b)


# ═══════════════════════════ T15 a4-milik (muka) ═══════════════════════════
def a4_milik():
    bid = 'a4-milik'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    setup(f)
    tJangan, tPerb, tKecil = at('jangan pakai', 589), at('perbaikan', 590.4), at('kecil.', 590.9)
    tInti, tAI, tMer, tKerj, tItu, tMil, tSen = (at('Intinya', 591.6), at('bikin AI', 592.9), at('merasa', 593.6), at('kerjaan itu', 594.1),
                                                 at('itu miliknya', 594.6), at('miliknya', 594.9), at('sendiri.', 595.4))
    f.shade(SHADE_R, t=t0 + 0.05)
    f.glass(1410, 340, 460, None,
            card_row('ban', 'JANGAN DIPAKAI', 'Buat perbaikan kecil', ic_cls='bad', hs=32, hid='a4mh'),
            t=tJangan - 0.15, cls='dark pad', o=FACE_R, i='a4mc')
    f.pulse('#a4mc', tKecil, 1.05)
    f.shade(SHADE_L, t=tInti - 0.3)
    f.el('<i></i>INTINYA', 64, 262, cls='eyb', t=tInti - 0.1, o={'y': 14})
    f.kw([('AI', 0), ('merasa', 0), ('kerjaan', 0), ('itu', 0), ('miliknya', 1), ('sendiri', 1)], 64, 330,
         [tAI, tMer - 0.1, tKerj - 0.1, tItu - 0.05, tMil - 0.1, tSen - 0.15], w=500, size=64)
    custom_out(f, lead=0.16, d=0.14)
    f.build()


ALL = [g4_docs, a4_pasangin, g4_95, a4_nemuin, w4_grill, g4_rencana, a4_ambisius, g4_lengkap, a4_serahin, w4_owner, w4_75, a4_milik]
