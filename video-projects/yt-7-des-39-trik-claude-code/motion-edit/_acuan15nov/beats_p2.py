#!/usr/bin/env python3
"""Agen 2: kebiasaan 2 (ASD-STE100), 3 (perintah pendek), 4 (minta gambar).
w13-ste · g13b-pesawat · g14-lugas · w15-pendek · g16-tabrak · w17-cyber · g18-deploy · g18b-lima · g19-gambar · a20-baca
Semua waktu = at(...) dari take (otoritas = transcript-l3 / w.py), bukan script.md."""
import json

import kit
from core import at
from kit import Face, esc
from icons import icon
from nate import G
from timeline import T


# ═══════════════════════════ helper lokal ═══════════════════════════
def wtag(w, t, inner, x, y, cls='', out=None, z=None):
    """label di koordinat PLATE (ikut kamera jendela), ukuran layar tetap: skala 1/(k*z)."""
    b = w.b
    i = b.nid('wt')
    s = 1 / (w.k * (z or w.z))
    w.ann.append(f'<div class="abs" style="left:{x}px;top:{y}px;transform:scale({s:.4f});transform-origin:0 0;z-index:5">'
                 f'<div id="{i}" class="p2tag {cls}" style="position:relative">{inner}</div></div>')
    b.js(f"POP('#{i}', {b.L(t)}, {{from:0.7}});")
    if out is not None:
        b.js(f"OUT('#{i}', {b.L(out)}, {{y:0}});")
    return i


def wfade(w, y0, light=True, ramp=46, a=0.9):
    """kabut di bawah komentar utama (biar fokus ke satu kalimat). Koordinat plate."""
    c = '246,246,239' if light else '13,13,14'
    hh = w.ph - y0
    w.ann.append(f'<div class="abs" style="left:0;top:{y0}px;width:{w.pw}px;height:{hh}px;z-index:2;'
                 f'background:linear-gradient(rgba({c},0),rgba({c},{a}) {ramp}px,rgba({c},{a}))"></div>')


def wmove(b, w, t, x=0, y=0, s=1.0, d=0.7):
    """geser/skala jendela utuh (wrapper 3D)."""
    b.js(f"tl.to('#{w.id}s', {{x:{x}, y:{y}, scale:{s}, duration:{d}, ease:'power3.inOut'}}, F({b.L(t)}));")


def wdim(b, w, t, o=0.35, d=0.4):
    b.js(f"tl.to('#{w.id}', {{opacity:{o}, duration:{d}, ease:'power1.inOut'}}, F({b.L(t)}));")


def jsto(b, sel, t, vars_, d=0.5, ease='power2.out'):
    v = dict(vars_)
    v.update({'duration': d, 'ease': ease})
    b.js(f"tl.to({json.dumps(sel)}, {json.dumps(v)}, F({b.L(t)}));")


P2CSS = (
    '.p2tag{display:inline-flex;align-items:center;gap:10px;height:54px;padding:0 22px;border-radius:16px;background:#FF991C;color:#0A0A0A;'
    'font:700 26px/54px Inter;white-space:nowrap;box-shadow:0 12px 30px rgba(0,0,0,.5)}'
    '.p2tag.dark{background:rgba(12,12,12,.94);color:#fff;border:1.5px solid rgba(255,255,255,.18)}'
    '.p2k{font:400 16px Mono;letter-spacing:.16em;text-transform:uppercase;color:#FF991C}'
    '.p2mut{color:rgba(255,255,255,.62)}'
    '.p2bar{position:relative;height:16px;border-radius:8px;background:rgba(255,255,255,.08);overflow:hidden}'
    '.p2bar i{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:8px;background:linear-gradient(90deg,#E07A00,#FF991C,#FFD08A);'
    'transform-origin:0 50%;box-shadow:0 0 18px rgba(255,153,28,.6)}'
    '.p2bar i.red{background:linear-gradient(90deg,#b8322a,#FF5A4E);box-shadow:0 0 18px rgba(255,90,78,.6)}'
    '.p2bar i.gry{background:rgba(255,255,255,.4);box-shadow:none}'
    '.p2caret{display:inline-block;width:12px;height:30px;background:#FF991C;vertical-align:-5px;margin-left:4px;box-shadow:0 0 12px rgba(255,153,28,.7)}'
)


def setup(b):
    b.css.append(P2CSS)


# ═══════════════════════════ w13-ste ═══════════════════════════
def w13():
    """Dua jendela berlapis: postingan Karpathy (x-formats) + situs resmi asd-ste100.org.
    151 'Namanya' -> stabilo ASD-STE100 · 153 'Padahal ... sederhana' · 155.8 'aturan bahasa Inggris' (situs resmi)
    · 158.6 'buku panduan perawatan pesawat' -> stabilo 'originally developed for aerospace maintenance documentation'."""
    t0, t1 = T('w13-ste')
    b = G('w13-ste', t0, t1)
    setup(b)
    tNama = at('Namanya', 150)
    tRibet = at('kedengarannya', 151)
    tPadahal = at('Padahal', 152)
    tSed = at('sederhana', 153)
    tAsd = at('ASDST-100', 154)
    tAturan = at('aturan', 155)
    tInggris = at('Inggris', 155)
    tYang = at('Yang dipakai', 157)
    tBuku = at('buku', 158)
    tRawat = at('perawatan', 159)
    tPesawat = at('pesawat', 160)

    # jendela 1: postingan Karpathy, masuk sudah punch-in di baris ASD-STE100
    w1 = b.window('x-formats', 130, 150, 780, 700, t0 + 0.1, url='x.com/karpathy', ry=11, rx=3, view=(300, 250, 1.0))
    w1.mark(tNama + 0.05, 'ASD-STE100')
    b.srcpill('x.com/karpathy · 2 Okt 2026', 190, 880, t0 + 0.6)

    # kartu kanan: ribet -> sederhana
    card = b.glass(1010, 300, 780, None,
                   '<div class="p2k">ASD-STE100</div>'
                   '<div style="position:relative;display:inline-block;margin-top:18px">'
                   '<div id="w13r" style="font:700 44px/1.2 Unbounded;letter-spacing:-.03em;color:rgba(255,255,255,.6)">Kedengarannya ribet</div>'
                   '<div class="strike" id="w13k" style="left:-6px;top:30px;width:calc(100% + 12px)"></div></div>'
                   '<div id="w13s" style="margin-top:26px;font:700 58px/1.12 Unbounded;letter-spacing:-.04em">Padahal maksudnya<br><span class="goldtxt" id="w13g">sederhana</span></div>',
                   t=tRibet - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w13a')
    b.css.append('#w13a{padding:40px 46px}')
    b.js(f"tl.set('#w13r', {{autoAlpha:0}}, 0); IN('#w13r', {b.L(tRibet)}, {{y:16}});")
    b.js(f"STRIKE('#w13k', {b.L(tPadahal)});")
    b.js(f"tl.to('#w13r', {{opacity:.35, duration:.3}}, F({b.L(tPadahal + 0.2)}));")
    b.anim('IN', '#w13s', tPadahal + 0.15, {'y': 24, 'blur': 12})
    b.anim('IN', '#w13g', tSed - 0.1, {'y': 20, 's': 0.8, 'blur': 14})
    b.lit('#w13a', tSed)
    b.out('#w13a', tAsd - 0.15)

    # jendela 2: situs resmi, berlapis di depan kanan
    w1.top(tAsd - 0.1)
    wdim(b, w1, tAsd, 0.42)
    w2 = b.window('asd', 860, 210, 950, 620, tAsd - 0.05, url='asd-ste100.org', ry=-10, rx=3)
    w2.box(tAturan, 'Simplified Technical English', pad=10)
    wtag(w2, tInggris - 0.1, 'Aturan bahasa Inggris', 470, 612)
    b.srcpill('asd-ste100.org · situs resmi', 1010, 862, tAsd + 0.4, out=tYang - 0.1)
    w2.out(tYang - 0.1)

    # balik ke postingan: 'originally developed for aerospace maintenance documentation'
    b.js(f"tl.to('#{w1.id}', {{opacity:1, duration:.4}}, F({b.L(tYang)}));")
    w1.focus(tYang + 0.1, 'originally developed for aerospace maintenance documentation', z=1.12, dy=30)
    w1.mark(tRawat - 0.1, 'originally developed for aerospace maintenance documentation', d=0.6)
    b.glass(1010, 320, 780, None,
            f'<div class="row" style="gap:28px"><span class="tile" id="w13pl" style="width:116px;height:116px;border-radius:32px">{icon("plane", 58)}</span>'
            '<div><div class="p2k">DIPAKAI BUAT NULIS</div>'
            '<div style="margin-top:12px;font:700 46px/1.14 Unbounded;letter-spacing:-.035em">Buku panduan<br>perawatan <span class="goldtxt">pesawat</span></div></div></div>',
            t=tBuku - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='w13b')
    b.css.append('#w13b{padding:40px 44px}')
    b.lit('#w13pl', tPesawat - 0.05)
    b.lit('#w13b', tPesawat - 0.05)
    b.pulse('#w13pl', tPesawat - 0.05, 1.12)
    b.build()


# ═══════════════════════════ g13b-pesawat ═══════════════════════════
def _book(b, t_in):
    """buku manual kaca 3D terbuka. Halaman kanan = blok kata (bisa diringkas). Balikin None."""
    # baris halaman kanan: tiap kata = (lebar, jenis) jenis: w biasa | c istilah rumit | f kata gak perlu | t ekor kalimat
    lines = [
        [(54, 'w'), (96, 'c'), (40, 'f'), (62, 'w'), (48, 't'), (70, 't')],
        [(70, 'w'), (44, 'f'), (88, 'c'), (52, 'w'), (60, 't')],
        [(46, 'w'), (60, 'w'), (104, 'c'), (36, 'f'), (56, 't'), (40, 't')],
        [(66, 'w'), (38, 'f'), (58, 'w'), (90, 'c'), (52, 't')],
        [(50, 'w'), (92, 'c'), (44, 'f'), (60, 'w'), (46, 't'), (58, 't')],
        [(62, 'w'), (54, 'w'), (40, 'f'), (84, 'c'), (50, 't')],
    ]
    rows = ''
    for ln in lines:
        blocks = ''.join(f'<span class="g13b-wd g13b-{k}" style="width:{wd}px"></span>' for wd, k in ln)
        rows += f'<div class="g13b-ln">{blocks}<span class="g13b-dot"></span></div>'
    left_lines = ''.join(f'<span class="g13b-ll" style="width:{w}px"></span>' for w in (230, 270, 210, 250, 190))
    html = (
        '<div class="abs p3 x" id="g13bk" style="left:110px;top:210px;width:860px;height:620px;transform:rotateX(20deg) rotateY(16deg) rotateZ(-3deg)">'
        '<div class="g13b-shadow"></div>'
        # halaman kiri
        '<div class="gl solid g13b-pg" style="left:0;top:0;width:424px;height:620px;transform-origin:100% 50%;transform:rotateY(16deg)">'
        f'<div class="tile on abs" id="g13bpl" style="left:44px;top:48px;width:118px;height:118px;border-radius:32px">{icon("plane", 60)}</div>'
        '<div class="abs" style="left:44px;top:196px;font:400 16px Mono;letter-spacing:.16em;color:rgba(255,255,255,.55)">PANDUAN PERAWATAN</div>'
        '<div class="abs" style="left:44px;top:226px;font:700 36px/1.15 Unbounded;letter-spacing:-.03em">Pesawat</div>'
        f'<div class="abs" style="left:44px;top:312px;display:flex;flex-direction:column;gap:24px">{left_lines}</div>'
        '</div>'
        # halaman kanan
        '<div class="gl solid g13b-pg" style="left:436px;top:0;width:424px;height:620px;transform-origin:0% 50%;transform:rotateY(-16deg)">'
        f'<div class="abs" id="g13bR" style="left:40px;top:64px;right:18px;display:flex;flex-direction:column;gap:38px">{rows}</div>'
        '<div class="badge abs" id="g13bok" style="right:-18px;top:-18px;width:76px;height:76px">' + icon('check', 40, 3) + '</div>'
        '</div></div>')
    b.raw(html)
    b.css.append(
        '.g13b-pg{border-radius:22px}'
        '.g13b-shadow{position:absolute;left:30px;right:30px;bottom:-60px;height:80px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.7),rgba(0,0,0,0));transform:translateZ(-40px)}'
        '.g13b-ll{display:block;height:12px;border-radius:6px;background:rgba(255,255,255,.12)}'
        '.g13b-ln{display:flex;align-items:center;gap:9px;height:22px;flex-wrap:nowrap;overflow:visible}'
        '.g13b-wd{display:inline-block;height:16px;border-radius:8px;background:rgba(255,255,255,.36);flex:none}'
        '.g13b-c{height:24px;border-radius:7px;background:repeating-linear-gradient(135deg,rgba(255,153,28,.85) 0 5px,rgba(255,153,28,.18) 5px 11px);border:2px solid rgba(255,190,100,.95);box-shadow:0 0 14px rgba(255,153,28,.45)}'
        '.g13b-c.on{background:rgba(255,255,255,.36);border-color:transparent;box-shadow:none}'
        '.g13b-f{background:rgba(255,255,255,.16)}'
        '.g13b-f.bad{background:#FF5A4E;box-shadow:0 0 14px rgba(255,90,78,.7)}'
        '.g13b-dot{display:inline-block;width:14px;height:14px;border-radius:50%;background:#FF991C;box-shadow:0 0 12px rgba(255,153,28,.8);flex:none}'
        '#g13bok{opacity:0;visibility:hidden}')
    b.js(f"IN3('#g13bk', {b.L(t_in)}, {{ry:-30, rx:30, z:-400, y:80, d:.85}});")
    b.js("tl.set('.g13b-dot', {autoAlpha:0, scale:0}, 0);")
    b.js("FLOAT('#g13bk', T0, DUR, 7, 6);")


def g13b():
    """Buku manual kaca 3D + 3 aturan (muncul pas diucap, bukunya ikut berubah) -> TUJUANNYA: teknisi pesawat gak salah paham."""
    t0, t1 = T('g13b-pesawat')
    b = G('g13b-pesawat', t0, t1)
    setup(b)
    tKosa = at('Kau', 161)
    tDibatasi = at('dibatasi', 161.5)
    tKal = at('kalimatnya', 162)
    tPendek = at('pendek-pendek', 163)
    tKata = at('kata yang nggak perlu', 164)
    tBuang = at('dibuang', 165)
    tTuj = at('Tujuannya', 165)
    tTek = at('teknisi', 167)
    tSalah = at('nggak salah paham', 167.8)
    tBaca = at('waktu baca', 169)

    b.el('<i></i>ATURAN ASD-STE100', 1040, 262, cls='eyb', t=t0 + 0.25, o={'y': 14}, i='g13beb')
    b.out('#g13beb', tTuj - 0.1)
    _book(b, t0 + 0.1)

    rules = [('1', 'Kosakata dibatasi', 'book', tKosa),
             ('2', 'Kalimat pendek-pendek', 'list', tKal),
             ('3', 'Kata yang gak perlu dibuang', 'trash', tKata)]
    for k, (n, txt, ic, t) in enumerate(rules):
        b.el(f'<span class="g13b-n">{n}</span><span class="g13b-ic">{icon(ic, 30, 2)}</span><span>{esc(txt)}</span>',
             1040, 330 + k * 140, 780, 114, cls='gl solid g13b-rule', t=t - 0.12, a='IN3',
             o={'ry': -30, 'rx': 6, 'z': -200, 'x': 60, 'y': 0}, i=f'g13br{k}')
    b.css.append('.g13b-rule{display:flex;align-items:center;gap:22px;padding:0 30px 0 24px;border-radius:26px;font:700 37px/1.15 Inter}'
                 '.g13b-n{display:inline-flex;align-items:center;justify-content:center;width:58px;height:58px;border-radius:17px;'
                 'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.16);font:700 26px Unbounded;flex:none}'
                 '.g13b-rule.on .g13b-n{background:#FF991C;color:#0A0A0A;border-color:#FFD08A}'
                 '.g13b-ic{display:flex;color:#FF991C;flex:none}')
    # aturan nyala satu-satu + buku ikut berubah
    for k, (_, _, _, t) in enumerate(rules):
        b.lit(f'#g13br{k}', t + 0.05)
        b.pulse(f'#g13br{k}', t + 0.05, 1.04)
        if k:
            b.unlit(f'#g13br{k - 1}', t + 0.05)
    # 1 kosakata dibatasi: istilah rumit (amber bergaris) jadi kata biasa yang pendek
    b.js(f"ON('.g13b-c', {b.L(tDibatasi + 0.15)}); tl.to('.g13b-c', {{width:52, height:16, duration:.5, ease:'power2.inOut', stagger:.05}}, F({b.L(tDibatasi + 0.1)}));")
    # 2 kalimat pendek: ekor kalimat dipotong, muncul titik
    b.js(f"tl.to('.g13b-t', {{width:0, autoAlpha:0, marginLeft:-9, duration:.5, ease:'power2.inOut', stagger:.03}}, F({b.L(tPendek)}));"
         f"tl.to('.g13b-dot', {{autoAlpha:1, scale:1, duration:.35, ease:'back.out(2.4)', stagger:.05}}, F({b.L(tPendek + 0.3)}));")
    # 3 kata yang gak perlu: merah lalu dibuang (jatuh)
    b.js(f"ON('.g13b-f', {b.L(tKata + 0.1)}, 'bad');"
         f"tl.to('.g13b-f', {{y:46, rotation:12, autoAlpha:0, duration:.45, ease:'power2.in', stagger:.05}}, F({b.L(tBuang)}));"
         f"tl.to('.g13b-f', {{width:0, marginLeft:-9, duration:.3, ease:'power2.inOut'}}, F({b.L(tBuang + 0.42)}));")

    # fase 2: TUJUANNYA
    b.js(f"OUT3('.g13b-rule', {b.L(tTuj - 0.1)}, {{ry:-24, z:-200, st:.05}});")
    b.glass(1040, 300, 780, None,
            '<div class="p2k">TUJUANNYA SUPAYA</div>'
            '<div class="row" id="g13bt" style="margin-top:26px;gap:26px">'
            f'<span class="tile" id="g13bw" style="width:120px;height:120px;border-radius:34px">{icon("wrench", 58)}</span>'
            '<div style="font:700 46px/1.12 Unbounded;letter-spacing:-.035em">Teknisi<br>pesawat</div></div>'
            '<div class="row" id="g13bc" style="margin-top:34px;gap:20px">'
            f'<span class="chk" style="width:64px;height:64px;border-radius:18px">{icon("check", 40, 3)}</span>'
            '<div style="font:700 50px/1.1 Unbounded;letter-spacing:-.04em"><span class="goldtxt">gak salah paham</span></div></div>'
            '<div id="g13bi" class="p2mut" style="margin-top:20px;margin-left:84px;font:400 30px/1.3 Inter">waktu baca instruksi</div>',
            t=tTuj, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='g13bg')
    b.css.append('#g13bg{padding:40px 46px}')
    b.anim('IN', '#g13bt', tTek - 0.15, {'y': 20, 'blur': 10})
    b.lit('#g13bw', tTek + 0.3)
    b.anim('IN', '#g13bc', tSalah - 0.15, {'x': -30, 'y': 0, 'blur': 10})
    b.lit('#g13bg', tSalah)
    b.anim('IN', '#g13bi', tBaca - 0.1, {'y': 14})
    b.js(f"tl.set('#g13bok', {{autoAlpha:0}}, 0); POP('#g13bok', {b.L(tSalah)}, {{from:0.3}});")
    b.ilus('ILUSTRASI', t0 + 0.4)
    b.build()


# ═══════════════════════════ g14-lugas ═══════════════════════════
def g14():
    """Banding 'Bertele-tele' vs 'Langsung ke inti' -> 'Kamu bisa niru pakai bahasa Indonesia' -> prompt diketik persis + klik SALIN."""
    t0, t1 = T('g14-lugas')
    b = G('g14-lugas', t0, t1)
    setup(b)
    tPenj = at('penjelasan', 171)
    tLangsung = at('langsung ke inti', 173)
    tNggak = at('nggak bisa disalah', 174)
    tKamu = at('Kamu bisa meniru', 176.5)
    tIndo = at('bahasa Indonesia', 178.5)
    tAkhir = at('di akhir', 180)
    tTambah = at('tambahkan', 181)
    tJelas = at('Jelasin pakai', 182.5)
    tTeknis = at('teknis', 186)

    h1 = b.head('Penjelasan yang [langsung ke inti]', tPenj - 0.15, eyebrow='Yang Karpathy mau', y=58, size=56, hl=tLangsung)
    long_lines = ''.join(f'<span class="g14-ln" style="width:{w}%"></span>' for w in (100, 94, 98, 88, 100, 92, 97, 84, 99, 70))
    b.glass(170, 260, 700, 560,
            '<div class="p2k" style="color:rgba(255,255,255,.55)">BERTELE-TELE</div>'
            f'<div class="g14-lines">{long_lines}</div>',
            t=tPenj + 0.25, cls='solid pad', o={'ry': 26, 'rx': 6, 'z': -220, 'y': 40}, i='g14a')
    b.lit('#g14a', tLangsung, 'dim')
    jsto(b, '#g14a', tLangsung, {'opacity': 0.42}, 0.4)
    short = ''.join(f'<div class="row" style="gap:20px"><span class="g14-dot"></span><span class="g14-sl" style="width:{w}px"></span></div>'
                    for w in (330, 260, 360))
    b.glass(1050, 260, 700, 560,
            '<div class="p2k">LANGSUNG KE INTI</div>'
            f'<div style="margin-top:50px;display:flex;flex-direction:column;gap:48px">{short}</div>'
            '<div class="row" id="g14c" style="position:absolute;left:40px;right:40px;bottom:36px;gap:18px;padding-top:28px;border-top:1.5px solid rgba(255,255,255,.1)">'
            f'<span class="chk" style="width:52px;height:52px;border-radius:15px">{icon("check", 30, 3)}</span>'
            '<span style="font:700 34px Inter">Gak bisa disalahartikan</span></div>',
            t=tLangsung - 0.15, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -220, 'y': 40}, i='g14b')
    b.lit('#g14b', tLangsung + 0.1)
    b.js(f"tl.set('#g14c', {{autoAlpha:0}}, 0); IN('#g14c', {b.L(tNggak - 0.1)}, {{x:-30, y:0, blur:8}});")
    b.css.append('.g14-lines{margin-top:40px;display:flex;flex-direction:column;gap:24px}'
                  '.g14-ln{display:block;height:16px;border-radius:8px;background:rgba(255,255,255,.22)}'
                  '#g14a.dim .g14-ln{background-image:repeating-linear-gradient(135deg,rgba(255,255,255,.28) 0 3px,transparent 3px 10px)}'
                  '.g14-dot{width:22px;height:22px;border-radius:50%;background:#FF991C;box-shadow:0 0 14px rgba(255,153,28,.8);flex:none}'
                  '.g14-sl{display:block;height:30px;border-radius:15px;background:rgba(255,255,255,.88)}'
                  '#g14b{padding:36px 40px}#g14a{padding:36px 40px}')
    b.out(f'#{h1},#g14a,#g14b', tKamu - 0.2)

    # fase 2: tiru pakai bahasa Indonesia
    tNiru = at('meniru', 177)
    h2 = b.head('Kamu bisa niru pakai [bahasa Indonesia]', tKamu, eyebrow='Cara niru', y=58, size=56, hl=tIndo)
    b.el(f'<span class="tile" style="width:96px;height:96px;border-radius:28px">{icon("plane", 48)}</span>'
         '<div><div class="p2k" style="color:rgba(255,255,255,.55)">CARA KARPATHY</div>'
         '<div style="margin-top:8px;font:700 36px/1.15 Unbounded;letter-spacing:-.03em">ASD-STE100</div>'
         '<div class="p2mut" style="margin-top:6px;font:400 24px Inter">aturan bahasa Inggris</div></div>',
         200, 400, 660, 220, cls='gl solid g14-pl', t=tNiru - 0.1, a='IN3', o={'ry': 28, 'rx': 6, 'z': -220, 'y': 30}, i='g14e')
    b.wires.append('<path id="g14ar" class="x" d="M890 510 L1020 510"/>')
    b.raw(f'<div class="abs x" id="g14ah" style="left:1004px;top:492px;color:#FF991C">{icon("send", 36, 2.4)}</div>')
    b.js(f"DRAW('#g14ar', {b.L(tIndo - 0.35)}, .35); FADE('#g14ah', {b.L(tIndo - 0.05)}, .2);")
    b.el(f'<span class="tile on" style="width:96px;height:96px;border-radius:28px">{icon("chat", 48)}</span>'
         '<div><div class="p2k">VERSI KAMU</div>'
         '<div style="margin-top:8px;font:700 36px/1.15 Unbounded;letter-spacing:-.03em">Bahasa Indonesia</div>'
         '<div class="p2mut" style="margin-top:6px;font:400 24px Inter">tinggal tambahin satu kalimat</div></div>',
         1060, 400, 660, 220, cls='gl solid on g14-pl', t=tIndo - 0.1, a='IN3', o={'ry': -28, 'rx': 6, 'z': -220, 'y': 30}, i='g14f')
    b.css.append('.g14-pl{display:flex;align-items:center;gap:28px;padding:0 36px;border-radius:30px}')
    b.out('#g14e,#g14f,#g14ar,#g14ah', tAkhir - 0.35)
    tx = 'Jelasin pakai kalimat pendek, satu ide satu kalimat, tanpa istilah teknis.'
    b.glass(260, 280, 1400, 560,
            '<div class="row" style="gap:18px;padding-bottom:24px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
            f'{kit.claude(56, 11)}<div><div style="font:600 24px Unbounded">Claude</div>'
            '<div class="p2mut" style="font:400 17px Inter;margin-top:4px">kolom permintaan</div></div></div>'
            '<div id="g14q" style="margin-top:30px;font:400 30px/1.4 Inter;color:rgba(255,255,255,.42)">…permintaan kamu di sini…</div>'
            '<div id="g14add" class="row" style="margin-top:28px;gap:12px">'
            '<span style="font:700 16px Mono;letter-spacing:.14em;color:#0A0A0A;background:#FF991C;border-radius:10px;padding:8px 14px">+ TAMBAHIN DI AKHIR</span>'
            '<span style="flex:1;height:0;border-top:2px dashed rgba(255,153,28,.5)"></span></div>'
            '<div style="margin-top:24px;font:700 38px/1.36 Inter;color:#fff;min-height:104px"><span id="g14t"></span><span class="p2caret" id="g14cr"></span></div>'
            '<div class="btn" id="g14btn" style="position:absolute;right:40px;bottom:34px;height:64px;font-size:26px;padding:0 34px">'
            f'<span id="g14bi">{icon("file", 24, 2.2)}</span>SALIN</div>'
            '<div class="btn ghost" id="g14ok" style="position:absolute;right:40px;bottom:34px;height:64px;font-size:26px;padding:0 34px">'
            f'{icon("check", 24, 3)}Udah disalin</div>',
            t=tAkhir - 0.1, cls='solid pad', o={'ry': -20, 'rx': 8, 'z': -260, 'y': 50}, i='g14p')
    b.css.append('#g14p{padding:30px 44px}#g14ok{background:#1b1b1b;color:#FF991C;border-color:rgba(255,153,28,.6)}')
    b.js(f"tl.set('#g14add,#g14cr,#g14ok', {{autoAlpha:0}}, 0); IN('#g14add', {b.L(tTambah - 0.1)}, {{x:-30, y:0}});")
    b.js(f"tl.set('#g14cr', {{autoAlpha:1}}, F({b.L(tJelas - 0.1)}));")
    cps = len(tx) / max(1.0, (tTeknis + 0.25) - tJelas)
    b.type('#g14t', tJelas, tx, round(cps, 2))
    tDone = tJelas + len(tx) / cps
    b.js(f"tl.set('#g14cr', {{autoAlpha:0}}, F({b.L(tDone + 0.1)}));")
    c = b.cursor(1330, 880, t=tDone - 0.3)
    b.move(c, tDone - 0.2, 1545, 800, 0.4)
    b.click(c, tDone + 0.25, '#g14btn')
    b.js(f"tl.to('#g14btn', {{autoAlpha:0, duration:.12}}, F({b.L(tDone + 0.38)})); tl.to('#g14ok', {{autoAlpha:1, duration:.15}}, F({b.L(tDone + 0.38)}));")
    b.build()


# ═══════════════════════════ w15-pendek ═══════════════════════════
def w15():
    """Plate hn-short (komentar Karpathy di HN, TERANG): stabilo 'shorter and dumber' pas 'makin pendek', 'too many requirements' pas
    'banyak syarat'. Kartu kanan: perintah memendek -> ketumpuk syarat -> meteran hasil turun."""
    t0, t1 = T('w15-pendek')
    b = G('w15-pendek', t0, t1)
    setup(b)
    tPer = at('perintah', 190.5)
    tPendek = at('makin pendek', 193)
    tSimpel = at('simpel', 194)
    tNamb = at('menambahkan', 196)
    tBanyak = at('banyak syarat', 196.8)
    tHasil = at('hasil kerja', 198)
    tMalah = at('malah', 199.8)
    tJelek = at('jelek', 201)

    w = b.window('hn-short', 90, 150, 1220, 620, t0 + 0.12, url='news.ycombinator.com', ry=7, rx=3, view=(433, 110, 1.15))
    wfade(w, 158, ramp=22)
    wmove(b, w, tPendek - 0.3, 20, 10, 1.05, 0.8)
    w.mark(tPendek - 0.05, 'My prompts are getting shorter and dumber', d=0.55)
    w.mark(tBanyak - 0.05, 'constraining the model with too many requirements', d=0.6)
    wmove(b, w, tHasil - 0.2, 0, 0, 1.0, 0.8)
    b.srcpill('news.ycombinator.com · komentar karpathy', 150, 842, t0 + 0.6)

    # kartu 1: perintah makin pendek, makin simpel
    bars = ''.join(f'<span class="w15-pb" id="w15b{k}" style="width:{wd}%"></span>' for k, wd in enumerate((100, 92, 64)))
    b.glass(1380, 190, 460, None,
            '<div class="row" style="gap:14px">' + kit.claude(48, 10) + '<div class="p2k">PERINTAH KE CLAUDE</div></div>'
            f'<div class="w15-pr">{bars}</div>'
            '<div class="row w15-ok" id="w15o1" style="margin-top:30px"><span class="chk">' + icon('check', 22, 3) + '</span>Makin pendek</div>'
            '<div class="row w15-ok" id="w15o2" style="margin-top:16px"><span class="chk">' + icon('check', 22, 3) + '</span>Makin simpel</div>',
            t=tPer - 0.1, cls='solid pad', o={'ry': -28, 'rx': 6, 'z': -220, 'y': 40}, i='w15a')
    b.css.append('.w15-pr{margin-top:26px;padding:22px 22px;border-radius:18px;background:#0b0b0c;border:1.5px solid rgba(255,255,255,.12);display:flex;flex-direction:column;gap:14px}'
                 '.w15-pb{display:block;height:14px;border-radius:7px;background:rgba(255,255,255,.55);transform-origin:0 50%}'
                 '.w15-ok{font:700 32px Inter;gap:16px}')
    b.js(f"tl.set('#w15o1,#w15o2', {{autoAlpha:0}}, 0); IN('#w15o1', {b.L(tPendek)}, {{x:-24, y:0}}); IN('#w15o2', {b.L(tSimpel - 0.1)}, {{x:-24, y:0}});")
    b.js(f"tl.to('#w15b1,#w15b2', {{height:0, marginTop:-14, autoAlpha:0, duration:.45, ease:'power2.inOut'}}, F({b.L(tPendek)}));"
         f"tl.to('#w15b0', {{width:'46%', backgroundColor:'#FF991C', boxShadow:'0 0 14px rgba(255,153,28,.7)', duration:.5, ease:'power2.inOut'}}, F({b.L(tPendek + 0.1)}));")
    b.lit('#w15a', tSimpel)
    b.out('#w15a', tNamb - 0.15)

    # kartu 2: banyak syarat -> hasil malah jelek
    chips = ''.join(f'<span class="w15-sy" id="w15s{k}">+ syarat</span>' for k in range(6))
    b.glass(1380, 190, 460, None,
            '<div class="p2k">KALAU NAMBAH BANYAK SYARAT</div>'
            '<div class="w15-pr" style="gap:0"><span class="w15-pb" style="width:46%;background:#FF991C"></span>'
            f'<div class="w15-st">{chips}</div></div>'
            '<div id="w15m" style="margin-top:30px"><div class="row" style="justify-content:space-between">'
            '<span style="font:700 26px Inter">Hasil kerja AI</span><span id="w15ml" style="font:700 24px Inter;color:#FF5A4E">malah sering jelek</span></div>'
            '<div class="p2bar" style="margin-top:14px;height:22px;border-radius:11px"><i id="w15mi" class="p2i"></i></div></div>',
            t=tNamb - 0.05, cls='solid pad', o={'ry': -28, 'rx': 6, 'z': -220, 'y': 40}, i='w15c')
    b.css.append('.w15-st{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}'
                 '.w15-sy{display:inline-flex;align-items:center;height:44px;padding:0 16px;border-radius:12px;background:rgba(255,255,255,.07);'
                 'border:1.5px solid rgba(255,255,255,.18);font:700 21px Inter;color:#fff;white-space:nowrap}')
    b.js(f"POP('#w15c .w15-sy', {b.L(tBanyak)}, {{from:.4, st:.13}});")
    b.js(f"tl.set('#w15m,#w15ml', {{autoAlpha:0}}, 0); IN('#w15m', {b.L(tHasil - 0.1)}, {{y:16}});"
         f"tl.set('#w15mi', {{scaleX:0}}, 0); tl.to('#w15mi', {{scaleX:.86, duration:.5, ease:'power2.out'}}, F({b.L(tHasil + 0.1)}));"
         f"tl.to('#w15mi', {{scaleX:.22, duration:.9, ease:'power2.inOut'}}, F({b.L(tMalah)}));"
         f"ON('#w15mi', {b.L(tMalah + 0.3)}, 'red'); IN('#w15ml', {b.L(tMalah)}, {{x:20, y:0}});")
    b.lit('#w15c', tMalah, 'bad')
    b.pulse('#w15c', tJelek - 0.1, 1.03)
    b.build()


# ═══════════════════════════ g16-tabrak ═══════════════════════════
def g16():
    """'Kenapa bisa begitu?' -> syarat saling bertabrakan: kartu 'jelasin selengkap mungkin' vs 'jawab singkat aja' tabrakan (kilat amber)
    -> Claude bingung ngikutin yang mana."""
    t0, t1 = T('g16-tabrak')
    b = G('g16-tabrak', t0, t1)
    setup(b)
    tKen = at('kenapa', 202)
    tSoal = at('Soalnya', 203.5)
    tSyarat = at('syarat yang kita tulis', 205)
    tTab = at('bertabrakan', 207)
    tAwal = at('di awal', 208.5)
    tJelas = at('jelasin selengkap', 209)
    tBawah = at('di bawahnya', 211.5)
    tJawab = at('jawab singkat', 212.5)
    tKay = at('Kayaknya', 213.8)
    tBing = at('bingung', 214.3)
    tNgik = at('ngikutin', 215)

    q = b.bigt('Kenapa bisa [begitu?]', 160, 400, tKen - 0.15, size=104, w=1600, align='center', out=tSyarat - 0.3)
    b.head('Syarat yang kita tulis saling [bertabrakan]', tSyarat - 0.1, eyebrow='Soalnya', y=58, size=54, hl=tTab)
    b.ilus('CONTOH', tAwal)
    rows = ''.join(f'<div class="row g16-dr" id="g16d{k}"><span class="g16-dn">{k + 1}</span><span class="g16-db" style="width:{w}px"></span></div>'
                   for k, w in enumerate((360, 290, 400, 250)))
    b.glass(620, 270, 680, 470,
            '<div class="row" style="gap:14px">' + kit.claude(44, 9) + '<span class="p2k">PERINTAH KAMU · SYARAT-SYARATNYA</span></div>'
            f'<div style="margin-top:34px;display:flex;flex-direction:column;gap:26px">{rows}</div>'
            f'<div class="abs" id="g16db" style="left:560px;top:150px;width:70px;height:120px;color:#FFD08A;filter:drop-shadow(0 0 16px rgba(255,153,28,.9))">'
            '<svg viewBox="0 0 24 46" style="width:70px;height:120px"><path d="M15 0 3 25h8L7 46l14-28h-8z" fill="currentColor"/></svg></div>',
            t=tSyarat - 0.15, cls='solid pad', o={'ry': -18, 'rx': 10, 'z': -240, 'y': 40}, i='g16doc')
    b.css.append('#g16doc{padding:34px 40px}.g16-dr{gap:18px;height:62px;padding:0 18px;border-radius:18px;background:rgba(255,255,255,.035);'
                 'border:1.5px solid rgba(255,255,255,.1)}'
                 '.g16-dr.bad{border-color:rgba(255,90,78,.9);background:rgba(255,90,78,.14);box-shadow:0 0 26px rgba(255,90,78,.35)}'
                 '.g16-dn{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:11px;background:rgba(255,255,255,.08);'
                 'font:700 17px Unbounded;color:rgba(255,255,255,.7);flex:none}'
                 '.g16-db{display:block;height:14px;border-radius:7px;background:rgba(255,255,255,.5)}')
    b.js(f"IN('#g16doc .g16-dr', {b.L(tSyarat + 0.15)}, {{x:-24, y:0, st:.12}}); tl.set('#g16db', {{autoAlpha:0}}, 0);")
    b.lit('#g16d0,#g16d2', tTab - 0.05, 'bad')
    b.js(f"tl.fromTo('#g16d0', {{x:0}}, {{x:14, duration:.06, yoyo:true, repeat:5, ease:'none', immediateRender:false}}, F({b.L(tTab)}));"
         f"tl.fromTo('#g16d2', {{x:0}}, {{x:-14, duration:.06, yoyo:true, repeat:5, ease:'none', immediateRender:false}}, F({b.L(tTab)}));"
         f"POP('#g16db', {b.L(tTab)}, {{from:.3}});")
    b.js(f"OUT3('#g16doc', {b.L(tAwal - 0.2)}, {{ry:0, z:-300, y:30}});")

    def card(i, n, lab, txt, ic, x):
        return (f'<div class="abs x" id="{i}" style="left:{x}px;top:330px;width:620px;height:230px">'
                f'<div class="gl solid" id="{i}g" style="inset:0;padding:30px 36px">'
                f'<div class="row" style="gap:14px"><span class="g16-n">{n}</span><span class="p2k">{lab}</span></div>'
                f'<div class="row" style="margin-top:26px;gap:20px"><span class="tile" style="width:76px;height:76px;border-radius:22px">{icon(ic, 38)}</span>'
                f'<div style="font:700 38px/1.16 Unbounded;letter-spacing:-.03em">{txt}</div></div></div></div>')
    b.raw(card('g16A', '1', 'DI AWAL', 'Jelasin selengkap mungkin', 'book', 190))
    b.raw(card('g16B', '2', 'DI BAWAHNYA', 'Jawab singkat aja', 'zap', 1110))
    b.css.append('.g16-n{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:13px;background:#FF991C;'
                 'color:#0A0A0A;font:700 20px Unbounded}'
                 '#g16fl{position:absolute;left:810px;top:295px;width:300px;height:300px;border-radius:50%;'
                 'background:radial-gradient(circle,rgba(255,240,200,1) 0%,rgba(255,190,90,.9) 18%,rgba(255,153,28,.45) 42%,rgba(255,153,28,0) 70%);mix-blend-mode:screen}'
                 '#g16bolt{position:absolute;left:900px;top:330px;width:120px;height:230px;color:#FFD08A;filter:drop-shadow(0 0 18px rgba(255,153,28,.95))}')
    b.js(f"IN3('#g16A', {b.L(tJelas - 0.15)}, {{ry:30, rx:6, z:-260, x:-160, y:0}});")
    b.js(f"IN3('#g16B', {b.L(tJawab - 0.15)}, {{ry:-30, rx:6, z:-260, x:160, y:0}});")
    b.lit('#g16Ag', tJelas + 0.2)
    b.lit('#g16Ag', tJawab - 0.1, '')
    b.lit('#g16Bg', tJawab + 0.15)
    # tabrakan
    tc = tKay - 0.3
    b.js(f"tl.to('#g16A', {{x:150, rotation:3, duration:.24, ease:'power3.in'}}, F({b.L(tc)}));"
         f"tl.to('#g16B', {{x:-150, rotation:-3, duration:.24, ease:'power3.in'}}, F({b.L(tc)}));"
         f"tl.to('#g16A', {{x:40, rotation:-7, y:24, duration:.6, ease:'elastic.out(1,0.45)'}}, F({b.L(tc + 0.24)}));"
         f"tl.to('#g16B', {{x:-40, rotation:7, y:24, duration:.6, ease:'elastic.out(1,0.45)'}}, F({b.L(tc + 0.24)}));")
    b.lit('#g16Ag,#g16Bg', tc + 0.24, 'bad')
    b.raw('<div id="g16fl" class="x"></div>')
    b.raw('<svg id="g16bolt" class="x" viewBox="0 0 24 46"><path d="M15 0 3 25h8L7 46l14-28h-8z" fill="currentColor"/></svg>')
    b.js(f"tl.set('#g16fl,#g16bolt', {{autoAlpha:0}}, 0);"
         f"tl.fromTo('#g16fl', {{autoAlpha:1, scale:.2}}, {{autoAlpha:0, scale:1.6, duration:.7, ease:'power2.out', immediateRender:false}}, F({b.L(tc + 0.22)}));"
         f"tl.fromTo('#g16bolt', {{autoAlpha:1, scale:.4}}, {{scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(tc + 0.22)}));")
    # Claude bingung
    b.el(f'{kit.claude(150, 30)}<div class="badge" id="g16q" style="right:-22px;top:-22px;width:64px;height:64px;font:700 34px Unbounded">?</div>',
         885, 610, 150, 150, cls='abs', t=tBing - 0.15, a='POP', o={'from': 0.4}, i='g16c')
    b.js(f"tl.set('#g16q', {{autoAlpha:0}}, 0); POP('#g16q', {b.L(tBing + 0.1)}, {{from:.2}});")
    b.js(f"tl.fromTo('#g16q', {{rotation:-14}}, {{rotation:14, duration:.3, yoyo:true, repeat:3, ease:'sine.inOut', immediateRender:false}}, F({b.L(tBing + 0.5)}));")
    b.el('<span style="font:700 40px/1.1 Unbounded;letter-spacing:-.03em">Bingung <span class="goldtxt">ngikutin yang mana?</span></span>',
         0, 795, 1920, None, cls='abs', t=tNgik - 0.25, style='text-align:center', i='g16t')
    b.build()


# ═══════════════════════════ w17-cyber ═══════════════════════════
def w17():
    """Plate hn-cyber (TERANG): stabilo 'check recent cyber stuff' + terjemahan; stabilo 'dispatches a few subagents and does the thing'
    -> jendela naik jadi bukti di atas, diagram Claude -> 4 sub agent (kerja barengan) -> proyek; celah ketemu -> proyek diperkuat."""
    t0, t1 = T('w17-cyber')
    b = G('w17-cyber', t0, t1)
    setup(b)
    tWaktu = at('Waktu Andri', 217)
    tAman = at('ngamanin', 218)
    tCuma = at('cuma ngetik', 220.4)
    tCheck = at('check recent', 221.8)
    tArti = at('artinya', 223)
    tCek = at('cek urusan', 224.5)
    tNgirim = at('langsung ngirim', 227.6)
    tSub = at('sub-agent', 228.6)
    tAsis = at('asisten-asisten', 229.6)
    tBareng = at('kerja barengan', 231.5)
    tCelah = at('celah keamanan', 232.8)
    tRamai = at('ramai', 233.8)
    tPro = at('projectnya', 234.6)

    h = b.head('Waktu Karpathy mau [ngamanin] proyeknya', tWaktu - 0.1, eyebrow='Contohnya', y=58, size=54, hl=tAman)
    w = b.window('hn-cyber', 310, 220, 1300, 310, t0 + 0.15, url='news.ycombinator.com', ry=0, rx=4, view=(421, 80, 1.1))
    wfade(w, 96, ramp=30)
    w.cam(tCuma, 421, 74, 1.2)
    w.mark(tCheck - 0.05, 'check recent cyber stuff', d=0.5)
    b.srcpill('news.ycombinator.com · komentar karpathy', 330, 562, t0 + 0.7, out=tSub - 0.2)
    # terjemahan
    b.glass(410, 660, 1100, None,
            '<div class="row" style="gap:24px"><span class="tile on" style="width:84px;height:84px;border-radius:24px">' + icon('shield', 42) + '</span>'
            '<div><div class="p2k" id="w17ak">ARTINYA KURANG LEBIH</div>'
            '<div id="w17tr" style="margin-top:10px;font:700 42px/1.2 Unbounded;letter-spacing:-.035em">“Cek urusan keamanan<br>siber terbaru”</div></div></div>',
            t=tArti - 0.1, cls='solid pad', o={'ry': 0, 'rx': 20, 'z': -200, 'y': 40}, i='w17t')
    b.js(f"tl.set('#w17tr', {{autoAlpha:0}}, 0); IN('#w17tr', {b.L(tCek - 0.15)}, {{y:14, blur:10}});")
    # 'dispatches a few subagents'
    w.mark(tNgirim - 0.05, 'dispatches a few subagents and does the thing', d=0.6)
    b.out(f'#{h},#w17t', tSub - 0.2)
    wmove(b, w, tSub - 0.1, 0, -228, 0.66, 0.75)

    # diagram: Claude -> 4 sub agent -> proyek
    cy = 655
    b.el(f'{kit.claude(170, 34)}<div style="margin-top:14px;font:700 26px Inter;text-align:center">Claude</div>',
         180, cy - 100, 170, None, cls='abs', t=tSub - 0.25, a='POP', o={'from': 0.5}, i='w17cl')
    ys = [cy - 195, cy - 65, cy + 65, cy + 195]
    ax, aw = 690, 430
    for k, y in enumerate(ys):
        b.wires.append(f'<path id="w17l{k}" class="x" d="M372 {cy - 15} C520 {cy - 15} 540 {y} {ax} {y}"/>')
        b.wires.append(f'<path id="w17r{k}" class="x" d="M{ax + aw} {y} C1260 {y} 1260 {cy} 1410 {cy}"/>')
        b.raw(f'<div class="pulse" id="w17p{k}"></div><div class="pulse" id="w17q{k}"></div>')
        ts = tSub + 0.1 + k * 0.16
        b.js(f"DRAW('#w17l{k}', {b.L(ts)}, .4);")
        b.el(f'<span class="tile" id="w17at{k}" style="width:66px;height:66px;border-radius:19px">{icon("search", 32)}</span>'
             f'<div><div style="font:700 27px Inter">Sub agent {k + 1}</div><div class="p2mut" style="font:400 19px Inter;margin-top:3px">asisten kecil</div></div>',
             ax, y - 50, aw, 100, cls='gl solid w17ag', t=ts + 0.2, a='IN3', o={'ry': -30, 'z': -200, 'x': -80, 'y': 0}, i=f'w17a{k}')
        b.js(f"TRAVEL('#w17p{k}', '#w17l{k}', {b.L(tBareng - 0.05)}, .7);")
        b.lit(f'#w17at{k}', tBareng + 0.55)
        b.js(f"DRAW('#w17r{k}', {b.L(tCelah - 0.35 + k * 0.05)}, .4); TRAVEL('#w17q{k}', '#w17r{k}', {b.L(tCelah + 0.05 + k * 0.07)}, .7);")
    b.css.append('.w17ag{display:flex;align-items:center;gap:20px;padding:0 24px 0 18px;border-radius:24px}')
    b.el('<span class="eyb" style="position:static"><i></i>KERJA BARENGAN</span>', ax + 40, ys[0] - 118, cls='abs', t=tBareng - 0.1, a='IN', o={'y': 14}, i='w17kb')
    # proyek
    b.el('<div class="p2k" style="color:rgba(255,255,255,.55)" id="w17pk">PROYEK KARPATHY</div>'
         f'<div class="row" style="margin-top:18px;gap:20px"><span class="tile" id="w17pt" style="width:92px;height:92px;border-radius:26px">'
         f'<span id="w17pa">{icon("app", 44)}</span></span>'
         '<div id="w17ps" style="font:700 30px/1.2 Unbounded;letter-spacing:-.02em">Proyek</div></div>'
         '<div class="row" id="w17holes" style="margin-top:18px;gap:10px">'
         '<span class="w17h"></span><span class="w17h"></span><span class="w17h"></span>'
         '<span style="font:700 20px Inter;color:#FFB3AC;margin-left:6px">celah keamanan</span></div>'
         '<div class="row" id="w17ok" style="margin-top:18px;gap:12px"><span class="chk">' + icon('shield', 22, 2.4) + '</span>'
         '<span style="font:700 26px Inter;color:#FF991C">Diperkuat</span></div>',
         1410, cy - 120, 400, 250, cls='gl solid pad', t=tSub + 0.5, a='IN3', o={'ry': -30, 'z': -200, 'x': 80, 'y': 0}, i='w17pj')
    b.css.append('.w17h{width:18px;height:18px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 12px rgba(255,90,78,.8)}'
                 '#w17pj{padding:26px 30px}')
    b.js(f"tl.set('#w17holes,#w17ok', {{autoAlpha:0}}, 0); POP('#w17holes', {b.L(tCelah + 0.3)}, {{from:.5}});"
         f"tl.to('#w17holes', {{autoAlpha:0, height:0, marginTop:0, duration:.25}}, F({b.L(tPro - 0.3)}));"
         f"POP('#w17ok', {b.L(tPro - 0.15)}, {{from:.4}});")
    b.lit('#w17pj', tPro - 0.2)
    b.lit('#w17pt', tPro - 0.2)
    b.pulse('#w17pj', tPro - 0.2, 1.05)
    b.ilus('ILUSTRASI', tSub + 0.3)
    b.build()


# ═══════════════════════════ g18-deploy ═══════════════════════════
def g18():
    """Deploy = naikin project ke server, biar bisa dibuka orang -> jawaban: kasih IP server ke Claude + 5 kata.
    Bukti: blog karpathy (urutan kata = urutan ucapan), stabilo nyapu per kata."""
    t0, t1 = T('g18-deploy')
    b = G('g18-deploy', t0, t1)
    setup(b)
    tDit = at('ditanya', 236.5)
    tDep = at('deploy project', 237.5)
    tAlias = at('alias', 238.3)
    tNaik = at('naikin project', 238.8)
    tServer = at('server', 239.8)
    tDibuka = at('dibuka', 243.5)
    tDilihat = at('dilihat', 244.7)
    tJaw = at('jawaban', 246)
    tKasih = at('kasih lewat', 246.8)
    tIP = at('IP', 247.4)
    tKe = at('ke cloud', 248.3)
    tLima = at('5 kata', 249.5)
    words = [('update', at('update', 250)), ('deploy', at('deploy', 250.6)), ('secure', at('secure', 251)),
             ('harden', at('harden', 251.4)), ('optimize', at('dan', 251.9))]

    h = b.head('Cara dia [deploy] project', tDit - 0.1, eyebrow='Pernah ditanya', y=58, size=60, hl=tDep)
    b.el('<span class="p2mut" style="font:400 32px Inter">alias </span><span style="font:700 32px Inter">naikin project ke server</span>',
         0, 196, 1920, None, cls='abs', t=tAlias, style='text-align:center', i='g18al')
    cy = 520
    xs = (420, 960, 1500)
    b.wires.append(f'<path id="g18w0" class="x" d="M{xs[0] + 95} {cy} L{xs[1] - 95} {cy}"/>')
    b.wires.append(f'<path id="g18w1" class="x" d="M{xs[1] + 95} {cy} L{xs[2] - 95} {cy}"/>')
    b.raw('<div class="pulse" id="g18p0"></div><div class="pulse" id="g18p1"></div>')
    nodes = [('app', 'Project', 'g18n0', tDep - 0.05), ('server', 'Server', 'g18n1', tServer - 0.25), ('globe', 'Bisa dibuka orang', 'g18n2', tDibuka - 0.15)]
    for (ic, lab, i, t), x in zip(nodes, xs):
        b.el(f'<span class="tile" id="{i}t" style="width:170px;height:170px;border-radius:46px;margin:0 auto">{icon(ic, 84)}</span>'
             f'<div style="margin-top:22px;font:700 30px/1.2 Inter;text-align:center">{lab}</div>',
             x - 160, cy - 85, 320, None, cls='abs', t=t, a='POP', o={'from': 0.5}, i=i)
    b.js(f"DRAW('#g18w0', {b.L(tNaik - 0.1)}, .5); TRAVEL('#g18p0', '#g18w0', {b.L(tNaik + 0.2)}, .7);")
    b.lit('#g18n0t', tNaik)
    b.lit('#g18n0t', tServer, '')
    b.lit('#g18n1t', tServer + 0.05)
    b.pulse('#g18n1', tServer + 0.05, 1.08)
    b.js(f"DRAW('#g18w1', {b.L(tDibuka - 0.35)}, .4); TRAVEL('#g18p1', '#g18w1', {b.L(tDibuka - 0.1)}, .6);")
    b.lit('#g18n1t', tDibuka, '')
    b.lit('#g18n2t', tDibuka + 0.05)
    b.el(f'<span class="row" style="gap:10px;font:700 24px Inter;color:rgba(255,255,255,.75)">{icon("users", 30, 2)}dan dilihat orang</span>',
         xs[2] - 150, cy + 165, 300, None, cls='abs', t=tDilihat - 0.1, style='display:flex;justify-content:center', i='g18us')
    b.out(f'#{h},#g18al,#g18n0,#g18n1,#g18n2,#g18w0,#g18w1,#g18us', tJaw - 0.25)

    # fase 2: blog (bukti) + chat ke Claude + 5 kata
    w = b.window('blog', 160, 96, 1600, 330, tJaw - 0.05, url='karpathy.bearblog.dev/hacker-tube', ry=0, rx=6, view=(541, 1540, 1.25))
    b.srcpill('karpathy.bearblog.dev · 1 Nov 2026', 190, 446, tJaw + 0.5)
    key = 'update, deploy, secure, harden and optimize the code'
    w.mark(words[0][1] - 0.08, key, idx=0, d=(words[3][1] + 0.35) - words[0][1])
    w.mark(words[4][1] - 0.05, key, idx=1, d=0.3)
    b.glass(300, 520, 1320, 116,
            '<div class="row" style="gap:20px;height:100%">' + kit.claude(64, 13) +
            '<span style="font:700 28px Inter">Ke Claude:</span>'
            '<span id="g18ip" class="g18-bub"><span class="p2mut" style="font:400 17px Mono;letter-spacing:.12em">IP SERVER</span>'
            '<span style="font:400 30px Mono;letter-spacing:.04em">xxx.xxx.xxx.xxx</span></span>'
            '<span id="g18ct" style="margin-left:auto;font:400 15px Mono;letter-spacing:.16em;color:rgba(255,255,255,.45)">CONTOH</span></div>',
            t=tKasih - 0.15, cls='solid', o={'ry': 0, 'rx': 24, 'z': -200, 'y': 40}, i='g18ch')
    b.css.append('#g18ch{padding:0 32px}.g18-bub{display:inline-flex;align-items:center;gap:16px;height:64px;padding:0 24px;border-radius:18px;'
                 'background:#2a2a2c;border:1.5px solid rgba(255,255,255,.14)}')
    b.js(f"tl.set('#g18ip', {{autoAlpha:0}}, 0); POP('#g18ip', {b.L(tIP - 0.1)}, {{from:.6}});")
    b.lit('#g18ch', tKe)
    # 5 slot kata
    cw, gap = 276, 22
    x0 = 960 - (5 * cw + 4 * gap) / 2
    for k, (wd, t) in enumerate(words):
        x = x0 + k * (cw + gap)
        b.el(f'<span class="g18-n">{k + 1}</span>', x, 690, cw, 92, cls='g18-slot', t=tLima - 0.1 + k * 0.06, a='FADE', i=f'g18s{k}')
        b.el(f'<span class="g18-n on">{k + 1}</span><span>{wd}</span>', x, 690, cw, 92, cls='g18-w', t=t - 0.05, a='POP', o={'from': 0.55}, i=f'g18k{k}')
    b.css.append('.g18-slot{display:flex;align-items:center;padding-left:16px;border-radius:24px;border:2px dashed rgba(255,255,255,.2);background:rgba(255,255,255,.02)}'
                 '.g18-w{display:flex;align-items:center;gap:16px;padding-left:16px;border-radius:24px;background:linear-gradient(165deg,rgba(36,36,36,.96),rgba(14,14,14,.94));'
                 'border:1.5px solid rgba(255,170,70,.95);box-shadow:inset 0 1.5px 0 rgba(255,220,170,.45),0 0 36px rgba(255,153,28,.35),0 18px 40px rgba(0,0,0,.5);'
                 'font:400 32px Mono;color:#fff}'
                 '.g18-n{display:inline-flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:14px;background:rgba(255,255,255,.06);'
                 'border:1.5px solid rgba(255,255,255,.14);font:700 20px Unbounded;color:rgba(255,255,255,.5);flex:none}'
                 '.g18-n.on{background:#FF991C;color:#0A0A0A;border-color:#FFD08A}')
    b.el('<span style="font:700 26px Inter">Terus ngetik </span><span class="am" style="font:700 26px Inter">5 kata</span>',
         x0, 800, 600, None, cls='abs', t=tLima - 0.1, i='g18l5')
    b.build()


# ═══════════════════════════ g18b-lima ═══════════════════════════
def g18b():
    """5 kata -> terjemahan muncul pas diucap -> Claude ngerjain semua (centang beruntun + progres) -> 'enteng banget'."""
    t0, t1 = T('g18b-lima')
    b = G('g18b-lima', t0, t1)
    setup(b)
    tCuma = at('cuma itu aja', 252.5)
    tArti = at('diartikan', 253.3)
    tr = [('update', 'perbarui', at('perbarui', 255)), ('deploy', 'pasang', at('pasang', 255.7)), ('secure', 'amankan', at('amankan', 256)),
          ('harden', 'perketat', at('perketat', 256.5)), ('optimize', 'bikin lebih cepat', at('lalu bikin', 257))]
    tCl = at('cloud itu yang ngerjain', 259)
    tSem = at('semuanya', 259.9)
    tEnt = at('Enteng', 261)

    b.head('Cuma [itu aja]', max(t0 + 0.12, tCuma - 0.15), eyebrow='5 kata', y=40, size=60, hl=tCuma + 0.2)
    x0, rw, rh, gap, y0 = 330, 1260, 92, 18, 230
    b.el('<span>YANG DIA KETIK</span>', x0 + 98, y0 - 40, cls='lab', t=t0 + 0.3, a='FADE', i='g18bEh')
    b.el('<span>ARTINYA</span>', x0 + 506, y0 - 40, cls='lab am', t=tArti - 0.1, a='FADE', i='g18bAh')
    b.css.append('#g18bEh,#g18bAh{font-size:17px}')
    for k, (en, idn, t) in enumerate(tr):
        y = y0 + k * (rh + gap)
        b.el(f'<span class="g18b-n" id="g18bn{k}">{k + 1}</span><span class="g18b-en">{en}</span>'
             '<span class="g18b-ar"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></span>'
             f'<span class="g18b-id" id="g18bi{k}">{idn}</span>'
             f'<span class="g18b-ck" id="g18bc{k}">{icon("check", 30, 3)}</span>',
             x0, y, rw, rh, cls='gl solid g18b-row', t=t0 + 0.1 + k * 0.07, a='IN3', o={'ry': -20, 'rx': 6, 'z': -200, 'y': 30, 'd': 0.55}, i=f'g18br{k}')
        b.js(f"tl.set('#g18bi{k}', {{autoAlpha:0}}, 0); IN('#g18bi{k}', {b.L(t - 0.1)}, {{x:-26, y:0, blur:8}});")
        b.lit(f'#g18br{k}', t - 0.1)
        b.lit(f'#g18br{k}', (tr[k + 1][2] - 0.1) if k < 4 else tCl - 0.2, '')
    b.css.append('.g18b-row{display:flex;align-items:center;gap:24px;padding:0 28px 0 20px;border-radius:24px}'
                 '.g18b-n{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:16px;background:rgba(255,255,255,.06);'
                 'border:1.5px solid rgba(255,255,255,.16);font:700 22px Unbounded;flex:none}'
                 '.g18b-row.on .g18b-n{background:#FF991C;color:#0A0A0A;border-color:#FFD08A}'
                 '.g18b-en{width:300px;font:400 36px Mono;color:#fff}'
                 '.g18b-ar{display:flex;color:rgba(255,153,28,.8);width:60px;justify-content:center}'
                 '.g18b-id{flex:1;font:700 38px/1 Unbounded;letter-spacing:-.03em}'
                 '.g18b-ck{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:16px;'
                 'border:2px dashed rgba(255,255,255,.22);color:transparent;flex:none}'
                 '.g18b-ck.on{background:#FF991C;border:2px solid #FFD08A;color:#0A0A0A;box-shadow:0 0 22px rgba(255,153,28,.6)}')
    # Claude ngerjain semuanya
    b.el(f'{kit.claude(64, 13)}<div style="flex:1"><div style="font:700 28px Inter">Claude yang ngerjain semuanya</div>'
         '<div class="p2bar" style="margin-top:12px"><i id="g18bpb" class="p2i"></i></div></div>',
         x0, 790, 780, 104, cls='gl solid g18b-cl', t=tCl - 0.35, a='IN3', o={'ry': 20, 'rx': 8, 'z': -200, 'y': 30}, i='g18bcl')
    b.css.append('.g18b-cl{display:flex;align-items:center;gap:22px;padding:0 30px 0 20px;border-radius:24px}')
    b.js(f"tl.set('#g18bpb', {{scaleX:0}}, 0); tl.to('#g18bpb', {{scaleX:1, duration:{(tSem + 0.5) - tCl:.2f}, ease:'power1.inOut'}}, F({b.L(tCl)}));")
    for k in range(5):
        tk = tCl + 0.12 + k * ((tSem + 0.4 - tCl) / 5)
        b.lit(f'#g18bc{k}', tk)
        b.pulse(f'#g18bc{k}', tk, 1.18)
    b.lit('#g18bcl', tSem + 0.5)
    b.chip('Kelihatannya enteng banget', 1150, 805, t=tEnt - 0.1, ic='zap', cls='on', i='g18bch')
    b.build()


# ═══════════════════════════ g19-gambar ═══════════════════════════
def g19():
    """Belum ngerti -> bukan tulisan panjang (dicoret) -> diagram / halaman web / video (stabilo 3 kalimat asli x-formats)
    -> otak nangkep gambar lebih cepat (balapan bar) -> 'Satu gambar bisa mewakili ribuan kata'."""
    t0, t1 = T('g19-gambar')
    b = G('g19-gambar', t0, t1)
    setup(b)
    b.fade_out = 0.5
    tBelum = at('belum dia ngerti', 265.5)
    tNggak = at('nggak minta', 267)
    tPenj = at('penjelasan tertulis', 267.5)
    tPanj = at('panjang', 269)
    tDia = at('Dia itu minta', 270)
    tDiag = at('diagram', 271)
    tWeb = at('halaman web', 271.8)
    tVid = at('video', 273)
    tAlas = at('Alasannya', 274)
    tOtak = at('otak', 274.6)
    tGam = at('gambar', 276)
    tJauh = at('jauh lebih cepat', 277)
    tBaca = at('baca tulisan', 278.4)
    tSatu = at('Satu gambar', 279.5)
    tRibu = at('ribuan', 281.4)

    h1 = b.head('Kalau ada yang [belum dia ngerti]', tBelum - 0.4, eyebrow='Kebiasaan 4', y=58, size=56, hl=tBelum)
    wall = ''.join(f'<span class="g19-ln" style="width:{w}%"></span>' for w in (100, 96, 99, 90, 100, 94, 97, 88, 100, 92, 98, 80, 95, 99, 86))
    b.glass(560, 240, 800, 620,
            '<div class="row" style="justify-content:space-between"><span class="p2k" style="color:rgba(255,255,255,.6)">PENJELASAN TERTULIS YANG PANJANG</span>'
            f'<span style="color:rgba(255,255,255,.4)">{icon("file", 30, 2)}</span></div>'
            f'<div class="g19-wall">{wall}</div>',
            t=tPenj - 0.2, cls='solid pad', o={'ry': -20, 'rx': 10, 'z': -260, 'y': 50}, i='g19w')
    b.css.append('#g19w{padding:34px 40px}.g19-wall{margin-top:30px;display:flex;flex-direction:column;gap:19px}'
                 '.g19-ln{display:block;height:12px;border-radius:6px;background:rgba(255,255,255,.2)}')
    b.lit('#g19w', tPanj, 'dim')
    jsto(b, '#g19w', tPanj, {'opacity': 0.45}, 0.4)
    b.raw('<div class="abs x" id="g19x" style="left:860px;top:450px;width:200px;height:200px">'
          f'<div class="tile bad" style="width:200px;height:200px;border-radius:56px">{icon("x", 110, 2.6)}</div></div>')
    b.js(f"POP('#g19x', {b.L(tPanj - 0.05)}, {{from:.3}});")
    b.out(f'#{h1},#g19w,#g19x', tDia - 0.15)

    # fase 2: diagram / halaman web / video + bukti
    h2 = b.head('Dia minta Claude bikinin…', tDia, eyebrow='Gantinya', y=58, size=54)
    w = b.window('x-formats', 150, 210, 720, 640, tDia + 0.1, url='x.com/karpathy', ry=12, rx=3, view=(300, 484, 1.0))
    b.srcpill('x.com/karpathy · 2 Okt 2026', 210, 872, tDia + 0.6, out=tAlas - 0.1)
    w.mark(tDiag - 0.05, 'Instead of writing, ask your LLM to create a diagram', d=0.6)
    w.mark(tWeb - 0.05, 'Ask for output "in HTML"', d=0.4)
    w.mark(tVid - 0.05, 'Explainer videos', d=0.35)
    cards = [('graph', 'Diagram', tDiag), ('web', 'Halaman web', tWeb), ('video', 'Video penjelasan', tVid)]
    for k, (ic, lab, t) in enumerate(cards):
        x = 930 + k * 300
        b.el(f'<span class="tile" id="g19t{k}" style="width:130px;height:130px;border-radius:36px">{icon(ic, 64)}</span>'
             f'<div style="margin-top:26px;font:700 30px/1.15 Unbounded;letter-spacing:-.03em;text-align:center">{lab}</div>',
             x, 330, 270, 330, cls='gl solid g19-c', t=t - 0.15, a='IN3', o={'ry': -32, 'rx': 8, 'z': -240, 'y': 50}, i=f'g19c{k}')
        b.lit(f'#g19t{k}', t)
        b.lit(f'#g19c{k}', t)
        if k:
            b.lit(f'#g19c{k - 1}', t, '')
            b.lit(f'#g19t{k - 1}', t, '')
    b.css.append('.g19-c{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px}')
    b.out(f'#{h2},#g19c0,#g19c1,#g19c2', tAlas - 0.1)
    w.out(tAlas - 0.1)

    # fase 3: otak nangkep gambar lebih cepat dari baca tulisan
    h3 = b.head('Otak kita nangkep [gambar] lebih cepat', tOtak - 0.15, eyebrow='Alasannya', y=58, size=54, hl=tGam)
    b.el(f'<span class="tile on" style="width:190px;height:190px;border-radius:52px">{icon("brain", 100)}</span>'
         '<div style="margin-top:18px;font:700 28px Inter;text-align:center">Otak kita</div>',
         200, 330, 190, None, cls='abs', t=tOtak - 0.1, a='POP', o={'from': 0.5}, i='g19b')
    lanes = [('image', 'Nangkep gambar', 'g19l0', tGam - 0.1, 400), ('file', 'Baca tulisan', 'g19l1', tBaca - 0.1, 600)]
    for ic, lab, i, t, y in lanes:
        b.wires.append(f'<path id="{i}w" class="x {"dim" if ic == "file" else ""}" d="M395 425 C500 425 520 {y + 50} 600 {y + 50}"/>')
        b.js(f"DRAW('#{i}w', {b.L(t - 0.1)}, .4);")
        b.el(f'<span class="tile" id="{i}t" style="width:84px;height:84px;border-radius:24px">{icon(ic, 42)}</span>'
             f'<div style="flex:1"><div class="row" style="justify-content:space-between"><span style="font:700 30px Inter">{lab}</span>'
             f'<span id="{i}lb" style="font:700 26px Inter"></span></div>'
             f'<div class="p2bar" style="margin-top:14px;height:22px;border-radius:11px"><i id="{i}b" class="p2i"></i></div></div>',
             600, y, 1120, 104, cls='gl solid g19-lane', t=t, a='IN3', o={'ry': -20, 'z': -200, 'x': 60, 'y': 0}, i=i)
    b.css.append('.g19-lane{display:flex;align-items:center;gap:26px;padding:0 34px 0 22px;border-radius:26px}'
                 '#g19l0lb{color:#FF991C}#g19l1lb{color:rgba(255,255,255,.5)}')
    b.js(f"tl.set('#g19l0b,#g19l1b', {{scaleX:0}}, 0);"
         f"tl.to('#g19l0b', {{scaleX:1, duration:.75, ease:'power3.out'}}, F({b.L(tGam + 0.1)}));"
         f"ON('#g19l1b', 0, 'gry'); tl.to('#g19l1b', {{scaleX:.3, duration:1.3, ease:'none'}}, F({b.L(tBaca + 0.05)}));")
    b.lit('#g19l0', tJauh)
    b.lit('#g19l0t', tJauh)
    b.el('<span class="chip on" style="position:static;height:58px;font-size:24px;padding:0 22px 0 9px;gap:12px">'
         f'<span class="ci" style="width:40px;height:40px">{icon("zap", 22, 2)}</span>jauh lebih cepat</span>',
         1390, 336, cls='abs', t=tJauh - 0.05, a='POP', o={'from': 0.5}, i='g19fast')
    b.out(f'#{h3},#g19b,#g19l0,#g19l1,#g19l0w,#g19l1w,#g19fast', tSatu - 0.2)

    # fase 4: satu gambar = ribuan kata
    b.el(f'<span class="tile on" style="width:150px;height:150px;border-radius:42px">{icon("image", 76)}</span>',
         885, 250, 150, 150, cls='abs', t=tSatu - 0.1, a='POP', o={'from': 0.4}, i='g19one')
    b.head('Satu gambar bisa mewakili [ribuan kata]', tSatu, y=470, size=74, hl=tRibu)
    b.build()


# ═══════════════════════════ a20-baca (muka) ═══════════════════════════
def a20():
    """Muka penuh. Kanan: kartu kaca banding waktu (Claude bikin gambar = cepat, kamu baca ribuan kata = lama).
    Kiri: 'Ngapain capek-capek baca?' lalu 'Bukan berarti gak usah baca'."""
    t0, t1 = T('a20-baca')
    f = Face('a20-baca', t0, t1)
    setup(f)
    tCl = at('Claude bisa bikin', 282.5)
    tCepat = at('lebih cepat', 284)
    tKamu = at('kamu baca', 285.6)
    tRibu = at('ribuan kata', 286.2)
    tNgap = at('Ngapain', 287)
    tCap = at('capek-capek', 287.6)
    tBaca = at('baca tulisannya', 288.3)
    tBukan = at('bukan berarti', 289.6)
    tMeng = at('mengabaikan', 290.5)

    f.shade('linear-gradient(270deg,rgba(6,6,6,.72) 0%,rgba(6,6,6,.3) 24%,rgba(6,6,6,0) 36%)', t=tCl - 0.3)
    f.glass(1372, 300, 500, None,
            '<div class="p2k">LEBIH CEPAT MANA?</div>'
            '<div id="a20r0" style="margin-top:26px"><div class="row" style="gap:16px">' + kit.claude(54, 11) +
            '<div style="font:700 26px/1.2 Inter">Claude bikin gambarnya</div></div>'
            '<div class="row" style="margin-top:14px;gap:14px"><div class="p2bar" style="flex:1;height:18px;border-radius:9px"><i id="a20b0" class="p2i"></i></div>'
            '<span id="a20l0" style="font:700 22px Inter;color:#FF991C;width:70px">cepat</span></div></div>'
            '<div id="a20r1" style="margin-top:30px"><div class="row" style="gap:16px">'
            f'<span class="tile" style="width:54px;height:54px;border-radius:16px">{icon("user", 28)}</span>'
            '<div style="font:700 26px/1.2 Inter">Kamu baca ribuan kata</div></div>'
            '<div class="row" style="margin-top:14px;gap:14px"><div class="p2bar" style="flex:1;height:18px;border-radius:9px"><i id="a20b1" class="gry"></i></div>'
            '<span id="a20l1" style="font:700 22px Inter;color:rgba(255,255,255,.5);width:70px">lama…</span></div></div>',
            t=tCl - 0.15, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a20k')
    f.css.append('#a20k{padding:30px 32px}')
    f.js(f"tl.set('#a20r1,#a20l0,#a20l1', {{autoAlpha:0}}, 0); tl.set('#a20b0,#a20b1', {{scaleX:0}}, 0);"
         f"tl.to('#a20b0', {{scaleX:1, duration:.6, ease:'power3.out'}}, F({f.L(tCepat - 0.1)})); FADE('#a20l0', {f.L(tCepat + 0.2)}, .3);"
         f"IN('#a20r1', {f.L(tKamu - 0.15)}, {{y:16}});"
         f"tl.to('#a20b1', {{scaleX:.62, duration:{tBukan - tRibu - 0.2:.2f}, ease:'none'}}, F({f.L(tRibu)})); FADE('#a20l1', {f.L(tRibu + 0.3)}, .3);")
    f.lit('#a20k', tCepat + 0.1)

    f.shade('linear-gradient(90deg,rgba(6,6,6,.78) 0%,rgba(6,6,6,.35) 25%,rgba(6,6,6,0) 38%)', t=tNgap - 0.3)
    f.kw([('Ngapain', 0), ('capek-capek', 1), ('baca?', 0)], 64, 380, [tNgap - 0.05, tCap - 0.05, tBaca - 0.05], w=520, size=64, out=tBukan - 0.25)
    f.glass(64, 420, 500, None,
            f'<div class="row" style="gap:20px"><span class="tile on" style="width:72px;height:72px;border-radius:20px">{icon("book", 36)}</span>'
            '<div class="p2k">TAPI</div></div>'
            '<div style="margin-top:20px;font:700 40px/1.18 Unbounded;letter-spacing:-.035em">Bukan berarti<br><span class="goldtxt">gak usah baca</span></div>'
            '<div id="a20m" class="p2mut" style="margin-top:14px;font:400 26px/1.35 Inter">Membaca tetap jangan diabaikan.</div>',
            t=tBukan - 0.1, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a20c')
    f.js(f"tl.set('#a20m', {{autoAlpha:0}}, 0); IN('#a20m', {f.L(tMeng - 0.1)}, {{y:12}});")
    f.build()


ALL = [w13, g13b, g14, w15, g16, w17, g18, g18b, g19, a20]
