#!/usr/bin/env python3
"""Agen 8 — trik 35–39 + penutup + kartu akhir (k35 1182,8 → 1371,1).
Plate asli: p8-goal (docs /goal), p8-wf-ultra + p8-wf-scale (docs workflows), p8-advisor (docs advisor), p8-projects (docs Claude Code Projects).
Logo kartu akhir = file resmi brand kit (assets/img/digifana-logo.svg) dipasang lewat <img>, gak digambar ulang."""
import math
import os
import shutil

from core import at, P
from kit import Face, esc, claude
from icons import icon
from nate import G
from timeline import T

# logo resmi → assets/media/p8/ (write_comp cuma nautin file dari assets/media)
_LOGO_SRC = P / 'assets/img/digifana-logo.svg'
_LOGO = P / 'assets/media/p8/digifana-logo.svg'
_LOGO.parent.mkdir(parents=True, exist_ok=True)
if _LOGO_SRC.exists() and (not _LOGO.exists() or _LOGO.read_bytes() != _LOGO_SRC.read_bytes()):
    shutil.copyfile(_LOGO_SRC, _LOGO)

SHADE_L = 'linear-gradient(90deg,rgba(6,6,6,.80) 0%,rgba(6,6,6,.40) 24%,rgba(6,6,6,0) 34%)'
SHADE_R = 'linear-gradient(270deg,rgba(6,6,6,.80) 0%,rgba(6,6,6,.40) 22%,rgba(6,6,6,0) 32%)'
SHADE_LR = ('linear-gradient(90deg,rgba(6,6,6,.80) 0%,rgba(6,6,6,.40) 22%,rgba(6,6,6,0) 32%,rgba(6,6,6,0) 70%,'
            'rgba(6,6,6,.40) 80%,rgba(6,6,6,.80) 100%)')


# ═══════════════════════════ helper lokal ═══════════════════════════
def done(b):
    """build + buang media dobel (plate sama 2x → os.link FileExistsError)."""
    b.media = list(dict.fromkeys(b.media))
    b.build()


def custom_out(b, lead=0.22, d=0.16):
    """ganti auto-out bawaan biar elemen yang nempel ke kata mepet akhir beat sempat kebaca."""
    b.auto_out = False
    b.js(f"OUT('.x', {max(b.dur - lead, 0):.3f}, {{y:-14, d:{d}}});")


def iso_lit(b, sid, k, t, n, lift=46):
    """lapis k nyala + naik dikit di tempat (iso_on bawaan geser lapis keluar bingkai)."""
    b.js(f"ON('#{sid}L{k}', {b.L(t)}); tl.to('#{sid}L{k}', {{z:{lift}, duration:.6, ease:'back.out(1.4)'}}, F({b.L(t)}));"
         f"ON('#{sid}T{k}', {b.L(t)}, 'labon'); PULSE('#{sid}T{k}', {b.L(t)});")
    for i in range(n):
        if i != k:
            b.js(f"tl.to('#{sid}L{i}', {{opacity:.5, z:0, duration:.4}}, F({b.L(t)})); OFF('#{sid}L{i}', {b.L(t)});"
                 f"tl.to('#{sid}T{i}', {{opacity:.45, duration:.4}}, F({b.L(t)}));")
    b.js(f"tl.to('#{sid}L{k}, #{sid}T{k}', {{opacity:1, duration:.3}}, F({b.L(t)}));")


def term(text_id, prompt='&gt;', pre='', size=34):
    """isi kotak terminal: prompt amber + teks (span id buat b.type)."""
    return (f'<div style="display:flex;align-items:center;gap:18px;height:100%;font:400 {size}px/1 Mono;color:#ececec">'
            f'<span class="am">{prompt}</span><span>{pre}<span id="{text_id}"></span><i class="p8cur"></i></span></div>')


CSS_COMMON = ('.p8cur{display:inline-block;width:3px;height:1.05em;background:#FF991C;vertical-align:-.18em;margin-left:6px}'
              '.p8row{display:flex;align-items:center;gap:16px}')


# ═══════════════════════════ T35 /goal ═══════════════════════════
def g8_goal():
    """Garis finis diketik di /goal → Claude jalan per putaran sampai bendera → (fase 2) plate docs: evaluator terpisah tiap putaran."""
    bid = 'g8-goal'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.css.append(CSS_COMMON + '.g8g-trk{position:absolute;height:6px;border-radius:3px;background:rgba(255,255,255,.12)}'
                 '.g8g-dot{position:absolute;width:30px;height:30px;border-radius:50%;background:#1a1a1a;border:2px solid rgba(255,255,255,.25)}'
                 '.g8g-v{position:absolute;width:220px;height:66px;border-radius:18px;display:flex;align-items:center;justify-content:center;gap:10px;font:700 36px Inter}'
                 '.g8g-v.no{background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.22);color:rgba(255,255,255,.7)}'
                 '.g8g-v.ok{background:#FF991C;color:#0A0A0A;box-shadow:0 0 30px rgba(255,153,28,.6)}')
    tKamu, tGaris, tSemua = at('kamu tentuin', 1185.5), at('garis finishnya', 1186), at('semua tes', 1188)
    tTerus, tSampai, tPenuh = at('terus kerja', 1190.5), at('sampai syarat', 1191.5), at('terpenuhi', 1192)
    tTiap, tModel, tCek, tKecapai, tBelum = (at('tiap putaran', 1193), at('model terpisah', 1194), at('ngecek', 1195),
                                             at('kecapai', 1196), at('belum', 1196.5))
    b.head('Kamu tentuin [garis finis]-nya', tKamu - 0.1, eyebrow='/goal', y=52, size=56, hl=tGaris + 0.05)
    # ── grup kiri: terminal + lintasan (fase 1 lebar, fase 2 mengecil ke kiri) ──
    trk = ('<div class="g8g-trk" style="left:150px;top:383px;width:1240px"></div>'
           '<div class="g8g-trk" id="g8gfill" style="left:150px;top:383px;width:1240px;background:#FF991C;transform-origin:0 50%;'
           'box-shadow:0 0 18px rgba(255,153,28,.6)"></div>')
    dots = ''.join(f'<div class="g8g-dot" id="g8gd{k}" style="left:{x}px;top:371px"></div>' for k, x in enumerate((460, 770, 1080)))
    labs = ''.join(f'<div class="lab" id="g8gl{k}" style="left:{x - 40}px;top:300px;width:110px;text-align:center">PUTARAN {k + 1}</div>'
                   for k, x in enumerate((460, 770, 1080)))
    verd = ''.join(f'<div class="g8g-v {c}" id="g8gv{k}" style="left:{x - 95}px;top:432px">{tx}</div>'
                   for k, (x, c, tx) in enumerate(((460, 'no', '✕ belum'), (770, 'no', '✕ belum'), (1080, 'ok', '✓ tercapai'))))
    b.raw(f'<div class="abs" id="g8gL" style="left:160px;top:210px;width:1600px;height:560px;transform-origin:0 0">'
          f'<div class="gl solid x" id="g8gt" style="left:0;top:0;width:1600px;height:130px;padding:0 40px">'
          f'{term("g8gty", pre="/goal ")}</div>'
          f'{trk}{dots}{labs}{verd}'
          f'<div class="abs x" id="g8gc" style="left:40px;top:330px">{claude(110, 22)}</div>'
          f'<div class="abs x" id="g8gf" style="left:1400px;top:310px;width:200px;text-align:center">'
          f'<span class="tile" id="g8gft" style="margin:0 auto;width:140px;height:140px;border-radius:40px">{icon("flag", 66)}</span>'
          f'<div style="margin-top:16px;font:700 24px/1.25 Inter">Syarat<br>terpenuhi</div></div></div>')
    b.js(f"IN3('#g8gt', {b.L(tKamu)}, {{ry:-14, rx:8, z:-200, y:40}});")
    b.type('#g8gty', tSemua - 0.12, 'semua tes lolos dan build-nya bersih', 22)
    b.lit('#g8gt', tGaris)
    b.js(f"IN('#g8gc', {b.L(tSemua + 0.3)}, {{x:-40, y:0, blur:8}}); IN('#g8gf', {b.L(tGaris + 0.1)}, {{x:40, y:0}});"
         f"FADE('#g8gL .g8g-trk:not(#g8gfill), #g8gL .g8g-dot, #g8gL .lab', {b.L(tSemua + 0.3)}, .4);"
         f"tl.set('#g8gfill', {{scaleX:0}}, 0); tl.set('.g8g-v', {{autoAlpha:0}}, 0);")
    # Claude jalan per putaran (3 lompatan) sampai bendera, pas 'terus kerja … terpenuhi'
    hops = [(tTerus - 0.05, 400, 0.25), (tTerus + 0.45, 710, 0.5), (tSampai - 0.05, 1020, 0.75), (tPenuh - 0.15, 1250, 1.0)]
    for k, (tt, x, fr_) in enumerate(hops):
        b.js(f"tl.to('#g8gc', {{x:{x}, duration:.42, ease:'power2.inOut'}}, F({b.L(tt)}));"
             f"tl.to('#g8gfill', {{scaleX:{fr_}, duration:.42, ease:'power2.inOut'}}, F({b.L(tt)}));")
        if k < 3:
            b.js(f"tl.to('#g8gd{k}', {{background:'#FF991C', borderColor:'#FFD08A', duration:.2}}, F({b.L(tt + 0.35)}));")
    b.lit('#g8gft', tPenuh)
    b.pulse('#g8gf', tPenuh + 0.05, 1.1)
    b.sfx(tPenuh, 'chime.mp3', -9)
    # fase 2: grup kecil ke kiri, plate docs masuk kanan
    b.js(f"tl.to('#g8gL .lab', {{autoAlpha:0, duration:.3}}, F({b.L(tTiap - 0.2)}));")
    b.js(f"tl.to('#g8gL', {{x:-60, y:110, scale:.6, duration:.8, ease:'power3.inOut'}}, F({b.L(tTiap - 0.2)}));")
    w = b.window('p8-goal', 1110, 196, 720, 640, tTiap - 0.05, url='code.claude.com/docs/en/goal', ry=-9, rx=3, view=(336, 1585, 1.0))
    w.mark(tModel - 0.05, 'adds a separate evaluator that checks your condition after every turn')
    w.focus(tModel + 0.6, 'adds a separate evaluator that checks your condition after every turn', z=1.35)
    w.mark(tCek + 0.2, 'completion is decided by a fresh model rather than the one doing the work')
    b.srcpill('code.claude.com/docs · /goal', 1130, 866, tTiap + 0.4)
    # vonis per putaran (fase 2): belum, belum, tercapai
    for k, tt in enumerate((tCek - 0.05, tCek + 0.45, tKecapai - 0.1)):
        b.js(f"POP('#g8gv{k}', {b.L(tt)}, {{from:.4}});")
    b.el('<span class="tile on" style="width:60px;height:60px;border-radius:18px">' + icon('eye', 30) + '</span>'
         '<span style="font:700 26px/1.25 Inter">Model terpisah ngecek<br>tiap putaran</span>', 120, 640, cls='p8row', t=tModel - 0.1, o={'y': 20})
    b.ilus('ILUSTRASI', t=tKamu)
    done(b)


# ═══════════════════════════ T36 ultracode / workflow ═══════════════════════════
def g8_ultra():
    """Dua cara minta: kata 'ultracode' di prompt atau 'pakai workflow' (plate docs) → kawanan agen latar belakang (plate tabel: 'Dozens to hundreds')."""
    bid = 'g8-ultra'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.css.append(CSS_COMMON + '.g8u-kw{display:inline-block;padding:2px 12px;border-radius:10px;background:#FF991C;color:#0A0A0A;font-weight:700}'
                 '.g8u-ag{position:absolute;width:62px;height:62px;border-radius:18px;display:flex;align-items:center;justify-content:center;'
                 'background:radial-gradient(circle at 50% 22%,rgba(255,255,255,.16),rgba(255,255,255,.04) 70%);border:1.5px solid rgba(255,255,255,.16);color:#fff}'
                 '.g8u-ag.on{background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);color:#0A0A0A;border-color:#FFD08A}')
    tAtau, tTulis, tUlt, tPrompt = at('atau kita', 1200.4), at('tulis kata', 1202), at('ultaco', 1202.5), at('from kamu', 1203.3)
    tMinta, tWork, tJalan, tPul, tRat, tAgent, tLatar = (at('minta cloud', 1204.4), at('workflow', 1205.4), at('bakal jalanin', 1206.2),
                                                         at('puluhan', 1206.8), at('ratusan', 1207.6), at('agent di latar', 1208), at('latar belakang', 1208.5))
    h1 = b.head('Tulis [ultracode] atau minta [workflow]', tAtau, y=52, size=54, hl=[tUlt - 0.05, tWork - 0.05], t_title=tAtau + 0.1)
    # opsi 1: kata ultracode di prompt
    b.el(f'<div class="k">CARA 1 · DI PROMPT KAMU</div><div style="margin-top:16px;font:400 30px/1.45 Mono;color:#ececec">'
         f'<span class="am">&gt;</span> <span id="g8uk" class="g8u-kw">ultracode</span> <span id="g8ut1"></span></div>',
         110, 230, 840, None, cls='gl solid pad', t=tTulis - 0.15, a='IN3', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 40}, i='g8uc1')
    b.js(f"POP('#g8uk', {b.L(tUlt - 0.1)}, {{from:.5}});")
    b.type('#g8ut1', tUlt + 0.35, 'rapikan semua file di folder ini', 26)
    b.el('ATAU', 470, 470, cls='lab am', t=tAtau + 0.2, a='FADE', i='g8uor')
    b.el(f'<div class="k">CARA 2 · MINTA LANGSUNG</div><div style="margin-top:16px;font:400 30px/1.45 Mono;color:#ececec">'
         f'<span class="am">&gt;</span> <span id="g8ut2"></span></div>',
         110, 530, 840, None, cls='gl solid pad', t=tMinta - 0.15, a='IN3', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 40}, i='g8uc2')
    b.type('#g8ut2', tMinta + 0.1, 'Pakai workflow buat tugas ini, ya.', 24)
    b.lit('#g8uc1', tUlt)
    b.unlit('#g8uc1', tWork - 0.1)
    b.lit('#g8uc2', tWork - 0.1)
    w1 = b.window('p8-wf-ultra', 1030, 210, 800, 560, tTulis + 0.1, url='code.claude.com/docs/en/workflows', ry=-10, rx=3, view=(352, 330, 1.08))
    w1.mark(tUlt + 0.05, 'include the keyword ultracode in your prompt')
    w1.mark(tWork - 0.25, 'Asking in your own words, for example')
    b.out('#g8uc1,#g8uc2,#g8uor', tJalan - 0.25)
    w1.out(tJalan - 0.3)
    # fase 2: kawanan agen di kiri + plate tabel 'Dozens to hundreds of agents per run'
    cols, rows, gx, gy = 9, 6, 86, 86
    ags = ''
    order = []
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            ags += f'<div class="g8u-ag" id="g8ua{k}" style="left:{c * gx}px;top:{r * gy}px">{icon("bot", 30)}</div>'
            order.append((abs(math.sin(k * 12.9898) * 43758.5453) % 1, k))
    b.raw(f'<div class="abs x" id="g8usw" style="left:140px;top:250px;width:{cols * gx}px;height:{rows * gy}px">{ags}</div>')
    b.js(f"tl.set('#g8usw', {{autoAlpha:0}}, 0); tl.set('#g8usw', {{autoAlpha:1}}, F({b.L(tPul - 0.2)}));")
    # puluhan dulu (14 agen), lalu ratusan (semua) — urutan 'acak' pakai hash
    order.sort()
    first = [k for _, k in order[:14]]
    rest = [k for _, k in order[14:]]
    b.js("tl.set('.g8u-ag', {autoAlpha:0}, 0);")
    for j, k in enumerate(first):
        b.js(f"POP('#g8ua{k}', {b.L(tPul - 0.15 + j * 0.035)}, {{from:.3, d:.3}});")
    for j, k in enumerate(rest):
        b.js(f"POP('#g8ua{k}', {b.L(tRat - 0.1 + j * 0.016)}, {{from:.3, d:.28}});")
    b.js(f"ON('.g8u-ag', {b.L(tAgent)}); tl.to('#g8usw', {{opacity:.9, duration:.3}}, F({b.L(tLatar)}));")
    b.el('<span class="tile on" style="width:54px;height:54px;border-radius:16px">' + icon('layers', 28) + '</span>'
         '<span style="font:700 28px Inter">Puluhan sampai ratusan agen · di latar belakang</span>',
         140, 790, cls='p8row', t=tRat - 0.05, o={'y': 18})
    w2 = b.window('p8-wf-scale', 1030, 210, 800, 560, tJalan - 0.15, url='code.claude.com/docs/en/workflows', ry=-10, rx=3, view=(900, 455, 1.45))
    w2.mark(tPul + 0.05, 'Dozens to hundreds of agents per run')
    w2.focus(tRat + 0.1, 'Dozens to hundreds of agents per run', z=2.2, dx=-60)
    b.srcpill('code.claude.com/docs · workflows', 1050, 800, tTulis + 0.4)
    b.sfx(tPul - 0.1, 'pop.mp3', -9)
    b.ilus('ILUSTRASI', t=tTulis)
    done(b)


def g8_video():
    """Contoh: video 20 menit dipecah jadi 20 potongan 1 menit → 20 agen jalan sekaligus."""
    bid = 'g8-video'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    N, X0, W, GAP = 20, 160, 1600, 8
    sw = (W - (N - 1) * GAP) / N
    b.css.append('.g8v-seg{position:absolute;top:0;height:110px;border-radius:12px;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.06));'
                 'border:1.5px solid rgba(255,255,255,.16)}'
                 '.g8v-seg.on{background:linear-gradient(180deg,#FFC46B,#FF991C);border-color:#FFD08A;box-shadow:0 0 20px rgba(255,153,28,.5)}'
                 '.g8v-ag{position:absolute;width:62px;height:62px;border-radius:18px;display:flex;align-items:center;justify-content:center;'
                 'background:radial-gradient(circle at 50% 22%,rgba(255,255,255,.16),rgba(255,255,255,.04) 70%);border:1.5px solid rgba(255,255,255,.16);color:#fff}'
                 '.g8v-ag.on{background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 26px rgba(255,153,28,.55)}')
    tMis, tMotion, tVid, t20, tMenit = at('misalnya kamu', 1209.3), at('motion graphic', 1210.5), at('buat video', 1211.3), at('20 menit', 1211.8), at('menit pecah', 1212)
    tPecah, tPot, tSatu, tJal, t20b, tAg, tSek = (at('pecah videonya', 1212.4), at('potongan', 1213.5), at('satu menit', 1213.9), at('jalanin 20', 1214.7),
                                                 at('20 agent', 1215.2), at('agent sekaligus', 1215.6), at('sekaligus', 1215.9))
    b.head('Bikin motion graphic buat video [20 menit]', tMis, eyebrow='Contoh', y=52, size=54, hl=t20 - 0.05, t_title=tMotion - 0.2)
    # strip video utuh (20 ruas nempel) → dipecah jadi 20 potongan
    segs = ''.join(f'<div class="g8v-seg" id="g8vs{k}" style="left:{k * (sw + GAP):.1f}px;width:{sw:.1f}px"></div>' for k in range(N))
    b.raw(f'<div class="abs x" id="g8vstrip" style="left:{X0}px;top:300px;width:{W}px;height:110px">{segs}</div>')
    b.js(f"IN('#g8vstrip', {b.L(tVid - 0.1)}, {{y:30, s:.96}});")
    # awalnya ruas rapat (kelihatan satu video utuh), 'pecah' → renggang
    b.js(f"tl.set('#g8vstrip .g8v-seg', {{borderRadius:0, borderLeftWidth:0, borderRightWidth:0}}, 0);")
    for k in range(N):
        b.js(f"tl.set('#g8vs{k}', {{x:{-k * GAP}, width:{sw + GAP + 0.5:.1f}}}, 0);"
             f"tl.to('#g8vs{k}', {{x:0, width:{sw:.1f}, borderRadius:12, borderLeftWidth:1.5, borderRightWidth:1.5, duration:.6, ease:'power3.out'}}, F({b.L(tPecah - 0.05 + k * 0.02)}));")
    b.el('<span style="font:400 20px Mono;letter-spacing:.14em;color:rgba(255,255,255,.6)">VIDEO</span> '
         '<span style="font:700 34px Unbounded" id="g8vdur">00:00</span>', X0, 240, cls='abs', t=tVid - 0.05, a='FADE')
    b.count('#g8vdur', t20 - 0.1, 0, 1200, 0.9, 'mmss')
    b.el('<span style="font:400 20px Mono;letter-spacing:.14em;color:rgba(255,255,255,.6)">1 POTONGAN = 1 MENIT</span>', X0 + W - 330, 245, 330,
         cls='abs', t=tPot, a='FADE', style='text-align:right')
    # 20 agen di bawah tiap potongan, nyala bareng pas 'sekaligus'
    ags = ''.join(f'<div class="g8v-ag" id="g8va{k}" style="left:{X0 + k * (sw + GAP) + (sw - 62) / 2:.1f}px;top:560px">{icon("bot", 30)}</div>' for k in range(N))
    b.raw(f'<div class="abs x" id="g8vags" style="left:0;top:0;width:1920px;height:700px">{ags}</div>')
    for k in range(N):
        x = X0 + k * (sw + GAP) + sw / 2
        b.wires.append(f'<path id="g8vw{k}" class="x" d="M{x:.0f} 414 L{x:.0f} 556"/>')
        b.js(f"DRAW('#g8vw{k}', {b.L(tJal + k * 0.025)}, .3);")
    b.js(f"POP('#g8vags .g8v-ag', {b.L(tJal + 0.1)}, {{from:.4, st:.025, d:.3}});"
         f"ON('#g8vags .g8v-ag, #g8vstrip .g8v-seg', {b.L(tSek - 0.15)}); PULSE('#g8vags', {b.L(tSek - 0.1)}, 1.04);")
    b.el('<span style="font:700 60px Unbounded;letter-spacing:-.03em"><span class="goldtxt">20 agen</span> sekaligus</span>', 0, 700, 1920,
         cls='abs', t=t20b - 0.1, style='text-align:center')
    b.sfx(tSek - 0.15, 'impact-bass.mp3', -9)
    b.ilus('CONTOH', t=tMis)
    done(b)


def a8_cepat():
    """Muka: 'cara ini bikin kerjaan lebih cepat dan kualitasnya juga lebih bagus' (kata 'bagus' mepet kartu k37)."""
    bid = 'a8-cepat'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tCara, tCepat, tKual = at('cara ini', 1216.5), at('lebih cepat', 1217.6), at('kualitasnya', 1218.3)
    f.shade(SHADE_R, t=t0 + 0.05)
    f.el('<i></i>KENAPA DIPECAH', 1430, 300, cls='eyb', t=tCara, o={'y': 12})
    f.chip('Kerjaan lebih cepat', 1430, 380, t=tCepat - 0.15, ic='zap', cls='on', a='IN3', o={'ry': 30, 'z': -160, 'x': 40, 'y': 0})
    f.chip('Kualitas lebih bagus', 1430, 480, t=tKual - 0.1, ic='star', a='IN3', o={'ry': 30, 'z': -160, 'x': 40, 'y': 0}, i='a8cq')
    f.lit('#a8cq', at('lebih bagus', 1219.4) - 0.1)
    custom_out(f, lead=0.2, d=0.15)
    done(f)


# ═══════════════════════════ T37 /advisor fable ═══════════════════════════
def g8_adv1():
    """Model biasa tetap kerja; ketik /advisor fable; Fable = model Claude paling pintar saat ini."""
    bid = 'g8-adv1'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    b.css.append(CSS_COMMON)
    tKer, tModel, tKetik, tSlash, tFab1, tFab2, tPintar = (at('kerjaan sehari-hari', 1223), at('model biasa', 1225), at('Ketik', 1226.5),
                                                          at('Slice Advisor', 1227), at('Fable', 1227.9), at('Fable itu', 1228.4), at('pintar', 1230.3))
    b.el(term('g8aty'), 460, 150, 1000, 110, cls='gl solid', t=tKetik - 0.25, a='IN3', o={'ry': -12, 'rx': 8, 'z': -200, 'y': 30},
         style='padding:0 40px', i='g8at')
    b.type('#g8aty', tSlash - 0.1, '/advisor fable', 13)
    b.lit('#g8at', tFab1)
    card = ('<div style="display:flex;flex-direction:column;align-items:center;gap:22px;padding-top:40px;text-align:center">'
            '<span class="tile {on}" id="{tid}" style="width:140px;height:140px;border-radius:40px">{ic}</span>'
            '<div style="font:600 40px Unbounded;letter-spacing:-.02em">{h}</div><div class="p" style="max-width:550px">{p}</div></div>')
    b.glass(200, 340, 600, 470, card.format(on='', tid='g8am', ic=icon('bot', 70), h='Model biasa kamu', p='Tetap ngerjain <b>kerjaan sehari-hari</b>'),
            t=tKer - 0.1, cls='dark', o={'ry': 24, 'rx': 6, 'z': -200, 'y': 40}, i='g8aL')
    b.lit('#g8am', tModel)
    b.glass(1120, 340, 600, 470, card.format(on='on', tid='g8af', ic=icon('star', 70), h='Fable',
                                             p='Model Claude yang <b>paling pintar</b> saat ini'),
            t=tFab1 - 0.15, cls='solid', o={'ry': -24, 'rx': 6, 'z': -200, 'y': 40}, i='g8aR')
    b.lit('#g8aR', tPintar - 0.1)
    b.pulse('#g8aR', tPintar - 0.05, 1.05)
    b.wire('M800 575 L1120 575', tFab1, cls='dim dash')
    b.el('PENASIHAT', 885, 530, 150, cls='lab am', t=tFab2, a='FADE', style='text-align:center')
    b.sfx(tFab1 - 0.1, 'click-soft.mp3', -7)
    b.ilus('ILUSTRASI', t=tKetik)
    done(b)


def g8_momen():
    """Pola 2: 3 kartu flip = 3 momen Claude minta pendapat Fable."""
    bid = 'g8-momen'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tMinta, tMomen, tMis = at('Cloud bakal minta', 1231.2), at('momen penting', 1233), at('Misalnya', 1234)
    tA, tB, tC = at('sebelum milih', 1234.4), at('waktu error', 1235.8), at('sebelum dia', 1238.2)
    b.head('Claude minta pendapat Fable di [momen penting]', tMinta - 0.05, y=56, size=54, hl=tMomen - 0.05, t_title=tMinta)
    b.numcards([
        {'icon': 'compass', 'label': 'Sebelum milih rencana', 't': tA - 0.1, 't_in': tMomen + 0.1, 'on': tA, 'off': tB - 0.1},
        {'icon': 'refresh', 'label': 'Waktu error yang sama terus muncul', 't': tB - 0.1, 't_in': tMomen + 0.25, 'on': tB, 'off': tC - 0.1},
        {'icon': 'check', 'label': 'Sebelum bilang kerjaannya selesai', 't': tC - 0.1, 't_in': tMomen + 0.4, 'on': tC},
    ], cy=560, w=440, h=480, gap=60, tilt=9, flip=True, label_size=32)
    done(b)


def a8_hemat():
    """Muka: Claude sendiri yang mutusin kapan nanya; penilaian model terbaik tanpa bayar Fable tiap pesan."""
    bid = 'a8-hemat'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tCl, tYang, tMut, tKap, tPer, tNan = (at('Cloud sendiri', 1240.3), at('yang mutusin', 1241.5), at('mutusin', 1241.8), at('kapan', 1242.2),
                                         at('perlu nanya', 1242.7), at('nanya', 1242.8))
    tKamu, tTerbaik, tTanpa, tBayar, tPesan = at('Kamu dapat', 1243.3), at('terbaik', 1244.5), at('tanpa harus', 1245), at('bayar', 1245.6), at('pesan', 1247.4)
    f.shade(SHADE_LR, t=t0 + 0.05)
    f.el('<i></i>YANG MUTUSIN', 64, 236, cls='eyb', t=tCl - 0.1, o={'y': 12})
    f.kw([('Claude', 0), ('sendiri', 0), ('yang', 0), ('mutusin', 1), ('kapan', 0), ('perlu', 0), ('nanya', 1)], 64, 300,
         [tCl - 0.05, tCl + 0.15, tYang - 0.05, tMut - 0.05, tKap - 0.05, tPer - 0.05, tNan - 0.05], w=500, size=56)
    f.glass(1420, 300, 440, None,
            f'<div class="k">KAMU DAPAT</div><div class="p8row" style="margin-top:14px"><span class="chk">{icon("check", 20, 2.6)}</span>'
            f'<div class="h" style="font-size:30px">Penilaian model terbaik</div></div>',
            t=tKamu - 0.1, cls='dark pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a8hk1')
    f.glass(1420, 500, 440, None,
            f'<div class="p8row"><span class="tile" style="width:60px;height:60px;border-radius:18px;flex:none">{icon("coin", 30)}</span>'
            f'<div class="h" style="font-size:28px">Tanpa bayar Fable di tiap pesan</div></div>',
            t=tTanpa - 0.1, cls='solid pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a8hk2')
    f.js(f"ON('#a8hk1', {f.L(tTerbaik - 0.1)}); OFF('#a8hk1', {f.L(tTanpa - 0.1)}); ON('#a8hk2', {f.L(tBayar - 0.05)}); PULSE('#a8hk2', {f.L(tPesan - 0.15)}, 1.05);")
    f.css.append(CSS_COMMON)
    done(f)


def w8_advisor():
    """Plate docs advisor: experimental · availability may change · may use more tokens."""
    bid = 'w8-advisor'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tFit, tEks, tBel, tAkun, tNam, tBia = (at('Fitur ini', 1247.9), at('eksperimen', 1249), at('Belum tentu', 1249.7), at('semua akun', 1251),
                                           at('mungkin bisa', 1251.9), at('biaya', 1252.7))
    w = b.window('p8-advisor', 130, 120, 1060, 700, t0 + 0.1, url='code.claude.com/docs/en/advisor', ry=9, rx=3, view=(352, 368, 1.08))
    w.mark(tEks - 0.1, 'The advisor tool is experimental')
    w.mark(tBel - 0.05, 'Behavior, pricing, and availability may change.')
    w.cam(tAkun + 0.15, 336, 1700, 1.15, d=0.75)
    w.mark(tNam - 0.05, 'may use more tokens')
    b.srcpill('code.claude.com/docs · advisor', 150, 880, t0 + 0.4)
    b.chip('Masih eksperimen', 1270, 250, t=tEks - 0.15, ic='alert', cls='on', a='IN3', o={'ry': -30, 'z': -160, 'x': -40, 'y': 0}, i='w8c1')
    b.chip('Belum tentu ada di semua akun', 1270, 360, t=tBel - 0.1, ic='lock', a='IN3', o={'ry': -30, 'z': -160, 'x': -40, 'y': 0}, i='w8c2')
    b.chip('Bisa nambah biaya', 1270, 470, t=tNam - 0.15, ic='coin', a='IN3', o={'ry': -30, 'z': -160, 'x': -40, 'y': 0}, i='w8c3')
    b.js(f"OFF('#w8c1', {b.L(tBel - 0.1)}); ON('#w8c2', {b.L(tBel - 0.1)}); OFF('#w8c2', {b.L(tNam - 0.15)}); ON('#w8c3', {b.L(tNam - 0.15)});")
    b.sfx(tEks - 0.1, 'pop.mp3', -9)
    done(b)


# ═══════════════════════════ T38 Fable jadi manajer ═══════════════════════════
PROMPT38 = [  # teks layar = versi naskah (Dika: "proyek", "code", "reset"=riset, "nge-check tracknya")
    ('Kamu manajer project ini.', ('Kamu manajer', 1260), 18),
    ('Jangan bikin, jangan nulis kode, jangan riset,', ('Jangan bikin', 1261.4), 19),
    ('dan jangan ngerjain apa pun sendiri.', ('dan jangan ngerjain', 1264), 21),
    ('Tugas kamu cuma ngatur.', ('Tugas kamu', 1266), 20),
    ('Kamu bikin rencana, jalanin sub agent, nentuin strategi,', ('Kamu bikin rencana', 1267.6), 18),
    ('terus baca hasil kerja mereka dan bantu ngeceknya.', ('terus baca', 1271.4), 22),
]


def g8_prompt():
    """Pola 7: prompt manajer diketik baris demi baris pas diucap. Baris 'Tugas kamu cuma ngatur.' = inti (amber)."""
    bid = 'g8-prompt'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tIni, tPakai, tFab, tContoh = at('Ini prompt', 1256.2), at('kamu pakai', 1257.5), at('Fible', 1258.4), at('contoh promptnya', 1259.4)
    b.head('Prompt ini kamu pakai bareng [Fable]', tIni - 0.05, eyebrow='Salin prompt ini', y=44, size=52, hl=tFab - 0.05, t_title=tIni + 0.05)
    lines = ''.join(f'<div class="g8pl"><span id="g8pt{k}"></span></div>' for k in range(len(PROMPT38)))
    box = (f'<div class="g8phd">{claude(52, 10)}<div><div style="font:600 24px Unbounded">Claude Code</div>'
           f'<div style="font:400 17px Inter;color:rgba(255,255,255,.55);margin-top:3px">model: Fable</div></div></div>'
           f'<div class="g8pbub" id="g8pbub">{lines}</div>')
    b.glass(260, 220, 1400, 580, box, t=tPakai - 0.2, cls='solid g8pbox', o={'ry': -16, 'rx': 7, 'z': -240, 'y': 40}, i='g8pw')
    b.js(f"tl.set('#g8pbub', {{autoAlpha:0}}, 0); IN('#g8pbub', {b.L(tContoh - 0.1)}, {{y:24, s:.97, blur:0, d:.4}});")
    for k, (tx, (ph, af), cps) in enumerate(PROMPT38):
        tt = at(ph, af)
        b.type(f'#g8pt{k}', tt - 0.08, tx, cps)
    tTug = at('Tugas kamu', 1266)
    b.js(f"tl.fromTo('#g8pt3', {{color:'#ffffff'}}, {{color:'#FFC27A', duration:.3, immediateRender:false}}, F({b.L(tTug + 0.9)}));"
         f"PULSE('#g8pbub', {b.L(at('ngatur', 1267) - 0.05)}, 1.015);")
    b.css.append('.g8pbox{overflow:hidden}.g8phd{position:absolute;left:0;right:0;top:0;height:92px;display:flex;align-items:center;gap:18px;padding:0 30px;'
                 'border-bottom:1.5px solid rgba(255,255,255,.08)}'
                 '.g8pbub{position:absolute;right:40px;left:150px;top:128px;padding:26px 34px;border-radius:26px;background:#2a2a2c;'
                 'border:1.5px solid rgba(255,255,255,.12)}'
                 '.g8pl{font:400 33px/1.45 Inter;min-height:48px}#g8pt3{font-weight:700}')
    b.ilus('ILUSTRASI', t=tPakai)
    done(b)


def g8_hub():
    """Pola 3: Fable di tengah ngatur 4 sub agent; sub agent pakai model lebih murah (Sonnet / Opus)."""
    bid = 'g8-hub'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tBeg, tTiap, tTug, tMas, tSub2, tMurah, tDari, tSon, tOpus = (at('dengan begini', 1274.6), at('tiap sub-agent', 1275.5), at('tugasnya', 1276.6),
                                                                 at('masing-masing', 1277), at('sub-agent nya', 1278), at('lebih murah', 1279.8),
                                                                 at('dari Fable', 1280.4), at('sonet', 1281.6), at('opus', 1282.4))
    b.head('Tiap sub agent dapat [tugasnya] sendiri', tBeg - 0.1, y=52, size=54, hl=tTug - 0.05)
    CX, CY, RX, RY = 960, 560, 610, 240
    angs = [215, 325, 145, 35]
    sats = [{'icon': 'bot', 'label': f'Sub agent {k + 1}', 'sub': f'tugas {k + 1}', 't': tTiap + 0.1 + k * 0.18, 'ang': a,
             'on': tMas + k * 0.12, 'pulse': [tMas + k * 0.12]} for k, a in enumerate(angs)]
    b.hub({'icon': 'star', 'label': 'Fable<br><span style="font:400 18px Inter;color:rgba(255,255,255,.62)">manajer</span>', 't': tBeg + 0.05, 'cls': 'on'},
          sats, cx=CX, cy=CY, rx=RX, ry=RY, csize=250, ssize=100, lbl=24)
    # tag model (Sonnet / Opus) pop di tiap sub agent pas diucap
    for k, a in enumerate(angs):
        x = CX + RX * math.cos(math.radians(a))
        y = CY + RY * math.sin(math.radians(a))
        nm, tt = (('Sonnet', tSon - 0.15) if k % 2 == 0 else ('Opus', tOpus - 0.18))
        b.el(nm, x + 30, y - 84, cls='pill am', t=tt, a='POP', o={'from': .5}, style='height:44px;font-size:20px;padding:0 18px')
    b.chip('Model lebih murah dari Fable', 770, 846, t=tMurah - 0.15, ic='coin', cls='sm', o={'y': 16})
    b.sfx(tSon - 0.15, 'pop.mp3', -9)
    custom_out(b, lead=0.2, d=0.15)
    done(b)


def a8_kuota():
    """Muka: percakapan utama tetap bersih, kepintaran Fable, kuota Fable hampir gak kepakai (meteran tipis)."""
    bid = 'a8-kuota'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tTetap, tBersih, tDapat, tKep, tFab, tKuota, tHampir, tTer = (at('tetap bersih', 1284.4), at('bersih', 1284.9), at('kamu dapat', 1285.4),
                                                                 at('kepintaran', 1286), at('Fable tapi', 1286.4), at('kuota', 1287.4),
                                                                 at('hampir', 1288.4), at('terpakai', 1289))
    f.shade(SHADE_LR, t=t0 + 0.05)
    f.chip('Percakapan utama tetap bersih', 64, 250, t=tTetap - 0.15, ic='chat', cls='sm', o={'y': 16})
    f.kw([('Kamu', 0), ('dapat', 0), ('kepintaran', 0), ('Fable', 1)], 64, 360, [tDapat - 0.1, tDapat + 0.15, tKep - 0.05, tFab - 0.05], w=490, size=58)
    f.glass(1420, 330, 440, None,
            f'<div class="k">KUOTA FABLE KAMU</div><div class="bar" style="position:relative;margin-top:22px;height:22px;border-radius:11px">'
            f'<i id="a8kb" style="border-radius:11px"></i></div>'
            f'<div class="p8row" style="margin-top:18px;justify-content:space-between"><span class="p" style="font-size:22px">terpakai</span>'
            f'<span style="font:700 30px Unbounded" class="am" id="a8kt">hampir nol</span></div>',
            t=tKuota - 0.15, cls='dark pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a8kg')
    f.js(f"tl.set('#a8kb', {{scaleX:0}}, 0); tl.to('#a8kb', {{scaleX:.05, duration:.6, ease:'power2.out'}}, F({f.L(tHampir - 0.1)}));"
         f"tl.set('#a8kt', {{autoAlpha:0}}, 0); FADE('#a8kt', {f.L(tTer - 0.25)}, .25);")
    f.css.append(CSS_COMMON)
    custom_out(f, lead=0.2, d=0.15)
    done(f)


# ═══════════════════════════ T39 Claude Code Projects ═══════════════════════════
PLANS = [('Pro', ('Pro', 1298.3)), ('Max', ('Max', 1298.9)), ('Ultra', ('Ultra', 1299.3)), ('Team', ('Team', 1299.9)), ('Enterprise', ('Enterprise', 1301.3))]


def w8_projects():
    """Plate docs Projects: public beta di 5 paket (pill nyala per paket pas diucap) + paket pribadi dibuka bertahap."""
    bid = 'w8-projects'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tFit, tVersi, tMan, tStat, tBeta, tPrib, tAkses, tBuka, tBert = (at('fitur ini versi', 1293.2), at('versi resmi', 1293.9), at('manajer tadi', 1295.8),
                                                                     at('statusnya', 1296.8), at('beta', 1297.5), at('paket pribadi', 1302.5),
                                                                     at('aksesnya', 1303.3), at('dibuka bertahap', 1304.3), at('bertahap', 1304.7))
    b.head('Versi resmi dari [cara kerja manajer] tadi', tFit - 0.1, eyebrow='Claude Code Projects', y=44, size=52, hl=tMan - 0.1, t_title=tFit + 0.05)
    w = b.window('p8-projects', 110, 205, 1000, 610, tFit + 0.2, url='code.claude.com/docs/en/claude-projects', ry=9, rx=3, view=(352, 356, 1.08))
    w.mark(tBeta - 0.05, 'Projects are in public beta on Pro, Max, Ultra, Team, and Enterprise plans.')
    w.focus(tBeta + 0.5, 'Projects are in public beta on Pro, Max, Ultra, Team, and Enterprise plans.', z=1.3)
    w.cam(tPrib - 0.4, 352, 470, 1.08)
    w.mark(tBuka - 0.1, 'Projects are rolling out gradually.')
    b.srcpill('code.claude.com/docs · Claude Code Projects', 130, 888, tFit + 0.6)
    b.el('<i></i>BETA DI PAKET', 1250, 214, cls='eyb', t=tStat, o={'y': 12})
    for k, (nm, (ph, af)) in enumerate(PLANS):
        tt = at(ph, af)
        b.el(f'<span class="tile" id="w8pt{k}" style="width:50px;height:50px;border-radius:14px;flex:none">{icon("check", 24, 2.4)}</span>'
             f'<span style="font:600 32px Unbounded;letter-spacing:-.02em">{nm}</span>',
             1250, 290 + k * 92, 540, 76, cls='gl dark w8pp', t=tt - 0.15, a='IN3', o={'ry': -26, 'z': -160, 'x': -30, 'y': 0}, i=f'w8p{k}')
        b.js(f"ON('#w8pt{k}', {b.L(tt)}); PULSE('#w8p{k}', {b.L(tt)}, 1.05);")
    b.css.append('.w8pp{display:flex;align-items:center;gap:20px;padding:0 20px;border-radius:22px}')
    b.chip('Paket pribadi: dibuka bertahap', 1250, 770, t=tAkses - 0.1, ic='clock', cls='sm on', o={'y': 16})
    b.js(f"tl.to('#w8p0, #w8p1, #w8p2', {{borderColor:'rgba(255,170,70,.9)', duration:.3}}, F({b.L(tPrib - 0.05)}));")
    b.sfx(tBeta - 0.05, 'pop.mp3', -9)
    done(b)


def g8_thread():
    """Percakapan utama → Claude mecah kerjaan jadi beberapa thread (cabang) yang kebuka di bawahnya. Mockup = ILUSTRASI."""
    bid = 'g8-thread'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tKamu, tSatu, tUtama, tMecah, tBeb, tThr, tCab, tBag, tBuka, tWeb, tApp, tLihat, tBawah = (
        at('Kamu cukup', 1305.2), at('satu percakapan', 1306.4), at('utama Terus', 1307), at('mecah', 1308.4), at('beberapa thread', 1310),
        at('Thread itu', 1310.9), at('cabang', 1311.5), at('bagian tugas', 1313.6), at('kamu buka', 1314.9), at('cloud.ai/code', 1315.4),
        at('aplikasi desktop', 1316.9), at('lihat thread', 1318.7), at('di bawah percakapan', 1320.3))
    b.css.append(CSS_COMMON + '.g8t-th{display:flex;flex-direction:column;gap:12px;padding:24px 26px;border-radius:24px}'
                 '.g8t-st{display:inline-flex;align-items:center;gap:8px;font:400 16px Mono;letter-spacing:.12em;color:rgba(255,255,255,.55)}'
                 '.g8t-st i{width:10px;height:10px;border-radius:50%;background:#FF991C;box-shadow:0 0 10px #FF991C}')
    # percakapan utama
    b.glass(460, 120, 1000, 190,
            f'<div class="p8row">{claude(56, 11)}<div><div style="font:600 26px Unbounded">Percakapan utama</div>'
            f'<div style="font:400 18px Inter;color:rgba(255,255,255,.55);margin-top:4px">kamu cukup ngobrol di sini</div></div></div>'
            f'<div style="margin-top:20px;margin-left:auto;width:max-content;max-width:640px;padding:12px 20px;border-radius:18px;background:#2a2a2c;'
            f'border:1.5px solid rgba(255,255,255,.12);font:700 24px Inter"><span id="g8tty"></span></div>',
            t=tKamu - 0.1, cls='solid pad', o={'ry': -14, 'rx': 8, 'z': -220, 'y': 40}, i='g8tm')
    b.type('#g8tty', tSatu - 0.1, 'Tolong kerjain 3 tugas ini, ya.', 20)
    b.lit('#g8tm', tUtama - 0.1)
    # thread di bawahnya
    tasks = [('Thread 1', 'Bagian A'), ('Thread 2', 'Bagian B'), ('Thread 3', 'Bagian C')]
    for k, (nm, sb) in enumerate(tasks):
        x = 260 + k * 500
        b.wire(f'M960 312 C960 400 {x + 200} 380 {x + 200} 456', tMecah + 0.1 + k * 0.15, cls='')
        b.glass(x, 460, 400, 200,
                f'<div class="p8row"><span class="tile" id="g8ttl{k}" style="width:56px;height:56px;border-radius:16px">{icon("chat", 28)}</span>'
                f'<div style="font:600 28px Unbounded">{nm}</div></div><div class="p" style="font-size:23px">ngerjain {sb.lower()}</div>'
                f'<div class="g8t-st"><i></i>JALAN</div>',
                t=tBeb - 0.1 + k * 0.15, cls='dark g8t-th', o={'ry': 0, 'rx': -24, 'z': -200, 'y': -40}, i=f'g8tt{k}')
        b.js(f"ON('#g8ttl{k}', {b.L(tThr + 0.2 + k * 0.12)});")
    b.glass(460, 710, 1000, None,
            '<div class="p8row"><span class="tile on" style="width:60px;height:60px;border-radius:18px;flex:none">' + icon('graph', 30) + '</span>'
            '<div class="h" style="font-size:29px;line-height:1.3">Thread = cabang percakapan yang ngerjain <span class="am">satu bagian tugas</span></div></div>',
            t=tCab - 0.15, cls='solid pad', o={'y': 30, 'rx': 10, 'z': -160, 'ry': 0}, i='g8tcap', out=tBuka - 0.1)
    # tempat buka: claude.ai/code + aplikasi desktop
    b.chip('claude.ai/code', 1500, 140, t=tWeb - 0.1, ic='web', cls='sm', o={'x': 30, 'y': 0})
    b.chip('Aplikasi desktop Claude', 1500, 220, t=tApp - 0.1, ic='laptop', cls='sm', o={'x': 30, 'y': 0}, i='g8tapp')
    b.css.append('#g8tapp{max-width:380px}')
    b.el('<span class="tile on" style="width:56px;height:56px;border-radius:16px">' + icon('eye', 28) + '</span>'
         '<span style="font:700 30px Inter">Thread kebuka <span class="am">di bawah</span> percakapan utama</span>',
         0, 740, 1920, cls='p8row', t=tLihat - 0.1, o={'y': 20}, style='justify-content:center')
    b.js(f"ON('#g8tt0, #g8tt1, #g8tt2', {b.L(tBawah - 0.1)}); PULSE('#g8tt0, #g8tt1, #g8tt2', {b.L(tBawah - 0.05)}, 1.04);")
    b.sfx(tBeb - 0.1, 'pop.mp3', -9)
    b.ilus('ILUSTRASI', t=tKamu)
    done(b)


def a8_sesi():
    """Muka: pusing ngurus 20 sesi → cukup 2–3 sesi, sesi itu yang ngebagi kerjaan ke thread di bawahnya."""
    bid = 'a8-sesi'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tPus, t20, tSesi, tMung, tCukup, t2, t3, tSesi2, tBiar, tBagi, tThr = (
        at('pusing', 1322.5), at('20 versi', 1323.3), at('sesi sekaligus', 1324.2), at('mungkin', 1325.2), at('cukup jalanin', 1325.7),
        at('2 atau', 1326.3), at('3 sesi', 1326.8), at('sesi biar', 1327.1), at('biar', 1327.4), at('ngebagi', 1328.9), at('thread di bawahnya', 1330.4))
    f.shade(SHADE_LR, t=t0 + 0.05)
    f.css.append(CSS_COMMON + '.a8s-g{position:absolute;display:grid;grid-template-columns:repeat(5,72px);gap:12px}'
                 '.a8s-g i{display:block;width:72px;height:54px;border-radius:12px;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.18)}'
                 '.a8s-t{display:flex;flex-direction:column;align-items:center;gap:10px}'
                 '.a8s-s{width:120px;height:70px;border-radius:16px;display:flex;align-items:center;justify-content:center;font:700 22px Inter;'
                 'background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);color:#0A0A0A}'
                 '.a8s-th{width:64px;height:34px;border-radius:10px;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.2)}')
    f.el('<i></i>PUSING NGURUS', 64, 236, cls='eyb', t=tPus - 0.15, o={'y': 12})
    f.el('<span style="font:700 76px Unbounded;letter-spacing:-.04em" class="am">20</span> <span style="font:700 40px Unbounded">sesi</span>',
         64, 300, cls='abs', t=t20 - 0.1, o={'y': 24, 'blur': 12})
    f.raw('<div class="a8s-g x" id="a8sg" style="left:64px;top:420px">' + '<i></i>' * 20 + '</div>')
    f.js(f"POP('#a8sg i', {f.L(t20)}, {{from:.4, st:.04, d:.26}}); tl.set('#a8sg', {{autoAlpha:1}}, 0);")
    f.strike(50, 520, 470, tMung - 0.05, rot=-14)
    f.js(f"tl.to('#a8sg', {{opacity:.35, duration:.4}}, F({f.L(tMung)}));")
    # kanan: 2–3 sesi, tiap sesi bercabang ke thread
    sess = ''
    for k in range(3):
        sess += (f'<div class="a8s-t" id="a8st{k}"><div class="a8s-s">Sesi {k + 1}</div>'
                 f'<div style="display:flex;gap:6px">' + ''.join(f'<div class="a8s-th" id="a8sth{k}{j}"></div>' for j in range(2)) + '</div></div>')
    f.glass(1420, 300, 450, None,
            f'<div class="k">CUKUP</div><div style="margin-top:8px;font:700 60px Unbounded;letter-spacing:-.03em"><span class="goldtxt">2–3</span> sesi</div>'
            f'<div style="display:flex;justify-content:space-between;margin-top:22px">{sess}</div>'
            f'<div class="p" id="a8sp" style="margin-top:20px;font-size:23px">Tiap sesi yang <b>ngebagi kerjaan</b> ke thread di bawahnya</div>',
            t=tCukup - 0.1, cls='dark pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a8sR')
    f.js(f"tl.set('#a8st2', {{opacity:.35}}, 0); tl.to('#a8st2', {{opacity:1, duration:.3}}, F({f.L(t3 - 0.1)}));"
         f"tl.set('.a8s-th', {{autoAlpha:0}}, 0); POP('.a8s-th', {f.L(tBagi - 0.1)}, {{from:.4, st:.06}});"
         f"tl.set('#a8sp', {{autoAlpha:0}}, 0); FADE('#a8sp', {f.L(tBagi)}, .35);"
         f"ON('#a8sR', {f.L(tThr - 0.1)});")
    done(f)


# ═══════════════════════════ PENUTUP ═══════════════════════════
LEVELS = [('Rapikan setup kamu', 'Trik 1–10', 'gauge'), ('Perbaiki cara ngomong ke Claude', 'Trik 11–18', 'chat'),
          ('Perlakukan Claude kayak karyawan baru', 'Trik 19–29', 'user'), ('Jalanin banyak Claude sekaligus', 'Trik 30–39', 'layers')]


def g8_recap():
    """Pola 6: 4 lapis isometrik = 4 level, nyala satu-satu pas 'pertama … keempat'."""
    bid = 'g8-recap'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tOke, t39, tDari, tSamp = at('Oke teman-teman', 1331.5), at('39 trick', 1333), at('dari level 1', 1334.6), at('sampai level', 1335.4)
    tL = [at('Pertama', 1336.4), at('Kedua', 1338.7), at('ketiga', 1341.3), at('keempat', 1344.1)]
    b.head('[39 trik] Claude Code, dari level 1 sampai level 4', tOke, eyebrow='Rangkuman', y=50, size=52, hl=t39 - 0.05, t_title=tOke + 0.3)
    sid = b.iso([dict(name=nm, icon=ic, t=tDari - 0.1 + k * 0.28, sub=sb) for k, (nm, sb, ic) in enumerate(LEVELS)],
                cx=620, cy=600, size=380, gapz=92, lx=1020, lstep=132)
    for k, tt in enumerate(tL):
        iso_lit(b, sid, k, tt - 0.1, 4)
    b.sfx(tL[0] - 0.1, 'click-soft.mp3', -8)
    b.sfx(tL[3] - 0.1, 'click-soft.mp3', -8)
    b.out(f'#{sid}iso', t1 - 0.34)   # nate.iso: wadah lapis gak punya kelas .x → gak kena auto-out
    done(b)


def a8_mulai():
    """Muka: gak perlu semuanya hari ini → mulai 3 trik di level 1 → bingung? ingat trik 11 (suruh Claude jelasin & pasangin)."""
    bid = 'a8-mulai'
    t0, t1 = T(bid)
    f = Face(bid, t0, t1)
    tKamu, tNg, tPas, tSem, tHari, tMulai, t3, tTrik, tLv, tKal, tBing, tIngat, t11, tSuruh, tJel, tPasang = (
        at('Kamu nggak', 1346.8), at('nggak perlu', 1347), at('pasang', 1347.5), at('semuanya', 1347.8), at('hari ini', 1348.2), at('Mulai', 1348.8),
        at('3 trik', 1349.5), at('trik di', 1349.8), at('level 1', 1350), at('Kalau ada', 1351.2), at('bingung', 1352.4), at('ingat', 1353),
        at('ke-11', 1353.3), at('Suruh', 1354), at('jelasin', 1355), at('pasangin', 1355.9))
    f.shade(SHADE_LR, t=t0 + 0.05)
    f.css.append(CSS_COMMON)
    f.kw([('Gak', 0), ('perlu', 0), ('pasang', 0), ('semuanya', 1), ('hari', 0), ('ini', 0)], 64, 300,
         [tKamu, tNg + 0.1, tPas - 0.05, tSem - 0.05, tHari - 0.05, tHari + 0.15], w=500, size=58, out=tKal - 0.15)
    chk = ''.join(f'<span class="tile on" id="a8mt{k}" style="width:76px;height:76px;border-radius:22px">{icon("check", 36, 2.4)}</span>' for k in range(3))
    f.glass(1420, 300, 440, None,
            f'<div class="k">MULAI AJA DARI</div><div style="margin-top:10px;font:700 46px/1.15 Unbounded;letter-spacing:-.03em">'
            f'<span class="goldtxt">3 trik</span><br>di Level 1</div><div class="p8row" style="margin-top:22px">{chk}</div>',
            t=tMulai - 0.1, cls='solid pad', o={'ry': 26, 'z': -200, 'y': 30}, i='a8mR')
    f.js(f"POP('#a8mR .tile', {f.L(t3 - 0.05)}, {{from:.4, st:.12}}); ON('#a8mR', {f.L(tLv)}); OFF('#a8mR', {f.L(tIngat - 0.1)});")
    f.el('<i></i>KALAU BINGUNG', 64, 236, cls='eyb', t=tBing - 0.15, o={'y': 12})
    f.glass(64, 300, 490, None,
            f'<div class="p8row"><span class="tile on" style="width:70px;height:70px;border-radius:20px;flex:none">{icon("book", 34)}</span>'
            f'<div style="font:700 36px Unbounded;letter-spacing:-.02em">Ingat trik 11</div></div>'
            f'<div class="p" id="a8mp" style="margin-top:16px">Suruh Claude yang <b>jelasin</b> dan <b>pasangin</b>.</div>',
            t=tIngat - 0.1, cls='solid pad on', o={'ry': -26, 'z': -200, 'y': 30}, i='a8mL')
    f.js(f"tl.set('#a8mp', {{autoAlpha:0}}, 0); FADE('#a8mp', {f.L(tSuruh - 0.1)}, .3);")
    custom_out(f, lead=0.2, d=0.15)
    done(f)


def g8_cta():
    """CTA: kotak komentar (diketik) 'trik nomor berapa yang paling kepakai' → like & subscribe diklik → lockup logo resmi, ditahan s.d. 1371,1."""
    bid = 'g8-cta'
    t0, t1 = T(bid)
    b = G(bid, t0, t1)
    tTulis, tKom, tNomor, tKep, tKalau, tKasih, tLike, tSub, tBiar, tSampai = (
        at('Terus tulis', 1356.6), at('komentar', 1357.6), at('trik nomor', 1358.3), at('kepakai', 1359.5), at('Kalau video', 1361),
        at('kasih', 1362.3), at('like', 1362.6), at('subscribe', 1363), at('Biar', 1363.4), at('Sampai jumpa', 1365.3))
    b.media.append('p8/digifana-logo.svg')
    h1 = b.head('Trik nomor berapa yang paling [kepakai] buat kamu?', tTulis, eyebrow='Tulis di kolom komentar', y=60, size=52, hl=tKep - 0.05,
                t_title=tNomor - 0.2)
    b.glass(360, 270, 1200, 230,
            f'<div class="p8row" style="gap:20px;align-items:flex-start"><span class="tile" style="width:64px;height:64px;border-radius:50%;flex:none">{icon("user", 30)}</span>'
            f'<div style="flex:1"><div class="k" style="color:rgba(255,255,255,.5)">TAMBAHKAN KOMENTAR</div>'
            f'<div style="margin-top:14px;padding-bottom:12px;border-bottom:2px solid rgba(255,255,255,.25);font:400 32px Inter;min-height:52px">'
            f'<span id="g8cty"></span><i class="p8cur"></i></div>'
            f'<div class="p8row" style="justify-content:flex-end;margin-top:18px;gap:14px"><span class="btn ghost" style="height:50px">Batal</span>'
            f'<span class="btn" style="height:50px;background:#FF991C">Komentar</span></div></div></div>',
            t=tKom - 0.3, cls='solid pad', o={'ry': -16, 'rx': 8, 'z': -240, 'y': 40}, i='g8cbox')
    b.type('#g8cty', tNomor - 0.05, 'Trik nomor … yang paling kepakai buat saya', 19)
    b.css.append(CSS_COMMON)
    b.el('ILUSTRASI', 1440, 512, cls='lab', t=tKom, a='FADE', i='g8cil')
    # like + subscribe
    b.el(f'<span class="btn ghost" id="g8clk" style="height:76px;padding:0 40px;font-size:30px">{icon("thumb", 30, 2.2)}Like</span>',
         560, 600, t=tKalau - 0.2, a='POP', i='g8clw')
    b.el(f'<span class="btn" id="g8csb" style="height:76px;padding:0 44px;font-size:30px;background:#FF991C;box-shadow:0 0 30px rgba(255,153,28,.45)">'
         f'{icon("bell", 30, 2.2)}Subscribe</span>', 900, 600, t=tKalau - 0.05, a='POP', i='g8csw')
    b.el(f'<span class="btn ghost" style="height:76px;padding:0 40px;font-size:30px">{icon("bell", 30, 2.2)}Subscribed</span>', 900, 600,
         t=tSub + 0.42, a='FADE', i='g8cdone')
    c = b.cursor(1400, 900, t=tKasih - 0.5)
    b.move(c, tKasih - 0.4, 690, 650, d=0.45)
    b.click(c, tLike - 0.05, '#g8clk')
    b.js(f"tl.to('#g8clk', {{background:'#FF991C', color:'#0A0A0A', borderColor:'#FFD08A', duration:.2}}, F({b.L(tLike + 0.02)}));")
    b.move(c, tLike + 0.15, 1060, 650, d=0.4)
    b.click(c, tSub + 0.1, '#g8csb')
    b.out('#g8csw', tSub + 0.4)
    # lockup logo resmi (file SVG brand kit apa adanya) + handle
    tLock = tBiar + 0.95       # logo masuk di 'sampai ke kamu', nyambung langsung tanpa layar kosong
    b.out(f'#{h1},#g8cbox,#g8cil,#g8clw,#g8cdone,#{c}', tBiar + 0.6)
    b.el('<img src="assets/media/p8/digifana-logo.svg" style="display:block;width:760px;height:auto" alt="digifana">', 580, 330, 760,
         cls='abs', t=tLock, a='IN', o={'y': 30, 'blur': 14, 'd': .6})
    b.el('<span class="lab" style="position:static;font-size:22px;color:rgba(255,255,255,.7)">@dikawbo · AI Automation Strategist</span>',
         0, 600, 1920, cls='abs', t=tLock + 0.35, a='FADE', style='text-align:center')
    b.sfx(tLock, 'chime.mp3', -8)
    b.auto_out = False          # kartu penutup ditahan sampai frame terakhir (1371,1)
    done(b)


ALL = [g8_goal, g8_ultra, g8_video, a8_cepat, g8_adv1, g8_momen, a8_hemat, w8_advisor, g8_prompt, g8_hub, a8_kuota,
       w8_projects, g8_thread, a8_sesi, g8_recap, a8_mulai, g8_cta]
