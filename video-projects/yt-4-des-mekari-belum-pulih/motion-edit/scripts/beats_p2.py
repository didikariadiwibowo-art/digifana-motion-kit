#!/usr/bin/env python3
"""Agen 2 · 4 DES VID 1 YT (insiden siber Mekari) · 124,8–206,8 dtk:
a20-berubah, g21-malware, g22-matikan, a23-keputusan, g24-infra, g25-rumah, a26-lambat, g27-bssn, g28-senin, a29-hariini,
g30-status, g31-qontak.

Semua waktu = detik ABSOLUT take (hasil at()). Frasa at() pakai ejaan WHISPER ("Macari", "kontak", "Sain", "flag", "Cyber").
Teks layar pakai ejaan benar + nada empati (Mekari korban serangan)."""
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx, _zfix
from timeline import T
import gaya  # noqa: F401  (pasang komponen gaya ke Beat)
from beats_p0 import split_giant, kamus, app_card, css  # noqa: F401

CARD_R = 271 / 231            # rasio kartu produk asli (tinggi / lebar)


def small(b, text, x, y, t, size=40, out=None, w=None, align='left', i=None):
    """Kata penghubung kecil (Inter 700, gaya .gsm) di lapis DEPAN — buat beat A yang kata raksasanya di atas kepala."""
    st = f'font-size:{size}px;' + (f'width:{w}px;text-align:{align};' if w else '')
    return b.el(esc(text), x, y, cls='gsm', t=t, a='IN', o={'y': 16, 'blur': 10, 'd': .32}, out=out, style=st, i=i)


def pil(b, text, x, y, t, kind='on', i=None, out=None, w=None):
    """Pil status produk (BENANG MERAH 4): kind 'on' = OPERASI TERBATAS kuning keemasan (teks hitam), 'bad' = MASIH DIPULIHKAN merah,
    'off' = kerangka redup (belum nyala)."""
    st = f'width:{w}px;justify-content:center;padding:0 8px;gap:8px;font-size:15px;letter-spacing:.06em;' if w else ''
    return b.el(f'<i></i>{esc(text)}', x, y, cls=f'p2pil {kind}', t=t, a='POP', o={'from': .6, 'ease': 'back.out(2.2)'}, out=out,
                style=st, i=i)


P2CSS = (
    '.p2pil{position:absolute;display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 18px;border-radius:999px;'
    'font:700 17px Mono;letter-spacing:.08em;white-space:nowrap;z-index:9}'
    '.p2pil i{width:10px;height:10px;border-radius:50%;flex:none}'
    '.p2pil.on{background:#FF991C;color:#0A0A0A;box-shadow:0 0 30px rgba(255,153,28,.45)}.p2pil.on i{background:#0A0A0A}'
    '.p2pil.bad{background:#3a0f0c;border:1.5px solid #FF5A4E;color:#FF8A80;box-shadow:0 0 26px rgba(224,53,43,.35)}.p2pil.bad i{background:#FF5A4E}'
    '.p2pil.off{background:rgba(255,255,255,.04);border:1.5px dashed rgba(255,255,255,.2);color:rgba(255,255,255,.4)}'
    '.p2pil.off i{background:rgba(255,255,255,.3)}'
)


def p2css(b):
    css(b)
    if P2CSS not in b.css:
        b.css.append(P2CSS)


# ═══════════════════════════ a20 · ceritanya berubah total ═══════════════════════════
def a20():
    """Di titik ini, ceritanya berubah total. Yang awalnya disebut pemeliharaan ternyata adalah serangan siber."""
    t0, t1 = T('a20-berubah')
    f = Face('a20-berubah', t0, t1)
    p2css(f)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    ty = at('Yang awalnya', t0)
    f.blok('ceritanya berubah total', 96, 400, at('ceritanya', t0) - .05, size=42, out=ty - .15)
    # fase 2: kata lama di ATAS kepala (12 huruf), dicoret pas "ternyata"
    tp = at('pemeliharaan', t0)
    tt = at('ternyata', t0)
    tx = at('adalah', t0, end=False) - .12
    small(f, 'yang awalnya disebut', 96, 138, ty + .1, size=40, out=tx)
    f.giant('PEMELIHARAAN', 60, -6, tp - .22, size=120, cls='chrome', w=1800, align='center', out=tx)
    f.strike(376, 46, 1168, tt, rot=-2, i='a20sk')
    f.out('#a20sk', tx)
    sfx(f, tt, 'tik-ganda.wav', -10)
    # fase 3: istilah baru mendarat di TEMPAT yang sama (pita atas, di atas kepala). SERANGAN 8 huruf gak muat di sisi kiri kepala
    # (cuma muat di size ±100) → satu baris di atas kepala, kepala cuma nyentuh kaki huruf. Akhir beat → tanpa auto-out (hard cut ke g21).
    ts = at('serangan cyber', t0)
    small(f, 'ternyata adalah', 96, 138, tx + .08, size=40)
    f.giant('SERANGAN SIBER', 60, -6, ts - .16, size=120, cls='goldtxt', w=1800, align='center')
    f.silhouette(ts)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g21 · malware ═══════════════════════════
def g21():
    """Terus di Kamis pagi, Mekari ngasih kabar baru. Sumber serangannya itu adalah malware, yaitu program jahat yang disusupkan ke dalam sistem."""
    t0, t1 = T('g21-malware')
    b = G('g21-malware', t0, t1)
    p2css(b)
    tk = at('Kamis', t0)
    tsb = at('Sumber', t0)
    hd = b.head('Mekari ngasih [kabar baru]', tk - .1, eyebrow='KAMIS PAGI · 26 NOVEMBER', y=170, size=80,
                t_title=at('Mekari', t0) - .12, hl=at('kabar baru', t0))
    b.out(f'#{hd}', tsb - .12)
    tm = at('malware', t0)
    b.daytrack(tk - .2, '26', '25', y=700, out=tm - .3, label=False)  # label '26' nyebut malware → jangan bocor sebelum diucapkan
    # kerangka: slot kosong tempat nama sumber serangan mendarat (biar gak ada jeda kosong 1,3 dtk)
    b.el('<span class="g21q">? ? ?</span>', 400, 262, 1120, 210, cls='slt g21slot', t=tsb + .15, a='IN', o={'y': 16, 'blur': 10, 'd': .35},
         out=tm - .2)
    b.css.append('.g21slot{display:flex;align-items:center;justify-content:center}'
                 '.g21q{font:700 64px Unbounded;letter-spacing:.2em;color:rgba(255,255,255,.18)}')
    # fase 2: MALWARE raksasa
    b.giant('MALWARE', 0, 250, tm - .2, size=230, cls='goldtxt', w=1920, align='center',
            small='sumber serangannya:', small_t=tsb + .05)
    b.halftone(960, 380, tm)
    b.pixels(1560, 250, tm + .05, d=1.1, n=4, spread=170)
    b.pixels(330, 470, tm + .15, d=1.0, n=3, spread=150, seed=91)
    b.glitch(tm)
    # kamus + "disusupkan ke dalam sistem"
    tpj = at('program jahat', t0)
    kamus(b, 'MALWARE', '<b>program jahat</b> yang disusupkan ke dalam sistem', 330, 600, 980, tpj - .15)
    td = at('disusupkan', t0)
    b.apptile('sistem', 1440, 584, td - .25, size=170, ic='server', i='g21sys')
    b.pixels(1525, 640, td, d=.9, n=4, spread=110, seed=37)
    b.lit('#g21sys', at('dalam sistem', t0), 'bad')
    b.pulse('#g21sys', at('dalam sistem', t0))
    b.srcpill('Update Mekari 26 Nov · dikutip Inilah.com', 960, 866, tm + .3)
    b.build()



# ═══════════════════════════ g22 · sistem dimatiin ═══════════════════════════
POWER = ('<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
         '<path d="M12 3v8"/><path d="M6.3 6.6a8 8 0 1 0 11.4 0"/></svg>')
G22CSS = (
    '.g22srv{border-radius:30px;overflow:hidden;background:linear-gradient(170deg,rgba(32,32,34,.94),rgba(14,14,15,.96));'
    'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
    '.g22srv .ah{display:flex;align-items:center;gap:16px;height:96px;padding:0 26px;border-bottom:1.5px solid rgba(255,255,255,.08);background:rgba(255,255,255,.035)}'
    '.g22srv .ah .tile{position:static;width:58px;height:58px;border-radius:17px;flex:none}'
    '.g22srv .at{font:700 30px Inter;color:#fff;white-space:nowrap}.g22srv .ag{font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-top:4px}'
    '.g22st{margin-left:auto;position:relative;height:38px;width:128px}'
    '.g22st>span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:8px;border-radius:999px;font:400 16px Mono;letter-spacing:.1em}'
    '.g22st>.a{background:#FF991C;color:#0A0A0A}.g22st>.b{background:#3a0f0c;border:1.5px solid #FF5A4E;color:#FF8A80;opacity:0}'
    '.g22st i{width:8px;height:8px;border-radius:50%;background:currentColor}'
    '.g22rk{padding:22px 26px 0}'
    '.g22row{display:flex;align-items:center;gap:12px;height:62px;padding:0 20px;margin-bottom:12px;border-radius:14px;background:rgba(255,255,255,.045);'
    'border:1.5px solid rgba(255,255,255,.08)}'
    '.g22row b{flex:1;height:8px;border-radius:4px;background:rgba(255,255,255,.08)}'
    '.g22led{width:13px;height:13px;border-radius:50%;background:#FF991C;box-shadow:0 0 12px rgba(255,153,28,.9)}'
    '.g22pw{position:absolute;left:50%;bottom:30px;width:104px;height:104px;margin-left:-52px;border-radius:50%;display:flex;align-items:center;'
    'justify-content:center;color:#FF991C;border:3px solid #FF991C;background:rgba(255,153,28,.08);box-shadow:0 0 30px rgba(255,153,28,.35)}'
    '.g22ban{position:absolute;width:62px;height:62px;margin:-31px 0 0 -31px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
    'color:#FF5A4E;background:#1a0807;border:2px solid #FF5A4E;box-shadow:0 0 24px rgba(255,90,78,.5);z-index:8}'
    '.g22hd{position:absolute;width:0;height:0}.g22hd svg{position:absolute;left:-14px;top:-14px}'
)


def g22():
    """Mekari juga bilang, sejak insidennya ketahuan, sistemnya dimatiin buat mencegah adanya pergerakan data."""
    t0, t1 = T('g22-matikan')
    b = G('g22-matikan', t0, t1)
    p2css(b)
    b.css.append(G22CSS)
    b.streak(t0 + .04)
    X, Y, W, H = 230, 210, 520, 540
    rows = ''.join(f'<div class="g22row"><i class="g22led"></i><i class="g22led"></i><b></b></div>' for _ in range(3))
    inner = (f'<div class="ah"><span class="tile on" id="g22ti">{icon("server", 30, 2)}</span><div><div class="at">Sistem Mekari</div>'
             f'<div class="ag">SERVER</div></div><span class="g22st"><span class="a" id="g22sa"><i></i>MENYALA</span>'
             f'<span class="b" id="g22sb"><i></i>MATI</span></span></div>'
             f'<div class="g22rk">{rows}</div><div class="g22pw" id="g22pw">{POWER}</div>')
    ts = at('Macari', t0)
    b.el(inner, X, Y, W, H, cls='g22srv', t=ts, a='IN3', o={'ry': 24, 'z': -300, 'y': 40, 'd': .65}, i='g22srv')
    # kedip LED (seek-safe: yoyo dengan repeat tetap)
    b.js(f"tl.fromTo('#g22srv .g22led', {{opacity:1}}, {{opacity:.25, duration:.18, yoyo:true, repeat:9, stagger:{{each:.09, from:'random'}}, "
         f"ease:'none', immediateRender:false}}, F({b.L(ts + .3)}));")
    # garis data dari server ke kanan, titik data jalan berulang
    ys = [(380, 280), (480, 480), (580, 680)]
    paths = []
    for k, (ya, yb) in enumerate(ys):
        pid = f'g22w{k}'
        b.wires.append(f'<path id="{pid}" class="x" d="M{X + W} {ya} C 1060 {ya} 1180 {yb} 1600 {yb}"/>')
        b.js(f"DRAW('#{pid}', {b.L(ts + .25 + k * .08)}, .5);")
        b.body.append(f'<div class="g22hd x" id="g22h{k}" style="left:1600px;top:{yb}px"><svg width="28" height="28" viewBox="0 0 28 28">'
                      f'<path d="M6 4 L22 14 L6 24" fill="none" stroke="#FF991C" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
        b.js(f"FADE('#g22h{k}', {b.L(ts + .7 + k * .08)}, .2);")
        paths.append(pid)
        b.body.append(f'<div class="pulse" id="g22d{k}"></div><div class="pulse" id="g22e{k}"></div>')
    toff = at('dimatiin', t0)
    for k, pid in enumerate(paths):
        tt = ts + .55 + k * .17
        n = 0
        while tt + .62 < toff - .05:
            b.js(f"TRAVEL('#g22{'de'[n % 2]}{k}', '#{pid}', {b.L(tt)}, .62);")
            tt += .38
            n += 1
    b.chip('sejak insidennya ketahuan', X, 104, t=at('sejak', t0) - .05, ic='alert', cls='bad sm')
    # tombol power diklik pas "dimatiin": tombol di tengah bawah kartu (x 490, y = 210 + 540 - 30 - 52)
    b.orb(1480, 880, X + W // 2, Y + H - 30 - 52, toff - .55, d=.5)
    b.js(f"tl.to('#g22srv', {{filter:'grayscale(1) brightness(.55)', duration:.3}}, F({b.L(toff)}));"
         f"tl.to('#g22sa', {{opacity:0, duration:.12}}, F({b.L(toff)})); tl.to('#g22sb', {{opacity:1, duration:.12}}, F({b.L(toff)}));"
         f"tl.to('#g22srv .g22led', {{background:'#3a3a3a', boxShadow:'0 0 0 rgba(0,0,0,0)', opacity:1, duration:.15}}, F({b.L(toff + .02)}));"
         f"tl.to('#g22pw', {{color:'#777', borderColor:'#555', boxShadow:'0 0 0 rgba(0,0,0,0)', background:'rgba(255,255,255,.03)', duration:.2}}, F({b.L(toff)}));"
         f"tl.to('{', '.join('#' + p for p in paths)}', {{stroke:'rgba(255,255,255,.2)', duration:.35}}, F({b.L(toff + .05)}));"
         f"tl.to('#g22h0 path, #g22h1 path, #g22h2 path', {{stroke:'rgba(255,255,255,.25)', duration:.35}}, F({b.L(toff + .05)}));")
    b.lit('#g22ti', toff, 'dim')
    b.stamp('DIMATIIN', X + 70, Y + 200, toff + .04, rot=-8, size=58)
    # "mencegah pergerakan data": tanda larangan di tiap garis + blok
    tm = at('mencegah', t0)
    for k, (ya, yb) in enumerate(ys):
        mx, my = 1190, round((ya + yb) / 2)
        b.el(icon('ban', 34, 2.4), mx, my, cls='g22ban', t=tm + k * .1, a='POP', o={'from': .3, 'ease': 'back.out(2.4)'})
    sfx(b, tm, 'pop-tinggi.wav', -12)
    b.blok('mencegah pergerakan data', 980, 780, at('pergerakan', t0) - .3, size=46)
    b.srcpill('Update Mekari 26 Nov · dikutip Inilah.com', 1130, 866, toff + .3)
    b.ilus()
    b.auto_out = False          # blok + larangan masih penuh pas kilat putih
    b.flash_out()
    b.build()


# ═══════════════════════════ a23 · keputusan paling penting ═══════════════════════════
def a23():
    """Terus Mekari mengambil keputusan yang menurutnya paling penting. Mereka gak nyalain lagi server yang lama."""
    t0, t1 = T('a23-keputusan')
    f = Face('a23-keputusan', t0, t1)
    p2css(f)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    small(f, 'Mekari mengambil keputusan', 96, 318, at('mengambil', t0) - .1, size=40)
    f.blok('paling penting', 96, 376, at('paling penting', t0) - .08, size=48)
    f.stamp('GAK DINYALAIN LAGI', 100, 486, at('nggak nyalain', t0) - .02, rot=-6, size=34)
    # SERVER kiri, LAMA kanan kepala; diucap di 0,7 dtk terakhir → masuk dari "di", LAMA utuh, tanpa auto-out
    tsv = at('server yang lama', t0)
    f.giant('SERVER', 40, 70, tsv - .38, size=140, cls='chrome', w=735 - 40, align='right')
    f.giant('LAMA', 1205, 70, tsv + .1, size=140, cls='chrome', w=1880 - 1205, align='left', letters=False, sfx=False)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g24 · infrastruktur baru ═══════════════════════════
G24CSS = (
    '.g24bk{border-radius:30px;padding:30px 34px;background:linear-gradient(170deg,rgba(32,32,34,.94),rgba(14,14,15,.96));'
    'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
    '.g24bk .tile{width:96px;height:96px;border-radius:26px}'
    '.g24bk .n{font:700 40px/1.1 Unbounded;letter-spacing:-.03em;color:#fff;margin-top:22px}'
    '.g24bk .k{font:400 16px Mono;letter-spacing:.16em;color:#FF991C;margin-top:18px}'
    '.g24bk .p{font:400 26px/1.35 Inter;color:rgba(255,255,255,.8);margin-top:6px}'
    '.g24bk.old>*{opacity:.55}.g24bk.bad>*{opacity:1}'
    '.g24bk.on{border-color:rgba(255,170,70,.95);box-shadow:inset 0 1.5px 0 rgba(255,220,170,.45),0 0 0 1px rgba(255,153,28,.35),'
    '0 0 56px rgba(255,153,28,.4),0 40px 110px rgba(0,0,0,.75)}'
    '.g24bk.bad{border-color:rgba(255,90,78,.9);box-shadow:0 0 46px rgba(255,90,78,.35),0 40px 110px rgba(0,0,0,.75)}'
    '.g24dv{position:absolute;width:0;border-left:4px dashed rgba(255,255,255,.35);transform-origin:50% 0}'
)


def g24():
    """Mereka bangun infrastruktur baru yang terpisah total dari sistem yang kena."""
    t0, t1 = T('g24-infra')
    b = G('g24-infra', t0, t1)
    p2css(b)
    b.css.append(G24CSS)
    W, Y = 560, 96
    XL, XR, SH = 170, 1190, 210            # posisi akhir; awalnya dempet di tengah lalu didorong menjauh pas "terpisah total"
    old = (f'<span class="tile" id="g24ti0">{icon("server", 46, 1.9)}</span><div class="n">Sistem lama</div>'
           f'<div class="p">server yang lama</div>')
    new = (f'<span class="tile on">{icon("server", 46, 1.9)}</span><div class="n">Infrastruktur baru</div>'
           f'<div class="k">INFRASTRUKTUR =</div><div class="p">server &amp; jaringan tempat aplikasi jalan</div>')
    # pembungkus (geser x) terpisah dari kartu (IN3 ngereset x kartu ke 0)
    tb = at('bangun', t0)
    for wid, cid, xx, inner, tin, ry, cl in (('g24Lw', 'g24L', XL, old, at('Mereka', t0) - .1, 22, 'g24bk old'),
                                             ('g24Rw', 'g24R', XR, new, tb - .1, -22, 'g24bk')):
        b.body.append(f'<div class="abs p3" id="{wid}" style="left:{xx}px;top:{Y}px;width:{W}px">'
                      f'<div class="{cl} x" id="{cid}" style="position:relative">{inner}</div></div>')
        b.js(f"IN3('#{cid}', {b.L(tin)}, {{ry:{ry}, z:-260, y:30, d:.6}});")
        sfx(b, tin, 'kartu-mendarat.wav', -11)
    b.js(f"gsap.set('#g24Lw', {{x:{SH}}}); gsap.set('#g24Rw', {{x:{-SH}}});")
    b.lit('#g24R', at('baru', t0), 'on')
    b.pulse('#g24R', at('baru', t0), 1.04)
    tp = at('terpisah total', t0)
    b.js(f"tl.to('#g24Lw', {{x:0, duration:.55, ease:'power3.inOut'}}, F({b.L(tp - .08)}));"
         f"tl.to('#g24Rw', {{x:0, duration:.55, ease:'power3.inOut'}}, F({b.L(tp - .08)}));")
    sfx(b, tp - .08, 'whoosh-udara.wav', -8)
    b.el('', 960, Y - 6, None, 400, cls='g24dv', t=tp + .25, a='IN', o={'y': -20, 'blur': 6, 'd': .35})
    b.blok('terpisah total', 960 - 170, Y + 150, tp + .3, size=44)
    # bukti: surat CEO (plate asli) — kalimat "infrastruktur baru"
    ti = at('infrastruktur', t0)
    w = b.window('pl-ceo-infra', 330, 560, 1260, 320, ti - .15, light=True, view=(905, 440, 2.0), ry=-4, rx=4)
    w.mark(at('baru', t0) - .2, 'infrastruktur baru')
    b.srcpill('Surat CEO Mekari · 30 Nov 2026', 1200, 868, ti + .35)
    # "dari sistem yang kena" — di 0,6 dtk terakhir → tanpa auto-out
    tk = at('kena', t0)
    b.lit('#g24L', at('sistem yang kena', t0), 'bad')
    b.lit('#g24ti0', at('sistem yang kena', t0), 'bad')
    b.stamp('KENA', XL + 330, Y + 30, tk - .2, rot=-9, size=50)
    b.auto_out = False
    b.build()


# ═══════════════════════════ g25 · analogi rumah ═══════════════════════════
HOUSE_S = ('M20 190 L210 40 L400 190', 'M70 151 L70 360 M350 360 L350 151', 'M0 360 L420 360', 'M300 112 L300 66 L336 66 L336 140',
           'M180 360 L180 250 L244 250 L244 360', 'M100 215 h60 v52 h-60 Z M100 241 h60 M130 215 v52',
           'M260 215 h60 v52 h-60 Z M260 241 h60 M290 215 v52')
HOUSE_F = 'M20 190 L210 40 L400 190 L350 190 L350 360 L70 360 L70 190 Z'
HK = 460 / 420                       # skala SVG rumah (viewBox 420×380 → 460×416)


def house(hid, cls='', extra=''):
    paths = ''.join(f'<path class="s" d="{d}"/>' for d in HOUSE_S)
    return (f'<svg class="g25hs {cls}" id="{hid}s" width="460" height="416" viewBox="0 0 420 380">'
            f'<path class="f" id="{hid}f" d="{HOUSE_F}"/>{paths}</svg>{extra}')


G25CSS = (
    '.g25hw{position:absolute;width:460px;height:416px;transform-origin:50% 50%}'
    '.g25hs{position:absolute;left:0;top:0;overflow:visible}'
    '.g25hs path.s{fill:none;stroke:rgba(255,255,255,.9);stroke-width:5;stroke-linecap:round;stroke-linejoin:round}'
    '.g25hs path.f{fill:rgba(255,255,255,.05);stroke:none}'
    '.g25hs.nw path.s{stroke:#FF991C;filter:drop-shadow(0 0 9px rgba(255,153,28,.65))}.g25hs.nw path.f{fill:rgba(255,153,28,.08)}'
    '.g25q{font:700 104px/1 Unbounded;color:#fff;text-align:center;text-shadow:0 0 40px rgba(255,255,255,.3)}'
    '.g25lk{width:80px;height:80px;border-radius:22px}'
    '.g25bx{width:62px;height:62px;border-radius:18px}'
    '.g25gt{border-radius:26px;background:linear-gradient(170deg,#1f1f21,#111112);border:1.5px solid rgba(255,170,70,.8);'
    'box-shadow:0 0 40px rgba(255,153,28,.3),0 30px 80px rgba(0,0,0,.7);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}'
    '.g25gt .tile{position:static;width:70px;height:70px;border-radius:20px}'
    '.g25gt b{font:400 16px Mono;letter-spacing:.16em;color:#FF991C}'
    '.g25ok{border-radius:50%;display:flex;align-items:center;justify-content:center;background:#FF991C;color:#0A0A0A;'
    'box-shadow:0 0 26px rgba(255,153,28,.7)}'
    '.g25hd{position:absolute;width:0;height:0}.g25hd svg{position:absolute;left:-14px;top:-14px}'
    '#g25ret{stroke:#FF5A4E;stroke-width:4.5}'
)


def g25():
    """Gampangnya tuh begini, temen-temen. Bayangin rumah kamu itu kemasukan maling, dan kamu nggak tahu malingnya masih ngumpet di dalam
    atau udah pergi. Terus, kalau kamu cuma ganti gembok, dia bisa balik lagi kapan aja. Jadi, cara paling aman adalah pindah rumah baru,
    terus tiap barang dicek dulu sebelum dibawa masuk."""
    t0, t1 = T('g25-rumah')
    b = G('g25-rumah', t0, t1)
    p2css(b)
    b.css.append(G25CSS)
    b.streak(t0 + .04)
    b.ilus('ILUSTRASI · ANALOGI')
    HX, HY = 730, 250                     # kiri-atas rumah lama (pusat 960, 458); pintu di (962, 584)
    DX, DY = 962, 584
    # ── fase 1: rumah + maling ──
    tb = at('Gampangnya', t0)
    tbay = at('Bayangin', t0)
    hd1 = b.head('Bayangin rumah kamu [kemasukan maling]', tb, eyebrow='ANALOGI · GAMPANGNYA BEGINI', y=70, size=64,
                 t_title=tbay - .06, hl=at('kemasukan', t0))
    locks = (f'<span class="tile g25lk x" id="g25lk0" style="position:absolute;left:192px;top:290px">{icon("lock", 38, 2)}</span>'
             f'<span class="tile on g25lk x" id="g25lk1" style="position:absolute;left:192px;top:290px">{icon("lock", 38, 2)}</span>')
    b.body.append(f'<div class="g25hw x" id="g25H" style="left:{HX}px;top:{HY}px">{house("g25H", extra=locks)}</div>')
    th = at('begini', t0)
    b.js(f"DRAW('#g25Hs path.s', {b.L(th)}, 1.0); FADE('#g25Hf', {b.L(th + .7)}, .5);")
    sfx(b, th, 'garis-cahaya.wav', -12)
    tkm = at('kemasukan', t0)
    b.el(icon('eye', 50, 2), 1445, 345, 110, 110, cls='tile bad', t=tkm, a='POP', o={'from': .4, 'ease': 'back.out(2)'}, i='g25m0',
         style='border-radius:30px')
    b.js(f"tl.to('#g25m0', {{x:{DX - 1500}, y:{DY - 400}, scale:.4, autoAlpha:0, duration:.55, ease:'power2.in'}}, F({b.L(at('maling', t0) + .1)}));")
    sfx(b, at('maling', t0) + .1, 'whoosh-turun.wav', -12)
    tq = at('masih ngumpet', t0)
    b.el('?', 860, 356, 200, cls='g25q', t=tq - .05, a='POP', o={'from': .3, 'ease': 'back.out(2.4)'}, i='g25q')
    b.pulse('#g25q', at('dalam', t0), 1.12)
    tx1 = at('Terus', t0) - .1
    b.chip('masih ngumpet di dalam?', 150, 470, t=tq + .05, ic='eye', out=tx1)
    b.chip('atau udah pergi?', 1180, 470, t=at('atau', t0), out=tx1)
    b.out('#g25q', tx1)
    # ── fase 2: cuma ganti gembok → maling bisa balik ──
    b.js(f"POP('#g25lk0', {b.L(at('kalau', t0) - .05)}, {{from:.4, ease:'back.out(2)'}});")
    c3 = b.chip('cuma ganti gembok', 150, 470, t=at('cuma', t0) - .05, ic='lock')
    tg = at('gembok', t0)
    b.js(f"tl.to('#g25lk0', {{y:150, rotation:38, autoAlpha:0, duration:.45, ease:'power2.in'}}, F({b.L(at('ganti', t0))}));"
         f"POP('#g25lk1', {b.L(tg - .02)}, {{from:.3, ease:'back.out(2.4)'}});")
    sfx(b, tg - .02, 'tink-kaca.wav', -10)
    tdia = at('dia bisa', t0)
    b.el(icon('eye', 50, 2), 1445, 345, 110, 110, cls='tile bad', t=tdia - .05, a='POP', o={'from': .4, 'ease': 'back.out(2)'}, i='g25m1',
         style='border-radius:30px')
    b.wires.append('<path id="g25ret" class="x" d="M1440 440 C 1300 400 1160 560 1006 574"/>')
    tbl = at('balik', t0)
    b.js(f"DRAW('#g25ret', {b.L(tbl - .15)}, .5);")
    b.body.append('<div class="g25hd x" id="g25rh" style="left:1006px;top:574px;transform:rotate(175deg)"><svg width="28" height="28" '
                  'viewBox="0 0 28 28"><path d="M6 4 L22 14 L6 24" fill="none" stroke="#FF5A4E" stroke-width="4" stroke-linecap="round" '
                  'stroke-linejoin="round"/></svg></div>')
    b.js(f"FADE('#g25rh', {b.L(tbl + .3)}, .15);")
    sfx(b, tbl - .15, 'whoosh-udara.wav', -11)
    c4 = b.chip('bisa balik lagi kapan aja', 1215, 640, t=at('kapan', t0) - .25, ic='refresh', cls='bad')
    # ── fase 3: pindah rumah baru + pintu cek ──
    tj = at('Jadi', t0)
    tx2 = tj - .08
    b.out(f'#{hd1}', tx2)
    b.js(f"OUT('#g25m1, #g25ret, #g25rh, #g25lk1', {b.L(tx2)});")
    b.out(f'#{c3}, #{c4}', tx2)
    b.js(f"tl.to('#g25H', {{x:-520, scale:.78, autoAlpha:.42, duration:.7, ease:'power3.inOut'}}, F({b.L(tj + .1)}));")
    sfx(b, tj + .1, 'whoosh-udara.wav', -9)
    hd2 = b.head('Cara paling aman: [pindah rumah baru]', at('cara', t0) - .1, y=84, size=64, hl=at('pindah', t0))
    b.chip('sistem lama', 330, 628, t=at('paling', t0), ic='server', cls='sm')
    tpd = at('pindah', t0)
    b.body.append(f'<div class="g25hw x" id="g25N" style="left:1250px;top:{HY}px;transform:scale(.78)">{house("g25N", "nw")}</div>')
    tnw = at('adalah', t0) - .05          # mulai digambar sebelum "pindah" biar sisi kanan gak kosong lama; utuh pas "rumah baru"
    b.js(f"DRAW('#g25Ns path.s', {b.L(tnw)}, 1.0); FADE('#g25Nf', {b.L(tnw + .7)}, .4);")
    sfx(b, tnw, 'garis-cahaya.wav', -10)
    b.chip('infrastruktur baru', 1330, 628, t=at('baru', t0) - .1, ic='server', cls='on sm')
    # jalur barang: pintu lama (441, 572) → pintu cek (960) → pintu baru (1482, 572)
    PY = 572
    b.wire(f'M500 {PY} L1420 {PY}', at('terus tiap', t0), cls='dim dash', dur=.3)
    ttp = at('tiap', t0)
    boxes = []
    for k in range(3):
        tk = ttp - .02 + k * .45
        bid = f'g25b{k}'
        b.body.append(f'<span class="tile g25bx x" id="{bid}" style="position:absolute;left:{441 - 31}px;top:{PY - 31}px">{icon("box", 30, 2)}</span>')
        boxes.append((bid, tk))
    b.el(f'<span class="tile on">{icon("search", 32, 2.2)}</span><b>DICEK</b>', 885, 462, 150, 210, cls='g25gt', t=ttp - .2, a='POP',
         o={'from': .5, 'ease': 'back.out(1.8)'}, i='g25gt')
    b.el(icon('check', 26, 3), 936, 404, 48, 48, cls='g25ok', t=boxes[0][1] + .45, a='POP', o={'from': .3, 'ease': 'back.out(2.6)'}, i='g25ok')
    for bid, tk in boxes:
        b.js(f"tl.set('#{bid}', {{autoAlpha:0}}, 0);"
             f"tl.fromTo('#{bid}', {{autoAlpha:0, scale:.4}}, {{autoAlpha:1, scale:1, duration:.2, ease:'back.out(2)', immediateRender:false}}, F({b.L(tk)}));"
             f"tl.to('#{bid}', {{x:{960 - 441}, duration:.45, ease:'power1.in'}}, F({b.L(tk + .05)}));"
             f"tl.to('#{bid}', {{x:{1482 - 441}, duration:.5, ease:'power2.out'}}, F({b.L(tk + .62)}));"
             f"tl.to('#{bid}', {{scale:.3, autoAlpha:0, duration:.16, ease:'power2.in'}}, F({b.L(tk + 1.1)}));")
        b.lit(f'#{bid}', tk + .5, 'on')
        b.pulse('#g25ok', tk + .5, 1.25)
        sfx(b, tk + .5, 'tik-ui.wav', -13)
    b.chip('barang = data &amp; layanan', 772, 700, t=at('barang', t0) - .05, ic='box', cls='sm')
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a26 · aman tapi lambat ═══════════════════════════
def a26():
    """Cara ini aman, tapi memang lambat."""
    t0, t1 = T('a26-lambat')
    f = Face('a26-lambat', t0, t1)
    p2css(f)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    small(f, 'cara ini', 40, 236, at('Cara', t0) - .02, size=40, w=695, align='right')
    f.giant('AMAN', 40, 70, at('aman', t0) - .22, size=128, cls='chrome', w=695, align='right')
    small(f, 'tapi memang', 1205, 236, at('tapi', t0) - .05, size=40)
    # "lambat" diucap 0,4 dtk sebelum cut → kata utuh (tanpa huruf per huruf), masuk pas "memang"
    f.giant('LAMBAT', 1205, 70, at('lambat', t0) - .3, size=128, cls='goldtxt', w=1880 - 1205, align='left', letters=False)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g27 · lapor resmi ke BSSN ═══════════════════════════
def g27():
    """Jumat, tanggal 27, Mekari itu lapor resmi lewat email ke BSSN, yaitu Badan Siber dan Sandi Negara."""
    t0, t1 = T('g27-bssn')
    b = G('g27-bssn', t0, t1)
    p2css(b)
    tj = at('Jumat', t0)
    b.head('Mekari [lapor resmi] ke BSSN', tj, eyebrow='JUMAT · 27 NOVEMBER', y=44, size=60, t_title=at('Mekari', t0) - .15,
           hl=at('lapor resmi', t0))
    b.daytrack(tj - .1, '27', '26', x=260, y=760, w=1400)
    w = b.window('pl-antara', 330, 200, 1260, 505, at('Mekari', t0) + .1, light=True, view=(770, 316, 1.7), ry=-5, rx=4)
    w.mark(at('lapor', t0), 'BSSN telah menerima surat pemberitahuan dan pelaporan insiden keamanan siber')
    te = at('email', t0)
    w.focus(te - .4, 'yang disampaikan melalui email pada Jumat, 27 November 2026', z=2.3, d=.7)
    w.mark(te, 'yang disampaikan melalui email pada Jumat, 27 November 2026')
    b.srcpill('ANTARA · 29 Nov 2026', 1250, 680, at('Mekari', t0) + .5)
    # kamus di DEPAN jendela 3D: diangkat translateZ (posisi dikompensasi kayak srcpill) biar gak ketutup jendela
    kx, ky = _zfix(1060, 540)
    kamus(b, 'BSSN', '<b>Badan Siber dan Sandi Negara</b>', kx, ky, 600, at('yaitu', t0) - .1, i='g27km')
    b.css.append('#g27km{translate:0 0 90px;background:linear-gradient(170deg,#1e1e20,#0e0e0f)}')
    b.build()


# ═══════════════════════════ g28 · Senin 30: mulai dibuka lagi ═══════════════════════════
ORDER = ['talenta', 'qontak', 'jurnal', 'sign', 'flex']          # BENANG MERAH 4: urutan tetap


def g28():
    """Senin, tanggal 30, Talenta, Jurnal, Qontak, dan Sign mulai bisa dibuka lagi, tapi masih terbatas."""
    t0, t1 = T('g28-senin')
    b = G('g28-senin', t0, t1)
    p2css(b)
    b.streak(t0 + .04)
    ts = at('Senin', t0)
    b.el(esc('SENIN · 30 NOVEMBER'), 110, 104, cls='eyebrow', t=ts, a='IN', o={'y': 18}, style='padding-left:22px')
    b.daytrack(ts - .1, '30', '27', x=260, y=760, w=1400)
    CW, CY, X0, GAP = 205, 200, 110, 26
    CH = round(CW * CARD_R)
    xs = [X0 + k * (CW + GAP) for k in range(4)]
    for x in xs:
        b.el('', x, CY, CW, CH, cls='slt', t=at('30', t0) - .1, a='FADE', o=None)
    said = {'talenta': at('Talenta', t0), 'jurnal': at('Jurnal', t0), 'qontak': at('Kontak', t0), 'sign': at('Sain', t0)}
    ids = []
    for k, key in enumerate(ORDER[:4]):
        cid = f'g28c{k}'
        app_card(b, key, xs[k], CY, CW, t=said[key] - .12, i=cid)
        b.js(f"tl.set('#{cid} img', {{filter:'grayscale(1) brightness(.5)'}}, 0);")
        ids.append(cid)
    tb = at('bisa dibuka', t0)
    b.js(f"tl.to('{', '.join(f'#{c} img' for c in ids)}', {{filter:'grayscale(0) brightness(1)', duration:.45, stagger:.08, ease:'power2.out'}}, "
         f"F({b.L(tb - .1)}));")
    sfx(b, tb - .1, 'riser-kilau.wav', -12)
    b.chip('mulai bisa dibuka lagi', X0, 568, t=at('mulai', t0), ic='check', cls='on')
    tm = at('masih terbatas', t0)
    for k, x in enumerate(xs):
        pil(b, 'MASIH TERBATAS', x, CY + CH + 18, tm - .1 + k * .08, 'on', w=CW)  # 30 Nov: surat CEO bilang 'terbatas'; 'operasi terbatas' = label halaman status 3 Des
    sfx(b, tm - .1, 'pop-tinggi.wav', -12)
    # bukti: surat CEO 30 Nov
    w = b.window('pl-ceo-30', 1060, 170, 750, 470, at('mulai', t0) - .2, light=True, view=(928, 440, 2.85), ry=-6, rx=4)
    w.mark(at('dibuka', t0), 'Kami telah memasuki tahap pemulihan layanan secara bertahap')
    b.srcpill('Surat CEO Mekari · 30 Nov 2026', 1100, 662, at('mulai', t0) + .3)
    b.auto_out = False
    b.flash_out()
    b.build()


# ═══════════════════════════ a29 · lompat ke hari ini ═══════════════════════════
def a29():
    """Sekarang kita lompat ke hari ini."""
    t0, t1 = T('a29-hariini')
    f = Face('a29-hariini', t0, t1)
    p2css(f)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    small(f, 'sekarang kita lompat ke', 40, 236, at('Sekarang', t0) - .02, size=40, w=695, align='right')
    f.streak(at('lompat', t0), behind=True)
    th = at('hari ini', t0)
    f.giant('HARI', 40, 70, th - .26, size=140, cls='goldtxt', w=695, align='right')
    # "ini" diucap 0,2 dtk sebelum cut → kata utuh, masuk tepat sesudah HARI biar udah tajam sebelum cut
    f.giant('INI', 1205, 70, th - .1, size=140, cls='goldtxt', w=1880 - 1205, align='left', letters=False, sfx=False)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g30 · status 3 Desember ═══════════════════════════
def g30():
    """Per tanggal 3 Desember jam setengah 5 sore, status Talenta, Jurnal, Qontak, Sign sampai Flex masih operasinya terbatas.
    Klikpajak, aplikasi buat ngurus pajak, malah masih dalam tahap pemulihan."""
    t0, t1 = T('g30-status')
    b = G('g30-status', t0, t1)
    p2css(b)
    tp = at('Pertanggal', t0)
    b.el(esc('KAMIS · 3 DESEMBER'), 185, 104, cls='eyebrow', t=tp, a='IN', o={'y': 18}, style='padding-left:22px')
    tk3 = at('Klik pajak', t0)
    b.daytrack(tp - .1, '3', '30', x=260, y=760, w=1400, out=tk3 - .3)
    # fase 1: halaman status resmi, jam pembaruan
    ts = at('status', t0)
    w = b.window('pl-st-head', 360, 160, 1200, 560, tp + .05, light=True, view=(880, 300, 2.0), ry=-5, rx=4)
    tj = at('jam', t0)
    w.focus(tj - .1, '3 Desember 2026, 16.30 WIB', z=3.0, d=.7)
    w.mark(tj + .2, '3 Desember 2026, 16.30 WIB')
    w.out(ts - .12)
    sp1 = b.srcpill('mekari.com/announcement · 3 Des 2026, 16.30 WIB', 360, 728, at('Desember', t0), out=tk3 - .3)
    # fase 2: papan status 6 slot, urutan tetap (Talenta, Qontak, Jurnal, Sign, Flex, Klikpajak), nyala pas namanya disebut
    CW, CY, X0, GAP = 230, 190, 185, 34
    CH = round(CW * CARD_R)
    xs = [X0 + k * (CW + GAP) for k in range(6)]
    for x in xs:
        b.el('', x, CY, CW, CH, cls='slt', t=ts, a='FADE', o=None)
    said = {'talenta': at('talenta', t0), 'jurnal': at('jurnal', t0), 'qontak': at('kontak', t0), 'sign': at('sign', t0),
            'flex': at('flag', t0)}
    cids, pids = [], []
    for k, key in enumerate(ORDER):
        cid = f'g30c{k}'
        app_card(b, key, xs[k], CY, CW, t=said[key] - .14, i=cid)
        cids.append(cid)
    to_ = at('operasinya', t0)
    for k in range(5):
        pids.append(pil(b, 'OPERASI TERBATAS', xs[k], CY + CH + 18, to_ - .05 + k * .09, 'on', w=CW))
    sfx(b, to_ - .05, 'pop-tinggi.wav', -12)
    # fase 3: Klikpajak — masih dalam tahap pemulihan
    sel = ', '.join([f'#{c} img' for c in cids])
    b.js(f"tl.to('{sel}', {{filter:'grayscale(.7) brightness(.42)', duration:.4}}, F({b.L(tk3 - .15)}));"
         f"tl.to('{', '.join('#' + q for q in pids)}', {{opacity:.35, duration:.4}}, F({b.L(tk3 - .15)}));")
    b.apptile('Klikpajak', xs[5], CY, tk3 - .05, size=CW, ic='file', i='g30kp')
    b.css.append(f'#g30kp{{min-height:{CH}px!important;height:{CH}px}}')
    kx, ky = _zfix(1090, 556)
    kamus(b, 'KLIKPAJAK', '<b>aplikasi buat ngurus pajak</b>', kx, ky, 640, at('aplikasi', t0) - .12, i='g30km')
    b.css.append('#g30km{translate:0 0 90px;background:linear-gradient(170deg,#1e1e20,#0e0e0f)}')
    tm = at('masih dalam', t0)
    w2 = b.window('pl-st-klikpajak', 185, 556, 840, 320, at('ngurus', t0) - .1, light=True, view=(960, 430, 3.0), ry=5, rx=4)
    w2.mark(tm, 'Mekari Klikpajak kembali dalam proses pemulihan')
    pil(b, 'MASIH DIPULIHKAN', xs[5], CY + CH + 18, tm, 'bad', w=CW)
    b.lit('#g30kp', tm, 'bad')
    b.pulse('#g30kp', tm, 1.05)
    sfx(b, tm, 'tik-ganda.wav', -11)
    b.srcpill('mekari.com/announcement · 3 Des 2026', 1100, 760, at('ngurus', t0) + .3)
    b.auto_out = False
    b.build()


# ═══════════════════════════ g31 · Qontak ═══════════════════════════
def g31():
    """Kalau kamu pakai Qontak, fitur utamanya udah bisa dipakai lagi, yaitu chat pelanggan, chatbot, dan broadcast.
    Tapi, sebagian fitur lain itu masih dipulihkan."""
    t0, t1 = T('g31-qontak')
    b = G('g31-qontak', t0, t1)
    p2css(b)
    b.streak(t0 + .04)
    tka = at('Kalau', t0)
    b.el(esc('KALAU KAMU PAKAI'), 120, 104, cls='eyebrow', t=tka, a='IN', o={'y': 18}, style='padding-left:22px')
    app_card(b, 'qontak', 120, 170, 250, t=at('kontak', t0) - .2, i='g31c')
    w = b.window('pl-st-qontak', 440, 150, 1360, 460, at('fitur', t0) - .15, light=True, view=(965, 455, 2.4), ry=-5, rx=4)
    w.mark(at('udah', t0), 'Mekari Qontak sudah dapat digunakan kembali secara bertahap')
    b.srcpill('mekari.com/announcement · 3 Des 2026', 1180, 768, at('udah', t0) + .2)
    # chat pelanggan → frasa "komunikasi pelanggan" di plate (stabilo manual, koordinat CSS plate)
    tc = at('chat pelanggan', t0)
    mid = b.nid('m')
    w.ann.append(f'<div id="{mid}" class="mk mul" style="left:691px;top:453px;width:173px;height:22px"></div>')
    b.js(f"MARK('#{mid}', {b.L(tc)}, .4);")
    w.mark(at('chatbot', t0) - .05, 'Chatbot & AI Agent, CRM, dan broadcast', d=.8)
    CY1 = 650
    b.chip('Chat pelanggan', 440, CY1, t=tc - .05, ic='check', cls='on')
    b.chip('Chatbot', 790, CY1, t=at('chatbot', t0) - .05, ic='check', cls='on')
    b.chip('Broadcast', 1040, CY1, t=at('broadcast', t0) - .1, ic='check', cls='on')
    tsb = at('sebagian', t0)
    b.chip('Fitur lain · masih dipulihkan', 440, CY1 + 100, t=tsb - .1, ic='refresh', cls='bad')
    w.mark(tsb, 'sementara beberapa fitur masih dalam proses pemulihan##2')
    b.auto_out = False
    b.flash_out()
    b.build()


ALL = [a20, g21, g22, a23, g24, g25, a26, g27, g28, a29, g30, g31]
