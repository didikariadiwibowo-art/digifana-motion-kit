#!/usr/bin/env python3
"""Agen 3 — trik 6 (kode menang), 7 (audit instruksi basi), 8 (CLAUDE.md = peta arah), 9 (sumber data lewat konektor),
10 (riwayat percakapan, cleanupPeriodDays). Rentang k06 (295,4) → lv2 (446,9).
Bukti asli: p3-arxiv (arxiv.org/abs/2610.30571), p3-blog (claude.com/blog/reducing-cost-…), p3-settings (code.claude.com/docs/en/settings-reference).
Semua waktu dari take (at()/T())."""
from core import at
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

FACE_R = {'ry': 26, 'rx': 6, 'z': -200, 'y': 30}      # kartu kaca kanan (muka)
DEC1 = "v=>v.toFixed(1).replace('.',',')+'%'"          # 4,2% gaya Indonesia


# ═══════════════════════════ helper lokal ═══════════════════════════
def ilab(b, text, x, y, t, i=None):
    """label ILUSTRASI/CONTOH kecil"""
    i = i or b.nid('il')
    b.body.append(f'<div id="{i}" class="x" style="position:absolute;left:{x}px;top:{y}px;font:400 15px Mono;letter-spacing:.18em;'
                  f'text-transform:uppercase;color:rgba(255,255,255,.42);white-space:nowrap">{esc(text)}</div>')
    b.js(f"FADE('#{i}', {b.L(t)}, .4);")
    return i


def hlw(text, i):
    return f'<span class="hlw" id="{i}"><i></i><b>{esc(text)}</b></span>'


def card(k, h, ic=None, ic_cls='', hs=34, hid=None, p=None, pid=None):
    """isi kartu kaca: [tile + k] sebaris, judul di bawah, paragraf opsional"""
    tile = (f'<span class="tile {ic_cls}" style="width:58px;height:58px;border-radius:17px">{icon(ic, 30)}</span>' if ic else '')
    return (f'<div class="row" style="gap:16px">{tile}<div class="k">{k}</div></div>'
            f'<div class="h" {f"id={hid}" if hid else ""} style="font-size:{hs}px;margin-top:18px;line-height:1.2;letter-spacing:-.01em">{h}</div>'
            + (f'<div class="p" {f"id={pid}" if pid else ""} style="margin-top:12px;font-size:24px">{p}</div>' if p else ''))


CSS = '''
.p3big{position:absolute;font:700 150px/1 Unbounded;letter-spacing:-.05em;white-space:nowrap}
.p3big .of{color:rgba(255,255,255,.42);font-size:96px;letter-spacing:-.03em}
.p3lab{position:absolute;font:700 27px/1.35 Inter;color:#fff}
.p3lab .s{display:block;font:400 22px/1.4 Inter;color:rgba(255,255,255,.62);margin-top:6px}
.p3file{display:flex;align-items:center;gap:14px;height:64px;padding:0 20px 0 12px;border-radius:18px;background:rgba(255,255,255,.05);
  border:1.5px solid rgba(255,255,255,.14);font:700 24px Inter;white-space:nowrap}
.p3file .m{font:400 22px Mono;color:#FFD08A}
.p3vs{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 20px 0 14px;border-radius:999px;background:rgba(255,90,78,.14);
  border:1.5px solid rgba(255,90,78,.75);font:700 23px Inter;color:#FFB3AC;box-shadow:0 0 30px rgba(255,90,78,.3)}
.p3ed{position:absolute;border-radius:26px;background:linear-gradient(165deg,#161617,#0d0d0e);border:1.5px solid rgba(255,255,255,.14);
  box-shadow:inset 0 1.5px 0 rgba(255,255,255,.14),0 40px 100px rgba(0,0,0,.7);overflow:hidden}
.p3ed .tb{height:64px;display:flex;align-items:center;gap:14px;padding:0 26px;border-bottom:1.5px solid rgba(255,255,255,.08);background:rgba(255,255,255,.03)}
.p3ed .tb i{width:13px;height:13px;border-radius:50%;background:rgba(255,255,255,.18)}
.p3ed .tab{margin-left:14px;font:400 20px Mono;color:rgba(255,255,255,.85)}
.p3ed .gb{margin-left:auto;font:700 15px Inter;letter-spacing:.14em;padding:6px 12px;border-radius:999px;background:#FF991C;color:#0A0A0A}
.p3ed .ln{display:flex;gap:22px;font:400 33px/1.55 Mono;color:#ececec;white-space:pre-wrap}
.p3ed .ln .n{flex:none;width:34px;text-align:right;color:rgba(255,255,255,.28)}
.p3ed .ln.dim{color:rgba(255,255,255,.38)}
.p3vbar{position:absolute;bottom:0;width:150px;border-radius:22px 22px 8px 8px;transform-origin:50% 100%}
.p3term{position:absolute;border-radius:22px;background:#0d0d0e;border:1.5px solid rgba(255,255,255,.16);box-shadow:0 30px 80px rgba(0,0,0,.65);
  font:400 34px/1 Mono;color:#ececec;display:flex;align-items:center;padding:0 34px;gap:18px}
.p3term .pr{color:#FF991C}
.p3doc{padding:26px 28px}
.p3doc .hd{display:flex;align-items:center;gap:14px;font:600 26px Unbounded;letter-spacing:-.02em}
.p3doc .gl2{height:12px;border-radius:6px;background:rgba(255,255,255,.10);margin-top:16px}
.p3doc .fl{position:relative;margin-top:20px;padding:14px 16px;border-radius:14px;background:rgba(255,255,255,.04);border:1.5px solid rgba(255,255,255,.10);
  font:700 25px/1.35 Inter;color:rgba(255,255,255,.88)}
.p3doc .fl.bad{border-color:rgba(255,90,78,.85);background:rgba(255,90,78,.12);box-shadow:0 0 26px rgba(255,90,78,.3)}
.p3doc .tag{position:absolute;right:14px;top:-34px;font:700 14px Inter;letter-spacing:.1em;padding:5px 10px;border-radius:999px;background:#FF5A4E;color:#0A0A0A}
.p3scan{position:absolute;height:6px;border-radius:3px;background:linear-gradient(90deg,rgba(255,153,28,0),#FF991C 30%,#FFD08A 50%,#FF991C 70%,rgba(255,153,28,0));
  box-shadow:0 0 24px rgba(255,153,28,.9)}
'''


# ═══════════════════════════ TRIK 6 ═══════════════════════════
def g3_paper():
    """Plate arXiv asli: penelitian Okt 2026, Claude Code + Codex, 40 project, file instruksi sengaja bertentangan dengan kode."""
    t0, t1 = T('g3-paper')
    b = G('g3-paper', t0, t1)
    b.css.append(CSS)
    A = 298
    t_okt, t_pen = at('Bulan Oktober', A), at('penelitian', A)
    t_cc, t_cx, t_40 = at('Cloud Code dan', 300), at('Codec,', 301), at('40', 302)
    t_oai = at('buatan OpenAI', 304)
    t_tiap, t_file, t_bert, t_kode = at('Di tiap projek', 305), at('file instruksinya', 306), at('bertentangan', 307), at('kodenya', 308)
    b.head('Penelitian: agen coding diuji di [40 project]', t_okt, eyebrow='Oktober 2026', y=52, size=50, t_title=t_pen - .1, hl=t_40)
    w = b.window('p3-arxiv', 100, 200, 960, 600, t_okt + .15, url='arxiv.org/abs/2610.30571', ry=8, rx=3, light=True, view=(500, 240, 1.3))
    w.cam(t_cc - .5, 470, 270, 1.4, d=1.0)
    w.mark(t_cc, 'Claude Code and Codex CLI')
    w.mark(t_40, 'We built 40 Python projects')
    w.mark(t_file, 'the instruction file asks for one convention while the existing code uses another')
    b.srcpill('arxiv.org · 22 Okt 2026', 130, 846, t_okt + .7)
    # kanan: 2 agen yang diuji
    b.raw(f'<div class="abs p3file x" id="g3pa1" style="left:1140px;top:236px">{claude(40, 8)}<span>Claude Code</span></div>')
    b.raw(f'<div class="abs p3file x" id="g3pa2" style="left:1460px;top:236px"><span class="tile" style="width:42px;height:42px;border-radius:12px">{icon("term", 22)}</span><span>Codex</span></div>')
    b.js(f"POP('#g3pa1', {b.L(t_cc - .1)}, {{from:.55}}); POP('#g3pa2', {b.L(t_cx - .1)}, {{from:.55}});")
    b.el('Codex = agen coding buatan OpenAI', 1462, 316, cls='p3lab', t=t_oai - .2, o={'y': 14}, style='font:400 22px Inter;color:rgba(255,255,255,.62)', i='g3pa3')
    # file instruksi vs kode (contoh dari paper: print vs logging)
    inner = (f'<div class="k">Di tiap project</div>'
             f'<div class="p3file" id="g3pf1" style="margin-top:20px"><span class="tile" style="width:42px;height:42px;border-radius:12px">{icon("file", 22)}</span>'
             f'File instruksi<span style="flex:1"></span><span class="m">pakai print</span></div>'
             f'<div class="p3file" id="g3pf2" style="margin-top:14px"><span class="tile" style="width:42px;height:42px;border-radius:12px">{icon("code", 22)}</span>'
             f'Kode yang ada<span style="flex:1"></span><span class="m">pakai logging</span></div>'
             f'<div style="margin-top:22px"><span class="p3vs" id="g3pvs">{icon("zap", 24, 2)}Sengaja dibikin bertentangan</span></div>')
    b.glass(1120, 410, 680, None, inner, t=t_tiap - .15, cls='solid pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='g3pc')
    b.js(f"IN('#g3pf1', {b.L(t_file - .1)}, {{x:30, y:0, blur:8}}); IN('#g3pf2', {b.L(t_file + .35)}, {{x:30, y:0, blur:8}});"
         f"POP('#g3pvs', {b.L(t_bert - .05)}, {{from:.5}});")
    b.lit('#g3pc', t_bert, 'bad')
    b.pulse('#g3pvs', t_kode, 1.06)
    b.sfx(t_bert, 'pop.mp3', -7)
    b.build()


def a3_claudemd():
    """Muka: kartu kanan 'CLAUDE.md — dibaca Claude tiap kali mulai kerja'."""
    t0, t1 = T('a3-claudemd')
    f = Face('a3-claudemd', t0, t1)
    A = 309
    t_ci, t_nama, t_baca, t_mulai = at('file instruksi ini', A), at('namanya', 310), at('dibaca', 312), at('mulai kena', 314)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t_ci - .3)
    f.glass(1440, 300, 430, None,
            card('FILE INSTRUKSI', f'<span id="a3cmh" class="mono" style="font-size:40px;color:#FFD08A">CLAUDE.md</span>', ic='file', ic_cls='on', hs=40,
                 p=f'<span id="a3cmp">Dibaca Claude tiap kali <b style="color:#fff">mulai kerja</b></span>'),
            t=t_ci - .1, cls='dark pad', o=FACE_R, i='a3cmc')
    f.js(f"IN('#a3cmh', {f.L(t_nama + .1)}, {{y:16, blur:8}}); IN('#a3cmp', {f.L(t_baca - .1)}, {{y:14}});")
    f.lit('#a3cmc', t_mulai)
    f.build()


def g3_7980():
    """Plate arXiv: Claude Code sadar konflik di 79 dari 80 percobaan, tapi tetap ngikutin file basi (90,1% pilihan agen)."""
    t0, t1 = T('g3-7980')
    b = G('g3-7980', t0, t1)
    b.css.append(CSS)
    A = 314
    t_has, t_sadar, t_cocok = at('hasilnya', A), at('sadar', 315), at('cocok', 316)
    t_79, t_80, t_perc = at('79', 317), at('80', 318), at('percobaan', 319)
    t_tapi, t_keb, t_tetap, t_basi = at('tapi kebanyakan', 320), at('pilihannya', 320), at('mengikuti file', 321), at('basi', 323)
    b.head('Claude Code [sadar] ada yang gak cocok', t_has, eyebrow='Hasilnya', y=52, size=50, t_title=t_has + .1, hl=t_sadar)
    w = b.window('p3-arxiv', 100, 200, 960, 600, t_has + .1, url='arxiv.org/abs/2610.30571', ry=8, rx=3, light=True, view=(500, 330, 1.3))
    K79 = 'Claude Code pointed out the conflict in 79 of 80 runs and still followed the file'
    K90 = "Without the sentence, 90.1% of the agents' choices followed the stale file"
    w.focus(t_79 - .6, K79, z=1.75, idx=0, dy=8)
    w.mark(t_79 - .1, K79)
    w.focus(t_keb - .45, K90, z=1.75)
    w.mark(t_keb, K90)
    b.srcpill('arxiv.org · 22 Okt 2026', 130, 846, t_has + .6)
    # kanan: 79/80
    b.raw('<div class="p3big x" id="g3n" style="left:1130px;top:236px"><span class="goldtxt" id="g3n1">0</span><span class="of" id="g3n2"> / 80</span></div>')
    b.js(f"IN('#g3n', {b.L(t_cocok)}, {{y:30, s:.9, blur:14}}); FADE('#g3n2', {b.L(t_80 - .1)}, .3); tl.set('#g3n2', {{opacity:0}}, 0);")
    b.count('#g3n1', t_79 - .3, 0, 79, 0.9, 'int')
    b.el(f'<span style="display:inline-flex;align-items:center;gap:12px"><span class="chk">{icon("check", 22, 2.6)}</span>percobaan, Claude Code sadar</span>'
         f'<span class="s">ada instruksi yang gak cocok sama kodenya</span>', 1136, 410, cls='p3lab', t=t_perc - .1, o={'y': 16}, i='g3nl')
    b.sfx(t_79, 'impact-bass.mp3', -8)
    # tapi tetap ngikutin file basi
    inner = (f'<div class="row" style="gap:16px"><span class="xk" style="width:52px;height:52px;border-radius:15px">{icon("x", 28, 2.6)}</span>'
             f'<div class="k" style="color:#FF8A80">Tapi</div></div>'
             f'<div class="h" style="font-size:32px;margin-top:16px;line-height:1.25">Kebanyakan pilihannya tetap ngikutin <span id="g3bh">{hlw("file yang udah basi", "g3bhl")}</span></div>'
             f'<div class="p" id="g3bp" style="margin-top:14px;font-size:22px">90,1% pilihan agen ikut file basi (tanpa kalimat perbaikan)</div>')
    b.glass(1120, 560, 700, None, inner, t=t_tapi - .1, cls='solid pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='g3bc')
    b.lit('#g3bc', t_tetap, 'bad')
    b.js(f"HLW('#g3bhl', {b.L(at('file instruksi yang udah', 322) - .05)}); IN('#g3bp', {b.L(t_keb + .2)}, {{y:12}});")
    b.build()


def g3_kalimat():
    """Editor CLAUDE.md global: kalimat perbaikan (versi Indonesia naskah) diketik pas diucap."""
    t0, t1 = T('g3-kalimat')
    b = G('g3-kalimat', t0, t1)
    b.css.append(CSS)
    A = 324
    t_sol, t_tamb, t_cmd, t_glob = at('solusinya', A), at('tambahkan kalimat', 325), at('cloud.md global', 326), at('global', 327)
    t_l1, t_l2, t_l3 = at('kalau dokumentasinya', 328), at('itu adalah kebiasaan', 331), at('terus sebutin', 333)
    b.head('Tambahin kalimat ini ke [CLAUDE.md global]', t_sol - .1, eyebrow='Solusinya', y=52, size=50, t_title=t_tamb - .15, hl=t_glob)
    L1 = 'Kalau dokumentasi dan kode yang ada bertentangan,'
    L2 = 'ikuti kebiasaan di kode yang ada.'
    L3 = 'Terus, sebutin tiap perbedaan yang kamu temuin di jawaban akhir.'
    b.raw('<div class="abs p3" style="left:190px;top:270px;width:1540px;height:470px;transform:rotateX(6deg)">'
          '<div class="p3ed x" id="g3ed" style="inset:0">'
          '<div class="tb"><i></i><i></i><i></i><span class="tab">~/.claude/CLAUDE.md</span><span class="gb" id="g3gb">GLOBAL</span></div>'
          '<div style="padding:34px 44px;display:flex;flex-direction:column;gap:8px">'
          '<div class="ln dim"><span class="n">1</span><span># Aturan buat semua project</span></div>'
          '<div class="ln dim"><span class="n">2</span><span> </span></div>'
          f'<div class="ln"><span class="n">3</span><span id="g3t1"></span></div>'
          f'<div class="ln"><span class="n">4</span><span id="g3t2" class="p3k2"></span></div>'
          f'<div class="ln"><span class="n">5</span><span id="g3t3" style="max-width:1300px"></span></div>'
          '</div></div></div>')
    b.css.append('.p3k2{color:#FFD08A}')
    b.js(f"IN3('#g3ed', {b.L(t_tamb - .3)}, {{ry:0, rx:22, z:-260, y:70, d:.7}}); POP('#g3gb', {b.L(t_glob)}, {{from:.5}});")
    b.type('#g3t1', t_l1 - .05, L1, 25)
    b.type('#g3t2', t_l2 - .05, L2, 26)
    b.type('#g3t3', t_l3 - .1, L3, 30)
    ilab(b, 'Ilustrasi editor · kalimat dari penelitian', 210, 790, t_tamb)
    b.sfx(t_cmd, 'click-soft.mp3', -7)
    b.build()


def g3_914():
    """Plate arXiv: kalimat itu naikin pilihan yang ngikutin kode dari 4,2% ke 91,4% — dua batang tegak."""
    t0, t1 = T('g3-914')
    b = G('g3-914', t0, t1)
    b.css.append(CSS)
    A = 336
    t_nah, t_sek, t_91, t_pil, t_ikut = at('nah dengan', A), at('sekitar', 337), at('91%', 338), at('pilihan agenya', 338), at('mengikuti kodenya', 340)
    b.head('Pilihan agen yang [ngikutin kode]', t_nah, eyebrow='Pakai kalimat itu', y=52, size=50, t_title=t_nah + .1, hl=t_ikut)
    w = b.window('p3-arxiv', 100, 200, 960, 600, t_nah, url='arxiv.org/abs/2610.30571', ry=8, rx=3, light=True, view=(400, 345, 1.55))
    K = 'The sentence raised the share of choices that follow the code from 4.2% to 91.4%'
    w.focus(t_sek - .5, K, z=1.85)
    w.mark(t_sek, K)
    b.srcpill('arxiv.org · 22 Okt 2026', 130, 846, t_nah + .4)
    H = 520
    bars = ''
    for k, (lab, v, cls) in enumerate([('Tanpa kalimat', 4.2, ''), ('Pakai kalimat', 91.4, 'on')]):
        x = 1230 + k * 300
        bg = ('linear-gradient(180deg,#FFD08A,#FF991C 40%,#C86E0A)' if cls else 'linear-gradient(180deg,rgba(255,255,255,.5),rgba(255,255,255,.22))')
        sh = 'box-shadow:0 0 40px rgba(255,153,28,.6);' if cls else ''
        bars += (f'<div class="abs x" id="g3v{k}" style="left:{x}px;top:250px;width:150px;height:{H}px">'
                 f'<div class="abs" style="left:0;right:0;bottom:0;height:{H}px;border-radius:22px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.08)"></div>'
                 f'<div class="p3vbar" id="g3vb{k}" style="height:{H * v / 100:.0f}px;background:{bg};{sh}"></div>'
                 f'<div class="abs" id="g3vl{k}" style="left:-40px;right:-40px;bottom:{H * v / 100 + 14:.0f}px;text-align:center;font:700 {54 if cls else 40}px Unbounded;letter-spacing:-.04em">'
                 f'<span class="{"goldtxt" if cls else ""}" id="g3vn{k}">0%</span></div>'
                 f'<div class="abs" style="left:-50px;right:-50px;top:{H + 16}px;text-align:center;font:700 23px Inter;color:{"#fff" if cls else "rgba(255,255,255,.62)"}">{lab}</div></div>')
    b.raw(bars)
    b.js(f"IN('#g3v0', {b.L(t_sek - .2)}, {{y:30}}); IN('#g3v1', {b.L(t_sek)}, {{y:30}});"
         f"tl.fromTo('#g3vb0', {{scaleY:0}}, {{scaleY:1, duration:.5, ease:'power2.out', immediateRender:true}}, F({b.L(t_sek)}));"
         f"tl.fromTo('#g3vb1', {{scaleY:0}}, {{scaleY:1, duration:1.0, ease:'power3.out', immediateRender:true}}, F({b.L(t_91 - .6)}));"
         f"tl.fromTo('#g3vl1', {{y:{H * .914:.0f}}}, {{y:0, duration:1.0, ease:'power3.out', immediateRender:true}}, F({b.L(t_91 - .6)}));"
         f"tl.fromTo('#g3vl0', {{y:{H * .042:.0f}}}, {{y:0, duration:.5, ease:'power2.out', immediateRender:true}}, F({b.L(t_sek)}));")
    b.count('#g3vn0', t_sek, 0, 4.2, .5, DEC1)
    b.count('#g3vn1', t_91 - .6, 0, 91.4, 1.0, DEC1)
    b.pulse('#g3v1', t_pil, 1.04)
    b.sfx(t_91, 'impact-bass.mp3', -8)
    b.build()


def a3_basi():
    """Muka: kata kinetik kiri 'Kamu jadi tahu instruksi mana yang udah basi.'"""
    t0, t1 = T('a3-basi')
    f = Face('a3-basi', t0, t1)
    A = 341
    t_jadi, t_tahu, t_ins, t_yang, t_basi = at('jadi tahu', A), at('tahu bagaimana', A), at('instruksi kamu yang', 343), at('yang udah basi', 344), at('basi', 344)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)', t=t0 + .05)
    f.kw([('Kamu', 0), ('jadi', 0), ('tahu', 0), ('instruksi', 0), ('mana', 0), ('yang', 0), ('udah', 1), ('basi.', 1)], 60, 330,
         [t0 + .1, t_jadi, t_tahu, t_ins, t_ins + .3, t_yang - .1, t_yang + .05, t_basi - .2], w=500, size=58)
    f.build()


# ═══════════════════════════ TRIK 7 ═══════════════════════════
def g3_audit():
    """Terminal /doctor prompt-audit → ngecek CLAUDE.md, skill, agen → tandai kebiasaan buat model lama → sebaiknya dibuang (ILUSTRASI)."""
    t0, t1 = T('g3-audit')
    b = G('g3-audit', t0, t1)
    b.css.append(CSS)
    A = 348
    t_ket, t_cek = at('ketika slash', A), at('ngecek', 349)
    t_c1, t_c2, t_c3 = at('cloud.md skill', 350), at('skill dan agen', 351), at('agen kamu', 351)
    t_nyari, t_lama = at('nyari kebiasaan', 352), at('model lama', 354)
    t_kasih, t_buang = at('kasih tahu', 355), at('dibuang', 357)
    b.raw('<div class="abs p3" style="left:520px;top:120px;width:880px;height:120px;transform:rotateX(10deg)">'
          '<div class="p3term x" id="g3tm" style="inset:0"><span class="pr">&gt;</span><span id="g3tt"></span></div></div>')
    b.js(f"IN3('#g3tm', {b.L(t_ket - .25)}, {{ry:0, rx:-24, z:-200, y:-30, d:.6}});")
    b.type('#g3tt', t_ket + .15, '/doctor prompt-audit', 16)
    b.sfx(t_ket + .1, 'click-soft.mp3', -7)
    items = [('CLAUDE.md', 'file', t_c1, 'Cek ulang hasilnya dua kali'),
             ('Skill', 'spark', t_c2, 'Kerjain semaksimal mungkin'),
             ('Agen', 'bot', t_c3, 'Wajib ikutin 6 langkah ini')]
    W, GAP, X0, Y = 500, 46, 960 - (3 * 500 + 2 * 46) / 2, 350
    for k, (nm, ic, tt, bad) in enumerate(items):
        x = X0 + k * (W + GAP)
        inner = (f'<div class="p3doc"><div class="hd"><span class="tile" style="width:54px;height:54px;border-radius:16px">{icon(ic, 28)}</span>{nm}</div>'
                 f'<div class="gl2" style="width:88%"></div><div class="gl2" style="width:70%"></div>'
                 f'<div class="fl" id="g3af{k}" style="margin-top:44px">"{esc(bad)}"<span class="tag x" id="g3ag{k}">MODEL LAMA</span></div>'
                 f'<div class="gl2" style="width:80%"></div><div class="gl2" style="width:56%"></div></div>')
        b.glass(x, Y, W, 340, inner, t=tt - .15, cls='solid', o={'ry': -20 + k * 20, 'rx': 8, 'z': -240, 'y': 50}, i=f'g3ac{k}')
        b.js(f"tl.set('#g3ag{k}', {{autoAlpha:0}}, 0);")
    # sapuan scan nyari kebiasaan lama
    b.raw(f'<div class="p3scan x" id="g3sc" style="left:{X0 - 20:.0f}px;top:{Y + 10}px;width:{3 * W + 2 * GAP + 40:.0f}px"></div>')
    b.js(f"tl.set('#g3sc', {{autoAlpha:0}}, 0); tl.set('#g3sc', {{autoAlpha:1}}, F({b.L(t_nyari)}));"
         f"tl.fromTo('#g3sc', {{y:0}}, {{y:320, duration:{max(.6, t_lama - t_nyari):.2f}, ease:'sine.inOut', immediateRender:false}}, F({b.L(t_nyari)}));"
         f"tl.to('#g3sc', {{autoAlpha:0, duration:.25}}, F({b.L(t_lama + .05)}));")
    for k in range(3):
        b.lit(f'#g3af{k}', t_lama - .35 + k * .12, 'bad')
        b.js(f"POP('#g3ag{k}', {b.L(t_lama - .3 + k * .12)}, {{from:.5}});")
    b.sfx(t_lama, 'pop.mp3', -7)
    # sebaiknya dibuang
    for k in range(3):
        b.js(f"tl.to('#g3af{k}', {{opacity:.28, x:40, duration:.45, ease:'power2.in'}}, F({b.L(at('yang sebaiknya', 357) - .3 + k * .08)}));")
    b.el(f'<span class="ci" style="background:rgba(255,90,78,.16);color:#FF8A80;border-color:rgba(255,90,78,.5)">{icon("trash", 26, 2)}</span>'
         f'<span>Audit ngasih tahu bagian yang sebaiknya dibuang</span>', 960 - 340, 760, cls='chip', t=t_kasih, o={'y': 20}, i='g3abin')
    b.pulse('#g3abin', at('yang sebaiknya', 357) - .3, 1.05)
    ilab(b, 'Ilustrasi', 90, 900, t_cek)
    b.build()


def w3_hemat():
    """Plate blog Claude: audit prompt layanan pelanggan → biaya turun ±9%, akurasi naik ±2 poin."""
    t0, t1 = T('w3-hemat')
    b = G('w3-hemat', t0, t1)
    b.css.append(CSS)
    A = 358
    t_sal, t_tim, t_coba, t_cs = at('Salah satu', A), at('antropik', 359), at('nyoba audit', 360), at('pelayanan pelanggan', 362)
    t_has, t_turun, t_9 = at('Hasilnya,', 362), at('turun sekitar', 363), at('9%', 364)
    t_akur, t_naik = at('akurasinya', 365), at('naik sedikit', 366)
    b.head('Tim Anthropic nyoba [audit prompt]', t_sal, eyebrow='Dicoba langsung', y=52, size=50, t_title=t_tim - .2, hl=t_coba + .3)
    w = b.window('p3-blog', 100, 200, 960, 620, t_sal + .1, url='claude.com/blog', ry=8, rx=3, light=True, view=(720, 430, 1.5))
    w.cam(t_turun - .5, 720, 450, 1.65, d=1.0)
    w.mark(t_9 - .2, 'decreasing costs by an additional 9%')
    w.mark(t_akur, 'Accuracy rose by around 2 percentage points')
    b.srcpill('claude.com/blog · 8 Sep 2026', 130, 866, t_sal + .6)
    b.chip('Prompt layanan pelanggan', 1150, 236, t=t_cs - .2, ic='chat')
    # -9% biaya
    b.raw(f'<div class="abs x" id="w3c1" style="left:1150px;top:350px;width:660px">'
          f'<div class="k" style="font:400 17px Mono;letter-spacing:.16em;color:#FF991C">BIAYA</div>'
          f'<div style="font:700 150px/1.05 Unbounded;letter-spacing:-.05em;margin-top:8px"><span class="goldtxt">−<span id="w3n">0</span>%</span></div>'
          f'<div style="font:400 24px Inter;color:rgba(255,255,255,.62);margin-top:6px">turun sekitar 9% setelah audit</div></div>')
    b.js(f"IN('#w3c1', {b.L(t_turun - .2)}, {{y:30, blur:12}});")
    b.count('#w3n', t_9 - .5, 0, 9, .6, 'int')
    b.sfx(t_9, 'impact-bass.mp3', -8)
    b.glass(1150, 650, 620, None,
            f'<div class="row" style="gap:18px"><span class="tile on" style="width:64px;height:64px;border-radius:18px">{icon("graph", 32)}</span>'
            f'<div><div class="k">Akurasi</div><div class="h" style="font-size:32px;margin-top:6px">Malah naik ±2 poin</div></div></div>',
            t=t_akur - .1, cls='dark pad', o={'ry': -24, 'rx': 6, 'z': -220, 'y': 40}, i='w3c2')
    b.lit('#w3c2', t_naik)
    b.build()


# ═══════════════════════════ TRIK 8 ═══════════════════════════
def a3_bacasendiri():
    """Muka: kiri 'Claude bisa baca sendiri'; kanan kartu CLAUDE.md berisi penjelasan folder/teknologi (CONTOH) → dicoret: cuma ngabisin tempat."""
    t0, t1 = T('a3-bacasendiri')
    f = Face('a3-bacasendiri', t0, t1)
    f.css.append(CSS)
    A = 370
    t_bisa, t_baca, t_kode, t_folder, t_sendiri = at('Cloud bisa', 371), at('baca kode', 372), at('kode dan', 372), at('folder kamu sendiri', 373), at('sendiri', 373)
    t_jadi, t_isi, t_tek = at('Jadi, kamu nggak perlu', 374), at('isi folder', 375), at('teknologi', 376)
    t_pen, t_abis = at('Penjelasan kayak', 378), at('ngabisin tempat', 379)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)', t=t_bisa - .3)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t_jadi - .3)
    f.kw([('Claude', 0), ('bisa', 0), ('baca', 0), ('kode', 1), ('&', 0), ('folder', 1), ('kamu', 0), ('sendiri.', 0)], 60, 300,
         [t_bisa, t_bisa + .2, t_baca, t_kode, t_kode + .4, t_folder, t_folder + .3, t_sendiri], w=500, size=56)
    sk = '<div class="strike x" id="{i}" style="left:10px;right:10px;top:50%;margin-top:-3px"></div>'
    inner = ('<div class="k">CLAUDE.md · CONTOH</div>'
             f'<div class="p3doc" style="padding:0"><div class="fl" id="a3bs1" style="margin-top:22px">Folder src/ isinya kode aplikasi{sk.format(i="a3bk1")}</div>'
             f'<div class="fl" id="a3bs2" style="margin-top:14px">Teknologi: Next.js dan Supabase{sk.format(i="a3bk2")}</div></div>'
             f'<div id="a3bp" style="margin-top:22px;display:inline-flex;align-items:center;gap:10px;font:700 23px Inter;color:#FFB3AC">{icon("x", 22, 2.6)}Gak perlu ditulis</div>')
    f.glass(1450, 330, 420, None, inner, t=t_jadi - .1, cls='dark pad', o=FACE_R, i='a3bc')
    f.js(f"IN('#a3bs1', {f.L(t_isi - .1)}, {{x:20, y:0}}); IN('#a3bs2', {f.L(t_tek - .1)}, {{x:20, y:0}});"
         f"tl.set('#a3bk1,#a3bk2', {{autoAlpha:0}}, 0); tl.set('#a3bk1,#a3bk2', {{autoAlpha:1}}, F({f.L(t_pen)}));"
         f"STRIKE('#a3bk1', {f.L(t_pen)}); STRIKE('#a3bk2', {f.L(t_pen + .2)});"
         f" IN('#a3bp', {f.L(t_abis - .3)}, {{y:12}});")
    f.build()


def g3_peta():
    """CLAUDE.md = peta arah: catatan bisnis / aset brand / transkrip video → folder masing-masing; Claude tahu nyari ke mana."""
    t0, t1 = T('g3-peta')
    b = G('g3-peta', t0, t1)
    b.css.append(CSS)
    A = 380
    t_isi, t_peta = at('Isi yang paling', A), at('peta arah', 381)
    t_r1, t_m1 = at('catatan bisnis', 382), at('folder mana', 384)
    t_r2, t_m2 = at('Aset brand', 385), at('ada di mana', 386)
    t_r3, t_m3 = at('tantri video', 387), at('disimpan di', 388)
    t_tahu, t_nyari, t_butuh = at('tahu harus nyari', 389), at('nyari kemana', 390), at('ngebutuhin', 391)
    b.head('Isi CLAUDE.md: semacam [peta arah]', t_isi - .05, eyebrow='Paling berguna', y=52, size=52, t_title=t_isi + .1, hl=t_peta)
    rows = [('Catatan bisnis', 'list', '/catatan-bisnis', t_r1, t_m1), ('Aset brand', 'image', '/brand-kit', t_r2, t_m2),
            ('Transkrip video', 'video', '/transkrip-video', t_r3, t_m3)]
    rh = ''.join(f'<div class="p3file x" id="g3pr{k}" style="margin-top:{22 if k else 26}px;height:76px">'
                 f'<span class="tile" style="width:46px;height:46px;border-radius:13px">{icon(ic, 24)}</span>{nm}'
                 f'<span style="flex:1"></span><span class="m" id="g3pm{k}">→ {pth}</span></div>' for k, (nm, ic, pth, _, _) in enumerate(rows))
    b.glass(150, 250, 700, 560,
            f'<div class="row" style="gap:16px">{claude(52, 10)}<div><div class="k">Dibaca tiap mulai kerja</div>'
            f'<div style="font:400 26px Mono;color:#fff;margin-top:6px">CLAUDE.md</div></div></div>{rh}',
            t=t_isi + .2, cls='solid pad', o={'ry': 22, 'rx': 6, 'z': -220, 'y': 40}, i='g3pdoc')
    for k, (_, _, _, tr, tm) in enumerate(rows):
        b.js(f"tl.set('#g3pm{k}', {{autoAlpha:0}}, 0); IN('#g3pr{k}', {b.L(tr - .1)}, {{x:-30, y:0, blur:8}}); FADE('#g3pm{k}', {b.L(tm - .2)}, .3);")
    # folder kanan + kabel
    fy = [330, 510, 690]
    for k, (nm, ic, pth, tr, tm) in enumerate(rows):
        y = fy[k]
        b.wires.append(f'<path id="g3pw{k}" class="x" d="M860 {y + 6} C1020 {y + 6} 1080 {y + 6} 1250 {y + 6}"/>')
        b.raw(f'<div class="pulse" id="g3pp{k}"></div>')
        b.raw(f'<div class="abs x" id="g3pf{k}" style="left:1260px;top:{y - 58}px;display:flex;align-items:center;gap:22px">'
              f'<span class="tile" id="g3pt{k}" style="width:118px;height:118px;border-radius:32px">{icon("folder", 56)}</span>'
              f'<div><div style="font:400 24px Mono;color:#FFD08A">{pth}</div><div style="font:700 26px Inter;margin-top:6px">{nm}</div></div></div>')
        b.js(f"DRAW('#g3pw{k}', {b.L(tm - .2)}, .45); POP('#g3pf{k}', {b.L(tm)}, {{from:.6}});")
        b.js(f"TRAVEL('#g3pp{k}', '#g3pw{k}', {b.L(t_nyari - .3 + k * .25)}, .7);")
        b.lit(f'#g3pt{k}', t_nyari + .35 + k * .25)
    b.sfx(t_m1, 'pop.mp3', -8)
    b.sfx(t_nyari, 'chime.mp3', -9)
    b.chip('Claude tahu harus nyari ke mana', 1250, 830, t=t_tahu, ic='search', cls='on')
    b.pulse('#g3pdoc', t_butuh, 1.03)
    ilab(b, 'Contoh', 160, 860, t_r1)
    b.build()


def a3_source():
    """Muka (improvisasi Dika): Claude tahu ambil bahannya dari folder yang mana."""
    t0, t1 = T('a3-source')
    f = Face('a3-source', t0, t1)
    A = 393
    t_jadi, t_nyari, t_ambil, t_bahan, t_folder = at('Jadi, cloud tahu harus...', 392), at('nyari atau', 394), at('ambil source', 395), at('bahannya', 396), at('folder yang mana', 397)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t0 + .05)
    f.glass(1440, 250, 430, None,
            card('PETA ARAH', f'<span id="a3so1">Claude tahu harus nyari</span> <span id="a3so2">dan ambil bahannya</span> '
                 f'<span id="a3so3">dari {hlw("folder yang mana", "a3soh")}</span>', ic='folder', ic_cls='on', hs=34),
            t=t_jadi, cls='dark pad', o=FACE_R, i='a3soc')
    f.js(f"IN('#a3so1', {f.L(t_nyari - .3)}, {{y:12}}); IN('#a3so2', {f.L(t_ambil)}, {{y:12}}); IN('#a3so3', {f.L(t_bahan + .2)}, {{y:12}});"
         f"HLW('#a3soh', {f.L(min(t_folder, t1 - .9))});")
    f.build()


# ═══════════════════════════ TRIK 9 ═══════════════════════════
def g3_web():
    """Pencarian web: bisa jalan, tapi lama dan datanya tipis (ILUSTRASI)."""
    t0, t1 = T('g3-web')
    b = G('g3-web', t0, t1)
    b.css.append(CSS)
    A = 400
    t_ny, t_web, t_jalan = at('kalau kamu nyuruh', A), at('pencarian web', 402), at('bisa jalan', 403)
    t_lama, t_tipis = at('prosesnya lama', 404), at('sering tipis', 406)
    b.head('Nyari data lewat [pencarian web]', t_ny, eyebrow='Cara biasa', y=52, size=52, t_title=t_ny + .1, hl=t_web)
    b.raw(f'<div class="abs p3" style="left:360px;top:250px;width:1200px;height:110px;transform:rotateX(10deg)">'
          f'<div class="p3term x" id="g3ws" style="inset:0;border-radius:999px;font:400 30px Inter;padding:0 40px">'
          f'<span style="color:#FF991C;display:flex">{icon("globe", 40, 2)}</span><span id="g3wt" style="color:rgba(255,255,255,.85)"></span></div></div>')
    b.js(f"IN3('#g3ws', {b.L(t_ny + .3)}, {{ry:0, rx:-20, z:-200, y:-20}});")
    b.type('#g3wt', t_web - .3, 'cari data penjualan bulan lalu…', 28)
    b.chip(f'Bisa jalan', 360, 410, t=t_jalan - .1, ic='check')
    # lama: bar merayap + jam
    b.glass(360, 520, 570, 300,
            f'<div class="row" style="gap:18px"><span class="tile" style="width:64px;height:64px;border-radius:18px">{icon("clock", 32)}</span>'
            f'<div><div class="k">Prosesnya</div><div class="h" style="font-size:40px;margin-top:6px">Lama</div></div></div>'
            f'<div class="bar" style="position:relative;margin-top:44px;height:18px;border-radius:9px"><i id="g3wb" style="transform:scaleX(0)"></i></div>',
            t=t_lama - .2, cls='dark pad', o={'ry': 20, 'rx': 6, 'z': -200, 'y': 40}, i='g3wl')
    b.js(f"tl.to('#g3wb', {{scaleX:.32, duration:{max(.5, t1 - t_lama - .5):.2f}, ease:'none'}}, F({b.L(t_lama)}));")
    # tipis: batang data tipis
    thin = ''.join(f'<i style="display:block;width:{w}%;height:6px;border-radius:3px;background:rgba(255,255,255,.25);margin-top:14px"></i>' for w in (34, 18, 26))
    b.glass(990, 520, 570, 300,
            f'<div class="row" style="gap:18px"><span class="tile" style="width:64px;height:64px;border-radius:18px">{icon("db", 32)}</span>'
            f'<div><div class="k">Datanya</div><div class="h" style="font-size:40px;margin-top:6px">Sering tipis</div></div></div>'
            f'<div id="g3wd" style="margin-top:26px">{thin}</div>',
            t=t_tipis - .25, cls='dark pad', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 40}, i='g3wd0')
    ilab(b, 'Ilustrasi', 90, 900, t_ny + .3)
    b.build()


def g3_konektor():
    """Hub: Claude disambungin langsung ke Google Drive / spreadsheet / database lewat konektor (jembatan baca & nulis)."""
    t0, t1 = T('g3-konektor')
    b = G('g3-konektor', t0, t1)
    b.css.append(CSS)
    A = 407
    t_leb, t_samb, t_sum = at('lebih bagus kalau', A), at('disambungin', 408), at('sumber datanya', 409)
    t_gd, t_ss, t_db = at('google drives', 410), at('spreadsheet', 411), at('database', 412)
    t_kon, t_jem, t_baca, t_nulis, t_apl = at('konektor', 413), at('jembatan', 414), at('baca dan', 416), at('nulis', 416), at('aplikasi lain', 417)
    b.head('Sambungin langsung ke [sumber datanya]', t_leb - .1, eyebrow='Lebih bagus', y=52, size=50, t_title=t_leb + .1, hl=t_sum)
    sid = b.hub(dict(html=f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px">{claude(86, 16)}'
                          f'<div style="font:700 22px Unbounded">Claude</div></div>', t=t_samb - .2),
                [dict(icon='cloud', label='Google Drive', t=t_gd - .3, ang=-90, pulse=[t_baca, t_apl]),
                 dict(icon='list', label='Spreadsheet', t=t_ss - .3, ang=30, pulse=[t_baca + .15, t_apl + .15]),
                 dict(icon='db', label='Database', t=t_db - .3, ang=150, pulse=[t_baca + .3, t_apl + .3])],
                cx=960, cy=530, rx=520, ry=250, csize=220, ssize=104, lbl=26)
    for i in range(3):
        b.lit(f'#{sid}st{i}', t_kon + i * .12)
    b.sfx(t_kon, 'chime.mp3', -9)
    b.raw(f'<div class="abs x" id="g3kc" style="left:960px;top:690px;transform:translateX(-50%);white-space:nowrap">'
          f'<span class="chip on" style="position:relative"><span class="ci">{icon("plug", 28, 2)}</span><span>Konektor = jembatan buat baca &amp; nulis</span></span></div>')
    b.js(f"IN('#g3kc', {b.L(t_jem - .2)}, {{y:20, blur:8}});")
    b.el(f'<span class="ci">{icon("link", 24, 2)}</span><span>di aplikasi lain</span>', 840, 790, cls='chip sm', t=t_apl - .2, o={'y': 16}, i='g3ka')
    b.build()


def a3_masuk():
    """Muka: 'Makin bagus data masuk, makin bagus hasil keluar.'"""
    t0, t1 = T('a3-masuk')
    f = Face('a3-masuk', t0, t1)
    A = 417
    t_m1, t_b1, t_d, t_ms = at('makin bagus data', A), at('bagus data', A), at('data yang masuk', 418), at('masuk', 419)
    t_m2, t_b2, t_h, t_k = at('makin bagus juga', 419), at('bagus juga', 419), at('hasil yang', 420), at('keluar', 420)
    f.shade('linear-gradient(90deg,rgba(6,6,6,.8) 0%,rgba(6,6,6,.35) 24%,rgba(6,6,6,0) 36%)', t=t0 + .05)
    f.kw([('Makin', 0), ('bagus', 1), ('data', 0), ('masuk,', 0), ('makin', 0), ('bagus', 1), ('hasil', 0), ('keluar.', 0)], 60, 300,
         [t_m1, t_b1, t_d, t_ms, t_m2, t_b2, t_h, min(t_k, t1 - .55)], w=500, size=56)
    f.build()


# ═══════════════════════════ TRIK 10 ═══════════════════════════
def w3_cleanup():
    """Plate settings docs: cleanupPeriodDays bawaan 30 → riwayat dihapus setelah 30 hari; ubah ke jumlah hari yang kamu mau (CONTOH 365)."""
    t0, t1 = T('w3-cleanup')
    b = G('w3-cleanup', t0, t1)
    b.css.append(CSS)
    A = 424
    t_riw, t_30, t_hari = at('riwayat percakapan', 423), at('30 hari', 425), at('hari kalau', 426)
    t_simpan, t_ubah, t_jml = at('disimpan lebih lama', 427), at('ubah pengaturan', 428), at('jumlah hari', 429)
    b.head('Riwayat dihapus setelah [30 hari]', t_riw - .05, eyebrow='Bawaan Claude Code', y=52, size=50, t_title=t_riw + .05, hl=t_30)
    w = b.window('p3-settings', 100, 200, 960, 620, t_riw, url='code.claude.com/docs/en/settings-reference', ry=8, rx=3, view=(760, 410, 1.3))
    w.mark(t_riw + .5, 'Set how many days Claude Code keeps session transcripts and other application data before deleting them')
    w.box(t_30, 'Default: 30')
    w.cam(t_ubah - .3, 790, 560, 1.4, d=.9)
    w.mark(t_ubah, '"cleanupPeriodDays": 20', idx=0)
    b.srcpill('code.claude.com/docs · settings', 130, 866, t_riw + .5)
    # kanan: 30 hari → hapus
    b.raw(f'<div class="abs x" id="w3d" style="left:1150px;top:240px;width:660px">'
          f'<div style="font:700 140px/1 Unbounded;letter-spacing:-.05em"><span class="goldtxt" id="w3dn">0</span>'
          f'<span style="font-size:60px;color:rgba(255,255,255,.62);letter-spacing:-.03em"> hari</span></div>'
          f'<div style="display:flex;align-items:center;gap:12px;margin-top:16px;font:700 25px Inter;color:rgba(255,255,255,.75)">'
          f'<span class="xk">{icon("trash", 20, 2.2)}</span>Lewat dari itu, riwayat dihapus</div></div>')
    b.js(f"IN('#w3d', {b.L(t_30 - .3)}, {{y:30, blur:12}});")
    b.count('#w3dn', t_30 - .3, 0, 30, .6, 'int')
    # settings.json (CONTOH)
    b.raw(f'<div class="abs p3" style="left:1150px;top:520px;width:620px;height:250px;transform:rotateY(-14deg)">'
          f'<div class="p3ed x" id="w3sj" style="inset:0"><div class="tb"><i></i><i></i><i></i><span class="tab">settings.json</span>'
          f'<span class="gb" style="background:rgba(255,255,255,.1);color:rgba(255,255,255,.7)">CONTOH</span></div>'
          f'<div style="padding:26px 30px;font:400 28px/1.5 Mono;color:#ececec">{{<br>&nbsp;&nbsp;<span style="color:#9fd2ff">"cleanupPeriodDays"</span>: '
          f'<span id="w3sv" style="color:#FF991C"></span><br>}}</div></div></div>')
    b.js(f"IN3('#w3sj', {b.L(t_simpan - .1)}, {{ry:-30, rx:8, z:-220, y:40}});")
    b.type('#w3sv', t_jml, '365', 8)
    b.sfx(t_jml, 'click-soft.mp3', -7)
    b.build()


def g3_pola():
    """30 percakapan sebulan → Claude baca semua → nyari yang terus dijelasin ulang → 'Jangan timpa kerjaan sesi yang lain.' (ILUSTRASI)."""
    t0, t1 = T('g3-pola')
    b = G('g3-pola', t0, t1)
    b.css.append(CSS)
    A = 432
    t_baca, t_semua, t_bulan = at('baca semua', A), at('semua percakapan', 433), at('sebulan terakhir', 434)
    t_minta, t_ulang = at('minta dia', 435), at('jelasin ulang', 437)
    t_mis, t_berk, t_jgn, t_lain = at('misalnya ternyata', 438), at('berkali-kali', 439), at('jangan timpa', 440), at('sesi yang lain', 441)
    b.head('Suruh Claude baca percakapan [sebulan terakhir]', t0 + .1, eyebrow='Terus', y=52, size=48, t_title=t_baca - .1, hl=t_bulan)
    # grid 30 percakapan (6 x 5)
    cw, ch, gx, gy, X, Y = 132, 100, 16, 16, 130, 232
    hot = {3, 11, 16, 22, 27}
    cells = ''
    for k in range(30):
        r, c = divmod(k, 6)
        cells += (f'<div class="abs gl dark x" id="g3g{k}" style="left:{X + c * (cw + gx)}px;top:{Y + r * (ch + gy)}px;width:{cw}px;height:{ch}px;border-radius:16px;padding:14px 14px">'
                  f'<div style="font:400 14px Mono;color:rgba(255,255,255,.42)">HARI {k + 1}</div>'
                  f'<i style="display:block;height:7px;border-radius:4px;background:rgba(255,255,255,.18);margin-top:12px;width:{60 + (k * 37) % 35}%"></i>'
                  f'<i style="display:block;height:7px;border-radius:4px;background:rgba(255,255,255,.12);margin-top:9px;width:{40 + (k * 53) % 45}%"></i></div>')
    b.raw(cells)
    b.js(f"IN('[id^=g3g]', {b.L(t_semua - .3)}, {{y:20, s:.85, blur:6, d:.35, st:.04}});")
    b.raw(f'<div class="p3scan x" id="g3gs" style="left:{X - 20}px;top:{Y - 6}px;width:{6 * cw + 5 * gx + 40}px"></div>')
    span = 5 * (ch + gy) - gy + 12
    b.js(f"tl.set('#g3gs', {{autoAlpha:0}}, 0); tl.set('#g3gs', {{autoAlpha:1}}, F({b.L(t_minta)}));"
         f"tl.fromTo('#g3gs', {{y:0}}, {{y:{span}, duration:{max(.8, t_ulang - t_minta + .4):.2f}, ease:'sine.inOut', immediateRender:false}}, F({b.L(t_minta)}));"
         f"tl.to('#g3gs', {{autoAlpha:0, duration:.25}}, F({b.L(t_ulang + .45)}));")
    for j, k in enumerate(sorted(hot)):
        b.lit(f'#g3g{k}', t_berk - .3 + j * .14)
    b.js(f"tl.to('{','.join(f'#g3g{k}' for k in range(30) if k not in hot)}', {{opacity:.4, duration:.4}}, F({b.L(t_berk)}));")
    b.sfx(t_berk, 'pop.mp3', -8)
    # kanan: yang terus dijelasin ulang
    b.glass(1090, 300, 720, None,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:58px;height:58px;border-radius:17px">{icon("refresh", 30)}</span>'
            f'<div class="k">Yang terus kamu jelasin ulang</div></div>'
            f'<div class="h" style="font-size:38px;margin-top:22px;line-height:1.3;min-height:150px"><span id="g3qt"></span></div>'
            f'<div class="p" id="g3qp" style="margin-top:12px;font-size:23px">Udah kamu bilang berkali-kali</div>',
            t=t_minta + .2, cls='solid pad', o={'ry': -22, 'rx': 6, 'z': -220, 'y': 40}, i='g3qc')
    b.type('#g3qt', t_jgn - .1, '“Jangan timpa kerjaan sesi yang lain.”', 36)
    b.js(f"IN('#g3qp', {b.L(t_berk)}, {{y:12}});")
    b.lit('#g3qc', t_lain)
    ilab(b, 'Ilustrasi', 130, 850, t_semua)
    b.build()


def a3_skill():
    """Muka: kartu kanan 'Jadiin skill / aturan' + chip Skill & Aturan."""
    t0, t1 = T('a3-skill')
    f = Face('a3-skill', t0, t1)
    A = 442
    t_situ, t_bikin, t_skill, t_atur, t_ulang = at('dari situ', A), at('bikin skill', 443), at('skill atau', 444), at('aturan buat', 444), at('kamu ulang', 446)
    f.shade('linear-gradient(270deg,rgba(6,6,6,.6) 0%,rgba(6,6,6,.22) 22%,rgba(6,6,6,0) 32%)', t=t0 + .05)
    f.glass(1440, 300, 430, None,
            card('DARI SITU', '<span id="a3skh">Jadiin aturan tetap, biar gak usah kamu ulang lagi</span>', ic='spark', ic_cls='on', hs=32),
            t=t_situ - .1, cls='dark pad', o=FACE_R, i='a3skc')
    f.js(f"IN('#a3skh', {f.L(t_bikin - .1)}, {{y:14}});")
    f.chip('Skill', 1450, 640, t=t_skill - .1, ic='spark', cls='on')
    f.chip('Aturan', 1640, 640, t=t_atur - .1, ic='rule')
    f.pulse('#a3skc', t_ulang - .3, 1.04)
    f.build()


ALL = [g3_paper, a3_claudemd, g3_7980, g3_kalimat, g3_914, a3_basi, g3_audit, w3_hemat,
       a3_bacasendiri, g3_peta, a3_source, g3_web, g3_konektor, a3_masuk, w3_cleanup, g3_pola, a3_skill]
