#!/usr/bin/env python3
"""Agen 6 — arah ke depan + penutup (779,1–876,5 dtk): a46-software, g47-bidang, g48-fullstack, g49-macet, a50-siap, g52-mulai, a53-komen.
(g51-enam dikerjain koordinator.) Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya pola Nate Herk, brand DIGIFANA.
Benang merah: g48 garis 5 tahap 'ujung ke ujung' dipakai lagi g49 (tahap tengah jadi 'Kamu'); g47 bidang (data/keamanan/tampilan/AI) dipakai lagi
g49 fase 2 (spesialis di perusahaan besar); g52 fase 3 = adegan copy-paste g07 (WhatsApp → Excel → Aplikasi pembukuan), panah merah jadi emas."""
import json

import kit
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

# bayangan tipis di sisi muka biar teks/kartu kaca kebaca (kiri gorden, kanan tembok)
SHADE_LR = ('linear-gradient(90deg,rgba(6,6,6,.75) 0%,rgba(6,6,6,.28) 21%,rgba(6,6,6,0) 29%,rgba(6,6,6,0) 70%,'
            'rgba(6,6,6,.45) 77%,rgba(6,6,6,.8) 100%)')
SHADE_R = 'linear-gradient(90deg,rgba(6,6,6,0) 0%,rgba(6,6,6,0) 70%,rgba(6,6,6,.45) 77%,rgba(6,6,6,.8) 100%)'

# ═══════════════════════════ CSS bersama file ini (prefix p6) ═══════════════════════════
P6CSS = (
    '.p6mono{font:400 16px Mono;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.5)}'
    '.p6lab{position:absolute;font:400 17px Mono;letter-spacing:.16em;text-transform:uppercase;color:#FF991C;white-space:nowrap;'
    'text-shadow:0 2px 14px rgba(0,0,0,.8)}'
    '.p6lab.mut{color:rgba(255,255,255,.6)}'
    '.p6av{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.08);'
    'border:1.5px solid rgba(255,255,255,.2);color:#fff;flex:none}'
    '.p6slot{position:absolute;border-radius:28px;border:2px dashed rgba(255,255,255,.13)}'
    '.p6cap{position:absolute;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:radial-gradient(circle,#FFE2B0,#FF991C 60%);'
    'box-shadow:0 0 0 6px rgba(255,153,28,.18),0 0 26px rgba(255,153,28,.85)}'
    '.p6bad{border-color:rgba(255,90,78,.75)!important;color:#FFB3AC}'
    'svg.wires path.p6red{stroke:#FF5A4E}'
    # dokumen antre (g49)
    '.p6doc{position:absolute;width:66px;height:82px;border-radius:13px;background:linear-gradient(165deg,#2c2c2e,#1a1a1c);'
    'border:1.5px solid rgba(255,255,255,.22);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.8);'
    'box-shadow:0 10px 24px rgba(0,0,0,.55)}'
    # bagian kerjaan (g49 fase 2)
    '.p6task{display:flex;align-items:center;gap:12px;height:52px;padding:0 14px;border-radius:14px;background:rgba(255,255,255,.04);'
    'border:1.5px solid rgba(255,255,255,.1);margin-top:12px}'
    '.p6task .ico{display:flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:9px;background:rgba(255,255,255,.07);'
    'color:rgba(255,255,255,.6);flex:none}'
    '.p6task .ic1,.p6task .lb1{display:none}'
    '.p6task .lb0{display:flex;flex-direction:column;gap:7px;flex:1}'
    '.p6task .lb0 i{display:block;height:9px;border-radius:5px;background:rgba(255,255,255,.14)}'
    '.p6task.on{background:rgba(255,153,28,.14);border-color:rgba(255,170,70,.9);box-shadow:0 0 22px rgba(255,153,28,.3)}'
    '.p6task.on .ic0,.p6task.on .lb0{display:none}'
    '.p6task.on .ic1{display:flex;background:#FF991C;color:#0A0A0A}'
    '.p6task.on .lb1{display:block;font:700 15px Mono;letter-spacing:.12em;color:#FFB347}'
    # jendela aplikasi karangan (g52)
    '.p6win{position:absolute;inset:0;border-radius:22px;overflow:hidden;background:#101012;border:1.5px solid rgba(255,255,255,.14);'
    'box-shadow:0 50px 120px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.04)}'
    '.p6win.on{border-color:rgba(255,170,70,.95);box-shadow:0 0 0 1px rgba(255,153,28,.35),0 0 46px rgba(255,153,28,.4),0 50px 120px rgba(0,0,0,.75)}'
    '.p6tb{position:absolute;left:0;right:0;top:0;height:58px;background:linear-gradient(#1f1f21,#18181a);display:flex;align-items:center;gap:12px;'
    'padding:0 18px;border-bottom:1px solid rgba(255,255,255,.08);font:700 21px Inter;color:#fff;white-space:nowrap}'
    '.p6tb .dots{display:flex;gap:7px;margin-right:4px}.p6tb .dots i{width:11px;height:11px;border-radius:50%;background:#3b3b3e}'
    '.p6tb .tile{width:36px;height:36px;border-radius:11px}'
    '.p6bd{position:absolute;left:0;right:0;top:58px;bottom:0;padding:18px}'
    '.p6bub{max-width:92%;padding:12px 16px;border-radius:18px 18px 18px 6px;background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.1);'
    'font:400 22px/1.36 Inter;color:#fff}'
    '.p6tbl{display:grid;grid-template-columns:1.5fr .6fr 1.2fr;border:1px solid rgba(255,255,255,.12);border-radius:10px;overflow:hidden;font:700 22px Inter}'
    '.p6tbl span{height:46px;display:flex;align-items:center;padding:0 12px;border-right:1px solid rgba(255,255,255,.08);'
    'border-bottom:1px solid rgba(255,255,255,.08);white-space:nowrap;color:#fff}'
    '.p6tbl .th{background:rgba(255,255,255,.06);font:400 14px Mono;letter-spacing:.08em;color:rgba(255,255,255,.55)}'
    '.p6tbl span.hi{background:rgba(255,153,28,.2)}'
    '.p6led{display:flex;align-items:center;gap:14px;margin-top:12px;padding:14px 14px;border-radius:14px;background:rgba(255,255,255,.05);'
    'border:1.5px solid rgba(255,255,255,.1)}'
    '.p6led.hi{border-color:rgba(255,170,70,.9);background:rgba(255,153,28,.12)}'
    '.p6led .tile{width:46px;height:46px;border-radius:13px}'
    '.p6led b{display:block;font:700 22px Inter}.p6led span{display:block;margin-top:4px;font:400 22px Inter;color:rgba(255,255,255,.72)}'
    '.p6arr{position:absolute;height:38px;border-radius:999px;display:flex;align-items:center;justify-content:center;font:400 17px Mono;'
    'letter-spacing:.06em;white-space:nowrap}'
    '.p6arr.red{background:rgba(40,8,6,.92);border:1.5px solid rgba(255,90,78,.8);color:#FF8A80}'
    '.p6arr.gold{background:#FF991C;color:#0A0A0A;border:1.5px solid #FFD08A;font-weight:700;box-shadow:0 0 26px rgba(255,153,28,.55)}'
    '.p6fin{display:inline-flex;align-items:center;gap:18px;height:92px;padding:0 40px 0 14px;border-radius:26px;background:#FF991C;color:#0A0A0A;'
    'font:700 40px Unbounded;letter-spacing:-.03em;border:1.5px solid #FFD08A;box-shadow:0 0 60px rgba(255,153,28,.5),0 24px 50px rgba(0,0,0,.5)}'
    '.p6fin .tile{width:66px;height:66px;border-radius:18px;background:#0A0A0A;color:#FF991C;border-color:rgba(0,0,0,.4);box-shadow:none}'
    # kolom komentar (a53)
    '.p6row{display:flex;align-items:center;gap:12px;height:48px;padding:0 12px;border-radius:14px;margin-top:6px;font:700 22px Inter;color:#fff;'
    'border:1.5px solid transparent;white-space:nowrap}'
    '.p6row .n{display:flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:9px;background:rgba(255,255,255,.08);'
    'font:700 15px Unbounded;color:rgba(255,255,255,.75);flex:none}'
    '.p6row svg{flex:none;color:rgba(255,255,255,.6)}'
    '.p6row.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A;box-shadow:0 0 26px rgba(255,153,28,.45)}'
    '.p6row.on .n{background:rgba(10,10,10,.15);color:#0A0A0A}.p6row.on svg{color:#0A0A0A}'
    '.p6in{display:flex;align-items:center;gap:10px;margin-top:16px}'
    '.p6in .fld{position:relative;flex:1;height:50px;border-radius:14px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.16);'
    'display:flex;align-items:center;padding:0 14px;font:400 22px Inter;color:#fff;white-space:nowrap;overflow:hidden}'
    '.p6in .ph{position:absolute;left:14px;color:rgba(255,255,255,.35)}'
    '.p6car{display:inline-block;width:2px;height:24px;background:#FF991C;margin-left:3px}'
)


def css(b):
    if P6CSS not in b.css:
        b.css.append(P6CSS)


def cchip(b, text, y, t, ic=None, cls='', i=None, out=None, x=0, w=1920):
    """chip di tengah (flex center). Id pembungkus = i, chip = i+'c'."""
    i = i or b.nid('cc')
    small = 'sm' in cls
    inner = (f'<span class="ci">{icon(ic, 22 if small else 28, 2)}</span><span>{text}</span>' if ic
             else f'<span style="padding-left:18px">{text}</span>')
    b.raw(f'<div class="abs x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;display:flex;justify-content:center">'
          f'<span class="chip {cls}" id="{i}c" style="position:relative">{inner}</span></div>')
    b.js(f"IN('#{i}', {b.L(t)}, {{y:20, blur:8}});")
    if out is not None:
        b.out('#' + i, out)
    return i


def card3(b, i, x, y, w, h, inner, t, ry=0.0, rx=0.0, cls='solid', o=None, style='', z=0):
    """kartu kaca di pembungkus 3D (miring tetap) + masuk IN3. Id kartu = i."""
    b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;transform:translateZ({z}px) rotateY({ry}deg) rotateX({rx}deg)">'
          f'<div class="gl {cls} x" id="{i}" style="inset:0;{style}">{inner}</div></div>')
    b.js(f"IN3('#{i}', {b.L(t)}, {kit.J(o or {'ry': -26, 'rx': 8, 'z': -220, 'y': 40})});")
    return i


def dot(b, i):
    b.raw(f'<div class="pulse" id="{i}"></div>')
    return i


def grow(b, cid, steps, pad=28, d=0.42):
    """kartu tumbuh ngikut isi yang muncul: steps = [(t, id elemen terbawah yang udah kelihatan)]; tinggi = bawah elemen + pad.
    Langkah pertama = tinggi awal (t-nya diabaikan). Diukur waktu build (font udah dimuat). Seek-safe: fromTo, immediateRender:false."""
    ids = ','.join(f"'{i}'" for _, i in steps)
    js = (f"(function(){{const el=$('#{cid}'); el.style.overflow='hidden'; const H=[{ids}].map(i=>{{const e=$('#'+i); let top=0, n=e;"
          f"while(n && n!==el){{top+=n.offsetTop; n=n.offsetParent;}} return top+e.offsetHeight+{pad};}});"
          f"gsap.set(el,{{height:H[0]}});")
    for k, (t, _) in enumerate(steps[1:], 1):
        js += f"tl.fromTo(el,{{height:H[{k - 1}]}},{{height:H[{k}], duration:{d}, ease:'power3.out', immediateRender:false}},F({b.L(t)}));"
    b.js(js + '})();')


# ═══════════════════════════ a46-software (muka) ═══════════════════════════
def a46():
    """Muka. Kanan: kartu kecil 'Cerita tadi nunjukin ke mana arahnya' (kompas). Kiri: 'JUDUL VIDEO INI · Project AI' (lalu redup)
    → 'KE DEPANNYA · Semua bakal jadi urusan software' kata per kata, 'software' emas."""
    t0, t1 = T('a46-software')
    f = Face('a46-software', t0, t1)
    css(f)
    f.auto_out = False                       # 'software' diucap mepet akhir beat → keluar sendiri lebih telat, frame terakhir tetap bersih
    f.shade(SHADE_LR, t=t0 + 0.05, out=t1 - 0.5)
    t_cer, t_kem, t_ara = at('Cerita tadi', 778.9), at('kemana', 780), at('arahnya', 780.5)
    t_jud, t_pro, t_ai = at('Judul video', 781), at('Project AI', 782), at('AI', 782.4)
    t_tapi, t_dep = at('Tapi ke depannya', 783), at('depannya', 783.5)
    t_sem, t_bak, t_jadi, t_uru, t_sof = at('semua bakal', 784.5), at('bakal jadi', 785), at('jadi urusan', 785.2), at('urusan', 785.5), at('software', 785.9)
    # kanan: arah cerita
    card = (f'<div class="row" style="gap:16px"><span class="tile" id="a46t" style="width:70px;height:70px;border-radius:20px">{icon("compass", 36)}</span>'
            f'<div class="k">CERITA TADI</div></div>'
            f'<div style="margin-top:18px;font:600 32px/1.28 Unbounded;letter-spacing:-.03em">Nunjukin ke mana '
            f'<span class="hlw" id="a46h"><i></i><b>arahnya</b></span></div>')
    f.glass(1466, 230, 404, None, card, t=t_cer + 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a46c', out=t_tapi - 0.1)
    f.js(f"ON('#a46t', {f.L(t_kem - 0.05)}); PULSE('#a46t', {f.L(t_kem - 0.05)}, 1.12); HLW('#a46h', {f.L(t_ara - 0.05)});")
    # kiri: judul video → ke depannya
    f.el('JUDUL VIDEO INI', 62, 236, cls='p6lab mut', t=t_jud - 0.05, a='FADE', i='a46l1')
    k1 = f.kw([('Project', 0), ('AI', 0)], 60, 270, [t_pro - 0.15, t_ai - 0.15], w=390, size=60)
    f.to(f'#{k1}, #a46l1', t_tapi, {'opacity': 0.32}, 0.4)
    f.el('KE DEPANNYA', 62, 404, cls='p6lab', t=t_dep - 0.15, a='FADE', i='a46l2')
    f.kw([('Semua', 0), ('bakal', 0), ('jadi', 0), ('urusan', 0), ('software', 1)], 60, 438,
         [t_sem - 0.15, t_bak - 0.15, t_jadi - 0.15, t_uru - 0.15, t_sof - 0.18], w=392, size=52)
    f.js(f"OUT('.x', {f.dur - 0.24:.3f}, {{y:-14, d:0.16}});")
    f.build()


# ═══════════════════════════ g47-bidang ═══════════════════════════
G47 = [('db', 'Data', 'Ada yang ngurus', 'A'), ('shield', 'Keamanan', 'Ada yang ngurus', 'B'),
       ('design', 'Tampilan aplikasi', 'Ada yang bikin', 'C'), ('sparkles', 'AI', 'Ada yang ngurus', 'D')]


def g47():
    """head 'Sekarang orang masih misah-misahin bidangnya' + 4 slot bersekat; kartu bidang (Data · Keamanan · Tampilan aplikasi · AI) masuk tepat kata.
    'Ke depannya semua bidang' → keempatnya meluncur ke tengah jadi satu kartu emas; ubin di dalamnya merapat pas 'menyatu'."""
    t0, t1 = T('g47-bidang')
    b = G('g47-bidang', t0, t1)
    b.fade_in = 0.5
    b.auto_out = False                       # 'menyatu' diucap 0,3 dtk sebelum beat habis → keluar lebih telat
    css(b)
    t_sek, t_mis = at('Sekarang orang', 786.9), at('misah-misahin', 788)
    tk = [at('data', 789.6), at('keamanan', 790.5), at('tampilan', 791.8), at('AI', 793.8)]
    t_ked, t_sem, t_bak, t_meny = at('Kedepannya', 794.3), at('semua bidang', 794.9), at('bakalan', 795.8), at('menyatu', 796)
    hd = b.head('Sekarang orang masih [misah-misahin] bidangnya', t_sek - 0.05, y=64, size=52, hl=t_mis - 0.05)
    CW, CH, GAP, CY = 360, 400, 90, 290
    x0 = 960 - (4 * CW + 3 * GAP) / 2
    out1 = [hd]
    for k in range(4):
        x = x0 + k * (CW + GAP)
        b.raw(f'<div class="p6slot x" id="g47s{k}" style="left:{x:.0f}px;top:{CY}px;width:{CW}px;height:{CH}px"></div>')
        b.js(f"FADE('#g47s{k}', {b.L(t_mis + 0.1 + k * 0.08)}, .3);")
        out1.append(f'g47s{k}')
        if k:
            wid = b.wire(f'M{x - GAP / 2:.0f} {CY - 30} L{x - GAP / 2:.0f} {CY + CH + 30}', t_mis + 0.05 + k * 0.08, cls='dim dash')
            out1.append(wid)
    for k, (ic, name, pre, ini) in enumerate(G47):
        x = x0 + k * (CW + GAP)
        kk = k - 1.5
        inner = (f'<div class="abs" style="left:22px;top:20px;display:flex;align-items:center;gap:10px">'
                 f'<span class="p6av">{icon("user", 22, 2)}</span><span style="font:400 19px Inter;color:rgba(255,255,255,.66)">{pre}</span></div>'
                 f'<div class="tile abs" id="g47t{k}" style="left:{(CW - 140) / 2:.0f}px;top:96px;width:140px;height:140px;border-radius:38px">{icon(ic, 68)}</div>'
                 f'<div class="abs" style="left:14px;right:14px;top:262px;text-align:center;font:600 33px/1.18 Unbounded;letter-spacing:-.03em">{name}</div>')
        card3(b, f'g47c{k}', x, CY, CW, CH, inner, tk[k] - 0.2, ry=-kk * 6, rx=3, z=-abs(kk) * 30,
              o={'ry': -26 if k < 2 else 26, 'rx': 8, 'z': -220, 'y': 40})
        b.js(f"ON('#g47c{k}, #g47t{k}', {b.L(tk[k] - 0.05)}); PULSE('#g47t{k}', {b.L(tk[k] - 0.05)}, 1.1);")
        if k:
            b.js(f"OFF('#g47c{k - 1}, #g47t{k - 1}', {b.L(tk[k] - 0.05)});")
        sfx(b, tk[k] - 0.15, 'pop.mp3', -10)
    # ke depannya: semua meluncur ke tengah
    tg = t_ked - 0.05
    b.out(', '.join('#' + i for i in out1), tg)
    for k in range(4):
        cx = x0 + k * (CW + GAP) + CW / 2
        b.to(f'#g47c{k}', tg + 0.02 + abs(k - 1.5) * 0.05, {'x': round(960 - cx), 'y': 30, 'scale': 0.42, 'autoAlpha': 0}, 0.6, 'power2.inOut')
    sfx(b, tg + 0.1, 'whoosh-short.mp3', -8)
    TX = [0, 150, 300, 450]
    tiles = ''.join(f'<span class="tile on" id="g47u{k}" style="position:absolute;left:{TX[k]}px;top:0;width:110px;height:110px;border-radius:32px;'
                    f'z-index:{k + 1}">{icon(ic, 54)}</span>' for k, (ic, _, _, _) in enumerate(G47))
    inner = (f'<div class="k" style="text-align:center">KE DEPANNYA</div>'
             f'<div style="position:relative;width:560px;height:110px;margin:22px auto 0">{tiles}</div>'
             f'<div style="margin-top:30px;text-align:center;font:700 56px/1.1 Unbounded;letter-spacing:-.04em">Semua bidang bakal '
             f'<span class="hlw" id="g47h"><i></i><b>nyatu</b></span></div>')
    card3(b, 'g47big', 960 - 520, 290, 1040, 360, inner, t_sem - 0.1, cls='solid on', style='padding:34px 40px',
          o={'ry': 0, 'rx': 14, 'z': -420, 'y': 30, 'blur': 14})
    sfx(b, t_sem - 0.1, 'impact-bass.mp3', -10)
    # ubin merapat pas 'bakalan menyatu'
    CL = [165, 195, 225, 255]
    tm = t_bak - 0.1
    for k in range(4):
        b.to(f'#g47u{k}', tm, {'x': CL[k] - TX[k]}, 0.45, 'power3.inOut')
    b.js(f"HLW('#g47h', {b.L(tm + 0.05)}); PULSE('#g47big', {b.L(t_meny - 0.1)}, 1.04);")
    b.js(f"OUT('.x', {b.dur - 0.22:.3f}, {{y:-14, d:0.15}});")
    b.build()


# ═══════════════════════════ g48-fullstack ═══════════════════════════
LY = 560                                     # garis 'ujung ke ujung' (dipakai juga g49)
NX = [240, 600, 960, 1320, 1680]
CAPS = (110, 1810)
G48 = [('chat', 'Ngobrol sama klien'), ('map', 'Rancang alur'), ('design', 'Bikin tampilan'), ('server', 'Bikin sistem di belakang'),
       ('rocket', 'Aplikasi jalan &amp; dipakai')]


def g48():
    """Fase 1: 'Jalan karier yang paling masuk akal' + chip 'buat orang di bidang teknologi' → teks emas besar 'Full stack'.
    Fase 2: 'Full stack' naik ke kiri atas + kartu kamus ARTINYA. Fase 3: garis ujung ke ujung, 5 tahap nyala tepat kata + titik cahaya."""
    t0, t1 = T('g48-fullstack')
    b = G('g48-fullstack', t0, t1)
    css(b)
    t_mak, t_jal, t_mas = at('Makanya', 796.5), at('jalan karir', 797.5), at('masuk akal', 798.5)
    t_bid, t_fs, t_fs2, t_art = at('bidang teknologi', 799.5), at('full stack memang', 800.5), at('Full stack itu', 801.5), at('artinya', 802.3)
    t_uj, t_uj2 = at('dari ujung', 804.3), at('ke ujung', 804.9)
    tn = [at('ngobrol', 805.8), at('ngerancang', 807), at('bikin tampilannya', 808.8), at('bikin sistem', 809.8), at('aplikasinya jalan', 811.3)]
    t_dip = at('dipakai', 812.4)
    # ── fase 1
    hd = b.head('Jalan karier yang paling [masuk akal]', t_mak - 0.05, eyebrow='Menurut saya', y=140, size=62, t_title=t_jal - 0.1, hl=t_mas - 0.05)
    ch = cchip(b, 'Buat orang di bidang teknologi', 318, t_bid - 0.25, ic='laptop', i='g48c1')
    big = b.bigt('Full stack', 0, 450, t_fs - 0.12, size=170, cls='goldtxt', w=1920, align='center')
    sfx(b, t_fs - 0.1, 'impact-bass.mp3', -9)
    # ── fase 2: naik ke kiri atas + kamus (pusat teks besar 960,537 → 440,160, skala .5)
    tm = t_fs2 - 0.15
    b.out(f'#{hd}, #{ch}', tm - 0.05)
    b.to(f'#{big}', tm, {'x': -520, 'y': -377, 'scale': 0.5}, 0.65, 'power3.inOut')
    kam = (f'<div class="k">ARTINYA</div><div style="margin-top:12px;font:700 36px/1.32 Inter">Kamu bisa ngerjain satu project '
           f'<span class="hlw" id="g48h"><i></i><b>dari ujung ke ujung</b></span></div>')
    b.glass(860, 70, 960, None, kam, t=t_art - 0.2, cls='dark pad', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 30}, i='g48k',
            style='padding:28px 34px')
    b.js(f"HLW('#g48h', {b.L(t_uj - 0.05)});")
    # ── fase 3: garis ujung ke ujung
    b.wire(f'M{CAPS[0]} {LY} L{CAPS[1]} {LY}', t_uj - 0.1, cls='dim dash')
    for j, (cx, tc) in enumerate(zip(CAPS, (t_uj - 0.05, t_uj2 - 0.05))):
        b.raw(f'<div class="p6cap x" id="g48e{j}" style="left:{cx}px;top:{LY}px"></div>')
        b.js(f"POP('#g48e{j}', {b.L(tc)}, {{from:.2}});")
    b.el('UJUNG', CAPS[0] - 30, LY + 26, cls='p6lab mut', t=t_uj, a='FADE', i='g48u0')
    b.el('UJUNG', CAPS[1] - 30, LY + 26, cls='p6lab mut', t=t_uj2, a='FADE', i='g48u1')
    TS = 136
    prev_x = CAPS[0] + 14
    for k, ((ic, lab), tt) in enumerate(zip(G48, tn)):
        x = NX[k]
        b.raw(f'<div class="abs x" id="g48n{k}" style="left:{x - 160}px;top:{LY - TS / 2 - 34:.0f}px;width:320px;text-align:center">'
              f'<div class="p6mono" style="height:26px;color:rgba(255,255,255,.45)">0{k + 1}</div>'
              f'<span class="tile" id="g48t{k}" style="margin:8px auto 0;width:{TS}px;height:{TS}px;border-radius:38px">{icon(ic, 66)}</span>'
              f'<div style="margin-top:16px;font:700 28px/1.22 Inter">{lab}</div></div>')
        b.js(f"POP('#g48n{k}', {b.L(tt - 0.15)}, {{from:.55}}); ON('#g48t{k}', {b.L(tt - 0.05)}); PULSE('#g48t{k}', {b.L(tt - 0.05)}, 1.1);")
        if k:
            b.js(f"OFF('#g48t{k - 1}', {b.L(tt - 0.05)});")
        sfx(b, tt - 0.12, 'pop.mp3', -11)
        wid = b.wire(f'M{prev_x:.0f} {LY} L{x - TS / 2 - 8:.0f} {LY}', tt - 0.5, dur=0.35)
        dot(b, f'g48p{k}')
        b.js(f"TRAVEL('#g48p{k}', '#{wid}', {b.L(tt - 0.5)}, .4);")
        prev_x = x + TS / 2 + 8
    # akhir: semua tahap nyala + titik cahaya lewat satu garis penuh
    wl = b.wire(f'M{prev_x:.0f} {LY} L{CAPS[1] - 14} {LY}', t_dip - 0.3, dur=0.25)
    b.js(f"ON('#g48t0, #g48t1, #g48t2, #g48t3, #g48t4', {b.L(t_dip - 0.15)}); PULSE('#g48e1', {b.L(t_dip)}, 1.4);")
    b.wires.append(f'<path id="g48all" d="M{CAPS[0]} {LY} L{CAPS[1]} {LY}" style="stroke:none"/>')
    dot(b, 'g48pa')
    b.js(f"TRAVEL('#g48pa', '#g48all', {b.L(t_dip - 0.2)}, .55);")
    sfx(b, t_dip - 0.15, 'chime.mp3', -12)
    b.build()


# ═══════════════════════════ g49-macet ═══════════════════════════
G49_N = [('chat', 'Ngobrol sama klien'), ('map', 'Rancang alur'), None, ('server', 'Sistem di belakang'), ('rocket', 'Jalan &amp; dipakai')]
G49_COL = [('db', 'Data'), ('shield', 'Keamanan'), ('design', 'Tampilan'), ('sparkles', 'AI')]


def g49():
    """Fase 1: garis 5 tahap (g48), tahap tengah jadi 'Kamu' pas 'pegang satu bagian'; kerjaan numpuk antre, Kamu merah = titik macet;
    tahap lain jadi ubin otomasi emas + titik cahaya jalan pas 'udah bisa jalan pakai otomasi'.
    Fase 2: panel 'Perusahaan besar' 4 spesialis (bidang g47); bagian kerjaannya satu-satu jadi otomatis (makin cepat) pas 'makin banyak … diambil alih'."""
    t0, t1 = T('g49-macet')
    b = G('g49-macet', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_kal, t_peg = at('Kalau misalkan kamu pegang', 813.4), at('pegang satu', 814.2)
    t_baka, t_tit, t_mac = at('bakal jadi titik', 815.3), at('titik macet', 815.9), at('macet', 816.3)
    t_sem, t_nun = at('Semua kerjaan', 816.8), at('nunggu kamu', 817.5)
    t_lain, t_jal, t_oto = at('bagian lainnya', 818.9), at('bisa jalan', 819.9), at('otomasi', 820.5)
    t_per, t_pos, t_fok = at('perusahaan besar', 821.3), at('posisi', 822), at('fokus', 822.4)
    t_mung, t_tapi, t_lama = at('mungkin masih', 823.5), at('Tapi, makin', 824.4), at('lama', 825.2)
    t_dia, t_oto2 = at('diambil alih', 827.6), at('otomasi', 828.7)
    ph1 = []
    # ── fase 1
    hd = b.head('Kamu bakal jadi [titik macet]', t_kal - 0.05, eyebrow='Kalau kamu pegang satu bagian', y=60, size=58,
                t_title=t_baka - 0.15, hl=t_tit - 0.05)
    ph1.append(hd)
    ph1.append(b.wire(f'M{CAPS[0]} {LY} L{CAPS[1]} {LY}', t0 + 0.1, cls='dim dash'))
    TS = 112
    for k, n in enumerate(G49_N):
        if n is None:
            continue
        ic, lab = n
        x = NX[k]
        b.raw(f'<div class="abs x" id="g49n{k}" style="left:{x - 140}px;top:{LY - TS / 2:.0f}px;width:280px;text-align:center">'
              f'<div style="position:relative;margin:0 auto;width:{TS}px;height:{TS}px">'
              f'<span class="tile" style="position:absolute;inset:0;width:{TS}px;height:{TS}px;border-radius:32px">{icon(ic, 54)}</span>'
              f'<span class="tile on" id="g49z{k}" style="position:absolute;inset:0;width:{TS}px;height:{TS}px;border-radius:32px">{icon("zap", 54)}</span></div>'
              f'<div style="margin-top:14px;font:700 23px/1.22 Inter;color:rgba(255,255,255,.8)">{lab}</div></div>')
        b.js(f"POP('#g49n{k}', {b.L(t0 + 0.15 + k * 0.07)}, {{from:.6}}); tl.set('#g49z{k}', {{autoAlpha:0}}, 0);")
        ph1.append(f'g49n{k}')
    # Kamu (tahap tengah)
    KS = 140
    b.raw(f'<div class="abs x" id="g49k" style="left:{960 - 160}px;top:{LY - KS / 2:.0f}px;width:320px;text-align:center">'
          f'<span class="tile" id="g49kt" style="margin:0 auto;width:{KS}px;height:{KS}px;border-radius:40px">{icon("user", 70)}</span>'
          f'<div style="margin-top:14px;font:600 30px Unbounded;letter-spacing:-.03em">Kamu</div>'
          f'<div style="margin-top:4px;font:400 21px Inter;color:rgba(255,255,255,.64)">pegang satu bagian</div></div>')
    b.js(f"POP('#g49k', {b.L(t_peg - 0.1)}, {{from:.5}}); ON('#g49kt', {b.L(t_peg)}); PULSE('#g49kt', {b.L(t_peg)}, 1.1);"
         f"ON('#g49kt', {b.L(t_mac - 0.05)}, 'bad'); PULSE('#g49kt', {b.L(t_mac - 0.05)}, 1.14);")
    sfx(b, t_peg - 0.1, 'pop.mp3', -9)
    ph1.append('g49k')
    # garis merah putus antara tahap 2 dan Kamu + antrean kerjaan
    ph1.append(b.wire(f'M{NX[1] + TS / 2 + 8:.0f} {LY} L{960 - KS / 2 - 10} {LY}', t_mac - 0.1, cls='p6red dash'))
    for k in range(5):
        x = 960 - KS / 2 - 14 - 66 - k * 34
        y = LY - 41 - (k % 2) * 9
        b.raw(f'<div class="p6doc x" id="g49q{k}" style="left:{x:.0f}px;top:{y:.0f}px;transform:rotate({(-4 if k % 2 else 3)}deg)">{icon("file", 32, 1.9)}</div>')
        b.js(f"IN('#g49q{k}', {b.L(t_sem - 0.1 + k * 0.24)}, {{x:-70, y:0, blur:6, d:.35}});")
        ph1.append(f'g49q{k}')
    sfx(b, t_sem, 'whoosh-short.mp3', -12)
    ph1.append(b.chip('Semua kerjaan nunggu kamu', 520, 400, t=t_nun - 0.2, ic='clock', cls='bad p6bad', i='g49c1'))
    # tahap lain jalan pakai otomasi
    for j, k in enumerate((0, 1, 3, 4)):
        b.js(f"POP('#g49z{k}', {b.L(t_lain + j * 0.1)}, {{from:.4}});")
    sfx(b, t_lain, 'pop.mp3', -10)
    w1 = b.wire(f'M{NX[0] + TS / 2 + 8} {LY} L{NX[1] - TS / 2 - 8} {LY}', t_jal - 0.25, dur=0.3)
    w2 = b.wire(f'M{NX[3] + TS / 2 + 8} {LY} L{NX[4] - TS / 2 - 8} {LY}', t_jal - 0.15, dur=0.3)
    ph1 += [w1, w2]
    dot(b, 'g49p1')
    dot(b, 'g49p2')
    b.js(f"TRAVEL('#g49p1', '#{w1}', {b.L(t_jal + 0.1)}, .45); TRAVEL('#g49p2', '#{w2}', {b.L(t_jal + 0.25)}, .45);"
         f"TRAVEL('#g49p1', '#{w1}', {b.L(t_oto + 0.05)}, .45); TRAVEL('#g49p2', '#{w2}', {b.L(t_oto + 0.2)}, .45);")
    ph1.append(cchip(b, 'Bagian lainnya udah bisa jalan pakai otomasi', 790, t_jal - 0.2, ic='zap', cls='on', i='g49c2'))
    # ── fase 2: perusahaan besar
    tf = t_per - 0.25
    b.out(', '.join('#' + i for i in ph1), tf, {'st': 0.012, 'd': 0.26})
    PX, PY, PW, PH = 160, 150, 1600, 470
    cols = ''
    CWc, GAPc = 350, 26
    cx0 = (PW - (4 * CWc + 3 * GAPc)) / 2
    for c, (ic, name) in enumerate(G49_COL):
        tasks = ''.join(f'<div class="p6task" id="g49b{c}{r}"><span class="ico ic0">{icon("file", 19, 2)}</span><span class="ico ic1">{icon("zap", 19, 2.2)}</span>'
                        f'<span class="lb0"><i style="width:{[78, 62, 70][r]}%"></i><i style="width:{[44, 52, 36][r]}%"></i></span><span class="lb1">OTOMATIS</span></div>'
                        for r in range(3))
        cols += (f'<div class="gl dark x" id="g49col{c}" style="left:{cx0 + c * (CWc + GAPc):.0f}px;top:118px;width:{CWc}px;height:322px;padding:22px 22px">'
                 f'<div class="row" style="gap:14px"><span class="tile" id="g49u{c}" style="width:66px;height:66px;border-radius:19px">{icon("user", 32)}</span>'
                 f'<div><div class="p6mono" style="font-size:15px">SPESIALIS</div>'
                 f'<div style="margin-top:6px;display:flex;align-items:center;gap:9px;font:700 27px Inter">'
                 f'<span style="color:#FF991C;display:flex">{icon(ic, 24, 2)}</span>{name}</div></div></div>'
                 f'<div style="margin-top:8px">{tasks}</div></div>')
    head = (f'<div class="row" style="position:absolute;left:36px;top:28px;gap:18px"><span class="tile on" style="width:62px;height:62px;border-radius:18px">'
            f'{icon("server", 32)}</span><div style="font:600 34px Unbounded;letter-spacing:-.03em">Perusahaan besar</div></div>'
            f'<div class="p6mono x" id="g49fk" style="position:absolute;right:36px;top:52px;color:#FF991C">POSISI FOKUS DI SATU BIDANG</div>')
    b.raw(f'<div class="abs p3" style="left:{PX}px;top:{PY}px;width:{PW}px;height:{PH}px;transform:rotateX(4deg)">'
          f'<div class="gl solid x" id="g49pan" style="inset:0">{head}{cols}</div></div>')
    b.js(f"IN3('#g49pan', {b.L(t_per - 0.15)}, {{ry:-18, rx:10, z:-320, y:50, d:.7}}); FADE('#g49fk', {b.L(t_fok - 0.1)}, .35);")
    sfx(b, t_per - 0.15, 'whoosh-short.mp3', -9)
    for c in range(4):
        b.js(f"IN3('#g49col{c}', {b.L(t_pos - 0.15 + c * 0.18)}, {{ry:-22, rx:6, z:-160, y:40, d:.55}});")
    b.ilus('ILUSTRASI', t=t_per + 0.3)
    b.chip('Mungkin masih ada', PX, PY + PH + 34, t=t_mung - 0.15, ic='check', i='g49c3')
    b.to('#g49c3', t_tapi, {'opacity': 0.38}, 0.4)
    # bagian kerjaan diambil alih otomasi satu-satu, makin lama makin cepat
    order = [(0, 2), (2, 1), (1, 0), (3, 2), (0, 0), (2, 2), (3, 0), (1, 2), (0, 1), (3, 1), (2, 0), (1, 1)]
    ta, tb_ = t_lama - 0.05, t_dia + 0.55
    for j, (c, r) in enumerate(order):
        tt = ta + (tb_ - ta) * (j / (len(order) - 1)) ** 0.62
        b.js(f"ON('#g49b{c}{r}', {b.L(tt)}); PULSE('#g49b{c}{r}', {b.L(tt)}, 1.05);")
    sfx(b, ta, 'pop.mp3', -12)
    b.chip('Makin banyak bagian kerjaan diambil alih otomasi', 960 - 200, PY + PH + 34, t=t_dia - 0.15, ic='zap', cls='on', i='g49c4')
    b.js(f"tl.to('#g49u0, #g49u1, #g49u2, #g49u3', {{opacity:.35, duration:.4}}, F({b.L(t_oto2 - 0.15)}));")
    b.build()


# ═══════════════════════════ a50-siap (muka) ═══════════════════════════
def a50():
    """Muka. Fase 1: kiri kata kinetik 'Pegang project dari awal sampai akhir'; kanan kartu 'Makin siap ngadepin perubahan di dunia teknologi
    · beberapa tahun ke depan'. Fase 2 (kabar baiknya): kanan kartu emas + logo Claude 'Dengan bantuan AI, belajar jadi full stack sekarang
    jauh lebih gampang'."""
    t0, t1 = T('a50-siap')
    f = Face('a50-siap', t0, t1)
    css(f)
    f.shade(SHADE_LR, t=t0 + 0.05, out=t1 - 0.5)
    t_meg, t_pro, t_dari, t_awal = at('megang', 830.6), at('proyek dari', 830.9), at('dari awal', 831.1), at('awal', 831.3)
    t_samp, t_akh = at('sampai akhir', 831.7), at('akhir', 832)
    t_siap, t_per, t_tek, t_tah = at('makin siap', 832.5), at('perubahan', 833.9), at('dunia teknologi', 834.6), at('beberapa tahun', 835.4)
    t_kab, t_ban, t_ai, t_bel = at('kabar baiknya', 836.7), at('bantuan AI', 837.6), at('AI', 838.1), at('belajar jadi', 838.4)
    t_fs, t_jauh, t_gam = at('full stack sekarang', 839.2), at('jauh lebih', 840), at('gampang', 840.4)
    # ── fase 1
    k1 = f.kw([('Pegang', 0), ('project', 0), ('dari', 0), ('awal', 1), ('sampai', 1), ('akhir', 1)], 60, 270,
              [t_meg - 0.15, t_pro - 0.15, t_dari - 0.15, t_awal - 0.15, t_samp - 0.15, t_akh - 0.15], w=392, size=56)
    card = (f'<div class="row" id="a50r" style="gap:16px"><span class="tile" id="a50t" style="width:70px;height:70px;border-radius:20px">{icon("rocket", 36)}</span>'
            f'<div class="k">MAKIN SIAP</div></div>'
            f'<div id="a50l1" style="margin-top:18px;font:700 32px/1.3 Inter">Ngadepin perubahan</div>'
            f'<div id="a50l2" style="font:700 32px/1.3 Inter">di dunia teknologi</div>'
            f'<div id="a50l3" class="row" style="margin-top:18px;gap:10px;font:400 22px Inter;color:rgba(255,255,255,.7)">'
            f'<span style="color:#FF991C;display:flex">{icon("calendar", 24, 2)}</span>beberapa tahun ke depan</div>')
    f.glass(1466, 220, 404, None, card, t=t_siap - 0.1, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a50c')
    f.js(f"IN('#a50l1', {f.L(t_per - 0.2)}, {{y:16, blur:8}}); IN('#a50l2', {f.L(t_tek - 0.15)}, {{y:16, blur:8}});"
         f"IN('#a50l3', {f.L(t_tah - 0.15)}, {{y:14, blur:6}}); ON('#a50t', {f.L(t_siap)}); PULSE('#a50t', {f.L(t_siap)}, 1.12);")
    grow(f, 'a50c', [(None, 'a50r'), (t_per - 0.25, 'a50l1'), (t_tek - 0.2, 'a50l2'), (t_tah - 0.2, 'a50l3')])
    # ── fase 2: kabar baiknya
    tf = t_kab - 0.25
    f.out(f'#{k1}, #a50c', tf)
    card2 = (f'<div class="row" id="a50gr" style="gap:16px"><span id="a50cl">{kit.claude(70, 14)}</span><div class="k">KABAR BAIKNYA</div></div>'
             f'<div id="a50m1" style="margin-top:20px;font:400 26px/1.35 Inter;color:rgba(255,255,255,.78)">Dengan bantuan AI,</div>'
             f'<div id="a50m2" style="margin-top:6px;font:700 33px/1.28 Inter">belajar jadi full stack sekarang</div>'
             f'<div id="a50m3" style="margin-top:12px;font:700 33px/1.28 Inter"><span class="hlw" id="a50h"><i></i><b>jauh lebih gampang</b></span></div>')
    f.glass(1466, 200, 404, None, card2, t=t_kab - 0.1, cls='solid on pad', o={'ry': 26, 'rx': 6, 'z': -220, 'y': 30}, i='a50g')
    f.js(f"IN('#a50m1', {f.L(t_ban - 0.15)}, {{y:14, blur:6}}); PULSE('#a50cl', {f.L(t_ai - 0.05)}, 1.15);"
         f"IN('#a50m2', {f.L(t_bel - 0.15)}, {{y:16, blur:8}}); IN('#a50m3', {f.L(t_jauh - 0.15)}, {{y:16, blur:8}});"
         f"HLW('#a50h', {f.L(t_gam - 0.05)});")
    grow(f, 'a50g', [(None, 'a50gr'), (t_ban - 0.2, 'a50m1'), (t_bel - 0.2, 'a50m2'), (t_jauh - 0.2, 'a50m3')])
    sfx(f, t_kab - 0.1, 'chime.mp3', -13)
    f.build()


# ═══════════════════════════ g52-mulai ═══════════════════════════
G52_B = [('box', 'Bisnis kamu sendiri'), ('server', 'Kantor tempat kamu kerja'), ('users', 'Bisnis teman kamu')]
G52_Q = ['Data', 'apa', 'aja', 'yang', 'setiap', 'hari', 'kamu', 'salin', 'dari', 'satu', 'aplikasi', 'ke', 'aplikasi', 'lain?']


def _g52_win(k, name, ic, body):
    return (f'<div class="p6win x" id="g52w{k}"><div class="p6tb"><div class="dots"><i></i><i></i><i></i></div>'
            f'<span class="tile" id="g52wt{k}">{icon(ic, 20, 2)}</span>{esc(name)}</div><div class="p6bd">{body}</div></div>')


def g52():
    """Fase 1: 'Kalau mau mulai, caranya sederhana' + 'Cari satu bisnis' → 3 kartu (Bisnis sendiri · Kantor · Bisnis teman) tepat kata.
    Fase 2: 'Tanya satu pertanyaan ini ke pemiliknya' + kartu pertanyaan besar, kata muncul ikut ucapan.
    Fase 3 (benang merah g07): 3 jendela WhatsApp → Excel → Aplikasi pembukuan, panah merah 'copy-paste' pas 'salin dari satu aplikasi ke aplikasi
    lain'; pas 'dari pertanyaan tersebut nanti bisa jadi' panah jadi garis emas 'otomatis' + data ngalir; 'Project AI pertama kamu'."""
    t0, t1 = T('g52-mulai')
    b = G('g52-mulai', t0, t1)
    b.fade_out = 0.5
    css(b)
    t_kal, t_sed = at('Kalau kamu misalkan ingin', 854.6), at('sederhana', 856.8)
    t_cari = at('Cari satu bisnis', 857.2)
    tb = [at('bisnis kamu sendiri', 858.4), at('kantor', 859.5), at('bisnis teman', 860.9)]
    t_ter, t_tan, t_pem = at('Terus tanya', 861.7), at('tanya satu', 862), at('pemiliknya', 863.2)
    tq = []
    a_ = 863.9
    for w in G52_Q:
        a_ = at(w.rstrip('?'), a_)
        tq.append(a_)
        a_ += 0.02
    t_sal, t_dari, t_lain = tq[7], tq[8], tq[11]
    t_dp, t_nan, t_pro = at('Dari pertanyaan tersebut', 867.9), at('nanti bisa jadi', 869), at('proyek AI pertama', 870.3)
    # ── fase 1
    ph1 = [b.head('Kalau mau mulai, caranya [sederhana]', t_kal - 0.05, y=110, size=60, hl=t_sed - 0.05)]
    ph1.append(cchip(b, 'Cari satu bisnis', 262, t_cari - 0.15, ic='search', i='g52c1'))
    CW, CH, GAP, CY = 440, 300, 70, 400
    x0 = 960 - (3 * CW + 2 * GAP) / 2
    for k, ((ic, lab), tt) in enumerate(zip(G52_B, tb)):
        kk = k - 1
        inner = (f'<div class="tile abs" id="g52t{k}" style="left:{(CW - 120) / 2:.0f}px;top:38px;width:120px;height:120px;border-radius:34px">{icon(ic, 58)}</div>'
                 f'<div class="abs" style="left:18px;right:18px;top:184px;text-align:center;font:600 29px/1.2 Unbounded;letter-spacing:-.03em">{lab}</div>')
        card3(b, f'g52b{k}', x0 + k * (CW + GAP), CY, CW, CH, inner, tt - 0.2, ry=-kk * 6, rx=3, z=-abs(kk) * 30)
        b.js(f"ON('#g52b{k}, #g52t{k}', {b.L(tt - 0.05)}); PULSE('#g52t{k}', {b.L(tt - 0.05)}, 1.1);")
        if k:
            b.js(f"OFF('#g52b{k - 1}, #g52t{k - 1}', {b.L(tt - 0.05)});")
        sfx(b, tt - 0.15, 'pop.mp3', -10)
        ph1.append(f'g52b{k}')
    # ── fase 2: pertanyaan
    b.out(', '.join('#' + i for i in ph1), t_ter - 0.15, {'st': 0.03})
    b.raw(f'<div class="abs x" id="g52ask" style="left:0;top:48px;width:1920px;display:flex;justify-content:center">'
          f'<span class="chip" style="position:relative"><span class="ci" id="g52pm">{icon("user", 28, 2)}</span>'
          f'<span>Tanya satu pertanyaan ini ke pemiliknya</span></span></div>')
    b.js(f"IN('#g52ask', {b.L(t_tan - 0.15)}, {{y:20, blur:8}}); PULSE('#g52pm', {b.L(t_pem)}, 1.2);")
    spans = ''.join(f'<span style="display:inline-block;white-space:pre{";color:#FF991C" if w == "salin" else ""}">{esc(w)} </span>' for w in G52_Q)
    q = (f'<div class="abs" style="left:30px;top:4px;font:700 120px/1 Unbounded"><span class="goldtxt">“</span></div>'
         f'<div id="g52qt" style="margin-left:96px;font:700 40px/1.32 Inter;letter-spacing:-.01em">{spans}</div>')
    b.glass(250, 140, 1420, None, q, t=tq[0] - 0.3, cls='solid on', o={'ry': -16, 'rx': 8, 'z': -260, 'y': 40}, i='g52q',
            style='padding:30px 40px 30px 34px')
    b.js(f"WORDS('#g52qt span', {json.dumps([b.L(t - 0.12) for t in tq])});")
    # ── fase 3: benang merah — WhatsApp → Excel → Aplikasi pembukuan
    WW, WH, WG, WY = 470, 262, 160, 400
    wx0 = 960 - (3 * WW + 2 * WG) / 2
    chat = (f'<div class="p6mono" style="font-size:15px;margin-bottom:10px">PESANAN MASUK</div>'
            f'<div class="p6bub">Kak, pesan 2 kemeja ukuran L, kirim ke Bandung ya</div>')
    xl = ('<div class="p6tbl"><span class="th">BARANG</span><span class="th">QTY</span><span class="th">KOTA</span>'
          '<span id="g52x0">Kemeja L</span><span id="g52x1">2</span><span id="g52x2">Bandung</span>'
          '<span></span><span></span><span></span></div>')
    led = (f'<div class="p6mono" style="font-size:15px">JURNAL PENJUALAN</div>'
           f'<div class="p6led" id="g52l0"><span class="tile">{icon("coin", 24, 2)}</span><div><b>Penjualan baru</b>'
           f'<span>Kemeja L × 2 · Bandung</span></div></div>')
    wins = [('WhatsApp', 'wa', chat), ('Excel', 'graph', xl), ('Aplikasi pembukuan', 'book', led)]
    tw = t_sal - 0.55
    for k, (nm, ic, body) in enumerate(wins):
        x = wx0 + k * (WW + WG)
        b.raw(f'<div class="abs p3" style="left:{x:.0f}px;top:{WY}px;width:{WW}px;height:{WH}px;transform:rotateY({(1 - k) * 5}deg) rotateX(3deg)">'
              f'{_g52_win(k, nm, ic, body)}</div>')
        b.js(f"IN3('#g52w{k}', {b.L(tw + k * 0.12)}, {{ry:-24, rx:9, z:-280, y:50, d:.6}});")
    sfx(b, tw, 'whoosh-short.mp3', -9)
    b.ilus('ILUSTRASI', t=tw + 0.4)
    # data disalin: baris Excel (pas 'salin'), baris pembukuan (pas 'ke aplikasi lain')
    b.js(f"tl.set('#g52x0, #g52x1, #g52x2', {{autoAlpha:0}}, 0);"
         f"IN('#g52x0, #g52x1, #g52x2', {b.L(t_sal + 0.05)}, {{y:10, blur:4, d:.3, st:.12}}); ON('#g52x0, #g52x1, #g52x2', {b.L(t_sal + 0.05)}, 'hi');"
         f"IN('#g52l0', {b.L(t_lain + 0.1)}, {{y:14, blur:6, d:.35}}); ON('#g52l0', {b.L(t_lain + 0.1)}, 'hi');"
         f"OFF('#g52x0, #g52x1, #g52x2', {b.L(t_lain + 0.1)});")
    AY = WY + WH / 2
    segs = []
    for j in range(2):
        xa = wx0 + (j + 1) * WW + j * WG + 8
        xb = xa + WG - 16
        segs.append((xa, xb))
    red, gold = [], []
    for j, (xa, xb) in enumerate(segs):
        tr = (t_sal, t_lain - 0.05)[j]
        red.append(b.wire(f'M{xa:.0f} {AY:.0f} L{xb:.0f} {AY:.0f}', tr, cls='p6red dash'))
        red.append(b.wire(f'M{xb - 14:.0f} {AY - 12:.0f} L{xb:.0f} {AY:.0f} L{xb - 14:.0f} {AY + 12:.0f}', tr, cls='p6red dash'))
        mid = (xa + xb) / 2
        b.el('copy-paste', round(mid - 75), round(AY - 66), 150, cls='p6arr red', t=tr + 0.05, a='POP', o={'from': .6}, i=f'g52r{j}')
        red.append(f'g52r{j}')
        sfx(b, tr, 'click-soft.mp3', -10)
    # jadi otomatis
    tg = t_dp + 0.3
    b.out(', '.join('#' + i for i in red), tg, {'y': 0, 'd': 0.25})
    for j, (xa, xb) in enumerate(segs):
        gold.append(b.wire(f'M{xa:.0f} {AY:.0f} L{xb:.0f} {AY:.0f}', tg + 0.05 + j * 0.12, dur=0.35))
        b.wire(f'M{xb - 14:.0f} {AY - 12:.0f} L{xb:.0f} {AY:.0f} L{xb - 14:.0f} {AY + 12:.0f}', tg + 0.35 + j * 0.12, dur=0.2)
        mid = (xa + xb) / 2
        b.el('otomatis', round(mid - 72), round(AY - 66), 144, cls='p6arr gold', t=tg + 0.3 + j * 0.12, a='POP', o={'from': .5}, i=f'g52g{j}')
        dot(b, f'g52p{j}')
    sfx(b, tg + 0.3, 'chime.mp3', -11)
    b.to('#g52q, #g52ask', t_dp - 0.05, {'opacity': 0.5}, 0.4)          # pertanyaan tetap kelihatan (sumber project), redup
    # data ngalir sendiri: titik cahaya lewat 2 garis, jendela nyala bergantian
    for r, base in enumerate((t_nan - 0.35, t_nan + 0.55)):
        b.js(f"ON('#g52w0', {b.L(base - 0.1)}); TRAVEL('#g52p0', '#{gold[0]}', {b.L(base)}, .4); ON('#g52w1', {b.L(base + 0.4)});"
             f"PULSE('#g52x0, #g52x1, #g52x2', {b.L(base + 0.4)}, 1.06); TRAVEL('#g52p1', '#{gold[1]}', {b.L(base + 0.45)}, .4);"
             f"ON('#g52w2', {b.L(base + 0.85)}); PULSE('#g52l0', {b.L(base + 0.85)}, 1.05);")
    b.js(f"ON('#g52wt0, #g52wt1, #g52wt2', {b.L(t_nan + 1.3)});")
    b.el(f'<span class="p6fin"><span class="tile">{icon("zap", 34, 2.2)}</span>Project AI pertama kamu</span>', 0, 722, 1920, cls='abs',
         t=t_pro - 0.15, a='POP', o={'from': .6}, i='g52fin', style='display:flex;justify-content:center')
    sfx(b, t_pro - 0.15, 'impact-bass.mp3', -9)
    b.build()


# ═══════════════════════════ a53-komen (muka) ═══════════════════════════
A53 = [('bot', 'Agen CS'), ('dash', 'Portal data'), ('zap', 'Pusat otomasi'), ('target', 'Marketing &amp; sales'), ('file', 'Pengolahan dokumen'),
       ('app', 'Ganti satu aplikasi')]


def a53():
    """Muka. Kanan: kartu 'Kolom komentar' (ILUSTRASI) berisi 6 jenis project; satu baris nyala emas bergantian 3x pas 'mana yang paling pengen
    kamu pelajari', kolom isi ngetik 'Saya pilih nomor …'."""
    t0, t1 = T('a53-komen')
    f = Face('a53-komen', t0, t1)
    css(f)
    f.shade(SHADE_R, t=t0 + 0.05, out=t1 - 0.45)
    t_tul, t_kol, t_6 = at('tulis', 872), at('kolom komentar', 872.6), at('6 jenis', 873.6)
    t_man, t_pal, t_pel = at('Mana yang', 874.7), at('paling pengen', 875.1), at('pelajari', 875.8)
    rows = ''.join(f'<div class="p6row" id="a53r{k}"><span class="n">{k + 1}</span>{icon(ic, 22, 2)}<span>{lb}</span></div>'
                   for k, (ic, lb) in enumerate(A53))
    card = (f'<div class="row" id="a53hd" style="gap:14px"><span class="tile" id="a53t" style="width:56px;height:56px;border-radius:17px">{icon("comment", 30)}</span>'
            f'<div style="font:600 24px Unbounded;letter-spacing:-.02em">Kolom komentar</div>'
            f'<span class="p6mono" style="margin-left:auto;align-self:flex-start;font-size:12px;color:rgba(255,255,255,.4)">ILUSTRASI</span></div>'
            f'<div class="p6mono" id="a53k" style="margin-top:16px;font-size:14px;color:#FF991C">6 JENIS PROJECT TADI</div>{rows}'
            f'<div class="p6in" id="a53in"><span class="p6av">{icon("user", 20, 2)}</span><div class="fld"><span class="ph" id="a53ph">Tulis komentar…</span>'
            f'<span id="a53ty"></span><i class="p6car" id="a53car"></i></div></div>')
    f.glass(1462, 120, 414, None, card, t=t_tul - 0.15, cls='dark', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a53c',
            style='padding:22px 20px 22px')
    f.js(f"ON('#a53t', {f.L(t_kol - 0.05)}); PULSE('#a53t', {f.L(t_kol - 0.05)}, 1.12); FADE('#a53k', {f.L(t_6 - 0.1)}, .3);"
         f"IN('#a53c .p6row', {f.L(t_6 - 0.1)}, {{x:24, y:0, blur:6, d:.3, st:.06}});")
    grow(f, 'a53c', [(None, 'a53hd'), (t_6 - 0.15, 'a53in')], pad=22, d=0.45)
    seq = [(1, t_man - 0.05), (4, t_pal + 0.05), (2, t_pel - 0.1)]
    for j, (k, tt) in enumerate(seq):
        f.js(f"ON('#a53r{k}', {f.L(tt)}); PULSE('#a53r{k}', {f.L(tt)}, 1.04);")
        if j:
            f.js(f"OFF('#a53r{seq[j - 1][0]}', {f.L(tt)});")
        sfx(f, tt, 'click-soft.mp3', -12)
    tt0 = t_man + 0.05
    f.js(f"FOUT('#a53ph', {f.L(tt0)}, .1); TYPE('#a53ty', {f.L(tt0 + 0.05)}, 'Saya pilih nomor …', 22);"
         f"tl.set('#a53car', {{autoAlpha:0}}, 0); tl.set('#a53car', {{autoAlpha:1}}, F({f.L(tt0)}));"
         f"tl.fromTo('#a53car', {{opacity:1}}, {{opacity:0, duration:.22, yoyo:true, repeat:5, ease:'steps(1)', immediateRender:false}}, F({f.L(tt0 + 0.9)}));")
    f.build()


ALL = [a46, g47, g48, g49, a50, g52, a53]
