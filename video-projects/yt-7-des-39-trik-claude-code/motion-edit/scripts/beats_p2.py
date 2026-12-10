#!/usr/bin/env python3
"""Agen 2: trik 3 (context rot), 4 (auto compact), 5 (cara nulis larangan). Rentang k03 (150,96) -> k06 (295,40).
a2-kotor · g2-token · w2-boolean · a2-fokus · g2-clear · g2-skill · g2-compact · w2-400k · g2-autocmd · a2-untung ·
g2-kapital · w2-never · g2-tulis · a2-izin
Semua waktu = at(...) dari take (otoritas = transcript-l3 / w.py). Plate: plates/p2-*.png (lihat analysis/plates-p2.md)."""
import json

import kit
from core import at
from kit import Face, esc
from icons import icon
from nate import G
from timeline import T


# ═══════════════════════════ helper lokal ═══════════════════════════
P2CSS = (
    '.p2k{font:400 16px Mono;letter-spacing:.16em;text-transform:uppercase;color:#FF991C}'
    '.p2mut{color:rgba(255,255,255,.62)}'
    '.p2h{font:700 40px/1.16 Unbounded;letter-spacing:-.035em;color:#fff}'
    '.p2bar{position:relative;height:18px;border-radius:9px;background:rgba(255,255,255,.08);overflow:hidden}'
    '.p2bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:9px;background:linear-gradient(90deg,#E07A00,#FF991C,#FFD08A);'
    'transform-origin:0 50%;box-shadow:0 0 18px rgba(255,153,28,.6)}'
    '.p2bar i.red{background:linear-gradient(90deg,#b8322a,#FF5A4E)}'
    '.p2bar i.gry{background:rgba(255,255,255,.42);box-shadow:none}'
    '.p2caret{display:inline-block;width:12px;height:30px;background:#FF991C;vertical-align:-5px;margin-left:4px;box-shadow:0 0 12px rgba(255,153,28,.7)}'
    '.p2bub{height:20px;border-radius:10px;background:rgba(255,255,255,.22)}'
    '.p2bub.me{align-self:flex-end;background:rgba(255,255,255,.34)}'
    '.p2cap{font:700 1em Unbounded;letter-spacing:.02em;color:#fff;text-shadow:0 0 22px rgba(255,255,255,.55)}'
)


def setup(b):
    b.css.append(P2CSS)


def jsto(b, sel, t, vars_, d=0.5, ease='power2.out'):
    v = dict(vars_)
    v.update({'duration': d, 'ease': ease})
    b.js(f"tl.to({json.dumps(sel)}, {json.dumps(v)}, F({b.L(t)}));")


def bars(ws, me_every=3):
    """gelembung chat abu (lebar %) buat 'isi percakapan'."""
    return ''.join(f'<div class="p2bub{" me" if k % me_every == 1 else ""}" style="width:{w}%"></div>' for k, w in enumerate(ws))


SHADE_L = 'linear-gradient(90deg,rgba(6,6,6,.80) 0%,rgba(6,6,6,.36) 26%,rgba(6,6,6,0) 38%)'
SHADE_R = 'linear-gradient(270deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.32) 22%,rgba(6,6,6,0) 34%)'


# ═══════════════════════════ TRIK 3 · context rot ═══════════════════════════
def a2_kotor():
    """Muka. Kiri: 'Ingatan Claude yang makin kotor' (kinetik). Kanan: kartu CONTEXT = semua isi percakapan yang diingat Claude."""
    t0, t1 = T('a2-kotor')
    f = Face('a2-kotor', t0, t1)
    setup(f)
    tGamp = at('bahasa gampangnya', 153)
    tIng = at('ingatan', 155)
    tCl = at('cloud yang makin', 155)
    tYang = at('yang makin', 155.5)
    tMakin = at('makin kotor', 156)
    tKotor = at('kotor', 156.8)
    tKon = at('konteks itu', 157)
    tSemua = at('semua isi', 158)
    tPerc = at('percakapan yang lagi', 159)
    tIngat = at('diingat', 160)

    f.shade(SHADE_L, t=t0 + 0.1)
    f.el('<i></i>BAHASA GAMPANGNYA', 64, 250, cls='eyb', t=tGamp - 0.1, o={'y': 14})
    f.kw([('Ingatan', 0), ('Claude', 0), ('yang', 0), ('makin', 0), ('kotor', 1)], 64, 320,
         [tIng - 0.05, tCl - 0.05, tYang - 0.05, tMakin - 0.05, tKotor - 0.05], w=490, size=60)
    f.shade(SHADE_R, t=tKon - 0.4)
    f.glass(1420, 250, 440, None,
            f'<div class="row" style="gap:16px"><span class="tile on" style="width:64px;height:64px;border-radius:18px">{icon("brain", 34)}</span>'
            '<div class="p2k">CONTEXT</div></div>'
            '<div id="a2kt" style="margin-top:22px;font:700 34px/1.22 Inter">Semua isi percakapan yang lagi <span class="am">diingat Claude</span></div>'
            f'<div id="a2kb" style="margin-top:24px;display:flex;flex-direction:column;gap:12px">{bars([70, 52, 84, 46, 64], 2)}</div>',
            t=tKon - 0.15, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a2kc')
    f.js(f"tl.set('#a2kt', {{autoAlpha:0}}, 0); IN('#a2kt', {f.L(tSemua - 0.1)}, {{y:14}});"
         f"IN('#a2kb .p2bub', {f.L(tPerc - 0.1)}, {{x:-20, y:0, st:.12, blur:4}});")
    f.lit('#a2kc', tIngat)
    f.build()


def g2_token():
    """Isi percakapan dihitung pakai token = potongan kata. Kalimat dipecah jadi potongan (ILUSTRASI) + hitungan."""
    t0, t1 = T('g2-token')
    b = G('g2-token', t0, t1)
    setup(b)
    tTok = at('token yaitu', 162)
    tPot = at('potongan kata', 163)
    tAI = at('dipakai AI', 164)
    tPanj = at('panjang teks', 165)
    b.head('Isi percakapan dihitung pakai [token]', t0 + 0.15, eyebrow='Context', y=70, size=56, hl=tTok - 0.05)
    groups = [['Ing', 'atan'], ['Claude'], ['mak', 'in'], ['kot', 'or']]
    toks = [x for g in groups for x in g]
    n = len(toks)
    spans, k = [], 0
    for g in groups:
        spans.append(''.join(f'<span class="g2tk" id="g2tk{k + j}">{esc(x)}</span>' for j, x in enumerate(g)))
        k += len(g)
    spans = '<span class="g2sp"> </span>'.join(spans)
    b.raw(f'<div class="abs x" id="g2tr" style="left:0;width:1920px;top:400px;text-align:center"><div class="g2trow">{spans}</div></div>')
    b.css.append('.g2trow{display:inline-flex;align-items:center;font:700 70px/1 Unbounded;letter-spacing:-.03em;color:#fff;white-space:pre}'
                 '.g2tk{display:inline-block;padding:18px 0;border-radius:18px}.g2sp{display:inline-block;width:.3em}'
                 '.g2tk.on{background:rgba(255,153,28,.14);box-shadow:inset 0 0 0 2px rgba(255,170,70,.9),0 0 26px rgba(255,153,28,.35);padding:18px 14px}')
    b.anim('IN', '#g2tr', t0 + 0.5, {'y': 30, 'blur': 12})
    # pecah jadi potongan: renggang + kotak per token
    for k in range(n):
        dx = (k - (n - 1) / 2) * 26
        b.js(f"ON('#g2tk{k}', {b.L(tPot + k * 0.05)}); tl.to('#g2tk{k}', {{x:{dx:.0f}, duration:.45, ease:'back.out(1.6)'}}, F({b.L(tPot + k * 0.05)}));")
    b.glass(660, 610, 600, None,
            '<div class="row" style="gap:28px;justify-content:center">'
            '<div style="font:700 96px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt" id="g2tn">0</span></div>'
            '<div style="font:700 40px/1.1 Unbounded">token<div class="p2mut" style="font:400 26px Inter;margin-top:8px">buat ngitung panjang teks</div></div></div>',
            t=tAI - 0.1, cls='solid pad', o={'ry': 0, 'rx': 14, 'z': -200, 'y': 40}, i='g2tc')
    b.count('#g2tn', tAI + 0.1, 0, n, 0.7, 'int')
    b.lit('#g2tc', tPanj)
    b.ilus('ILUSTRASI · POTONGANNYA BISA BEDA', t0 + 0.4)
    b.build()


def w2_boolean():
    """Plate ASLI boolean.ai 'Context Rot Quantified' (15 Sep 2026). Fase 1: siapa & 250 ribu token. Fase 2: gak nyambung = hampir sama,
    mirip tugas = turun 15% (stabilo kalimat kesimpulan)."""
    t0, t1 = T('w2-boolean')
    b = G('w2-boolean', t0, t1)
    setup(b)
    tSep = at('September', 167)
    tPer = at('perusahaan riset', 168)
    tOpus = at('opus 5', 169.5)
    t250 = at('250', 172)
    tTok = at('token ke percakapan', 173.5)
    tKal = at('kalau teksnya nggak', 175)
    tHamp = at('hampir sama aja', 178)
    tMirip = at('teksnya mirip', 179.8)
    tTingkat = at('tingkat keberhasilannya', 182)
    tTurun = at('turun sekitar', 183.5)
    t15 = at('15 persen', 184.5)

    # fase 1: atas artikel
    w1 = b.window('p2-boolean-top', 110, 150, 1000, 700, t0 + 0.1, url='boolean.ai/blog/context-rot-quantified', ry=9, rx=3, light=True,
                  view=(550, 300, 1.12))
    w1.mark(tSep - 0.05, 'Sep 15, 2026')
    w1.box(tPer, 'Context Rot Quantified', pad=8)
    w1.focus(tOpus - 0.4, 'Claude Opus 5', z=1.5, dy=20)
    w1.mark(tOpus - 0.05, 'Claude Opus 5')
    w1.mark(t250 - 0.05, '250k')
    sp1 = b.srcpill('boolean.ai · 15 Sep 2026', 140, 878, t0 + 0.6)
    b.glass(1200, 230, 620, None,
            '<div class="p2k">UJI COBA · SEPTEMBER 2026</div>'
            f'<div class="row" id="w2b1" style="margin-top:26px;gap:18px"><span class="tile" style="width:64px;height:64px;border-radius:18px">{icon("search", 32)}</span>'
            '<div style="font:700 30px/1.2 Inter">Perusahaan riset AI</div></div>'
            f'<div class="row" id="w2b2" style="margin-top:18px;gap:18px">{kit.claude(64, 14)}'
            '<div style="font:700 30px/1.2 Inter">Model Claude Opus 5</div></div>'
            '<div id="w2b3" style="margin-top:34px;padding-top:26px;border-top:1.5px solid rgba(255,255,255,.1)">'
            '<div style="font:700 72px/1 Unbounded;letter-spacing:-.04em"><span class="goldtxt" id="w2bn">0</span></div>'
            '<div style="margin-top:12px;font:700 28px/1.3 Inter">token teks <span class="p2mut" style="font-weight:400">dimasukin ke percakapan</span></div></div>',
            t=tPer - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w2bc')
    b.css.append('#w2bc{padding:34px 38px}')
    b.js(f"tl.set('#w2b2,#w2b3', {{autoAlpha:0}}, 0); IN('#w2b2', {b.L(tOpus - 0.2)}, {{x:-20, y:0}}); IN('#w2b3', {b.L(t250 - 0.2)}, {{y:20}});")
    b.count('#w2bn', t250, 0, 250000, 1.0, 'id')
    b.lit('#w2bc', tTok)
    w1.out(tKal - 0.25)
    b.out(f'#w2bc,#{sp1}', tKal - 0.25)

    # fase 2: kesimpulan artikel
    w2 = b.window('p2-boolean-end', 110, 150, 1000, 700, tKal - 0.15, url='boolean.ai/blog/context-rot-quantified', ry=9, rx=3, light=True,
                  view=(550, 470, 1.25))
    w2.mark(tKal + 0.3, 'Claude Opus 5 is very good at ignoring unrelated context', d=0.5)
    w2.focus(tTingkat - 0.6, 'loses 15% of solved tasks at 250k tokens of context relevant to the task at hand', z=1.55)
    w2.mark(tTurun - 0.1, 'loses 15% of solved tasks at 250k tokens of context relevant to the task at hand', d=0.55)
    b.srcpill('boolean.ai · Context Rot Quantified', 140, 878, tKal + 0.2)
    b.glass(1200, 210, 620, None,
            '<div id="w2r1"><div class="p2k" style="color:rgba(255,255,255,.6)">Teks gak nyambung sama tugas</div>'
            '<div class="row" style="margin-top:16px;gap:16px"><div class="p2bar" style="flex:1"><i class="gry" id="w2i1"></i></div>'
            '<span id="w2l1" style="font:700 24px Inter;width:160px;white-space:nowrap">hampir sama</span></div></div>'
            '<div id="w2r2" style="margin-top:40px"><div class="p2k">Teks mirip sama tugas</div>'
            '<div class="row" style="margin-top:16px;gap:16px"><div class="p2bar" style="flex:1"><i id="w2i2"></i></div>'
            '<span style="width:160px"></span></div></div>'
            '<div id="w2r3" style="margin-top:34px;padding-top:26px;border-top:1.5px solid rgba(255,255,255,.1)" class="row">'
            '<div style="font:700 86px/1 Unbounded;letter-spacing:-.05em"><span class="goldtxt" id="w2pn">0%</span></div>'
            '<div style="font:700 28px/1.25 Inter;margin-left:8px">tugas yang berhasil<br><span class="p2mut" style="font-weight:400">turun sekitar 15%</span></div></div>',
            t=tKal, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w2rc')
    b.css.append('#w2rc{padding:36px 38px}')
    b.js("gsap.set('#w2i1,#w2i2', {scaleX:0});"
         f"tl.set('#w2l1,#w2r2,#w2r3', {{autoAlpha:0}}, 0);"
         f"BARTO('#w2i1', {b.L(tKal + 0.4)}, 1, .6); FADE('#w2l1', {b.L(tHamp - 0.1)}, .3);"
         f"IN('#w2r2', {b.L(tMirip - 0.2)}, {{y:16}}); BARTO('#w2i2', {b.L(tMirip + 0.1)}, 1, .6);"
         f"BARTO('#w2i2', {b.L(tTurun)}, .85, .7, 'power2.inOut'); ON('#w2i2', {b.L(tTurun)}, 'red');"
         f"IN('#w2r3', {b.L(t15 - 0.35)}, {{y:16}});")
    b.count('#w2pn', t15 - 0.2, 0, 15, 0.6, "v=>'−'+Math.round(v)+'%'")
    b.build()


def a2_fokus():
    """Muka. Kanan: percakapan penuh hal mirip tapi gak kepakai. Kiri: 'Claude lebih gampang salah fokus'. Chip contoh: percobaan yang gagal."""
    t0, t1 = T('a2-fokus')
    f = Face('a2-fokus', t0, t1)
    setup(f)
    tPerc = at('percakapan yang penuh', 186)
    tMirip = at('mirip tapi', 187.5)
    tKepake = at('kepake', 188.5)
    tBikin = at('bikin kloider', 189)
    tLebih = at('lebih gampang', 189.8)
    tGamp = at('gampang salah', 190)
    tSalah = at('salah fokus', 190.8)
    tFokus = at('fokus', 191.1)
    tCont = at('contoh yang paling', 191.5)
    tPerco = at('percobaan yang gagal', 192.5)
    tGagal = at('gagal tadi', 193.5)

    f.shade(SHADE_R, t=tPerc - 0.4)
    f.glass(1420, 230, 440, None,
            '<div class="p2k">ARTINYA</div>'
            '<div style="margin-top:18px;font:700 32px/1.22 Inter">Percakapan penuh <span class="am">hal mirip</span>…</div>'
            f'<div id="a2fb" style="margin-top:22px;display:flex;flex-direction:column;gap:12px">{bars([80, 62, 74, 56, 70], 2)}</div>'
            '<div id="a2ft" style="margin-top:20px;font:400 26px/1.3 Inter" class="p2mut">…tapi gak kepakai</div>',
            t=tPerc - 0.15, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a2fc')
    f.js(f"IN('#a2fb .p2bub', {f.L(tMirip - 0.2)}, {{x:-20, y:0, st:.08, blur:4}}); tl.set('#a2ft', {{autoAlpha:0}}, 0); IN('#a2ft', {f.L(tKepake - 0.15)}, {{y:12}});"
         f"tl.to('#a2fb .p2bub', {{opacity:.35, duration:.4, stagger:.05}}, F({f.L(tKepake)}));")
    f.shade(SHADE_L, t=tBikin - 0.3)
    f.el(f'<span class="tile" style="width:58px;height:58px;border-radius:16px">{kit.claude(40, 0)}</span>', 64, 250, cls='abs', t=tBikin - 0.05, a='POP', i='a2fl')
    f.kw([('Claude', 0), ('lebih', 0), ('gampang', 0), ('salah', 1), ('fokus', 1)], 64, 330,
         [tBikin + 0.25, tLebih - 0.05, tGamp + 0.25, tSalah - 0.05, tFokus - 0.05], w=480, size=60)
    f.chip('Contoh: percobaan yang gagal', 1420, 690, t=tPerco - 0.2, ic='x', cls='sm bad', i='a2fx')
    f.pulse('#a2fx', tGagal)
    f.out('#a2fc', tCont - 0.1)
    f.build()


TERM_CSS = ('.p2term{border-radius:26px;overflow:hidden}'
            '.p2tb{position:absolute;left:0;right:0;top:0;height:58px;display:flex;align-items:center;gap:10px;padding:0 22px;'
            'border-bottom:1.5px solid rgba(255,255,255,.08);font:400 17px Mono;color:rgba(255,255,255,.5)}'
            '.p2tb i{width:13px;height:13px;border-radius:50%;background:#3b3b3e}.p2tb span{margin-left:14px}'
            '.p2ln{position:absolute;left:36px;right:36px;display:flex;align-items:center;gap:16px;font:400 25px/1.3 Mono;color:#ececec}'
            '.p2ln .pr{color:#FF991C}'
            '.p2ln .ab{display:flex;flex-direction:column;gap:9px;flex:1}.p2ln .ab div{height:13px;border-radius:7px;background:rgba(255,255,255,.2)}'
            '.p2tin{position:absolute;left:24px;right:24px;bottom:22px;height:66px;border-radius:16px;background:#0b0b0c;border:1.5px solid rgba(255,255,255,.16);'
            'display:flex;align-items:center;padding:0 22px;font:400 28px Mono;color:#fff}.p2tin .pr{color:#FF991C;margin-right:14px}'
            '#g2ct{display:inline-block;max-width:400px;overflow:hidden;white-space:nowrap}')


def g2_clear():
    """Terminal (ILUSTRASI): koreksi 2x masih salah -> /clear -> mulai dari awal. Kanan: hitungan koreksi -> kartu /rewind (mundur ke titik sebelum salah)."""
    t0, t1 = T('g2-clear')
    b = G('g2-clear', t0, t1)
    setup(b)
    b.css.append(TERM_CSS)
    tNgor = at('ngoreksi', 195)
    tD2 = at('D2 kali', 195.8)
    tMasih = at('masih salah', 196.8)
    tSlash = at('slash clear', 197.6)
    tTerus = at('terus mulai', 198.4)
    tAwal = at('dari awal', 199)
    tJuga = at('kamu juga bisa', 199.5)
    tRew = at('slash rewind', 200.5)
    tMundur = at('mundur', 201.7)
    tTitik = at('titik sebelum', 202.3)
    tSalah2 = at('dia salah', 203)

    ai = lambda wd: f'{kit.claude(36, 7)}<div class="ab"><div style="width:{wd[0]}%"></div><div style="width:{wd[1]}%"></div></div><span class="xk">{icon("x", 20, 3)}</span>'
    rows = [('me', '<span class="pr">&gt;</span>Rapikan tabel penjualan minggu ini', t0 + 0.2),
            ('ai', ai((88, 60)), t0 + 0.4),
            ('me', '<span class="pr">&gt;</span>Bukan gitu, kolom tanggalnya salah', tNgor - 0.1),
            ('ai', ai((80, 52)), tNgor + 0.35),
            ('me', '<span class="pr">&gt;</span>Urutkan dari yang terbaru', tD2 - 0.1),
            ('ai', ai((84, 46)), tMasih - 0.1)]
    lines = ''.join(f'<div class="p2ln" id="g2cl{k}" style="top:{94 + k * 78}px">{h}</div>' for k, (_, h, _) in enumerate(rows))
    b.glass(150, 170, 1000, 690,
            '<div class="p2tb"><i></i><i></i><i></i><span>Claude Code</span></div>' + lines +
            '<div class="abs" id="g2cn" style="left:0;right:0;top:250px;text-align:center">'
            f'<span class="chk" style="width:70px;height:70px;border-radius:20px">{icon("check", 40, 3)}</span>'
            '<div style="margin-top:22px;font:700 40px/1.2 Unbounded;letter-spacing:-.03em">Mulai dari awal</div>'
            '<div class="p2mut" style="margin-top:10px;font:400 26px Inter">percakapan baru, ingatan bersih</div></div>'
            '<div class="p2tin"><span class="pr">&gt;</span><span id="g2ct"></span><span class="p2caret"></span></div>',
            t=t0 + 0.12, cls='solid p2term', o={'ry': 22, 'rx': 6, 'z': -220, 'y': 30, 'd': 0.5}, i='g2cw')
    for k, (_, _, t) in enumerate(rows):
        if k < 2:
            b.anim('FADE', f'#g2cl{k}', t, 0.25)
        else:
            b.anim('IN', f'#g2cl{k}', t, {'y': 14, 'blur': 6, 'd': 0.3})
    b.type('#g2ct', tSlash + 0.05, '/clear', 16)
    b.js(f"OUT('.p2ln', {b.L(tTerus)}, {{y:-24, st:.04, d:.28}}); tl.set('#g2cn', {{autoAlpha:0}}, 0); IN('#g2cn', {b.L(tAwal - 0.35)}, {{y:20, s:.9}});"
         f"tl.to('#g2ct', {{maxWidth:0, duration:.25, ease:'power2.in'}}, F({b.L(tTerus + 0.1)}));")
    b.ilus('ILUSTRASI', t0 + 0.3)
    # kanan fase 1: hitungan koreksi
    b.glass(1250, 260, 560, None,
            '<div class="p2k">KAMU UDAH NGOREKSI</div>'
            '<div class="row" style="margin-top:14px;gap:10px;align-items:baseline"><div style="font:700 130px/1 Unbounded;letter-spacing:-.05em">'
            '<span class="goldtxt" id="g2cc">0</span></div><div style="font:700 64px Unbounded" class="am">×</div></div>'
            f'<div class="row" id="g2cm" style="margin-top:20px;gap:14px"><span class="xk" style="width:46px;height:46px;border-radius:13px">{icon("x", 26, 3)}</span>'
            '<span style="font:700 32px Inter">dan masih salah</span></div>'
            '<div id="g2cs" style="margin-top:30px;padding-top:24px;border-top:1.5px solid rgba(255,255,255,.1)">'
            '<div class="p2mut" style="font:400 22px Inter">ketik</div><div style="margin-top:8px;font:400 44px Mono;color:#FF991C">/clear</div></div>',
            t=tNgor - 0.2, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='g2ck')
    b.css.append('#g2ck{padding:34px 38px}')
    b.count('#g2cc', tNgor, 0, 1, 0.25, 'int')
    b.count('#g2cc', tD2, 1, 2, 0.25, 'int')
    b.js(f"tl.set('#g2cm,#g2cs', {{autoAlpha:0}}, 0); IN('#g2cm', {b.L(tMasih - 0.1)}, {{x:-20, y:0}}); IN('#g2cs', {b.L(tSlash - 0.1)}, {{y:14}});")
    b.lit('#g2ck', tSlash)
    b.out('#g2ck', tJuga - 0.2)
    # kanan fase 2: /rewind — garis waktu pesan, playhead mundur ke titik sebelum salah
    dots = ''
    for k in range(5):
        cls = 'g2rd bad' if k == 3 else 'g2rd'
        dots += f'<div class="{cls}" id="g2rd{k}" style="left:{k * 112}px"></div>'
    b.glass(1250, 250, 560, 470,
            '<div class="p2k">ATAU KETIK</div><div style="margin-top:8px;font:400 52px Mono;color:#FF991C">/rewind</div>'
            '<div class="p2mut" style="margin-top:10px;font:400 24px Inter">mundur ke titik sebelum dia salah</div>'
            f'<div class="abs" style="left:40px;top:300px;width:470px;height:60px"><div class="g2rl"></div>{dots}'
            '<div class="g2ph" id="g2ph" style="left:448px"></div></div>'
            '<div class="abs" id="g2rx" style="left:362px;top:372px;font:400 17px Mono;letter-spacing:.12em;color:#FF5A4E">SALAH</div>',
            t=tJuga - 0.05, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='g2rw')
    b.css.append('#g2rw{padding:34px 38px}'
                 '.g2rl{position:absolute;left:0;right:0;top:28px;height:4px;border-radius:2px;background:rgba(255,255,255,.16)}'
                 '.g2rd{position:absolute;top:18px;width:24px;height:24px;border-radius:50%;background:#2a2a2c;border:2px solid rgba(255,255,255,.4)}'
                 '.g2rd.bad{background:#FF5A4E;border-color:#FFB0A8;box-shadow:0 0 16px rgba(255,90,78,.7)}'
                 '.g2rd.dim{opacity:.25}'
                 '.g2ph{position:absolute;top:0;width:6px;height:60px;margin-left:9px;border-radius:3px;background:#FF991C;box-shadow:0 0 18px rgba(255,153,28,.9)}')
    b.js(f"tl.to('#g2cw', {{opacity:.4, duration:.4}}, F({b.L(tJuga)}));"
         f"tl.to('#g2ph', {{x:-{2 * 112}, duration:.8, ease:'power3.inOut'}}, F({b.L(tMundur)}));"
         f"ON('#g2rd3,#g2rd4', {b.L(tMundur + 0.5)}, 'dim'); PULSE('#g2rd2', {b.L(tTitik)}, 1.4);")
    b.lit('#g2rw', tTitik)
    b.build()


def g2_skill():
    """Sebelum dihapus, simpan pelajarannya -> instruksi / skill. Fase 2: skill = kumpulan instruksi siap pakai buat satu jenis tugas -> gak keulang."""
    t0, t1 = T('g2-skill')
    b = G('g2-skill', t0, t1)
    setup(b)
    tHapus = at('dihapus', 204.5)
    tMasuk = at('masukin dulu', 205.4)
    tPel = at('pelajarannya', 206)
    tIns = at('ke instruksi', 206.5)
    tSkill = at('atau skill', 207.5)
    tItu = at('skill itu', 208.6)
    tKum = at('kumpulan instruksi', 209.4)
    tSiap = at('siap pakai', 210.8)
    tSatu = at('satu jenis', 211.9)
    tKes = at('kesalahan yang sama', 214)
    tUlang = at('terulang', 216)

    h1 = b.head('Sebelum dihapus, [simpan pelajarannya]', t0 + 0.15, eyebrow='Tapi', y=60, size=52, hl=tPel)
    b.glass(170, 300, 560, 440,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:60px;height:60px;border-radius:17px">{icon("chat", 30)}</span>'
            '<div style="font:700 28px Inter">Percakapan tadi</div></div>'
            f'<div style="margin-top:26px;display:flex;flex-direction:column;gap:14px">{bars([78, 60, 86, 50], 2)}</div>',
            t=t0 + 0.3, cls='solid pad', o={'ry': 24, 'rx': 6, 'z': -220, 'y': 40}, i='g2sk')
    b.tile('trash', 640, 270, 96, t=tHapus - 0.1, cls='bad', i='g2st')
    b.el(f'<span class="tile on" style="width:50px;height:50px;border-radius:14px">{icon("spark", 26)}</span>'
         '<div><div class="p2k" style="color:rgba(10,10,10,.6)">PELAJARAN</div><div style="font:700 25px/1.2 Inter;color:#0A0A0A">Urutkan dari yang terbaru</div></div>',
         200, 600, 500, 96, cls='g2les', t=tMasuk - 0.1, a='IN', o={'y': 30, 's': 0.85, 'blur': 10}, i='g2sl')
    b.css.append('.g2les{display:flex;align-items:center;gap:18px;padding:0 24px;border-radius:24px;background:linear-gradient(165deg,#FFC27A,#FF991C);'
                 'box-shadow:0 0 40px rgba(255,153,28,.5),0 20px 50px rgba(0,0,0,.5)}.g2les .tile.on{background:#0A0A0A;color:#FF991C;border-color:#0A0A0A}')
    b.pulse('#g2sl', tPel + 0.1, 1.08)
    w1 = b.wire('M720 648 C900 648 920 380 1110 380', tIns - 0.2, dur=0.45)
    w2 = b.wire('M720 648 C900 648 920 600 1110 600', tSkill - 0.2, dur=0.45)
    b.glass(1120, 300, 620, 160,
            f'<div class="row" style="gap:22px;height:100%"><span class="tile" id="g2si" style="width:96px;height:96px;border-radius:26px">{icon("file", 46)}</span>'
            '<div><div style="font:700 36px Unbounded;letter-spacing:-.03em">Instruksi</div><div class="p2mut" style="font:400 24px Mono;margin-top:8px">CLAUDE.md</div></div></div>',
            t=tIns - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 30}, i='g2sa')
    b.glass(1120, 520, 620, 160,
            f'<div class="row" style="gap:22px;height:100%"><span class="tile" id="g2sj" style="width:96px;height:96px;border-radius:26px">{icon("book", 46)}</span>'
            '<div><div style="font:700 36px Unbounded;letter-spacing:-.03em">Skill</div><div class="p2mut" style="font:400 24px Inter;margin-top:8px">siap dipakai lagi</div></div></div>',
            t=tSkill - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 30}, i='g2sb')
    b.css.append('#g2sa,#g2sb{padding:0 30px}')
    b.lit('#g2sa', tIns + 0.25)
    b.lit('#g2si', tIns + 0.25)
    b.lit('#g2sb', tSkill + 0.25)
    b.lit('#g2sj', tSkill + 0.25)
    b.out(f'#{h1},#g2sk,#g2st,#g2sl,#{w1},#{w2},#g2sa,#g2sb', tItu - 0.25)
    # fase 2: definisi skill
    b.glass(360, 170, 1200, 470,
            f'<div class="row" style="gap:40px"><span class="tile on" style="width:170px;height:170px;border-radius:46px;flex:none">{icon("book", 86)}</span>'
            '<div><div class="p2k">SKILL ITU</div>'
            '<div id="g2sd1" style="margin-top:16px;font:700 54px/1.12 Unbounded;letter-spacing:-.04em">Kumpulan instruksi<br><span class="goldtxt" id="g2sd2">siap pakai</span></div>'
            '<div id="g2sd3" style="margin-top:20px;font:400 32px/1.3 Inter" class="p2mut">buat satu jenis tugas</div></div></div>'
            '<div class="row" id="g2sx" style="margin-top:44px;gap:14px;padding-top:30px;border-top:1.5px solid rgba(255,255,255,.1)">'
            '<span class="p2k" style="color:rgba(255,255,255,.5)">CONTOH</span>'
            '<span class="g2pill">Rapikan tabel penjualan</span></div>',
            t=tItu - 0.1, cls='solid pad', o={'ry': 0, 'rx': 16, 'z': -260, 'y': 50, 'd': 0.6}, i='g2sD')
    b.css.append('#g2sD{padding:44px 54px}'
                 '.g2pill{display:inline-flex;align-items:center;height:52px;padding:0 22px;border-radius:16px;background:rgba(255,255,255,.06);'
                 'border:1.5px solid rgba(255,255,255,.16);font:700 25px Inter}')
    b.js(f"tl.set('#g2sd1,#g2sd2,#g2sd3,#g2sx', {{autoAlpha:0}}, 0); IN('#g2sd1', {b.L(tKum - 0.15)}, {{y:18}});"
         f"IN('#g2sd2', {b.L(tSiap - 0.15)}, {{y:14, s:.85}}); IN('#g2sd3', {b.L(tSatu - 0.15)}, {{y:14}}); IN('#g2sx', {b.L(tSatu + 0.5)}, {{y:14}});")
    b.glass(510, 690, 900, 120,
            f'<div class="row" style="gap:22px;height:100%;justify-content:center"><span class="chk" id="g2sc" style="width:62px;height:62px;border-radius:18px">{icon("check", 36, 3)}</span>'
            '<span style="font:700 36px Inter">Kesalahan yang sama <span class="am">gak keulang</span></span></div>',
            t=tKes - 0.15, cls='solid', o={'ry': 0, 'rx': 14, 'z': -200, 'y': 30}, i='g2sz')
    b.lit('#g2sz', tUlang - 0.2)
    b.pulse('#g2sc', tUlang - 0.2, 1.2)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


# ═══════════════════════════ TRIK 4 · auto compact ═══════════════════════════
BAR_CSS = ('.p2trk{position:absolute;border-radius:22px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.14);overflow:hidden;'
           'box-shadow:inset 0 2px 0 rgba(255,255,255,.08),0 30px 70px rgba(0,0,0,.5)}'
           '.p2trk .fl{position:absolute;left:0;top:0;bottom:0;width:100%;transform-origin:0 50%;background:linear-gradient(90deg,#8a4a00,#E07A00 55%,#FF991C);'
           'box-shadow:0 0 30px rgba(255,153,28,.5)}'
           '.p2trk .rot{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(135deg,rgba(255,90,78,.55) 0 10px,rgba(255,90,78,.12) 10px 22px);'
           '-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%);mask-image:linear-gradient(90deg,transparent,#000 22%)}'
           '.p2tick{position:absolute;font:400 18px Mono;letter-spacing:.06em;color:rgba(255,255,255,.55);white-space:nowrap;transform:translateX(-50%)}'
           '.p2tick:before{content:"";position:absolute;left:50%;top:-18px;width:2px;height:12px;background:rgba(255,255,255,.3)}'
           '.p2mk{position:absolute;width:6px;border-radius:3px;background:#fff;box-shadow:0 0 18px rgba(255,255,255,.8)}'
           '.p2mk.bad{background:#FF5A4E;box-shadow:0 0 22px rgba(255,90,78,.9)}'
           '.p2mk.on{background:#FF991C;box-shadow:0 0 22px rgba(255,153,28,.9)}')


def track(b, x, y, w, h, bid, ticks, t, rot=None):
    """bar context 0..1 juta token. ticks = [(frac, label)]. id: {bid}T track, {bid}F fill, {bid}R zona."""
    rz = (f'<div class="rot x" id="{bid}R" style="left:{rot[0] * w:.0f}px;width:{(rot[1] - rot[0]) * w:.0f}px"></div>' if rot else '')
    b.raw(f'<div class="p2trk x" id="{bid}T" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="fl" id="{bid}F"></div>{rz}</div>')
    tk = ''.join(f'<div class="p2tick" style="left:{x + fr_ * w:.0f}px;top:{y + h + 26}px">{esc(lb)}</div>' for fr_, lb in ticks)
    b.raw(f'<div class="x" id="{bid}K">{tk}</div>')
    b.js(f"gsap.set('#{bid}F', {{scaleX:0}}); IN('#{bid}T', {b.L(t)}, {{y:20, s:.96}}); FADE('#{bid}K', {b.L(t + 0.2)}, .4);")
    if rot:
        b.js(f"tl.set('#{bid}R', {{autoAlpha:0}}, 0);")


def g2_compact():
    """Fase 1: percakapan kepanjangan -> otomatis diringkas = auto compact. Fase 2 (versi lama): bar 1 juta, ringkasan baru jalan dekat 1 juta,
    keburu masuk zona ingatan kotor."""
    t0, t1 = T('g2-compact')
    b = G('g2-compact', t0, t1)
    setup(b)
    b.css.append(BAR_CSS)
    tOto = at('otomatis meringkasnya', 220.8)
    tRing = at('meringkasnya', 221.5)
    tFit = at('fitur ini', 222.5)
    tAuto = at('auto compact', 223.8)
    tLama = at('versi lama', 224.9)
    tRk = at('ringkasan ini', 225.5)
    tJalan = at('baru jalan', 226.3)
    tHamp = at('hampir 1 juta', 227.7)
    tJuta = at('1 juta token', 228)
    tKeg = at('kegedean', 229.2)
    tKebu = at('keburu masuk', 230.6)
    tZona = at('zona ingatan', 231.5)
    tKotor = at('kotor tadi', 232)

    # fase 1
    ws = [72, 54, 86, 48, 66, 80, 58, 74, 50, 68, 62, 84, 46, 70, 56, 78]
    bub = ''.join(f'<div class="p2bub{" me" if k % 2 else ""} g2cb" style="width:{w}%"></div>' for k, w in enumerate(ws))
    b.glass(300, 190, 600, 660,
            f'<div class="row" style="gap:14px"><span class="tile" style="width:54px;height:54px;border-radius:15px">{icon("chat", 28)}</span>'
            '<div style="font:700 26px Inter">Percakapan kepanjangan</div></div>'
            f'<div style="margin-top:26px;height:500px;overflow:hidden"><div id="g2cq" style="display:flex;flex-direction:column;gap:18px">{bub}</div></div>'
            '<div class="abs g2sum" id="g2cs2" style="left:40px;right:40px;top:250px">'
            f'<div class="row" style="gap:14px"><span class="tile on" style="width:56px;height:56px;border-radius:16px">{icon("layers", 30)}</span>'
            '<div style="font:700 30px Unbounded;color:#0A0A0A">Ringkasan</div></div>'
            '<div style="margin-top:20px;display:flex;flex-direction:column;gap:12px"><i></i><i style="width:76%"></i><i style="width:58%"></i></div></div>',
            t=t0 + 0.05, cls='solid pad', o={'ry': 22, 'rx': 6, 'z': -220, 'y': 30, 'd': 0.5}, i='g2cg')
    b.css.append('.g2sum{padding:30px 32px;border-radius:24px;background:linear-gradient(165deg,#FFC27A,#FF991C);box-shadow:0 0 50px rgba(255,153,28,.5)}'
                 '.g2sum i{display:block;height:16px;border-radius:8px;background:rgba(10,10,10,.35)}'
                 '.g2sum .tile.on{background:#0A0A0A;color:#FF991C;border-color:#0A0A0A}')
    b.js(f"IN('#g2cq .g2cb', {b.L(t0 + 0.25)}, {{y:16, st:.07, blur:4, d:.3}});"
         f"tl.to('#g2cq', {{y:-130, duration:1.3, ease:'power1.inOut'}}, F({b.L(t0 + 0.7)}));"
         f"tl.to('#g2cq .g2cb', {{scaleY:0, y:(i)=>300-i*36, autoAlpha:0, duration:.5, ease:'power3.in', stagger:.03}}, F({b.L(tRing - 0.1)}));"
         f"tl.set('#g2cs2', {{autoAlpha:0}}, 0); IN('#g2cs2', {b.L(tRing + 0.35)}, {{y:0, s:.6, d:.5, ease:'back.out(1.6)'}});")
    b.el(f'<span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("zap", 42)}</span>'
         '<div><div class="p2k">CLAUDE</div><div style="font:700 40px/1.15 Unbounded;letter-spacing:-.03em;margin-top:6px">otomatis<br>ngeringkas</div></div>',
         1020, 380, None, None, cls='row', t=tOto - 0.1, a='IN', o={'x': 30, 'y': 0, 'blur': 10}, style='gap:26px', i='g2co')
    b.css.append('#g2co{gap:26px}')
    h = b.head('Fitur ini namanya [auto compact]', tFit - 0.1, y=56, size=56, hl=tAuto)
    b.out('#g2cg,#g2co', tLama - 0.45)
    # fase 2: versi lama
    jalan = 0.967
    track(b, 160, 470, 1600, 96, 'g2b', [(0, '0'), (.25, '250 ribu'), (.5, '500 ribu'), (.75, '750 ribu'), (1, '1 juta token')], tLama - 0.2,
          rot=(0.2, 1.0))
    b.el('<i></i>VERSI LAMA', 160, 340, cls='eyb', t=tLama - 0.1, o={'y': 14}, i='g2bl')
    b.js(f"tl.to('#g2bF', {{scaleX:{jalan}, duration:{tJuta + 0.3 - tJalan:.2f}, ease:'power1.inOut'}}, F({b.L(tJalan)}));")
    mx = 160 + 1600 * jalan
    b.raw(f'<div class="p2mk x" id="g2bm" style="left:{mx - 3:.0f}px;top:444px;height:148px"></div>')
    b.anim('FADE', '#g2bm', tRk, 0.3)
    b.el('<div class="p2k" style="color:rgba(255,255,255,.6);text-align:right">RINGKASAN BARU JALAN</div>'
         '<div style="margin-top:8px;font:700 38px/1.1 Unbounded;letter-spacing:-.03em;text-align:right">hampir <span class="goldtxt">1 juta</span> token</div>',
         1060, 318, 700, None, cls='', t=tHamp - 0.1, a='IN', o={'y': 16}, i='g2bt')
    b.lit('#g2bm', tKeg, 'bad')
    b.pulse('#g2bt', tKeg, 1.06)
    b.js(f"FADE('#g2bR', {b.L(tKebu)}, .6);")
    b.el(f'<span class="tile bad" style="width:64px;height:64px;border-radius:18px">{icon("brain", 32)}</span>'
         '<div style="font:700 34px/1.15 Inter">Keburu masuk <span style="color:#FF5A4E">zona ingatan kotor</span></div>',
         560, 690, None, None, cls='row', t=tZona - 0.25, a='IN', o={'y': 20}, style='gap:20px', i='g2bz')
    b.pulse('#g2bz', tKotor)
    b.build()


def w2_400k():
    """Plate ASLI docs model-config: 'Compaction near 400K on a 1M model'. Kanan: batas bawaan turun dari ±1 juta ke ±400 ribu -> update Claude Code."""
    t0, t1 = T('w2-400k')
    b = G('w2-400k', t0, t1)
    setup(b)
    b.css.append(BAR_CSS)
    tTer = at('terbaru', 233)
    tBatas = at('batas bawaan', 233.8)
    tTurun = at('diturunin', 235)
    t400 = at('400 ribu', 236.5)
    tUpd = at('update dulu', 238)
    w = b.window('p2-compact', 100, 160, 1000, 690, t0 + 0.05, url='code.claude.com/docs/en/model-config', ry=9, rx=3, view=(712, 260, 1.25))
    w.box(tTer + 0.1, 'Compaction near 400K on a 1M model', pad=8)
    w.mark(t400 - 0.15, 'so your session compacts near 400K tokens', d=0.5)
    b.srcpill('code.claude.com · Model configuration', 130, 880, t0 + 0.5)
    b.glass(1190, 210, 630, None,
            '<div class="p2k">VERSI TERBARU · BATAS BAWAAN</div>'
            '<div class="abs" style="left:38px;right:38px;top:150px;height:60px"><div class="p2trk" style="left:0;right:0;top:0;height:60px;border-radius:16px">'
            '<div class="fl" id="w2kF"></div></div>'
            '<div class="p2mk on" id="w2km" style="left:0;top:-14px;height:88px"></div></div>'
            '<div class="abs" style="left:38px;top:236px;font:400 17px Mono;color:rgba(255,255,255,.5)">0</div>'
            '<div class="abs" style="right:38px;top:236px;font:400 17px Mono;color:rgba(255,255,255,.5)">1 juta</div>'
            '<div class="abs" id="w2kl" style="left:38px;top:290px"><span class="p2mut" style="font:400 24px Inter">sekitar</span>'
            '<div style="font:700 66px/1.05 Unbounded;letter-spacing:-.04em"><span class="goldtxt" id="w2kn">967 ribu</span></div>'
            '<div style="font:700 26px Inter;margin-top:6px">token</div></div>',
            t=tTer - 0.1, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w2kc')
    b.css.append('#w2kc{height:470px;padding:34px 38px}')
    b.js(f"gsap.set('#w2kF', {{scaleX:.967}}); gsap.set('#w2km', {{x:{554 * 0.967:.0f}}});"
         f"tl.to('#w2kF', {{scaleX:.4, duration:.9, ease:'power3.inOut'}}, F({b.L(tTurun)}));"
         f"tl.to('#w2km', {{x:{554 * 0.4:.0f}, duration:.9, ease:'power3.inOut'}}, F({b.L(tTurun)}));"
         f"tl.set('#w2kl', {{autoAlpha:0}}, 0); IN('#w2kl', {b.L(tBatas)}, {{y:14}});")
    b.count('#w2kn', tTurun, 967, 400, 1.0, "v=>Math.round(v)+' ribu'")
    b.lit('#w2kc', t400)
    b.chip('Update dulu Claude Code kamu', 1190, 720, t=tUpd - 0.15, ic='refresh', cls='on', i='w2ku')
    b.build()


def g2_autocmd():
    """Atur sendiri: ketik /autocompact + batas (contoh 200k, ILUSTRASI) -> batas lebih rendah -> berguna buat tugas panjang yang ditinggal semalaman."""
    t0, t1 = T('g2-autocmd')
    b = G('g2-autocmd', t0, t1)
    setup(b)
    b.css.append(BAR_CSS)
    tNgatur = at('ngatur sendiri', 240.6)
    tSlash = at('slash auto', 241.9)
    tTulis = at('tulis batas', 243.3)
    tRendah = at('lebih rendah', 245.3)
    tBerg = at('berguna banget', 245.8)
    tTugas = at('tugas panjang', 246.8)
    tTing = at('tinggal semalaman', 248)
    b.el('<i></i>MAU NGATUR SENDIRI?', 360, 120, cls='eyb', t=tNgatur - 0.15, o={'y': 14})
    b.el('<span class="pr">&gt;</span><span id="g2at"></span><span class="am" id="g2av"></span><span class="p2caret"></span>',
         360, 190, 1200, None, cls='prompt', t=t0 + 0.3, a='IN3', o={'ry': 0, 'rx': 18, 'z': -200, 'y': 30}, style='font-size:44px;padding:30px 36px', i='g2ap')
    b.type('#g2at', tSlash - 0.1, '/autocompact', 20)
    b.type('#g2av', tTulis + 0.15, ' 200k', 9)
    b.el('ketik perintahnya, terus tulis batas yang kamu mau', 360, 340, 1200, None, cls='p2mut', t=tTulis - 0.1, a='IN', o={'y': 12},
         style='font:400 26px Inter;text-align:center')
    track(b, 360, 470, 1200, 70, 'g2u', [(0, '0'), (.2, '200 ribu'), (.4, '400 ribu'), (1, '1 juta token')], t0 + 0.45)
    b.raw('<div class="p2mk on x" id="g2um" style="left:357px;top:450px;height:110px"></div>')
    b.js(f"gsap.set('#g2uF', {{scaleX:.4}}); gsap.set('#g2um', {{x:{1200 * 0.4:.0f}}}); FADE('#g2um', {b.L(t0 + 0.5)}, .3);"
         f"tl.to('#g2uF', {{scaleX:.2, duration:.8, ease:'power3.inOut'}}, F({b.L(tRendah - 0.1)}));"
         f"tl.to('#g2um', {{x:{1200 * 0.2:.0f}, duration:.8, ease:'power3.inOut'}}, F({b.L(tRendah - 0.1)}));")
    b.el('<span class="p2k">BATAS LEBIH RENDAH</span>', 610, 420, None, None, t=tRendah, a='IN', o={'x': -20, 'y': 0}, i='g2ul')
    b.glass(510, 660, 900, None,
            f'<div class="row" style="gap:26px"><span class="tile" id="g2ui" style="width:92px;height:92px;border-radius:26px">{icon("clock", 46)}</span>'
            '<div><div style="font:700 34px/1.2 Inter">Berguna banget buat <span class="am">tugas panjang</span></div>'
            '<div id="g2us" class="p2mut" style="margin-top:8px;font:400 27px Inter">yang kamu tinggal semalaman</div></div></div>',
            t=tBerg - 0.15, cls='solid pad', o={'ry': 0, 'rx': 14, 'z': -200, 'y': 30}, i='g2uc')
    b.js(f"tl.set('#g2us', {{autoAlpha:0}}, 0); IN('#g2us', {b.L(tTing - 0.2)}, {{y:12}});")
    b.lit('#g2uc', tTugas)
    b.lit('#g2ui', tTing)
    b.ilus('ILUSTRASI · 200K = CONTOH', t0 + 0.4)
    b.build()


def a2_untung():
    """Muka. Kiri: 'Ada untung ruginya'. Kanan: makin sering diringkas -> detail ikut kebuang. Kiri fase 2: coba dulu, lihat yang cocok."""
    t0, t1 = T('a2-untung')
    f = Face('a2-untung', t0, t1)
    setup(f)
    tMem = at('memang ada', 249)
    tUnt = at('untuk ruginya', 249.6)
    tRugi = at('ruginya', 249.9)
    tMakin = at('makin sering', 250.9)
    tDir = at('diringkas', 251.5)
    tBany = at('makin banyak detail', 252)
    tKeb = at('kebuang', 253.7)
    tJadi = at('jadi coba', 254.3)
    tCoba = at('coba dulu', 254.7)
    tCocok = at('cocok buat', 256.5)

    f.shade(SHADE_L, t=t0 + 0.1)
    f.kw([('Memang', 0), ('ada', 0), ('untung', 1), ('ruginya', 1)], 64, 320,
         [tMem - 0.05, tMem + 0.2, tUnt - 0.05, tRugi - 0.05], w=480, size=64, out=tJadi - 0.2)
    f.shade(SHADE_R, t=tMakin - 0.4)
    chips = ['nama file', 'keputusan', 'angka', 'alasan']
    ch = ''.join(f'<span class="a2ud" id="a2ud{k}">{c}</span>' for k, c in enumerate(chips))
    f.glass(1420, 250, 440, None,
            f'<div class="row" style="gap:16px"><span class="tile" style="width:60px;height:60px;border-radius:17px">{icon("layers", 30)}</span>'
            '<div class="p2k">MAKIN SERING<br>DIRINGKAS</div></div>'
            f'<div style="margin-top:26px;display:flex;flex-wrap:wrap;gap:12px">{ch}</div>'
            '<div id="a2ut" style="margin-top:26px;font:700 30px/1.25 Inter">makin banyak detail yang <span style="color:#FF5A4E">ikut kebuang</span></div>',
            t=tMakin - 0.15, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a2uc')
    f.css.append('.a2ud{display:inline-flex;align-items:center;height:48px;padding:0 18px;border-radius:14px;background:rgba(255,255,255,.08);'
                 'border:1.5px solid rgba(255,255,255,.18);font:700 22px Inter}.a2ud.bad{border-color:rgba(255,90,78,.8);color:#FF5A4E}')
    f.js(f"IN('.a2ud', {f.L(tDir - 0.1)}, {{y:12, st:.08, blur:4}}); tl.set('#a2ut', {{autoAlpha:0}}, 0); IN('#a2ut', {f.L(tBany - 0.1)}, {{y:12}});"
         f"ON('#a2ud1,#a2ud3', {f.L(tKeb - 0.5)}, 'bad');"
         f"tl.to('#a2ud1,#a2ud3', {{y:70, rotation:14, autoAlpha:0, duration:.5, ease:'power2.in', stagger:.08}}, F({f.L(tKeb - 0.05)}));")
    f.glass(64, 330, 480, None,
            f'<div class="row" style="gap:18px"><span class="chk" style="width:60px;height:60px;border-radius:17px">{icon("check", 34, 3)}</span>'
            '<div class="p2k">JADI</div></div>'
            '<div style="margin-top:20px;font:700 42px/1.15 Unbounded;letter-spacing:-.035em">Coba dulu</div>'
            '<div id="a2uk" class="p2mut" style="margin-top:14px;font:400 28px/1.35 Inter">terus lihat mana yang <span class="am">cocok buat kerjaan kamu</span></div>',
            t=tCoba - 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a2uj')
    f.js(f"tl.set('#a2uk', {{autoAlpha:0}}, 0); IN('#a2uk', {f.L(tCocok - 0.6)}, {{y:12}});")
    f.lit('#a2uj', tCocok)
    f.build()


# ═══════════════════════════ TRIK 5 · cara nulis larangan ═══════════════════════════
def g2_kapital():
    """Banyak orang nulis larangan pakai huruf kapital: file instruksi (ILUSTRASI) dengan NEVER & IMPORTANT."""
    t0, t1 = T('g2-kapital')
    b = G('g2-kapital', t0, t1)
    setup(b)
    tBany = at('Banyak orang', 262)
    tKap = at('huruf kapital', 264)
    tNever = at('never atau', 265.8)
    tImp = at('important Menurut', 266.8)
    b.head('Banyak orang nulis larangan pakai [huruf kapital]', tBany - 0.1, eyebrow='Larangan', y=60, size=50, hl=tKap)
    b.glass(420, 270, 1080, 500,
            f'<div class="row" style="gap:16px;padding-bottom:22px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
            f'<span class="tile" style="width:56px;height:56px;border-radius:16px">{icon("file", 28)}</span>'
            '<div style="font:400 26px Mono;color:rgba(255,255,255,.75)">CLAUDE.md</div></div>'
            '<div id="g2kl0" class="g2kl" style="margin-top:34px;position:relative"><span id="g2ka">jangan ubah folder klien.</span>'
            '<span id="g2kb" style="position:absolute;left:0;top:0;font-weight:700">JANGAN UBAH FOLDER KLIEN!</span></div>'
            '<div id="g2kl1" class="g2kl" style="margin-top:22px"><span class="p2cap">NEVER</span> hapus file apa pun.</div>'
            '<div id="g2kl2" class="g2kl" style="margin-top:22px"><span class="p2cap">IMPORTANT:</span> CEK ULANG SEMUA ANGKA.</div>',
            t=tBany + 0.2, cls='solid pad', o={'ry': 0, 'rx': 16, 'z': -260, 'y': 50, 'd': 0.6}, i='g2kd')
    b.css.append('#g2kd{padding:34px 44px}.g2kl{font:400 40px/1.25 Mono;color:#ececec;white-space:nowrap}')
    tIns = at('di instruksi', 263.2)
    b.js(f"tl.set('#g2kl0,#g2kb', {{autoAlpha:0}}, 0); IN('#g2kl0', {b.L(tIns)}, {{x:-20, y:0}});"
         f"tl.to('#g2ka', {{autoAlpha:0, duration:.2}}, F({b.L(tKap + 0.2)})); tl.fromTo('#g2kb', {{autoAlpha:0, scale:1.15}}, {{autoAlpha:1, scale:1, duration:.3, ease:'back.out(2)', immediateRender:false}}, F({b.L(tKap + 0.2)}));")
    b.js(f"tl.set('#g2kl1,#g2kl2', {{autoAlpha:0}}, 0); IN('#g2kl1', {b.L(tNever - 0.15)}, {{x:-30, y:0, s:1.06}}); IN('#g2kl2', {b.L(tImp - 0.2)}, {{x:-30, y:0, s:1.06}});")
    b.pulse('#g2kl1 .p2cap', tNever + 0.25, 1.15)
    b.pulse('#g2kl2 .p2cap', tImp + 0.1, 1.15)
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


def w2_never():
    """Plate ASLI: panduan prompt Fable 5.2 ('never' = absolut) lalu best practices Claude Code (IMPORTANT/caps -> over-apply)."""
    t0, t1 = T('w2-never')
    b = G('w2-never', t0, t1)
    setup(b)
    tMod = at('model terbaru', 268.5)
    tKata = at('kata never', 269.9)
    tMut = at('aturan mutlak', 271)
    tTerus = at('Terus kata', 272)
    tImp = at('important itu', 272.8)
    tKap = at('kapital bikin', 274.4)
    tNer = at('nerapin', 275.6)
    tKeb = at('kebablasan', 276.7)
    w1 = b.window('p2-never', 100, 170, 980, 640, t0 + 0.05, url='platform.claude.com/docs/…/prompting-claude-fable-5-2', ry=9, rx=3,
                  view=(560, 290, 1.2))
    w1.focus(tKata - 0.5, 'The model treats an instruction that contains', z=1.75, dx=-60, dy=20)
    w1.mark(tKata - 0.05, 'The model treats an instruction that contains', d=0.45)
    w1.mark(tMut - 0.1, 'as absolute', d=0.35)
    sp1 = b.srcpill('platform.claude.com · panduan prompt Fable 5.2', 120, 860, t0 + 0.5)
    b.glass(1170, 270, 650, None,
            '<div class="p2k">MENURUT ANTHROPIC</div>'
            '<div style="margin-top:20px;font:700 44px/1.2 Unbounded;letter-spacing:-.03em">Kata <span class="p2cap">NEVER</span></div>'
            '<div id="w2nm" style="margin-top:14px;font:700 44px/1.2 Unbounded;letter-spacing:-.03em">dianggap <span class="goldtxt">aturan mutlak</span></div>',
            t=tKata - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w2nc')
    b.css.append('#w2nc{padding:40px 44px}')
    b.js(f"tl.set('#w2nm', {{autoAlpha:0}}, 0); IN('#w2nm', {b.L(tMut - 0.15)}, {{y:16}});")
    b.lit('#w2nc', tMut + 0.2)
    w1.out(tTerus - 0.15)
    b.out(f'#w2nc,#{sp1}', tTerus - 0.15)
    # fase 2: best practices
    w2 = b.window('p2-caps', 840, 170, 980, 640, tTerus, url='code.claude.com/docs/en/best-practices', ry=-9, rx=3, view=(712, 300, 1.45))
    w2.mark(tImp - 0.05, 'Add IMPORTANT or ALL CAPS to instructions Claude keeps missing', d=0.4, step=0.15)
    w2.focus(tKap - 0.3, 'piling on emphasis mostly makes Claude over-apply the rule', z=1.9, dx=-50)
    w2.mark(tNer - 0.1, 'piling on emphasis mostly makes Claude over-apply the rule', d=0.5)
    b.srcpill('code.claude.com · Best practices', 860, 860, tTerus + 0.4)
    b.glass(100, 280, 660, None,
            '<div class="p2k">KATA <span style="color:#fff">IMPORTANT</span> DITULIS KAPITAL</div>'
            f'<div class="row" style="margin-top:24px;gap:20px">{kit.claude(70, 15)}'
            '<div style="font:700 40px/1.18 Unbounded;letter-spacing:-.03em">Claude nerapin<br>aturannya</div></div>'
            '<div id="w2nk" style="margin-top:18px;font:700 58px/1.1 Unbounded;letter-spacing:-.04em;color:#FF5A4E">kebablasan</div>',
            t=tKap - 0.1, cls='solid pad', o={'ry': 26, 'rx': 6, 'z': -220, 'y': 40}, i='w2nd')
    b.css.append('#w2nd{padding:40px 44px}')
    b.js(f"tl.set('#w2nk', {{autoAlpha:0}}, 0); IN('#w2nk', {b.L(tKeb - 0.15)}, {{x:-30, y:0, s:1.1}});")
    b.lit('#w2nd', tKeb, 'bad')
    b.build()


def g2_tulis():
    """Jadi: (1) kasih alasan di tiap aturan, (2) tulis apa yang harus dilakuin. Contoh: 'Jangan pernah hapus file' dicoret -> 'Tanya saya dulu sebelum kamu hapus file'."""
    t0, t1 = T('g2-tulis')
    b = G('g2-tulis', t0, t1)
    setup(b)
    tKasih = at('kasih alasan', 277.9)
    tAlasan = at('alasan di', 278.2)
    tAtau = at('Kalau tulis', 279.8)
    tHarus = at('harus dilakukan', 281)
    tMis = at('Misalnya', 281.9)
    tJangan = at('jangan tulis', 282.6)
    tJP = at('jangan pernah', 283.3)
    tFile = at('file Tulis', 284.2)
    tTulis = at('Tulis aja', 284.5)
    tTanya = at('tanya dulu', 285)
    b.el('<i></i>JADI, CARA NULIS LARANGAN', 0, 90, 1920, None, cls='', t=t0 + 0.1, a='IN', o={'y': 14},
         style='display:flex;justify-content:center', i='g2te')
    b.css.append('#g2te i{width:9px;height:9px;border-radius:50%;background:#FF991C;box-shadow:0 0 12px #FF991C;margin-right:12px}'
                 '#g2te{font:400 17px Mono;letter-spacing:.14em;color:rgba(255,255,255,.72);align-items:center}')
    sid = b.numcards([dict(icon='help', label='Kasih alasan di tiap aturan', t=tKasih - 0.05, on=tAlasan + 0.1),
                      dict(icon='check', label='Tulis apa yang harus dilakuin', t=tAtau + 0.2, on=tHarus)],
                     cy=540, w=460, h=480, gap=150, flip=True, label_size=32)
    b.el('atau', 935, 520, None, None, t=tAtau - 0.05, a='POP', style='font:700 30px Unbounded;color:rgba(255,255,255,.6)', i='g2ta')
    b.out(f'#{sid}f0,#{sid}f1,#g2ta,#g2te', tMis - 0.1)
    # fase 2: contoh
    b.glass(330, 220, 1260, 230,
            f'<div class="row" style="gap:18px"><span class="xk" style="width:46px;height:46px;border-radius:13px">{icon("x", 26, 3)}</span>'
            '<span class="p2k" style="color:#FF5A4E">JANGAN TULIS</span></div>'
            '<div style="margin-top:22px"><span id="g2tq" style="position:relative;display:inline-block;font:700 52px/1.15 Unbounded;letter-spacing:-.03em">'
            '“Jangan pernah hapus file.”<div class="strike" id="g2tk" style="left:-10px;top:52%;width:calc(100% + 20px)"></div></span></div>',
            t=tJangan - 0.1, cls='solid pad', o={'ry': 0, 'rx': 16, 'z': -220, 'y': 40}, i='g2tA')
    b.css.append('#g2tA,#g2tB{padding:36px 48px}')
    b.js(f"tl.set('#g2tq', {{autoAlpha:0}}, 0); IN('#g2tq', {b.L(tJP - 0.15)}, {{y:16}}); STRIKE('#g2tk', {b.L(tFile)});"
         f"tl.to('#g2tA', {{opacity:.5, duration:.4}}, F({b.L(tTulis)}));")
    b.glass(330, 510, 1260, 260,
            f'<div class="row" style="gap:18px"><span class="chk" style="width:46px;height:46px;border-radius:13px">{icon("check", 26, 3)}</span>'
            '<span class="p2k">TULIS AJA</span></div>'
            '<div style="margin-top:22px;font:700 50px/1.18 Unbounded;letter-spacing:-.03em;min-height:120px"><span id="g2tt"></span><span class="p2caret"></span></div>',
            t=tTulis - 0.15, cls='solid pad', o={'ry': 0, 'rx': 16, 'z': -220, 'y': 40}, i='g2tB')
    b.type('#g2tt', tTanya - 0.15, '“Tanya dulu sebelum kamu hapus file.”', 30)
    b.lit('#g2tB', tTanya + 0.4)
    b.ilus('CONTOH', t0 + 0.4)
    b.build()


def a2_izin():
    """Muka. Kiri: 'Beneran gak boleh terjadi?' -> kartu gembok 'Taruh di pengaturan izin, bukan di instruksi'. Kanan: chip 'Dibahas lagi di level 3'."""
    t0, t1 = T('a2-izin')
    f = Face('a2-izin', t0, t1)
    setup(f)
    tBen = at('beneran nggak', 287.9)
    tNg = at('nggak boleh', 288.3)
    tTer = at('terjadi sama', 288.7)
    tSek = at('sama sekali', 289)
    tTaruh = at('taruh aturannya', 289.7)
    tPeng = at('pengaturan izin', 290.8)
    tBukan = at('bukan di instruksi', 292)
    tIns = at('instruksi Persoalan', 292.3)
    tLevel = at('level ketiga', 294.4)
    tPers = at('Persoalan', 292.8)

    f.shade(SHADE_L, t=t0 + 0.1)
    f.kw([('Beneran', 0), ('gak', 1), ('boleh', 1), ('terjadi', 0), ('sama', 0), ('sekali?', 0)], 64, 300,
         [tBen - 0.05, tNg - 0.05, tNg + 0.2, tTer - 0.05, tSek - 0.05, tSek + 0.25], w=490, size=58, out=tTaruh - 0.25)
    f.glass(64, 300, 490, None,
            f'<div class="row" style="gap:18px"><span class="tile on" id="a2it" style="width:76px;height:76px;border-radius:22px">{icon("lock", 38)}</span>'
            '<div class="p2k">TARUH ATURANNYA DI</div></div>'
            '<div id="a2ip" style="margin-top:22px;font:700 46px/1.12 Unbounded;letter-spacing:-.04em"><span class="goldtxt">Pengaturan izin</span></div>'
            '<div id="a2ib" style="margin-top:20px;font:400 30px Inter" class="p2mut">bukan di <span style="position:relative;display:inline-block">instruksi'
            '<div class="strike" id="a2ik" style="left:-6px;top:55%;width:calc(100% + 12px)"></div></span></div>',
            t=tTaruh - 0.1, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a2ic')
    f.js(f"tl.set('#a2ip,#a2ib', {{autoAlpha:0}}, 0); IN('#a2ip', {f.L(tPeng - 0.15)}, {{y:16}}); IN('#a2ib', {f.L(tBukan - 0.15)}, {{y:12}});"
         f"STRIKE('#a2ik', {f.L(tIns + 0.05)});")
    f.lit('#a2ic', tPeng + 0.3)
    f.pulse('#a2it', tPeng + 0.3, 1.12)
    f.shade(SHADE_R, t=tPers - 0.4)
    f.chip('Dibahas lagi di level 3', 1420, 640, t=tPers - 0.05, ic='layers', cls='sm', i='a2il')
    f.lit('#a2il', tLevel - 0.1)
    f.build()


ALL = [a2_kotor, g2_token, w2_boolean, a2_fokus, g2_clear, g2_skill, g2_compact, w2_400k, g2_autocmd, a2_untung,
       g2_kapital, w2_never, g2_tulis, a2_izin]
