#!/usr/bin/env python3
"""Agen 3 — beats_p3 (309,7–489,1 dtk): a21-sepele, g24-webhook, g25-langkah, g26-lambat, g28-sederhana, a29-janji, g30-tanya.
Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya ikut pola Nate Herk + brand DIGIFANA (beats_p0 / _acuan2des).
Contoh bisnis di bagian ini = kelas online (checkout → webhook → sistem pusat → 5 langkah). Adegan karangan berlabel ILUSTRASI / DATA CONTOH."""
import json
import math

from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

# bayangan tipis kiri-kanan buat beat muka: muka & bahu (x 460..1440) tetap bersih
SHADE = ('linear-gradient(90deg,rgba(6,6,6,.80) 0%,rgba(6,6,6,.34) 21%,rgba(6,6,6,0) 30%,rgba(6,6,6,0) 72%,'
         'rgba(6,6,6,.42) 78%,rgba(6,6,6,.84) 100%)')

# CSS bersama file ini (prefix p3)
P3CSS = (
    '.p3m{font:400 14px Mono;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.45);white-space:nowrap}'
    '.p3kd{margin-top:14px;font:400 32px/1.38 Inter;color:rgba(255,255,255,.84)}'
    '.p3kd b{color:#fff}'
    '.p3row{display:flex;align-items:center;gap:16px}'
)


# ═══════════════════════════ helper lokal ═══════════════════════════
def _h(i):
    """'acak' deterministik (hash), 0..1"""
    return abs(math.sin(i * 12.9898 + 4.1414) * 43758.5453) % 1


def _css(b, extra=''):
    if P3CSS not in b.css:
        b.css.append(P3CSS)
    if extra:
        b.css.append(extra)


def _shade(f, i, t):
    """bayangan sisi beat muka, didorong ke belakang (translateZ) + diperbesar balik, biar kartu kaca yang masuk 3D (z negatif)
    gak 'tenggelam' gelap di belakang bayangan (f.shade bawaan ada di bidang z=0)."""
    f.body.insert(0, f'<div id="{i}" class="shade" style="background:{SHADE};transform-origin:650px 480px;transform:translateZ(-700px) scale(1.42)"></div>')
    f.js(f"FADE('#{i}', {f.L(t)}, 0.5); FOUT('#{i}', {round(f.dur - 0.4, 3)}, 0.35);")


def _grow(b, cid, stages, pad=6, d=0.45):
    """kartu (overflow hidden) memanjang bertahap. stages = [(id elemen pertama yang belum muncul, detik muncul), ...] urut atas→bawah.
    Tinggi diukur waktu build (font udah dimuat)."""
    ids = json.dumps([s[0] for s in stages])
    tw = ''.join(f"tl.fromTo(el,{{height:H[{k}]}},{{height:H[{k + 1}],duration:{d},ease:'power3.out',immediateRender:false}},F({b.L(t)}));"
                 for k, (_, t) in enumerate(stages))
    b.js(f"(function(){{const el=$('#{cid}'); const H={ids}.map(i=>$('#'+i).offsetTop+{pad}); H.push(el.offsetHeight);"
         f"gsap.set(el,{{height:H[0]}}); {tw}}})();")


def _chip_c(b, html, y, t, i, ic=None, cls='', x=0, w=1920, out=None):
    """chip di tengah bidang x..x+w (pembungkus flex). html = isi mentah."""
    inner = (f'<span class="ci">{icon(ic, 28, 2)}</span><span>{html}</span>' if ic else f'<span style="padding-left:18px">{html}</span>')
    b.raw(f'<div class="abs x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;display:flex;justify-content:center">'
          f'<div class="chip {cls}" id="{i}c" style="position:relative">{inner}</div></div>')
    b.js(f"IN('#{i}', {b.L(t)}, {{y:20}});")
    if out is not None:
        b.out(f'#{i}', out)
    return i


def _eyb_c(b, text, y, t, i, x=0, w=1920, out=None):
    """pil eyebrow (titik amber) di tengah bidang x..x+w"""
    b.raw(f'<div class="abs x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;display:flex;justify-content:center">'
          f'<span class="eyb" style="position:relative"><i></i>{esc(text)}</span></div>')
    b.js(f"IN('#{i}', {b.L(t)}, {{y:14}});")
    if out is not None:
        b.out(f'#{i}', out)
    return i


def _kamus(b, i, term, ic, parts, x, y, w, t, size=32, o=None, cls='solid pad', tsize=34):
    """kartu kamus (benang merah): ubin + istilah + label mono ARTINYA, lalu kalimat definisi muncul per potongan.
    parts = [(html, detik), ...]. Id potongan {i}p{k}."""
    spans = ''.join(f'<span id="{i}p{k}">{h} </span>' for k, (h, _) in enumerate(parts))
    inner = (f'<div class="p3row" style="gap:18px"><span class="tile on" style="width:58px;height:58px;border-radius:17px">{icon(ic, 30)}</span>'
             f'<span style="font:700 {tsize}px Unbounded;letter-spacing:-.03em">{esc(term)}</span>'
             f'<span class="k" style="margin-left:auto">ARTINYA</span></div>'
             f'<div class="p3kd" style="font-size:{size}px">{spans}</div>')
    b.glass(x, y, w, None, inner, t=t, cls=cls, o=o or {'ry': -22, 'rx': 8, 'z': -220, 'y': 40}, i=i)
    for k, (_, tk) in enumerate(parts):
        b.js(f"FADE('#{i}p{k}', {b.L(tk)}, .3);")       # span inline: cuma opacity (transform gak jalan di inline)
    return i


# ═══════════════════════════ a21-sepele (muka, 26 dtk, 6 fase) ═══════════════════════════
A21CSS = (
    '.a21bar{position:relative;flex:1;height:10px;border-radius:5px;background:rgba(255,255,255,.1);overflow:hidden}'
    '.a21bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:5px;background:#FF991C;transform-origin:0 50%;'
    'box-shadow:0 0 14px rgba(255,153,28,.7)}'
    '.a21cr{margin-top:14px}.a21cr span{display:block;font:700 19px Inter;color:rgba(255,255,255,.75)}'
    '.a21tr{position:relative;margin-top:7px;height:16px;border-radius:8px;background:rgba(255,255,255,.08);overflow:hidden}'
    '.a21tr i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:8px;background:linear-gradient(90deg,#E07A00,#FF991C,#FFD08A);'
    'transform-origin:0 50%}'
    '.a21tr i.g{background:rgba(255,255,255,.32)}'
    '.a21n{font:700 92px/1 Unbounded;letter-spacing:-.05em}'
    '.a21nt{font:700 26px/1.15 Inter;color:rgba(255,255,255,.8)}'
    '.a21grid{display:grid;grid-template-columns:repeat(6,24px);gap:6px;flex:none}'
    '.a21grid i{display:block;width:24px;height:24px;border-radius:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.1)}'
    '.a21grid i.on{background:#FF991C;border-color:#FFD08A;box-shadow:0 0 16px rgba(255,153,28,.8)}'
    '.a21pg{margin-top:16px;padding:16px 18px;border-radius:18px;background:rgba(0,0,0,.35);border:1.5px solid rgba(255,255,255,.1)}'
    '.a21live{display:inline-block;width:12px;height:12px;border-radius:50%;background:#FF991C;box-shadow:0 0 12px #FF991C}'
    '.a21val{margin-top:10px;font:700 36px/1 Unbounded;letter-spacing:-.04em;color:#fff;white-space:nowrap}'
    '.a21vl{margin-top:6px;font:400 19px Inter;color:rgba(255,255,255,.6)}'
    '.a21bs{display:flex;align-items:flex-end;gap:9px;height:70px;margin-top:14px}'
    '.a21bs i{display:block;flex:1;border-radius:5px 5px 2px 2px;background:rgba(255,255,255,.22);transform-origin:50% 100%}'
    '.a21bs i.hi{background:#FF991C;box-shadow:0 0 14px rgba(255,153,28,.6)}'
    '.a21q{display:flex;align-items:center;gap:16px;margin-top:18px;font:700 26px/1.2 Inter}'
    '.a21q .tile{width:56px;height:56px;border-radius:16px}'
    '.a21sb{font:400 30px/1.3 Inter;color:rgba(255,255,255,.82);text-shadow:0 4px 24px rgba(0,0,0,.8)}'
)


def a21():
    """Muka 26 dtk, 6 fase (yang lama keluar dulu): 1 kiri 'Mungkin kelihatannya sepele' · 2 kiri 'Tapi lingkungan kita beda' ·
    3 kanan kartu 'nonton sampai sini' (progress) → 'kamu udah ngerti AI & otomasi lebih banyak' + bar banding ·
    4 kiri kartu pemilik bisnis '20 tahun jalan' + kalender 30 kotak (cuma 1 laporan bulanan) ·
    5 kanan kartu emas halaman sederhana 'angka hari ini' (DATA CONTOH) + 'nilainya gede banget' · 6 kiri 'Portal data itu' 3 baris."""
    t0, t1 = T('a21-sepele')
    f = Face('a21-sepele', t0, t1)
    _css(f, A21CSS)
    _shade(f, 'a21sh', t0 + 0.05)
    t_buat = at('Buat kita', 309.5)
    t_mung, t_kel, t_sep = at('mungkin kelihatannya', 311.5), at('kelihatannya', 312), at('sepele', 312.4)
    t_tapi, t_ling, t_kita, t_beda = at('Tapi lingkungan', 313.3), at('lingkungan', 313.9), at('kita itu beda', 314.4), at('beda', 314.9)
    t_keb = at('kebanyakan orang', 315.3)
    t_kamu, t_sini = at('Kalau kamu nonton', 316.3), at('sini', 318)
    t_kem, t_ai, t_oto, t_lebih, t_dari = (at('kemungkinan besar', 318.3), at('AI dan otomasi', 319.9), at('otomasi lebih', 320.5),
                                           at('lebih banyak', 321), at('dari kebanyakan pemilik', 321.6))
    t_pem, t_20, t_cuma, t_lap = at('Buat pemilik bisnis', 323), at('20 tahun', 324.4), at('cuma ngandelin', 326.1), at('laporan bulanan', 326.9)
    t_hal, t_angka, t_hari, t_nil, t_gede = (at('halaman sederhana', 327.8), at('angka hari', 329.5), at('hari ini itu', 329.9),
                                             at('nilainya gede', 330.5), at('gede banget', 330.9))
    t_jadi, t_gamp, t_seru, t_nil2, t_ting = (at('Jadi, portal', 331.9), at('gampang dibikin', 333), at('seru dikerjain', 334.2),
                                              at('nilainya tinggi', 335.2), at('tinggi', 335.5))

    # ── fase 1 (kiri): kelihatannya sepele
    f.el('<i></i>BUAT KITA YANG NGULIK AI', 60, 292, cls='eyb', t=t_buat - 0.05, o={'y': 14}, i='a21eb', out=t_tapi - 0.22)
    f.kw([('Mungkin', 0), ('kelihatannya', 0), ('sepele', 1)], 60, 356, [t_mung - .1, t_kel - .1, t_sep - .12], w=400, size=44, out=t_tapi - 0.22)

    # ── fase 2 (kiri): lingkungan kita beda
    f.kw([('Tapi', 0), ('lingkungan', 0), ('kita', 0), ('beda', 1)], 60, 330, [t_tapi - .1, t_ling - .1, t_kita - .1, t_beda - .12],
         w=400, size=48, out=t_kem - 0.2)
    f.el('sama kebanyakan orang', 62, 512, cls='a21sb', t=t_keb - .12, a='IN', o={'y': 12, 'blur': 6}, i='a21sb', out=t_kem - 0.2)

    # ── fase 3 (kanan): nonton sampai sini → udah ngerti lebih banyak
    c3 = (f'<div class="p3row" style="gap:12px"><span class="tile" id="a21pt" style="width:46px;height:46px;border-radius:14px">{icon("play", 22)}</span>'
          f'<div class="a21bar"><i id="a21pb"></i></div><span class="p3m" style="color:rgba(255,255,255,.7)">SAMPAI SINI</span></div>'
          f'<div class="h" id="a21tx" style="margin-top:22px;font-size:27px;line-height:1.32">Kamu udah ngerti '
          f'<span class="hlw" id="a21h"><i></i><b>AI &amp; otomasi</b></span> lebih banyak dari kebanyakan pemilik bisnis</div>'
          f'<div id="a21cm" style="margin-top:22px"><div class="a21cr"><span>Kamu</span><div class="a21tr"><i id="a21b1"></i></div></div>'
          f'<div class="a21cr"><span>Kebanyakan pemilik bisnis</span><div class="a21tr"><i class="g" id="a21b2"></i></div></div></div>')
    f.glass(1462, 190, 414, None, c3, t=t_kamu + 0.2, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a21c3',
            out=t_pem - 0.25, style='overflow:hidden')
    _grow(f, 'a21c3', [('a21tx', t_kem - 0.12), ('a21cm', t_lebih - 0.25)])
    f.js(f"gsap.set('#a21pb', {{scaleX:0}}); tl.to('#a21pb', {{scaleX:{318.2 / 879.9:.3f}, duration:{t_sini - t_kamu - 0.3:.2f}, ease:'power1.inOut'}}, F({f.L(t_kamu + 0.45)}));"
         f"ON('#a21pt', {f.L(t_sini - 0.05)}); PULSE('#a21pt', {f.L(t_sini - 0.05)}, 1.12);"
         f"IN('#a21tx', {f.L(t_kem - 0.12)}, {{y:14, blur:8}}); HLW('#a21h', {f.L(t_ai - 0.05)});"
         f"IN('#a21cm', {f.L(t_lebih - 0.25)}, {{y:12, blur:6}}); gsap.set('#a21b1, #a21b2', {{scaleX:0}});"
         f"tl.to('#a21b1', {{scaleX:1, duration:.7, ease:'power3.out'}}, F({f.L(t_lebih)}));"
         f"tl.to('#a21b2', {{scaleX:.34, duration:.6, ease:'power3.out'}}, F({f.L(t_dari + 0.1)}));")

    # ── fase 4 (kiri): pemilik bisnis 20 tahun, cuma laporan bulanan
    cells = ''.join(f'<i id="a21d{k}"></i>' for k in range(30))
    c4 = (f'<div class="k">PEMILIK BISNIS</div>'
          f'<div id="a21s1" class="p3row" style="margin-top:20px;gap:18px;align-items:center"><span class="a21n"><span class="goldtxt" id="a21n">20</span></span>'
          f'<span class="a21nt">tahun<br>jalan</span></div>'
          f'<div id="a21s2" style="margin-top:20px"><div style="font:400 23px/1.3 Inter;color:rgba(255,255,255,.72)">Selama ini cuma ngandelin</div>'
          f'<div class="p3row" style="margin-top:14px;gap:18px"><div class="a21grid">{cells}</div>'
          f'<div><span class="tile" id="a21ft" style="width:54px;height:54px;border-radius:16px">{icon("file", 28)}</span>'
          f'<div style="margin-top:10px;font:700 24px/1.2 Inter">Laporan<br>bulanan</div></div></div></div>')
    f.glass(46, 214, 396, None, c4, t=t_pem + 0.1, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a21c4',
            out=t_jadi - 0.2, style='overflow:hidden')
    _grow(f, 'a21c4', [('a21s1', t_20 - 0.2), ('a21s2', t_cuma - 0.15)])
    f.js(f"IN('#a21s1', {f.L(t_20 - 0.2)}, {{y:12, blur:6}}); IN('#a21s2', {f.L(t_cuma - 0.15)}, {{y:12, blur:6}});"
         f"ON('#a21d29', {f.L(t_lap)}); PULSE('#a21d29', {f.L(t_lap)}, 1.35); ON('#a21ft', {f.L(t_lap)}); PULSE('#a21ft', {f.L(t_lap)}, 1.12);")
    f.count('#a21n', t_20 - 0.1, 1, 20, 0.8, 'int')

    # ── fase 5 (kanan): halaman sederhana, angka hari ini → nilainya gede banget
    bars = ''.join(f'<i id="a21v{k}" style="height:{hgt}%" {"class=hi" if k == 6 else ""}></i>' for k, hgt in enumerate((34, 48, 40, 62, 55, 72, 92)))
    c5 = (f'<div class="k">HALAMAN SEDERHANA</div>'
          f'<div class="a21pg"><div class="p3row" style="gap:10px"><i class="a21live"></i><span class="p3m" style="color:#fff">HARI INI</span>'
          f'<span class="p3m" style="margin-left:auto">DATA CONTOH</span></div>'
          f'<div class="a21val" id="a21val">Rp0</div><div class="a21vl">Penjualan hari ini</div>'
          f'<div class="a21bs">{bars}</div></div>'
          f'<div class="h" id="a21g" style="margin-top:22px;font-size:30px">Nilainya <span class="hlw" id="a21gh"><i></i><b>gede banget</b></span></div>')
    f.glass(1462, 200, 414, None, c5, t=t_hal - 0.1, cls='solid pad on', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a21c5',
            out=t_jadi - 0.2, style='overflow:hidden')
    _grow(f, 'a21c5', [('a21g', t_nil - 0.12)])
    f.count('#a21val', t_angka - 0.1, 0, 3480000, 1.0, "v=>'Rp'+(Math.round(v/1000)*1000).toLocaleString('id-ID')")
    f.js(f"gsap.set('.a21bs i', {{scaleY:0}}); tl.to('.a21bs i', {{scaleY:1, duration:.45, ease:'back.out(1.6)', stagger:.06}}, F({f.L(t_hari - 0.1)}));"
         f"IN('#a21g', {f.L(t_nil - 0.12)}, {{y:12, blur:6}}); HLW('#a21gh', {f.L(t_gede - 0.05)}); PULSE('#a21c5', {f.L(t_gede)}, 1.03);")
    sfx(f, t_gede, 'chime.mp3', -12)

    # ── fase 6 (kiri): portal data itu gampang · seru · nilainya tinggi
    rows = [('a21q0', 'wrench', 'Gampang dibikin', t_gamp), ('a21q1', 'smile', 'Seru dikerjain', t_seru),
            ('a21q2', 'coin', 'Nilainya tinggi buat klien', t_nil2)]
    c6 = '<div class="k">JADI, PORTAL DATA ITU</div>' + ''.join(
        f'<div class="a21q" id="{i}"><span class="tile" id="{i}t">{icon(ic, 28)}</span><span>{tx}</span></div>' for i, ic, tx, _ in rows)
    f.glass(46, 260, 396, None, c6, t=t_jadi + 0.3, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a21c6',
            style='overflow:hidden;padding-bottom:30px')
    _grow(f, 'a21c6', [(i, tt - 0.12) for i, _, _, tt in rows])
    for i, _, _, tt in rows:
        f.js(f"IN('#{i}', {f.L(tt - 0.12)}, {{x:-24, y:0, blur:6, d:.35}});")
        sfx(f, tt - 0.1, 'pop.mp3', -11)
    f.js(f"ON('#a21q0t', {f.L(t_gamp)}); OFF('#a21q0t', {f.L(t_seru - 0.1)}); ON('#a21q1t', {f.L(t_seru)}); OFF('#a21q1t', {f.L(t_nil2 - 0.1)});"
         f"ON('#a21q2t', {f.L(t_nil2)}); ON('#a21c6', {f.L(t_ting - 0.1)}); PULSE('#a21q2t', {f.L(t_ting - 0.1)}, 1.15);"
         f"tl.to('#a21q2 span:last-child', {{color:'#FFB347', duration:.25}}, F({f.L(t_ting - 0.1)}));")
    f.build()


# ═══════════════════════════ g24-webhook ═══════════════════════════
G24CSS = (
    '.g24co{position:absolute;inset:0;border-radius:24px;overflow:hidden}'
    '.g24url{position:absolute;left:0;right:0;top:0;height:50px;display:flex;align-items:center;gap:9px;padding:0 18px;'
    'background:linear-gradient(#1f1f21,#171719);border-bottom:1px solid rgba(255,255,255,.08)}'
    '.g24url i{width:12px;height:12px;border-radius:50%;background:#3b3b3e;flex:none}'
    '.g24url span{margin-left:12px;height:30px;display:flex;align-items:center;padding:0 14px;border-radius:9px;background:rgba(255,255,255,.06);'
    'font:400 15px Mono;color:rgba(255,255,255,.6)}'
    '.g24btn{position:absolute;left:26px;right:26px;top:292px;height:70px;border-radius:999px;background:#FF991C;color:#0A0A0A;'
    'display:flex;align-items:center;justify-content:center;font:700 28px Inter;box-shadow:0 0 34px rgba(255,153,28,.45)}'
    '.g24ok{position:absolute;left:26px;right:26px;top:292px;height:70px;border-radius:20px;background:rgba(255,153,28,.1);'
    'border:2px solid rgba(255,170,70,.9);display:flex;align-items:center;gap:14px;padding:0 16px;font:700 26px Inter;color:#fff}'
    '.g24ok .chk{width:42px;height:42px;border-radius:12px}'
    '.g24lb{position:absolute;text-align:center;font:700 27px/1.2 Inter;color:#fff}'
    '.g24env{position:absolute;left:-92px;top:-29px;width:184px;height:58px;border-radius:999px;display:flex;align-items:center;justify-content:center;'
    'gap:10px;background:#FF991C;color:#0A0A0A;font:700 24px Inter;box-shadow:0 0 34px rgba(255,153,28,.75),0 12px 30px rgba(0,0,0,.5);z-index:30}'
)


def g24():
    """Contoh alur kelas online (ILUSTRASI/DATA CONTOH): kartu checkout 'Kelas Online · Rp499.000' + kursor klik Bayar pas 'beli' →
    'Pembayaran masuk' → ubin Aplikasi pembayaran → paket 'webhook' terbang ke ubin Sistem pusat → kartu kamus WEBHOOK (3 potong ikut ucapan)
    → kartu 'Mirip API' + arti API (pertama kali disebut di video). Paket terbang lagi tiap 'dikirim' & 'kejadian'."""
    t0, t1 = T('g24-webhook')
    b = G('g24-webhook', t0, t1)
    _css(b, G24CSS)
    t_biar = at('biar kebayang', 364)
    t_mis, t_beli, t_web = at('misalkan ada orang', 366.5), at('beli kelas', 367.5), at('website kamu', 368.5)
    t_beg, t_bayar, t_masuk = at('begitu pembayarannya', 369.2), at('pembayarannya masuk', 369.5), at('masuk', 370.2)
    t_apl, t_wh, t_sis = at('aplikasi pembayaran', 370.5), at('webhook ke', 371.8), at('sistem pusat', 372.5)
    t_wh2, t_kab, t_oto, t_dik = at('webhook itu', 373.2), at('kabar otomatis', 374), at('otomatis', 374.4), at('dikirim satu', 375)
    t_ham, t_api = at('hampir sama', 377), at('API', 378.4)
    t_wak, t_kej = at('waktu ada kejadian', 379.1), at('kejadian', 379.5)

    b.el('<i></i>BIAR KEBAYANG · CONTOH ALURNYA', 110, 66, cls='eyb', t=t_biar - 0.05, o={'y': 14}, i='g24eb')
    b.ilus('ILUSTRASI · DATA CONTOH', t=t_mis)

    # kartu checkout
    CX, CY, CW, CH = 110, 160, 500, 410
    co = (f'<div class="g24co"><div class="g24url"><i></i><i></i><i></i><span>website kamu · checkout</span></div>'
          f'<span class="tile on abs" style="left:26px;top:78px;width:86px;height:86px;border-radius:24px">{icon("video", 42)}</span>'
          f'<div class="abs" style="left:132px;top:84px"><div class="k">CHECKOUT</div>'
          f'<div style="margin-top:8px;font:700 32px Unbounded;letter-spacing:-.03em">Kelas Online</div></div>'
          f'<div class="abs" style="left:26px;right:26px;top:192px;height:1.5px;background:rgba(255,255,255,.09)"></div>'
          f'<div class="abs" style="left:26px;top:222px;font:400 23px Inter;color:rgba(255,255,255,.6)">Total</div>'
          f'<div class="abs" style="right:26px;top:210px;font:700 40px Unbounded;letter-spacing:-.04em"><span class="goldtxt">Rp499.000</span></div>'
          f'<div class="g24btn" id="g24btn">Bayar sekarang</div>'
          f'<div class="g24ok" id="g24ok"><span class="chk">{icon("check", 26, 3)}</span>Pembayaran masuk</div>'
          f'<div class="abs p3m" style="right:22px;bottom:14px">DATA CONTOH</div></div>')
    b.glass(CX, CY, CW, CH, co, t=t_mis - 0.12, cls='solid', o={'ry': -24, 'rx': 8, 'z': -240, 'y': 40}, i='g24co')
    cid = b.cursor(760, 800, t=t_mis + 0.1)
    b.move(cid, t_mis + 0.2, CX + 250, CY + 330, d=0.7)
    b.click(cid, t_beli, '#g24btn')
    b.js(f"FOUT('#{cid}', {b.L(t_bayar - 0.2)}, .25); tl.set('#g24ok', {{autoAlpha:0}}, 0);"
         f"FOUT('#g24btn', {b.L(t_bayar)}, .2); POP('#g24ok', {b.L(t_masuk - 0.12)}, {{from:.7}}); PULSE('#g24co', {b.L(t_masuk)}, 1.03);")
    sfx(b, t_masuk, 'chime.mp3', -12)

    # alur: checkout → aplikasi pembayaran → sistem pusat
    FY = 365
    w1 = b.wire(f'M{CX + CW + 4} {FY} L884 {FY}', t_beg - 0.1, cls='dim dash')
    b.wires.append(f'<path id="g24t1" d="M{CX + CW + 4} {FY} L884 {FY}" style="stroke:none"/>')
    b.raw('<div class="pulse x" id="g24p1"></div>')
    b.js(f"TRAVEL('#g24p1', '#g24t1', {b.L(t_masuk - 0.05)}, .45);")
    b.tile('coin', 890, FY - 70, 140, t=t_apl - 0.12, i='g24ta')
    b.el('Aplikasi<br>pembayaran', 810, FY + 86, 300, cls='g24lb', t=t_apl, a='IN', o={'y': 14, 'blur': 6}, i='g24la')
    b.js(f"ON('#g24ta', {b.L(t_masuk + 0.3)}); PULSE('#g24ta', {b.L(t_masuk + 0.3)}, 1.1);")
    w2 = b.wire(f'M1036 {FY} L1494 {FY}', t_wh - 0.4, dur=0.5)
    b.tile('server', 1500, FY - 80, 160, t=t_sis - 0.35, i='g24ts')
    b.el('Sistem pusat', 1430, FY + 96, 300, cls='g24lb', t=t_sis - 0.1, a='IN', o={'y': 14, 'blur': 6}, i='g24ls')
    b.raw(f'<div class="g24env x" id="g24env">{icon("mail", 26, 2.2)}webhook</div>')
    for tt, d in ((t_wh - 0.05, 0.8), (t_dik, 0.6), (t_kej - 0.15, 0.6)):
        b.js(f"TRAVEL('#g24env', '#{w2}', {b.L(tt)}, {d}); PULSE('#g24ts', {b.L(tt + d)}, 1.12);")
        sfx(b, tt, 'whoosh-short.mp3', -12)
    b.js(f"ON('#g24ts', {b.L(t_wh + 0.75)});")
    b.el('<i></i>WEBHOOK', 1188, FY - 74, cls='eyb', t=t_wh - 0.1, a='FADE', i='g24wl', style='height:38px;font-size:15px')

    # kartu kamus WEBHOOK
    _kamus(b, 'g24k', 'Webhook', 'mail',
           [('<span class="hlw" id="g24kh"><i></i><b>Kabar otomatis</b></span>', t_kab - 0.1),
            ('yang dikirim satu aplikasi ke aplikasi lain,', t_dik - 0.1),
            ('<b>waktu ada kejadian tertentu.</b>', t_wak - 0.1)],
           110, 618, 1060, t_wh2 - 0.1, size=31)
    b.js(f"HLW('#g24kh', {b.L(t_oto)}); ON('#g24k', {b.L(t_kej - 0.05)}); PULSE('#g24k', {b.L(t_kej - 0.05)}, 1.02);")
    # kartu 'mirip API' + arti API
    api = (f'<div class="p3row" style="gap:16px"><span class="tile" id="g24ai" style="width:58px;height:58px;border-radius:17px">{icon("plug", 30)}</span>'
           f'<div><div class="k">CARA KERJANYA</div><div style="margin-top:6px;font:700 30px Unbounded;letter-spacing:-.03em">Mirip API</div></div></div>'
           f'<div id="g24at" style="margin-top:20px;font:400 25px/1.4 Inter;color:rgba(255,255,255,.8)">'
           f'<b style="color:#FF991C">API</b> = jalur resmi buat aplikasi saling tukar data</div>')
    b.glass(1230, 618, 590, None, api, t=t_ham - 0.12, cls='dark pad', o={'ry': 22, 'rx': 8, 'z': -200, 'y': 40}, i='g24api',
            style='overflow:hidden')
    _grow(b, 'g24api', [('g24at', t_api - 0.15)])
    b.js(f"IN('#g24at', {b.L(t_api - 0.15)}, {{y:12, blur:6}}); ON('#g24ai', {b.L(t_api - 0.1)}); PULSE('#g24ai', {b.L(t_api - 0.1)}, 1.12);")
    b.build()


# ═══════════════════════════ g25-langkah ═══════════════════════════
G25CSS = (
    '.g25gh{position:absolute;border-radius:24px;border:2px dashed rgba(255,255,255,.16);background:rgba(255,255,255,.015)}'
    '.g25gh b{position:absolute;left:18px;top:18px;width:64px;height:64px;border-radius:18px;display:flex;align-items:center;justify-content:center;'
    'border:1.5px dashed rgba(255,255,255,.2);font:700 24px Unbounded;color:rgba(255,255,255,.3)}'
    '.g25ic{display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.75);flex:none}'
    '.gl.on .g25ic{color:#FF991C}'
    '.g25pl{display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 16px 0 12px;border-radius:999px;background:rgba(255,255,255,.07);'
    'border:1.5px solid rgba(255,255,255,.16);font:700 21px Inter;white-space:nowrap}'
    '.g25big{font:700 120px/1 Unbounded;letter-spacing:-.05em;white-space:nowrap}'
)


def g25():
    """Kabar = pemicu: kartu 'Webhook masuk' (PEMICU) kiri + '7–8 langkah jalan berurutan'; kanan 5 slot putus-putus lalu kartu langkah
    nyala TEPAT kata (titik cahaya turun lewat garis): 1 dicek & dicatat · 2 akses kelas · 3 CRM · 4 email · 5 notifikasi tim (WhatsApp / Telegram).
    Akhir: semua nyala, 'Jalan sendiri' + chip 'Tanpa ada yang ngetik' (ikon keyboard dicoret). ILUSTRASI."""
    t0, t1 = T('g25-langkah')
    b = G('g25-langkah', t0, t1)
    _css(b, G25CSS)
    t_nah, t_pem, t_alur = at('nah kabar', 380.8), at('pemicu', 382), at('alur kerja', 383)
    t_bel, t_7, t_8, t_lang, t_ber = at('belakang layar', 384), at('7 atau', 385.3), at('8 langkah', 386), at('langkah yang', 386.3), at('berurutan', 387)
    s = [at('pembayarannya dicek', 388), at('pembeli langsung', 389.9), at('status pelanggannya', 392), at('email selamat', 395), at('terus tim', 397)]
    t_cat, t_aks, t_crm, t_dik = at('dicatat', 389.3), at('akses', 390.6), at('CRM', 393.6), at('dikirim', 396)
    t_notif, t_wa, t_tg = at('notifikasi', 398), at('whatsapp', 398.6), at('telegram', 399.5)
    t_sem, t_jalan, t_tanpa, t_ngetik = at('semuanya itu', 400.3), at('jalan sendiri', 401), at('tanpa ada', 401.7), at('ngetik', 402.3)

    hd = b.head('Kabar itu jadi [pemicu] satu alur kerja', t_nah - 0.08, y=44, size=50, hl=t_pem - 0.05)
    b.ilus('ILUSTRASI', t=t_nah + 0.5)
    # kiri: pemicu
    TX, TY, TW, TH = 110, 236, 470, 156
    trig = (f'<div class="p3row" style="height:100%;gap:20px;padding:0 26px"><span class="tile on" id="g25tt" style="width:92px;height:92px;border-radius:26px">'
            f'{icon("mail", 46)}</span><div><div class="k">PEMICU</div><div style="margin-top:8px;font:700 32px Unbounded;letter-spacing:-.03em">Webhook masuk</div></div></div>')
    b.glass(TX, TY, TW, TH, trig, t=t_nah, cls='solid on', o={'ry': -24, 'rx': 8, 'z': -220, 'y': 40}, i='g25tr', out=t_sem - 0.15)
    b.pulse('#g25tr', t_pem, 1.04)
    b.el('<i></i>DI BELAKANG LAYAR', TX, 448, cls='eyb', t=t_bel - 0.1, o={'y': 14}, i='g25eb', out=t_sem - 0.15)
    b.raw(f'<div class="abs x" id="g25cnt" style="left:{TX}px;top:510px"><span class="g25big"><span class="goldtxt" id="g25n7">7</span>'
          f'<span class="goldtxt" id="g25n8">–8</span></span>'
          f'<div id="g25cl" style="margin-top:12px;font:700 34px/1.2 Inter">langkah, jalan<br><span class="hlw" id="g25ch"><i></i><b>berurutan</b></span></div></div>')
    b.js(f"tl.set('#g25cnt', {{autoAlpha:1}}, 0); IN('#g25n7', {b.L(t_7 - 0.1)}, {{y:30, s:.8, blur:12}}); IN('#g25n8', {b.L(t_8 - 0.1)}, {{x:-20, y:0, blur:10}});"
         f"IN('#g25cl', {b.L(t_lang - 0.1)}, {{y:14, blur:6}}); HLW('#g25ch', {b.L(t_ber)});"
         f"OUT('#g25cnt', {b.L(t_sem - 0.15)});")
    sfx(b, t_7 - 0.1, 'impact-bass.mp3', -10)

    # kanan: 5 langkah (diagonal), slot putus-putus dulu
    SX0, SY0, SDX, SP, SW, SH = 690, 168, 30, 130, 1000, 102
    STEPS = [('check', 'Pembayaran dicek &amp; dicatat', ''),
             ('key', 'Pembeli langsung dapat akses kelas', ''),
             ('users', 'Status pelanggan di CRM diperbarui', ''),
             ('mail', 'Email selamat datang dikirim', ''),
             ('bell', 'Tim dapat notifikasi',
              f'<span class="g25pl" id="g25wa" style="margin-left:auto">{icon("wa", 22, 2)}WhatsApp</span>'
              f'<span class="g25pl" id="g25tg">{icon("send", 22, 2)}Telegram</span>')]
    pos = [(SX0 + k * SDX, SY0 + k * SP) for k in range(5)]
    for k, (x, y) in enumerate(pos):
        b.raw(f'<div class="g25gh x" id="g25g{k}" style="left:{x}px;top:{y}px;width:{SW}px;height:{SH}px"><b>{k + 1}</b></div>')
        b.js(f"FADE('#g25g{k}', {b.L(t_7 + k * (t_ber - t_7) / 5)}, .3); FOUT('#g25g{k}', {b.L(s[k])}, .2);")
    # garis tulang punggung di kiri kartu + titik cahaya turun
    spx = [x - 34 for x, _ in pos]
    spy = [y + SH / 2 for _, y in pos]
    seg0 = f'M{TX + TW + 4} {TY + TH / 2:.0f} C{TX + TW + 60} {TY + TH / 2:.0f} {spx[0] - 40} {spy[0]:.0f} {spx[0]} {spy[0]:.0f}'
    segs = [seg0] + [f'M{spx[k - 1]} {spy[k - 1]:.0f} L{spx[k]} {spy[k]:.0f}' for k in range(1, 5)]
    seg_ids = []
    for k, (x, y) in enumerate(pos):
        tk = s[k]
        sw = b.wire(segs[k], tk - 0.45, dur=0.35)
        seg_ids.append(sw)
        b.wire(f'M{spx[k]} {spy[k]:.0f} L{x - 2} {spy[k]:.0f}', tk - 0.12, dur=0.15)
        b.raw(f'<div class="pulse x" id="g25p{k}"></div>')
        b.js(f"TRAVEL('#g25p{k}', '#{sw}', {b.L(tk - 0.45)}, .4);")
        ic, title, extra = STEPS[k]
        inner = (f'<div class="p3row" style="height:100%;gap:18px;padding:0 22px 0 18px">'
                 f'<span class="tile" id="g25n{k}" style="width:64px;height:64px;border-radius:18px;font:700 26px Unbounded">{k + 1}</span>'
                 f'<span class="g25ic">{icon(ic, 32, 2)}</span><span style="font:700 30px Inter;white-space:nowrap">{title}</span>{extra}</div>')
        b.glass(x, y, SW, SH, inner, t=tk - 0.15, cls='dark', o={'ry': -22, 'rx': 6, 'z': -160, 'y': 26, 'x': 40}, i=f'g25s{k}', style='border-radius:24px')
        b.js(f"ON('#g25s{k}', {b.L(tk)}); ON('#g25n{k}', {b.L(tk)}); PULSE('#g25n{k}', {b.L(tk)}, 1.15);")
        sfx(b, tk, 'pop.mp3', -10)
        if k < 4:
            b.js(f"OFF('#g25s{k}', {b.L(s[k + 1] - 0.05)});")
    # denyut kata kunci di dalam langkah
    b.pulse('#g25n0', t_cat, 1.12)
    b.pulse('#g25n1', t_aks, 1.12)
    b.pulse('#g25n2', t_crm, 1.12)
    b.pulse('#g25n3', t_dik, 1.12)
    b.js(f"POP('#g25wa', {b.L(t_wa - 0.1)}, {{from:.6}}); POP('#g25tg', {b.L(t_tg - 0.1)}, {{from:.6}}); PULSE('#g25n4', {b.L(t_notif)}, 1.12);")

    # akhir: semua jalan sendiri
    b.js(f"ON('#g25s0, #g25s1, #g25s2, #g25s3, #g25s4', {b.L(t_sem - 0.05)});"
         f"tl.fromTo('#g25s0, #g25s1, #g25s2, #g25s3, #g25s4', {{scale:1}}, {{scale:1.025, duration:.16, yoyo:true, repeat:1, ease:'power2.out', stagger:.08, immediateRender:false}}, F({b.L(t_sem - 0.05)}));")
    for k in range(1, 5):
        b.js(f"TRAVEL('#g25p{k}', '#{seg_ids[k]}', {b.L(t_sem + (k - 1) * 0.22)}, .25);")
    b.js(f"FOUT('#{seg_ids[0]}', {b.L(t_sem - 0.15)}, .25);")          # kabel dari kartu pemicu ikut hilang
    b.bigt('Jalan\n[sendiri]', TX, 300, t_jalan - 0.1, size=96)
    b.chip('Tanpa ada yang ngetik', TX, 548, t=t_tanpa - 0.12, ic='kbd', i='g25kb')
    b.strike(TX + 10, 606, 64, t_ngetik - 0.05, rot=-42, i='g25sk')
    sfx(b, t_jalan - 0.1, 'impact-bass.mp3', -10)
    b.build()


# ═══════════════════════════ g26-lambat ═══════════════════════════
G26CSS = (
    '.g26gt{position:absolute;display:flex;align-items:center;justify-content:center;width:140px;height:140px;border-radius:38px;'
    'border:2px dashed rgba(255,255,255,.22);background:rgba(255,255,255,.02);color:rgba(255,255,255,.32)}'
    '.g26dk{position:absolute;inset:0}'
    '.g26av{width:76px;height:76px;border-radius:22px;font:700 34px Unbounded}'
    '.g26slot{position:absolute;left:30px;top:128px;width:210px;height:156px;border-radius:18px;border:2px dashed rgba(255,255,255,.12)}'
    '.g26st{position:absolute;left:30px;right:30px;bottom:26px;height:58px;display:flex;align-items:center;gap:12px;font:700 24px Inter;white-space:nowrap}'
    '.g26st .tile{width:44px;height:44px;border-radius:13px}'
    '.g26doc{position:absolute;width:210px;height:156px;border-radius:18px;padding:18px 20px;background:linear-gradient(165deg,#f4f1ea,#dcd8cf);'
    'color:#1a1a1a;box-shadow:0 20px 40px rgba(0,0,0,.55);z-index:20}'
    '.g26doc i{display:block;height:9px;border-radius:5px;background:rgba(0,0,0,.18);margin-top:11px}'
    '.g26clk{position:absolute;left:286px;top:150px}'
    '.g26gauge{position:absolute}'
)


def _arc(cx, cy, r, a0, a1):
    """busur SVG, sudut derajat (0 = atas, searah jarum jam positif)"""
    p0 = (cx + r * math.sin(math.radians(a0)), cy - r * math.cos(math.radians(a0)))
    p1 = (cx + r * math.sin(math.radians(a1)), cy - r * math.cos(math.radians(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    return f'M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 {large} {1 if a1 > a0 else 0} {p1[0]:.1f} {p1[1]:.1f}'


def g26():
    """Fase 1: 'Di kebanyakan bisnis, alur kayak gini belum ada' — 5 ubin alur tadi versi putus-putus + chip 'Belum ada',
    lalu ubinnya berantakan (geser/miring acak deterministik) pas 'berantakan'.
    Fase 2: meja Bagian A (dokumen + jam muter 'lagi dikerjain') & Bagian B (redup 'nunggu A selesai'); A centang pas 'selesai';
    dokumen pindah pelan ke B pas 'baru bisa dilanjutin'; B nyala pas 'bagian B'.
    Fase 3: gauge kecepatan kerja, jarum turun ke zona merah + chip 'Jalannya jadi lambat'. ILUSTRASI."""
    t0, t1 = T('g26-lambat')
    b = G('g26-lambat', t0, t1)
    _css(b, G26CSS)
    t_jika, t_alur, t_belum = at('jika banyakkan', 403.6), at('alur seperti ini', 404.6), at('belum ada', 405.5)
    t_proses, t_beran = at('prosesnya masih', 406.7), at('berantakan', 407.3)
    t_satu, t_kerja, t_nunggu, t_bagA, t_sel = at('satu kerjaan', 408.2), at('kerjaan harus', 408.5), at('nunggu', 409.3), at('bagian A', 410.3), at('selesai', 410.9)
    t_baru, t_lanjut, t_bagB = at('baru bisa', 411.5), at('dilanjutkan', 411.9), at('bagian B', 412.8)
    t_sebab, t_banyak, t_jln, t_lambat = at('itu sebabnya', 413.6), at('banyak bisnis', 414.9), at('jalannya', 415.5), at('lambat', 416.2)

    # ── fase 1
    hd = b.head('Di kebanyakan bisnis, alur kayak gini [belum ada]', t_jika - 0.06, y=60, size=48, hl=t_belum - 0.05)
    GI = ['check', 'key', 'users', 'mail', 'bell']
    gx = [960 + (k - 2) * 260 for k in range(5)]
    GY = 330
    gw = b.wire(f'M{gx[0]} {GY + 70} L{gx[-1]} {GY + 70}', t_alur - 0.1, cls='dim dash')
    for k, ic in enumerate(GI):
        b.el(icon(ic, 62, 1.8), gx[k] - 70, GY, cls='g26gt', t=t_alur - 0.1 + k * 0.07, a='POP', o={'from': .6}, i=f'g26g{k}')
    _chip_c(b, 'Belum ada', 584, t_belum - 0.08, 'g26c1', ic='x', cls='bad')
    # berantakan: ubin geser + miring acak (hash, deterministik)
    for k in range(5):
        dx, dy, rot = (_h(k + 1) - .5) * 200, (_h(k + 11) - .5) * 150, (_h(k + 21) - .5) * 60
        b.js(f"tl.to('#g26g{k}', {{x:{dx:.0f}, y:{dy:.0f}, rotation:{rot:.0f}, duration:.55, ease:'back.out(1.6)'}}, F({b.L(t_beran - 0.15 + k * 0.04)}));")
    b.js(f"FOUT('#{gw}', {b.L(t_beran - 0.2)}, .25); ON('.g26gt', {b.L(t_beran - 0.15)}, 'bad');")
    b.css.append('.g26gt.bad{border-color:rgba(255,90,78,.55);color:rgba(255,140,130,.75)}')
    _chip_c(b, 'Prosesnya masih berantakan', 690, t_proses - 0.1, 'g26c2', ic='alert', cls='bad')
    tf2 = t_satu - 0.32
    b.out(f'#{hd}, #g26c1, #g26c2, #g26g0, #g26g1, #g26g2, #g26g3, #g26g4', tf2)
    b.ilus('ILUSTRASI', t=t_satu)

    # ── fase 2: meja A & B
    AX, BX, DY, DW, DH = 170, 1250, 300, 500, 380
    clk = ('<svg class="g26clk" viewBox="0 0 100 100" width="150" height="150"><circle cx="50" cy="50" r="42" fill="rgba(255,255,255,.04)" '
           'stroke="rgba(255,255,255,.5)" stroke-width="4"/><line x1="50" y1="50" x2="50" y2="28" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
           '<line id="g26hd" x1="50" y1="50" x2="50" y2="16" stroke="#FF991C" stroke-width="4" stroke-linecap="round"/>'
           '<circle cx="50" cy="50" r="5" fill="#FF991C"/></svg>')
    da = (f'<div class="g26dk"><div class="p3row abs" style="left:30px;top:28px;gap:18px"><span class="tile g26av" id="g26aa">A</span>'
          f'<span style="font:700 34px Unbounded;letter-spacing:-.03em">Bagian A</span></div><div class="g26slot"></div>{clk}'
          f'<div class="g26st" id="g26sa1"><span class="tile">{icon("clock", 24)}</span>Lagi dikerjain…</div>'
          f'<div class="g26st" id="g26sa2"><span class="tile on">{icon("check", 24, 2.6)}</span>Selesai</div></div>')
    db = (f'<div class="g26dk" id="g26bw"><div class="p3row abs" style="left:30px;top:28px;gap:18px"><span class="tile g26av" id="g26ba">B</span>'
          f'<span style="font:700 34px Unbounded;letter-spacing:-.03em">Bagian B</span></div><div class="g26slot"></div>'
          f'<div class="g26st" id="g26sb1" style="color:rgba(255,255,255,.6)"><span class="tile">{icon("clock", 24)}</span>Nunggu A selesai…</div>'
          f'<div class="g26st" id="g26sb2"><span class="tile on">{icon("play", 24)}</span>Dilanjutin</div></div>')
    b.glass(AX, DY, DW, DH, da, t=t_satu - 0.15, cls='solid', o={'ry': -24, 'rx': 8, 'z': -220, 'y': 40}, i='g26A')
    b.glass(BX, DY, DW, DH, db, t=t_nunggu - 0.2, cls='solid', o={'ry': 24, 'rx': 8, 'z': -220, 'y': 40}, i='g26B')
    b.js(f"tl.set('#g26sa2, #g26sb2', {{autoAlpha:0}}, 0); gsap.set('#g26bw', {{opacity:.5}});"
         f"gsap.set('#g26hd', {{svgOrigin:'50 50'}}); tl.fromTo('#g26hd', {{rotation:0}}, {{rotation:900, duration:{t_sel - t_nunggu:.2f}, ease:'none', immediateRender:false}}, F({b.L(t_nunggu)}));"
         f"FOUT('#g26sa1', {b.L(t_sel - 0.1)}, .15); POP('#g26sa2', {b.L(t_sel - 0.05)}, {{from:.7}}); ON('#g26aa', {b.L(t_sel - 0.05)}); PULSE('#g26aa', {b.L(t_sel)}, 1.15);"
         f"FOUT('.g26clk', {b.L(t_sel)}, .3);")
    sfx(b, t_sel, 'pop.mp3', -9)
    # dokumen kerjaan
    doc = ('<div style="display:flex;align-items:center;gap:10px;font:700 21px Inter">' + icon('file', 26, 2.2) + 'Kerjaan</div>'
           '<i style="width:86%"></i><i style="width:70%"></i><i style="width:80%"></i><i style="width:52%"></i>')
    b.el(doc, AX + 30, DY + 128, cls='g26doc', t=t_kerja - 0.1, a='POP', o={'from': .6}, i='g26doc')
    sfx(b, t_kerja - 0.1, 'pop.mp3', -11)
    dw = b.wire(f'M{AX + DW + 10} {DY + 206} L{BX - 10} {DY + 206}', t_nunggu - 0.05, cls='dim dash')
    td = t_baru - 0.05
    dd = t_bagB - 0.15 - td
    b.js(f"tl.to('#g26doc', {{x:{BX - AX}, duration:{dd:.2f}, ease:'power1.inOut'}}, F({b.L(td)}));"
         f"tl.to('#g26doc', {{y:-70, rotation:-4, duration:{dd / 2:.2f}, ease:'power1.out'}}, F({b.L(td)}));"
         f"tl.to('#g26doc', {{y:0, rotation:0, duration:{dd / 2:.2f}, ease:'power1.in'}}, F({b.L(td + dd / 2)}));")
    sfx(b, td, 'whoosh-short.mp3', -12)
    b.js(f"tl.to('#g26bw', {{opacity:1, duration:.3}}, F({b.L(t_bagB - 0.1)})); FOUT('#g26sb1', {b.L(t_bagB - 0.1)}, .15);"
         f"POP('#g26sb2', {b.L(t_bagB - 0.05)}, {{from:.7}}); ON('#g26ba', {b.L(t_bagB - 0.05)}); PULSE('#g26ba', {b.L(t_bagB)}, 1.15);"
         f"ON('#g26B', {b.L(t_bagB - 0.05)});")

    # ── fase 3: gauge kecepatan
    tg = t_sebab - 0.1
    b.js(f"FOUT('#{dw}', {b.L(tg)}, .25); tl.to('#g26A, #g26B, #g26doc', {{opacity:.38, duration:.4}}, F({b.L(tg)}));")
    _eyb_c(b, 'ITU SEBABNYA', 272, tg, 'g26eb')
    GW, GH = 440, 262
    ticks = ''.join(f'<path d="{_arc(220, 232, 168, a, a + 0.6)}" stroke="rgba(255,255,255,.4)" stroke-width="14"/>' for a in range(-90, 91, 30))
    gs = (f'<svg viewBox="0 0 {GW} {GH}" width="{GW}" height="{GH}" style="overflow:visible">'
          f'<path d="{_arc(220, 232, 190, -90, 90)}" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="28" stroke-linecap="round"/>'
          f'<path id="g26red" d="{_arc(220, 232, 190, -90, -42)}" fill="none" stroke="#FF5A4E" stroke-width="28" stroke-linecap="round" opacity=".55"/>'
          f'<path d="{_arc(220, 232, 190, 42, 90)}" fill="none" stroke="#FF991C" stroke-width="28" stroke-linecap="round" opacity=".55"/>'
          f'<g fill="none">{ticks}</g>'
          f'<line id="g26nd" x1="220" y1="232" x2="220" y2="70" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
          f'<circle cx="220" cy="232" r="16" fill="#fff"/><circle cx="220" cy="232" r="7" fill="#0A0A0A"/>'
          f'<text x="22" y="262" fill="#FF8A80" font-family="Mono" font-size="17" letter-spacing="2">LAMBAT</text>'
          f'<text x="418" y="262" fill="rgba(255,255,255,.55)" font-family="Mono" font-size="17" letter-spacing="2" text-anchor="end">CEPAT</text></svg>')
    b.el(gs, 960 - GW // 2, 340, GW, GH, cls='g26gauge', t=tg + 0.05, a='IN', o={'y': 30, 's': .85, 'blur': 10}, i='g26gg')
    b.el('KECEPATAN KERJA', 0, 628, 1920, cls='p3m', t=tg + 0.2, a='FADE', i='g26gl', style='text-align:center;font-size:16px')
    b.js(f"gsap.set('#g26nd', {{svgOrigin:'220 232', rotation:58}});"
         f"tl.to('#g26nd', {{rotation:-66, duration:1.0, ease:'back.out(1.1)'}}, F({b.L(t_banyak - 0.1)}));"
         f"tl.to('#g26red', {{opacity:1, duration:.3}}, F({b.L(t_banyak + 0.6)}));")
    _chip_c(b, 'Kerjaan jalannya jadi lambat', 676, t_jln - 0.15, 'g26c3', ic='gauge', cls='bad')
    sfx(b, t_banyak + 0.5, 'impact-bass.mp3', -11)
    b.build()


# ═══════════════════════════ g28-sederhana ═══════════════════════════
G28CSS = (
    '.g28it{position:absolute;width:220px;display:flex;flex-direction:column;align-items:center}'
    '.g28it .tile{width:96px;height:96px;border-radius:28px}'
    '.g28it b{margin-top:10px;font:700 21px Inter;white-space:nowrap;color:rgba(255,255,255,.85)}'
    '.g28ct{position:absolute;width:520px;display:flex;flex-direction:column;align-items:center}'
)


def g28():
    """Fase 1: 'Cakupannya luas banget' — 12 ubin marketing & sales menyebar dari tengah ke elips; 'paling sederhana' → semua redup,
    satu ubin emas di tengah 'Yang paling sederhana'. Fase 2: kartu 1 'Lihat yang udah dikerjain sekarang' (eye) → panah →
    kartu 2 'Otomasi bagian itu' (zap). Akhir chip 'Lagi-lagi soal integrasi'. Sesudahnya muka → fade_out."""
    t0, t1 = T('g28-sederhana')
    b = G('g28-sederhana', t0, t1)
    b.fade_out = 0.5
    _css(b, G28CSS)
    t_cak, t_luas = at('Cakupannya', 443), at('luas banget', 443.5)
    t_tapi, t_ampuh, t_sed = at('Tapi yang paling', 444.4), at('ampuh', 445.2), at('sederhana', 446.5)
    t_lihat, t_dik, t_skr = at('Kamu lihat', 447.3), at('dikerjain', 448.4), at('sekarang', 449.5)
    t_terus, t_oto, t_bag = at('Terus kamu', 450), at('otomasi bagian', 450.8), at('bagian itu', 451.4)
    t_lagi, t_int = at('Lagi-lagi', 452.2), at('integrasi', 453.6)

    h1 = b.head('Cakupannya [luas banget]', t_cak - 0.08, eyebrow='MARKETING & SALES', y=40, size=56, hl=t_luas - 0.05)
    b.out(f'#{h1}', t_tapi - 0.2)
    h2 = b.head('Yang paling ampuh justru yang paling [sederhana]', t_tapi - 0.05, y=56, size=50, hl=t_sed - 0.05)
    b.out(f'#{h2}', t_lihat - 0.3)
    ITEMS = [('target', 'Iklan'), ('image', 'Konten'), ('mail', 'Email'), ('users', 'CRM'), ('chat', 'Chat pelanggan'), ('phone', 'Telepon'),
             ('insta', 'Media sosial'), ('coin', 'Penjualan'), ('calendar', 'Jadwal'), ('filter', 'Funnel'), ('video', 'Video'), ('pen', 'Copywriting')]
    CX, CY, RX, RY = 960, 540, 690, 262
    n = len(ITEMS)
    te = t_luas - 0.2
    for k, (ic, lb) in enumerate(ITEMS):
        a = math.radians(-90 + k * 360 / n)
        x, y = CX + RX * math.cos(a), CY + RY * math.sin(a)
        b.raw(f'<div class="g28it x" id="g28i{k}" style="left:{x - 110:.0f}px;top:{y - 48:.0f}px"><span class="tile">{icon(ic, 44)}</span><b>{lb}</b></div>')
        b.js(f"tl.set('#g28i{k}', {{autoAlpha:0}}, 0); tl.fromTo('#g28i{k}', {{autoAlpha:0, x:{CX - x:.0f}, y:{CY - y:.0f}, scale:.3}},"
             f" {{autoAlpha:1, x:0, y:0, scale:1, duration:.6, ease:'back.out(1.3)', immediateRender:false}}, F({b.L(te + k * 0.035)}));")
    sfx(b, te, 'whoosh-short.mp3', -9)
    # paling sederhana: yang lain redup, satu ubin emas di tengah
    ts = t_sed - 0.1
    b.js(f"tl.to('.g28it', {{opacity:.22, scale:.88, duration:.45, ease:'power2.out'}}, F({b.L(ts)}));")
    b.raw(f'<div class="g28ct x" id="g28c" style="left:{CX - 260}px;top:{CY - 110}px"><span class="tile on" style="width:160px;height:160px;border-radius:44px">'
          f'{icon("sparkles", 80)}</span><div style="margin-top:20px;font:700 34px Unbounded;letter-spacing:-.03em;white-space:nowrap">Yang paling sederhana</div></div>')
    b.js(f"POP('#g28c', {b.L(ts)}, {{from:.4}});")
    sfx(b, ts, 'impact-bass.mp3', -10)
    tp = t_lihat - 0.3
    b.js(f"OUT('.g28it', {b.L(tp)}, {{st:.015}}); OUT('#g28c', {b.L(tp)});")

    # fase 2: lihat → otomasi
    sid = b.numcards([dict(icon='eye', label='Lihat yang udah<br>dikerjain sekarang', sub='di bisnis itu, apa yang udah jalan', t=t_lihat - 0.12,
                           on=t_lihat + 0.1, off=t_terus),
                      dict(icon='zap', label='Otomasi<br>bagian itu', sub='bagian yang tadi kamu lihat', t=t_terus - 0.12, on=t_oto - 0.05)],
                     cy=500, w=520, h=440, gap=220, tilt=6, label_size=30, icon_size=60)
    _eyb_c(b, 'CARANYA SEDERHANA', 196, t_lihat - 0.1, 'g28eb')
    x1 = 960 - 110
    aw = b.wire(f'M{x1 + 18} 500 L{x1 + 196} 500', t_terus - 0.1, dur=.35)
    b.wire(f'M{x1 + 174} 480 L{x1 + 198} 500 L{x1 + 174} 520', t_terus + 0.15, dur=.2)
    b.raw('<div class="pulse x" id="g28p"></div>')
    b.js(f"TRAVEL('#g28p', '#{aw}', {b.L(t_oto - 0.1)}, .5);")
    b.pulse(f'#{sid}i0', t_dik, 1.12)
    b.pulse(f'#{sid}i1', t_bag, 1.12)
    # akhir: soal integrasi
    _chip_c(b, 'Lagi-lagi soal <span class="hlw" id="g28h"><i></i><b>integrasi</b></span>', 790, t_lagi - 0.1, 'g28ig', ic='link', cls='on')
    b.js(f"HLW('#g28h', {b.L(t_int - 0.05)});")
    b.build()


# ═══════════════════════════ a29-janji (muka) ═══════════════════════════
A29CSS = (
    '.a29q{margin-top:16px;font:700 31px/1.34 Inter;color:#fff}'
    '.a29ln{position:relative;display:inline-block}'
    '.a29ln .strike{left:-6px;top:52%;width:calc(100% + 12px);margin-top:-3px}'
    '.a29tg{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 18px 0 10px;border-radius:999px;background:rgba(255,90,78,.16);'
    'border:1.5px solid rgba(255,90,78,.75);font:700 22px Inter;color:#FFB3AC;white-space:nowrap}'
    '.a29tg .tile{width:34px;height:34px;border-radius:10px}'
)


def a29():
    """Muka. Kiri: kata kinetik 'Gak usah nawarin janji muluk-muluk'. Kanan: kartu kutipan janji 'Saya bakal bikin sistem yang ngedatangin calon
    pembeli tanpa batas' muncul per potongan ikut ucapan → dicoret merah tiap baris + pil 'Terlalu over-claim'.
    Kiri (ganti): kartu 'Sistem yang rumit · biasanya malah gak jalan'."""
    t0, t1 = T('a29-janji')
    f = Face('a29-janji', t0, t1)
    _css(f, A29CSS)
    _shade(f, 'a29sh', t0 + 0.05)
    t_gak, t_usah, t_naw, t_jan, t_mul = at('gak usah', 455.5), at('usah', 455.8), at('nawarin', 456), at('janji', 456.3), at('muluk-muluk', 456.7)
    t_mis, t_gue, t_sis, t_mend, t_calon, t_tanpa = (at('Misalnya', 457), at('gue akan', 457.6), at('sistem yang mendatangkan', 458.6),
                                                     at('mendatangkan', 459.1), at('calon pembeli', 459.6), at('tanpa batas', 460.3))
    t_terl, t_over = at('terlalu over', 461.7), at('over claimed', 462)
    t_sis2, t_rumit, t_malah = at('sistem yang rumit', 463), at('rumit', 463.4), at('malah gak', 464.4)

    f.kw([('Gak', 0), ('usah', 0), ('nawarin', 0), ('janji', 0), ('muluk-muluk', 1)], 58, 330,
         [t_gak - .1, t_usah - .1, t_naw - .1, t_jan - .1, t_mul - .12], w=400, size=44, out=t_sis2 - 0.25)
    lines = [('“Saya bakal bikin', t_gue - 0.1), ('sistem yang', t_sis - 0.1), ('ngedatangin', t_mend - 0.1), ('calon pembeli', t_calon - 0.1),
             ('<span class="goldtxt">tanpa batas</span>”', t_tanpa - 0.1)]
    q = '<br>'.join(f'<span class="a29ln" id="a29l{k}"><span>{tx}</span><i class="strike" id="a29s{k}"></i></span>' for k, (tx, _) in enumerate(lines))
    card = (f'<div class="k">MISALNYA</div><div class="a29q">{q}</div>'
            f'<div id="a29tw" style="margin-top:22px"><span class="a29tg" id="a29tg"><span class="tile bad">{icon("alert", 20, 2.2)}</span>Terlalu over-claim</span></div>')
    f.glass(1462, 214, 414, None, card, t=t_mis - 0.12, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a29c', style='overflow:hidden')
    _grow(f, 'a29c', [('a29tw', t_over - 0.15)])
    for k, (_, tk) in enumerate(lines):
        f.js(f"IN('#a29l{k}', {f.L(tk)}, {{y:14, blur:6, d:.3}});")
    f.js(''.join(f"STRIKE('#a29s{k}', {f.L(t_terl - 0.05 + k * 0.08)}, .3);" for k in range(5))
         + f"tl.to('.a29q', {{opacity:.55, duration:.3}}, F({f.L(t_over)})); ON('#a29c', {f.L(t_over - 0.05)}, 'bad');"
         f"IN('#a29tw', {f.L(t_over - 0.15)}, {{y:10, blur:6}});")
    sfx(f, t_terl, 'impact-bass.mp3', -12)
    card2 = (f'<div class="p3row" style="gap:16px"><span class="tile bad" id="a29rt" style="width:60px;height:60px;border-radius:18px">{icon("wrench", 30)}</span>'
             f'<div class="k" style="color:#FF8A80">SISTEM YANG RUMIT</div></div>'
             f'<div class="h" style="margin-top:18px;font-size:32px;line-height:1.25">Biasanya malah<br>gak jalan</div>')
    f.glass(46, 300, 396, None, card2, t=t_sis2 - 0.1, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a29c2')
    f.js(f"PULSE('#a29rt', {f.L(t_rumit)}, 1.12); PULSE('#a29c2', {f.L(t_malah)}, 1.03);")
    f.build()


# ═══════════════════════════ g30-tanya ═══════════════════════════
G30CSS = (
    '.g30q{position:absolute;inset:0}'
    '.g30q .tile{position:absolute;left:148px;top:62px;width:104px;height:104px;border-radius:30px}'
    '.g30q .qt{position:absolute;left:22px;right:22px;top:196px;text-align:center;font:700 27px/1.3 Inter;color:#fff}'
    '.g30q .qs{position:absolute;left:22px;right:22px;top:322px;text-align:center;font:400 21px/1.3 Inter;color:#FFB347}'
    '.g30st polygon{fill:rgba(255,255,255,.05);stroke:rgba(255,255,255,.22);stroke-width:2}'
    '.g30st.on polygon{fill:rgba(255,153,28,.14);stroke:rgba(255,170,70,.9)}'
    '.g30st.bad polygon{fill:rgba(255,90,78,.2);stroke:#FF5A4E;stroke-width:3}'
    '.g30lb{position:absolute;display:flex;align-items:center;justify-content:center;gap:14px;font:700 27px Inter;white-space:nowrap}'
    '.g30lb .n{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:12px;'
    'background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.16);font:700 18px Unbounded}'
    '.g30dr{position:absolute;width:16px;height:22px;border-radius:50% 50% 50% 50% / 60% 60% 40% 40%;background:#FF5A4E;'
    'box-shadow:0 0 14px rgba(255,90,78,.8)}'
    '.g30tag{display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 22px 0 12px;border-radius:999px;background:rgba(255,90,78,.16);'
    'border:1.5px solid rgba(255,90,78,.8);font:700 25px Inter;color:#FFB3AC;white-space:nowrap}'
    '.g30tag .tile{width:38px;height:38px;border-radius:11px}'
)


def g30():
    """Fase 1: 'Tanya [4 hal] ini ke klien' + 4 kartu pertanyaan masuk & nyala TEPAT tiap pertanyaan.
    Fase 2: corong 4 tahap (Daftar → Dapat info → Di-follow-up → Beli), tahap 3 bocor (tetesan merah) + pil 'Di sini bocornya'
    + kartu kamus BOTTLENECK. Fase 3: 'Tanya alurnya dulu' (emas) vs 'Janji muluk-muluk' (dicoret, 'tapi gak jalan'). ILUSTRASI."""
    t0, t1 = T('g30-tanya')
    b = G('g30-tanya', t0, t1)
    b.fade_in = 0.5
    _css(b, G30CSS)
    t_mend, t_klien = at('mending kamu tanya', 465), at('klien', 466)
    q = [at('proses jualan', 466.5), at('waktu ada orang', 469.4), at('seberapa cepat', 474), at('siapa yang', 477)]
    t_apa, t_dalam, t_info, t_fol = at('apa yang terjadi', 471), at('lebih ke dalam', 472.4), at('informasi', 475.2), at('nge-follow', 477.4)
    t_jaw, t_nunj, t_bocor, t_bott = at('jawaban dari', 478.6), at('nunjukin bagian', 480.5), at('bocor', 481.8), at('bottlenecknya', 482.6)
    t_mend2, t_tanyakan, t_dari, t_janji, t_mul, t_tapi = (at('Mending kamu tanyakan', 484), at('tanyakan', 484.6), at('daripada', 485.5),
                                                           at('janji yang', 486.6), at('muluk-muluk', 487.5), at('tapi nggak', 488))

    # ── fase 1: 4 pertanyaan
    h1 = b.head('Tanya [4 hal] ini ke klien', t_mend - 0.06, eyebrow='MENDING KAMU', y=40, size=56, hl=t_klien - 0.05)
    QS = [('question', 'Proses jualan kamu sekarang seperti apa?', None),
          ('globe', 'Waktu ada orang daftar di website, apa yang terjadi setelahnya?', ('telusuri alurnya lebih dalam', t_dalam - 0.1)),
          ('clock', 'Seberapa cepat dia dapat info yang dia butuhin?', None),
          ('user', 'Terus, siapa yang <span style="white-space:nowrap">nge-follow-up</span> dia?', None)]
    QW, QH, QG = 400, 400, 30
    qx0 = 960 - (4 * QW + 3 * QG) / 2
    for k, (ic, tx, sub) in enumerate(QS):
        x = qx0 + k * (QW + QG)
        sh = f'<div class="qs" id="g30qs{k}">{sub[0]}</div>' if sub else ''
        inner = (f'<div class="g30q"><div class="abs" style="left:26px;top:20px;font:700 54px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{k + 1}</span></div>'
                 f'<span class="tile" id="g30qi{k}">{icon(ic, 50)}</span><div class="qt">{tx}</div>{sh}</div>')
        b.glass(x, 226, QW, QH, inner, t=q[k] - 0.2, cls='solid', o={'ry': -24, 'rx': 8, 'z': -220, 'y': 50}, i=f'g30c{k}')
        b.js(f"ON('#g30c{k}, #g30qi{k}', {b.L(q[k])}); PULSE('#g30qi{k}', {b.L(q[k])}, 1.12);")
        sfx(b, q[k] - 0.15, 'pop.mp3', -10)
        if k < 3:
            b.js(f"OFF('#g30c{k}, #g30qi{k}', {b.L(q[k + 1] - 0.05)});")
        if sub:
            b.js(f"FADE('#g30qs{k}', {b.L(sub[1])}, .3);")
    b.pulse('#g30qi1', t_apa, 1.1)
    b.pulse('#g30qi2', t_info, 1.1)
    b.pulse('#g30qi3', t_fol, 1.1)
    tf2 = t_jaw - 0.3
    b.out(f'#{h1}', tf2)
    b.js(f"OUT3('#g30c0, #g30c1, #g30c2, #g30c3', {b.L(tf2)}, {{ry:24, z:-260, st:.05}});")

    # ── fase 2: corong bocor
    h2 = b.head('Jawabannya nunjukin bagian yang paling [bocor]', t_jaw - 0.05, y=50, size=50, hl=t_bocor - 0.05)
    b.ilus('ILUSTRASI', t=t_jaw + 0.2)
    FX, FY, FW = 330, 196, 880
    STG = ['Daftar di website', 'Dapat info', 'Di-follow-up', 'Beli']
    SH_, SP_, DWD = 118, 136, 150
    polys, labels = '', ''
    for k, lb in enumerate(STG):
        a_, b_ = FW - k * DWD, FW - (k + 1) * DWD
        y = k * SP_
        c = FW / 2
        polys += (f'<g class="g30st x" id="g30s{k}"><polygon points="{c - a_ / 2:.0f},{y} {c + a_ / 2:.0f},{y} {c + b_ / 2:.0f},{y + SH_} {c - b_ / 2:.0f},{y + SH_}"/></g>')
        labels += (f'<div class="g30lb x" id="g30l{k}" style="left:{FX}px;width:{FW}px;top:{FY + y}px;height:{SH_}px">'
                   f'<span class="n" id="g30n{k}">{k + 1}</span>{lb}</div>')
    b.raw(f'<svg class="abs" style="left:{FX}px;top:{FY}px;overflow:visible" width="{FW}" height="{4 * SP_}" viewBox="0 0 {FW} {4 * SP_}">{polys}</svg>{labels}')
    for k in range(4):
        tk = t_jaw + 0.1 + k * 0.16
        b.js(f"IN('#g30s{k}', {b.L(tk)}, {{y:-24, s:1, blur:0, d:.4}}); IN('#g30l{k}', {b.L(tk + 0.05)}, {{y:-16, blur:6, d:.35}});")
    # aliran: tahap nyala berurutan pas 'nunjukin bagian mana'
    for k in range(2):
        b.lit(f'#g30s{k}', t_nunj - 0.1 + k * 0.25)
    # bocor di tahap 3
    tb = t_bocor - 0.1
    b.lit('#g30s2', tb, 'bad')
    b.js(f"tl.to('#g30s3, #g30l3', {{opacity:.4, duration:.35}}, F({b.L(tb + 0.1)})); PULSE('#g30l2', {b.L(tb)}, 1.06);")
    ex = FX + FW / 2 + (FW - 2 * DWD + FW - 3 * DWD) / 4 + 8
    ey = FY + 2 * SP_ + SH_ / 2
    for j in range(4):
        dx = (j - 1.5) * 16
        b.raw(f'<div class="g30dr x" id="g30d{j}" style="left:{ex + dx:.0f}px;top:{ey + 8:.0f}px"></div>')
        b.js(f"tl.set('#g30d{j}', {{autoAlpha:0}}, 0); tl.fromTo('#g30d{j}', {{autoAlpha:1, y:0, scale:.6}}, {{autoAlpha:0, y:150, scale:1, duration:.6, ease:'power1.in',"
             f" repeat:1, immediateRender:false}}, F({b.L(tb + 0.15 + j * 0.2)}));")
    lw = b.wire(f'M{ex + 34:.0f} {ey:.0f} L{ex + 96:.0f} {ey:.0f}', tb + 0.1, dur=.25)
    b.css.append(f'#{lw}{{stroke:#FF5A4E}}')
    b.el(f'<span class="g30tag"><span class="tile bad">{icon("alert", 22, 2.2)}</span>Di sini bocornya</span>', round(ex + 100), round(ey - 28),
         t=tb + 0.2, a='IN', o={'x': -20, 'y': 0, 'blur': 8}, i='g30tg')
    sfx(b, tb, 'impact-bass.mp3', -11)
    _kamus(b, 'g30k', 'Bottleneck', 'filter',
           [('Bagian alur yang <b>paling bocor</b>,', t_bott - 0.1), ('yang bikin prosesnya macet.', t_bott + 0.45)],
           1400, 236, 440, t_bott - 0.2, size=27, o={'ry': 22, 'rx': 8, 'z': -220, 'y': 40}, tsize=28)
    tf3 = t_mend2 - 0.28
    b.out(f'#{h2}, #g30tg, #g30k, #g30l0, #g30l1, #g30l2, #g30l3, #g30s0, #g30s1, #g30s2, #g30s3', tf3)
    b.js(f"FOUT('#{lw}', {b.L(tf3)}, .2);")

    # ── fase 3: tanya dulu vs janji muluk-muluk
    b.head('Mending kamu [tanyain] kayak gitu', t_mend2 - 0.05, y=60, size=54, hl=t_tanyakan - 0.02)
    L = (f'<div class="p3row" style="gap:20px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">{icon("question", 44)}</span>'
         f'<div class="k">LEBIH BAIK</div></div><div class="h" style="margin-top:22px;font-size:40px;font-family:Unbounded;letter-spacing:-.03em">Tanya alurnya<br>dulu</div>'
         f'<div class="p" style="margin-top:14px">jualan · daftar · info · follow-up</div>')
    b.glass(250, 290, 600, 360, L, t=t_tanyakan - 0.1, cls='solid pad on', o={'ry': -22, 'rx': 8, 'z': -220, 'y': 40}, i='g30L',
            style='padding:36px 40px')
    _eyb_c(b, 'DARIPADA', 440, t_dari - 0.1, 'g30vs', x=850, w=220)
    R = (f'<div class="p3row" style="gap:20px"><span class="tile bad" style="width:84px;height:84px;border-radius:24px">{icon("alert", 44)}</span>'
         f'<div class="k" style="color:#FF8A80">NAWARIN</div></div>'
         f'<div style="margin-top:22px"><span style="position:relative;display:inline-block;font:700 40px/1.2 Unbounded;letter-spacing:-.03em">'
         f'Janji muluk-muluk<i class="strike" id="g30sk" style="left:-6px;top:50%;width:calc(100% + 12px);margin-top:-3px"></i></span></div>'
         f'<div class="p" id="g30gj" style="margin-top:14px;color:#FFB3AC">tapi gak jalan</div>')
    b.glass(1070, 290, 600, 360, R, t=t_janji - 0.2, cls='dark pad', o={'ry': 22, 'rx': 8, 'z': -220, 'y': 40}, i='g30R', style='padding:36px 40px')
    b.js(f"STRIKE('#g30sk', {b.L(t_mul - 0.05)}); FADE('#g30gj', {b.L(t_tapi - 0.12)}, .25); ON('#g30R', {b.L(t_tapi - 0.1)}, 'bad');")
    sfx(b, t_mul - 0.05, 'impact-bass.mp3', -12)
    b.build()


ALL = [a21, g24, g25, g26, g28, a29, g30]
