#!/usr/bin/env python3
"""Agen 1 · 4 DES VID 1 YT (insiden siber Mekari) · 37,2–124,8 dtk:
a07-serangan, g08-status, g10-email, a11-tgl25, g12-jadwal, a13-biasa, g15-keluhan, g16-surat, g17-pihak3, a18-ig, g19-lima.

Pola ikut beats_p0 (koordinator). Semua at() pakai after=t0. CSS baru berprefix id beat."""
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T
import gaya  # noqa: F401  (pasang komponen gaya ke Beat)
from beats_p0 import split_giant, kamus, app_card, css

APP_W = 231 / 271          # rasio kartu produk asli (lebar/tinggi)


def small(b, text, x, y, t, size=40, w=None, align='left', behind=None, out=None, i=None, color=None):
    """Kata penghubung kecil Inter 700 (kelas .gsm). behind=None → di beat A ikut lapis belakang (Lm)."""
    behind = (b.mode == 'A') if behind is None else behind
    st = f'font-size:{size}px;' + (f'width:{w}px;text-align:{align};' if w else '') + (f'color:{color};' if color else '')
    return b.el(esc(text), x, y, cls='gsm' + (' Lm' if behind else ''), t=t, a='IN', o={'y': 16, 'blur': 10, 'd': .32},
                style=st, out=out, i=i)


# ═══════════════════════════ a07 · bukan perawatan biasa → serangan siber ═══════════════════════════
def a07():
    """Ternyata, tulisan maintenance tadi bukan perawatan sistem biasa. Itu adalah awal dari serangan cyber."""
    t0, t1 = T('a07-serangan')
    f = Face('a07-serangan', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    tout = at('Itu adalah', t0) - .14
    # fase 1: BUKAN (kiri kepala) … BIASA (kanan kepala); kepala nutup celah di antaranya (x 745–1196 di y 150–320)
    f.giant('BUKAN', 40, 150, at('bukan', t0) - .06, size=168, cls='chrome', w=695, align='right', out=tout,
            small='ternyata, maintenance tadi', small_t=at('Ternyata', t0), small_size=42)
    f.giant('BIASA', 1205, 150, at('biasa', t0) - .08, size=168, cls='chrome', w=675, align='left', out=tout,
            small='perawatan sistem', small_t=at('perawatan', t0), small_size=42)
    # fase 2: satu frasa panjang → DI ATAS kepala (kaki huruf cuma nyentuh rambut). Kata kunci di ujung beat:
    # utuh (letters=False) mulai dari 'dari', tanpa auto-out → potong keras pas kata masih penuh.
    small(f, 'itu awal dari', 40, 160, at('Itu adalah', t0), size=44, w=695, align='right')
    f.giant('SERANGAN SIBER', 60, -6, at('dari', t0) - .06, size=122, cls='goldtxt', w=1800, align='center', letters=False)
    f.glitch(at('serangan', t0) - .02)
    f.silhouette(at('cyber', t0) - .3)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g08 · status 3 Des: belum ada yang normal ═══════════════════════════
G08CSS = '#g08x{z-index:9;height:11px;border-radius:6px}'


def g08():
    """Dan sampai tanggal 3 Desember sore ini, belum ada satu layanan Mekari yang statusnya kembali normal."""
    t0, t1 = T('g08-status')
    b = G('g08-status', t0, t1)
    b.css.append(G08CSS)
    # plate halaman status asli (terang → light=True biar stabilo multiply kayak stabilo beneran)
    w = b.window('pl-st-head', 90, 150, 880, 600, t0 + .06, view=(960, 330, 1.5), light=True)
    w.focus(at('3 Desember', t0) - .2, '3 Desember 2026, 16.30 WIB', z=3.4, d=.75)
    w.mark(at('Desember', t0), '3 Desember 2026, 16.30 WIB')
    w.focus(at('Belum ada', t0) + .12, 'Pemulihan sedang berlangsung', z=3.4, d=.6)
    w.mark(at('satu', t0) + .15, 'Pemulihan sedang berlangsung')
    b.srcpill('mekari.com/announcement · 3 Des 2026, 16.30 WIB', 100, 785, t0 + .5)
    # kolom kanan: kalimat ucapan, kata NORMAL raksasa lalu dicoret merah
    b.el('<span style="font:400 18px Mono;letter-spacing:.16em;color:#FF991C">STATUS PER 3 DES · SORE</span>', 1016, 214, t=at('sore', t0) - .1,
         a='IN', o={'y': 14, 'blur': 8, 'd': .3})
    b.blok('belum ada satu layanan Mekari', 1008, 280, at('Belum ada', t0) - .05, size=38)
    small(b, 'yang statusnya kembali', 1016, 380, at('statusnya', t0) - .1, size=46)
    tn = at('kembali normal', t0)
    b.giant('NORMAL', 1010, 462, tn - .12, size=140, cls='chrome', letters=True)
    b.strike(1000, 524, 790, at('normal', t0) - .18, i='g08x')
    sfx(b, at('normal', t0) - .18, 'tik-ganda.wav', -10)
    b.auto_out = False          # NORMAL dicoret pas di ujung beat → tahan sampai kilat
    b.flash_out()
    b.build()


# ═══════════════════════════ g10 · email 24 Nov (ILUSTRASI) ═══════════════════════════
G10CSS = (
    '.g10-card{border-radius:32px;background:linear-gradient(170deg,rgba(32,32,34,.94),rgba(14,14,15,.95));border:1.5px solid rgba(255,255,255,.13);'
    'box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
    '.g10-card>.g10-hd{display:flex;align-items:center;gap:18px;height:96px;padding:0 30px;border-bottom:1.5px solid rgba(255,255,255,.08);'
    'background:rgba(255,255,255,.035);border-radius:32px 32px 0 0}'
    '.g10-hd>.tile{position:static;width:60px;height:60px;border-radius:18px}'
    '.g10-t{font:700 32px Inter;color:#fff;white-space:nowrap}.g10-g{font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-top:4px}'
    '.g10-ln{position:absolute;left:30px;right:30px;height:1.5px;background:rgba(255,255,255,.08)}'
    '.g10-k{font:400 18px Mono;letter-spacing:.18em;color:rgba(255,255,255,.5);white-space:nowrap}'
    '.g10-v{font:700 42px Inter;color:#fff;white-space:nowrap;letter-spacing:-.01em}'
    '.g10-v2{font:700 38px Inter;color:rgba(255,255,255,.9);white-space:nowrap}'
    '.g10-arr{position:absolute;overflow:visible}.g10-arr path{fill:none;stroke:#FF991C;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}'
    '.g10-clk{position:absolute;overflow:visible}.g10-clk circle{fill:rgba(255,153,28,.12);stroke:#FF991C;stroke-width:4}'
    '.g10-clk line{stroke:#fff;stroke-linecap:round}'
)


def g10():
    """Hari itu, Mekari mengirim email ke pengguna Talenta dan Flex. Isinya pemeliharaan darurat di fitur pencairan gaji,
    mulai malam itu sampai jam 9 pagi besok harinya."""
    t0, t1 = T('g10-email')
    b = G('g10-email', t0, t1)
    css(b)
    b.css.append(G10CSS)
    b.daytrack(t0 + .06, '24', '24', x=260, y=770, w=1400)
    X, Y, W, H = 330, 40, 1260, 620
    b.el(f'<div class="g10-hd"><span class="tile on">{icon("mail", 32, 2)}</span><div><div class="g10-t">Email dari Mekari</div>'
         f'<div class="g10-g">24 NOV · KOTAK MASUK PENGGUNA</div></div></div>'
         f'<div class="g10-ln" style="top:270px"></div><div class="g10-ln" style="top:450px"></div>',
         X, Y, W, H, cls='g10-card', t=at('Mekari', t0) - .12, a='IN3', o={'ry': -22, 'rx': 10, 'z': -320, 'y': 50, 'd': .7}, i='g10c')
    sfx(b, at('Mekari', t0) - .12, 'kartu-mendarat.wav', -10)
    b.pulse('#g10c .tile', at('email', t0))
    kx, vx = X + 40, X + 230

    def key(text, y, t):
        b.el(text, kx, y, cls='g10-k', t=t, a='IN', o={'y': 10, 'blur': 6, 'd': .28})

    # baris 1: KEPADA pengguna Talenta & Flex (+ kartu produk asli kecil)
    tp = at('pengguna', t0)
    key('KEPADA', Y + 168, tp - .1)
    b.el('<span id="g10p1">Pengguna</span><span id="g10p2">Talenta</span><span id="g10p3">&amp; Flex</span>', vx, Y + 152, cls='g10-v',
         style='display:flex;gap:16px')
    for k, tt in enumerate((tp - .05, at('talenta', t0) - .08, at('flag', t0) - .1)):
        b.js(f"IN('#g10p{k + 1}', {b.L(tt)}, {{y:16, blur:10, d:.3}});")
    app_card(b, 'talenta', 1226, Y + 112, 124, t=at('talenta', t0) - .05, o={'ry': -24, 'z': -200, 'y': 30, 'd': .5})
    app_card(b, 'flex', 1372, Y + 112, 124, t=at('flag', t0) - .05, o={'ry': -24, 'z': -200, 'y': 30, 'd': .5})
    # baris 2: SUBJEK pemeliharaan darurat · fitur pencairan gaji
    ti = at('Isinya', t0)
    key('SUBJEK', Y + 318, ti - .05)
    b.blok('Pemeliharaan darurat', vx - 6, Y + 296, at('pemeliharaan', t0) - .06, size=44)
    b.el(f'<span style="color:#FF991C;margin-right:14px">{icon("coin", 34, 2.2)}</span>di fitur pencairan gaji', vx, Y + 372, cls='g10-v2',
         t=at('fitur', t0) - .08, a='IN', o={'y': 16, 'blur': 10, 'd': .3}, style='display:flex;align-items:center')
    # baris 3: WAKTU mulai malam ini → besok jam 09.00 pagi (+ jam analog)
    tm = at('Mulai malam', t0)
    key('WAKTU', Y + 522, tm - .1)
    b.chip('mulai malam itu', vx - 4, Y + 492, t=tm - .05, ic='clock')
    b.body.append(f'<svg class="g10-arr x" id="g10ar" viewBox="0 0 120 40" style="left:{vx + 330}px;top:{Y + 510}px;width:120px;height:40px">'
                  '<path id="g10a1" d="M6 20 H108"/><path id="g10a2" d="M94 8 L110 20 L94 32"/></svg>')
    ts = at('sampai jam', t0)
    b.js(f"DRAW('#g10a1', {b.L(ts - .05)}, .35); DRAW('#g10a2', {b.L(ts + .25)}, .15);")
    tj = at('jam 9', t0)
    b.chip('besok, jam 09.00 pagi', vx + 468, Y + 492, t=tj - .05, ic='calendar', cls='on')
    cx, cy = 1508, Y + 530
    b.body.append(f'<svg class="g10-clk x" id="g10k" viewBox="-50 -50 100 100" style="left:{cx - 46}px;top:{cy - 46}px;width:92px;height:92px">'
                  '<circle r="44"/><line id="g10h" x1="0" y1="0" x2="0" y2="-22" stroke-width="6"/>'
                  '<line id="g10m" x1="0" y1="0" x2="0" y2="-34" stroke-width="4"/></svg>')
    b.js(f"POP('#g10k', {b.L(tj - .05)}, {{from:.4}});"
         f"gsap.set('#g10h', {{rotation:-90, svgOrigin:'0 0'}}); gsap.set('#g10m', {{rotation:0, svgOrigin:'0 0'}});"
         f"tl.fromTo('#g10m', {{rotation:-720}}, {{rotation:0, svgOrigin:'0 0', duration:.9, ease:'power3.out', immediateRender:false}}, F({b.L(tj)}));"
         f"tl.fromTo('#g10h', {{rotation:-150}}, {{rotation:-90, svgOrigin:'0 0', duration:.9, ease:'power3.out', immediateRender:false}}, F({b.L(tj)}));")
    sfx(b, tj, 'tik-ganda.wav', -13)
    b.srcpill('Inilah.com · 26 Nov 2026', 1250, 678, at('pemeliharaan', t0) + .2)
    b.ilus('ILUSTRASI')
    b.flash_out()
    b.build()


# ═══════════════════════════ a11 · besoknya tanggal 25 = tanggal gajian ═══════════════════════════
def a11():
    """Tapi masalahnya kemudian muncul. Besoknya tanggal 25, dan itu adalah tanggal gajian buat banyak perusahaan."""
    t0, t1 = T('a11-tgl25')
    f = Face('a11-tgl25', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    f.blok('tapi masalahnya muncul', 96, 430, at('masalahnya', t0) - .08, size=40, out=at('Besoknya', t0) - .2)
    # angka raksasa kiri kepala (rata kanan, berakhir x 735; kepala mulai ±740)
    f.giant('25', 40, 84, at('25', t0) - .14, size=290, cls='goldtxt', w=695, align='right',
            small='besoknya tanggal', small_t=at('Besoknya', t0), small_size=46)
    # kanan kepala (lapis depan, di atas rak yang udah diredupin): tanggal gajian
    f.blok('tanggal gajian', 1236, 196, at('tanggal gajian', t0) - .08, size=46)
    small(f, 'buat banyak perusahaan', 1244, 282, at('buat banyak', t0) - .08, size=36, behind=False)
    f.build()


# ═══════════════════════════ g12 · jadwal cair jatuh di jam pemeliharaan (ILUSTRASI · DATA CONTOH) ═══════════════════════════
G12CSS = (
    '.g12-ax{position:absolute;height:4px;border-radius:2px;background:rgba(255,255,255,.22)}'
    '.g12-tk{position:absolute;transform:translateX(-50%);font:400 19px Mono;letter-spacing:.1em;color:rgba(255,255,255,.55);white-space:nowrap}'
    '.g12-tk.am{color:#FF991C;font-weight:700}.g12-tk>i{display:block;width:2px;height:16px;margin:8px auto 0;background:rgba(255,255,255,.3)}'
    '.g12-tk.am>i{background:#FF991C;height:500px;opacity:.55}'
    '.g12-band{border-radius:18px;border:2px dashed rgba(255,255,255,.28);'
    'background:repeating-linear-gradient(135deg,rgba(255,255,255,.07) 0 14px,rgba(255,255,255,.025) 14px 28px);transform-origin:0 50%}'
    '.g12-band>b{position:absolute;left:22px;top:16px;font:700 20px Mono;letter-spacing:.16em;color:#fff;white-space:nowrap}'
    '.g12-rw{display:flex;flex-direction:column;justify-content:center;height:84px;padding:0 24px;border-radius:20px;'
    'background:linear-gradient(170deg,rgba(32,32,34,.92),rgba(14,14,15,.94));border:1.5px solid rgba(255,255,255,.13)}'
    '.g12-rw>b{font:700 34px Inter;color:#fff;white-space:nowrap}.g12-rw>s{text-decoration:none;font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5)}'
    '.g12-ln{position:absolute;height:2px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.18) 0 8px,transparent 8px 16px)}'
    '.g12-mk{display:flex;align-items:center;justify-content:center;gap:10px;width:170px;height:62px;border-radius:999px;'
    'background:#161616;border:2px solid rgba(255,255,255,.3);font:700 26px Inter;color:#fff;white-space:nowrap;box-shadow:0 14px 34px rgba(0,0,0,.5)}'
    '.g12-mk>.g12-bad{position:absolute;inset:-2px;border-radius:999px;background:#3a0f0c;border:2px solid #FF5A4E;color:#FF8A80;'
    'display:flex;align-items:center;justify-content:center;gap:8px;opacity:0}'
    '.g12-re{position:absolute;width:52px;height:52px;border-radius:50%;background:#FF991C;color:#0A0A0A;display:flex;align-items:center;'
    'justify-content:center;box-shadow:0 0 26px rgba(255,153,28,.6)}'
)


def g12():
    """Gaji yang jadwal cairnya jatuh di jam pemeliharaan bisa berstatus gagal. Mekari bilang gaji yang gagal bakal diproses ulang otomatis."""
    t0, t1 = T('g12-jadwal')
    b = G('g12-jadwal', t0, t1)
    b.css.append(G12CSS)
    # sumbu jam: kiri = "malam 24 Nov" (dipadatkan), lalu per jam 200 px dari 06.00
    X0, X1, AY = 620, 1780, 250
    hx = {'07.00': 960, '08.00': 1160, '09.00': 1360, '10.00': 1560, '11.00': 1760}
    ta = t0 + .12
    b.el('', X0, AY, X1 - X0, cls='g12-ax', t=ta, a='FADE', o=None, i='g12ax')
    b.el('MALAM 24 NOV  ≈', X0, AY - 46, cls='g12-tk', t=ta + .1, a='FADE', style='transform:none')
    # jendela jam pemeliharaan (malam → 09.00): dipasang duluan biar di BELAKANG baris & penanda
    b.el('<b>JAM PEMELIHARAAN</b>', X0, AY + 36, hx['09.00'] - X0, 460, cls='g12-band', t=None, i='g12bd')
    for k, (lab, x) in enumerate(hx.items()):
        b.el(f'{lab}<i></i>', x, AY - 46, cls='g12-tk' + (' am' if lab == '09.00' else ''), t=ta + .15 + k * .05, a='FADE')
    b.el('<span style="font:400 18px Mono;letter-spacing:.16em;color:#FF991C">JADWAL CAIR GAJI · 25 NOV</span>', 160, 236, t=ta, a='IN',
         o={'y': 12, 'blur': 8, 'd': .3})
    # 3 baris perusahaan contoh
    rows = [('PT A', '07.00', True), ('PT B', '08.30', True), ('PT C', '10.00', False)]
    tj = at('jadwal', t0)
    for k, (nm, jam, kena) in enumerate(rows):
        y = 360 + k * 130
        tt = tj - .05 + k * .16
        b.el(f'<b>{nm}</b><s>DATA CONTOH</s>', 160, y, 400, cls='g12-rw', t=tt, a='IN', o={'x': -30, 'y': 0, 'blur': 10, 'd': .36})
        b.el('', X0, y + 41, X1 - X0, cls='g12-ln', t=tt + .1, a='FADE')
        hh, mm = int(jam[:2]), int(jam[3:])
        mx = round(760 + (hh - 6 + mm / 60) * 200)
        b.el(f'<span>{icon("coin", 26, 2.2)}</span>{jam}<span class="g12-bad">{icon("x", 24, 2.8)}GAGAL</span>', mx - 85, y + 11,
             cls='g12-mk', t=tt + .12, a='POP', o={'from': .5}, i=f'g12m{k}', style='position:absolute')
    # jendela jam pemeliharaan (malam → 09.00)
    tp = at('jam pemeliharaan', t0)
    b.js(f"tl.set('#g12bd', {{autoAlpha:0, scaleX:0}}, 0); tl.to('#g12bd', {{autoAlpha:1, scaleX:1, duration:.55, ease:'power3.out'}}, F({b.L(tp - .1)}));")
    sfx(b, tp - .1, 'whoosh-udara.wav', -9)
    # yang jatuh di jendela → GAGAL (merah) pas "berstatus gagal"
    tg = at('gagal', t0) - .1
    for k in (0, 1):
        b.js(f"tl.to('#g12m{k} .g12-bad', {{opacity:1, duration:.12}}, F({b.L(tg + k * .12)}));"
             f"tl.fromTo('#g12m{k}', {{x:-10}}, {{x:0, duration:.34, ease:'elastic.out(1,0.3)', immediateRender:false}}, F({b.L(tg + k * .12)}));")
    b.js(f"tl.to('#g12bd', {{borderColor:'rgba(255,90,78,.75)', duration:.15}}, F({b.L(tg)}));")
    sfx(b, tg, 'tik-ganda.wav', -9)
    # kata Mekari: gaji yang gagal bakal diproses ulang otomatis
    tm = at('Makari bilang', t0)
    small(b, 'Kata Mekari, gaji yang gagal bakal', 160, 806, tm - .05, size=40)
    tr = at('diproses ulang', t0)
    b.chip('diproses ulang otomatis', 880, 792, t=tr - .08, ic='refresh', cls='on', i='g12ch')
    for k in (0, 1):
        y = 360 + k * 130
        hh, mm = int(rows[k][1][:2]), int(rows[k][1][3:])
        mx = round(760 + (hh - 6 + mm / 60) * 200)
        b.el(icon('refresh', 28, 2.4), mx + 96, y + 16, cls='g12-re', t=tr + .05 + k * .1, a='POP', o={'from': .3}, i=f'g12r{k}')
    b.js(f"tl.fromTo('#g12r0 svg, #g12r1 svg, #g12ch .ci svg', {{rotation:0}}, {{rotation:720, duration:1.6, ease:'power2.inOut', immediateRender:false}}, F({b.L(tr + .1)}));")
    b.ilus('ILUSTRASI · DATA CONTOH')
    b.flash_out()
    b.build()


# ═══════════════════════════ a13 · dikira gangguan teknis biasa ═══════════════════════════
def pil(b, top, text, x, y, t, ic='users', out=None, i=None):
    """Pil kaca K01 tanpa nama akun: baris kecil abu + kalimat tebal (lapis depan)."""
    i = i or b.nid('pl')
    b.el(f'<div class="cmav">{icon(ic, 26, 2)}</div><div class="cmtx"><div class="cmn">{esc(top)}</div><div class="cmb">{esc(text)}</div></div>',
         x, y, cls='cmt', t=None, i=i)
    b.js(f"CMT('#{i}', {b.L(t)});")
    sfx(b, t, 'tik-ui.wav', -13)
    if out is not None:
        b.js(f"OUT('#{i}', {b.L(out)});")
    return i


def a13():
    """Jadi waktu itu banyak orang yang mikir, ini cuma gangguan teknis biasa."""
    t0, t1 = T('a13-biasa')
    f = Face('a13-biasa', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    pil(f, 'waktu itu', 'banyak orang yang mikir…', 60, 330, at('waktu itu', t0) - .05)
    # kata kunci 'biasa' diucap 0,34 dtk sebelum beat habis → utuh, mulai dari 'teknis', tanpa auto-out
    f.giant('BIASA', 1215, 112, at('teknis', t0) - .06, size=168, cls='chrome', w=665, align='left', letters=False,
            small='ini cuma gangguan teknis', small_t=at('Ini cuma', t0) - .05, small_size=42)
    f.auto_out = False
    f.build()


# ═══════════════════════════ g15 · keluhan rame, karyawan → HR → Mekari (ILUSTRASI) ═══════════════════════════
G15CSS = (
    '.g15-bub{padding:18px 26px;border-radius:26px 26px 26px 8px;background:rgba(255,255,255,.94);color:#0A0A0A;font:700 30px/1.25 Inter;'
    'white-space:nowrap;box-shadow:0 20px 50px rgba(0,0,0,.55)}'
    '.g15-bub>s{display:block;text-decoration:none;font:400 15px Mono;letter-spacing:.14em;color:rgba(10,10,10,.5);margin-bottom:4px}'
    '.g15-arr{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;z-index:4}'
    '.g15-arr path{fill:none;stroke:#FF991C;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 10px rgba(255,153,28,.55))}'
    '.g15-lb{font:400 18px Mono;letter-spacing:.16em;color:#FF991C;white-space:nowrap;text-align:center}'
)


def g15():
    """Keluhan mulai rame di X dan Threads. Karyawan nanya gajinya ke HR, terus HR nanya ke Mekari."""
    t0, t1 = T('g15-keluhan')
    b = G('g15-keluhan', t0, t1)
    css(b)
    b.css.append(G15CSS)
    tk = at('Keluhan', t0)
    tc = at('Karyawan', t0)
    tout = tc - .2
    # fase 1: komentar jatuh beruntun (nama akun disamarkan)
    b.blok('keluhan mulai rame', 160, 70, tk - .06, size=44, out=tout)
    b.chip('di X', 640, 62, t=at('X', t0) - .08, ic='chat', cls='sm', out=tout)
    b.chip('Threads', 800, 62, t=at('T', t0) - .08, ic='chat', cls='sm', out=tout)
    cm = [('Pengguna X', 'Gaji belum masuk, aplikasinya maintenance terus', 160, 200),
          ('Pengguna Threads', 'HR kantor juga belum dapat kabar', 820, 330),
          ('Pengguna X', 'Udah tanggal 25, gaji kok belum cair?', 260, 470),
          ('Pengguna Threads', 'Aplikasinya masih maintenance dari semalam', 760, 610)]
    for k, (nm, tx, x, y) in enumerate(cm):
        b.comment(nm, tx, x, y, tk + k * .3, ic='user', out=tout + k * .03)
    # fase 2: rantai pertanyaan Karyawan → HR → Mekari
    S, Y = 210, 470
    xs = [250, 855, 1460]
    for k, x in enumerate(xs[1:]):
        b.el('', x, Y, S, S, cls='slt', t=tc + .1 + k * .08, a='IN', o={'y': 16, 'blur': 8, 'd': .3})
    b.apptile('Karyawan', xs[0], Y, tc - .05, size=S, ic='users', sub='gaji belum masuk')
    b.apptile('HR', xs[1], Y, at('HR', t0) - .12, size=S, ic='user', sub='admin HR')
    b.apptile('Mekari', xs[2], Y, at('Mekari', t0) - .2, size=S, ic='app', sub='penyedia aplikasi', cls='on')
    b.body.append('<svg class="g15-arr x" viewBox="0 0 1920 1080">'
                  f'<path id="g15a1" d="M{xs[0] + S + 20} {Y + S / 2} H{xs[1] - 24}"/><path id="g15h1" d="M{xs[1] - 42} {Y + S / 2 - 16} L{xs[1] - 24} {Y + S / 2} L{xs[1] - 42} {Y + S / 2 + 16}"/>'
                  f'<path id="g15a2" d="M{xs[1] + S + 20} {Y + S / 2} H{xs[2] - 24}"/><path id="g15h2" d="M{xs[2] - 42} {Y + S / 2 - 16} L{xs[2] - 24} {Y + S / 2} L{xs[2] - 42} {Y + S / 2 + 16}"/>'
                  '</svg>')
    tn1, tn2 = at('nanya', t0), at('HR nanya', t0) + .3
    b.js(f"DRAW('#g15a1', {b.L(tn1)}, .5); DRAW('#g15h1', {b.L(tn1 + .45)}, .15);"
         f"DRAW('#g15a2', {b.L(tn2)}, .45); DRAW('#g15h2', {b.L(tn2 + .4)}, .15);")
    b.el('NANYA GAJINYA', xs[0] + S + 20, Y + S / 2 + 22, xs[1] - xs[0] - S - 44, cls='g15-lb', t=tn1 + .2, a='FADE')
    b.el('NANYA KE MEKARI', xs[1] + S + 20, Y + S / 2 + 22, xs[2] - xs[1] - S - 44, cls='g15-lb', t=tn2 + .2, a='FADE')
    sfx(b, tn1, 'whoosh-udara.wav', -12)
    b.el('<s>KARYAWAN</s>Gaji saya kok belum masuk?', 150, 300, cls='g15-bub', t=tn1 + .05, a='IN', o={'y': 24, 's': .9, 'blur': 8, 'd': .34})
    sfx(b, tn1 + .05, 'pop-tinggi.wav', -14)
    b.el('<s>ADMIN HR</s>Kapan gajinya bisa cair?', 760, 300, cls='g15-bub', t=tn2 + .05, a='IN', o={'y': 24, 's': .9, 'blur': 8, 'd': .34})
    sfx(b, tn2 + .05, 'pop-tinggi.wav', -14)
    b.ilus('ILUSTRASI')
    b.auto_out = False          # ubin Mekari muncul di 0,4 dtk terakhir → tahan sampai potong ke g16
    b.build()


# ═══════════════════════════ g16 · surat CEO Rabu siang ═══════════════════════════
G16CSS = (
    '.g16-card{border-radius:32px;background:linear-gradient(170deg,rgba(32,32,34,.94),rgba(14,14,15,.95));border:1.5px solid rgba(255,255,255,.13);'
    'box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
    '.g16-card>.g16-hd{display:flex;align-items:center;gap:18px;height:100px;padding:0 32px;border-bottom:1.5px solid rgba(255,255,255,.08);'
    'background:rgba(255,255,255,.035);border-radius:32px 32px 0 0}'
    '.g16-hd>.tile{position:static;width:62px;height:62px;border-radius:18px}'
    '.g16-t{font:700 34px Inter;color:#fff;white-space:nowrap}.g16-g{font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-top:4px}'
    '.g16-k{font:400 18px Mono;letter-spacing:.18em;color:rgba(255,255,255,.5);white-space:nowrap}.g16-k.am{color:#FF991C}'
    '.g16-v{font:700 34px Inter;color:#fff;white-space:nowrap}'
    '.g16-tx{font:700 46px/1.42 Inter;color:#fff;letter-spacing:-.012em}'
    '.g16-tx>span{display:inline}'
    '.g16-gr{border-radius:26px;background:linear-gradient(170deg,rgba(30,30,32,.9),rgba(14,14,15,.92));border:1.5px solid rgba(255,255,255,.12);'
    'box-shadow:0 30px 80px rgba(0,0,0,.6)}'
    '.g16-gr>svg{position:absolute;left:24px;top:70px;overflow:visible}'
    '.g16-gr path{fill:none;stroke:#FF991C;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 8px rgba(255,153,28,.5))}'
    '.g16-dot{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 0 6px rgba(255,90,78,.25),0 0 30px rgba(255,90,78,.8)}'
    '.g16-bad{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:999px;background:#3a0f0c;border:1.5px solid #FF5A4E;'
    'color:#FF8A80;font:400 18px Mono;letter-spacing:.12em;white-space:nowrap}'
    '.g16-wr{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;z-index:3}'
    '.g16-wr path{fill:none;stroke:#FF991C;stroke-width:4;stroke-dasharray:10 10;stroke-linecap:round}'
)


def g16():
    """Kemudian Rabu siang, CEO Mekari Suwandi Soh mengirim surat ke pengguna. Dan surat itu, dia bilang timnya nemu aktivitas yang gak biasa
    di dalam sistem, termasuk di sistem pihak ketiga yang terhubung ke layanan Mekari."""
    t0, t1 = T('g16-surat')
    b = G('g16-surat', t0, t1)
    b.css.append(G16CSS)
    b.streak(t0 + .04)
    b.chip('Rabu siang · 25 Nov', 170, 50, t=at('Rabu', t0) - .1, ic='calendar', cls='sm')
    # fase 1: CEO (tanpa foto) → surat ke pengguna
    tc = at('CEO Mekari', t0)
    tl3 = at('Swadiswa', t0) - .25
    tsur = at('surat', t0)
    b.lower3('Suwandi Soh', 'CEO Mekari', 1330, 200, min(tl3, tc - .05), w=480, arrow='left', out=at('Dan surat', t0) - .1)
    X, Y, W, H = 170, 140, 1040, 650
    b.el(f'<div class="g16-hd"><span class="tile on">{icon("file", 32, 2)}</span><div><div class="g16-t">Surat dari CEO Mekari</div>'
         f'<div class="g16-g">SUWANDI SOH · RABU, 25 NOV</div></div></div>', X, Y, W, H, cls='g16-card', t=tsur - .45, a='IN3',
         o={'ry': 22, 'rx': 10, 'z': -320, 'y': 50, 'd': .7})
    sfx(b, tsur - .45, 'kartu-mendarat.wav', -10)
    tp = at('pengguna', t0)
    b.el('UNTUK', X + 36, Y + 136, cls='g16-k', t=tp - .1, a='IN', o={'y': 10, 'blur': 6, 'd': .28})
    b.el('Pengguna Mekari', X + 170, Y + 124, cls='g16-v', t=tp - .05, a='IN', o={'y': 14, 'blur': 8, 'd': .3})
    b.el('', X + 32, Y + 196, W - 64, 2, t=tp, a='FADE', style='background:rgba(255,255,255,.08)')
    # fase 2+3: inti surat (ringkasan kata-kata Dika, BUKAN kutipan langsung) muncul sepotong-sepotong pas diucap
    b.el('INTI SURATNYA · RINGKASAN', X + 36, Y + 226, cls='g16-k am', t=at('surat itu', t0) - .05, a='IN', o={'y': 10, 'blur': 6, 'd': .28})
    parts = [('g16s1', 'Tim Mekari nemu ', at('timnya', t0) - .05),
             ('g16s2', 'aktivitas yang <span class="hlw" id="g16h1"><i></i><b>gak biasa</b></span> ', at('aktivitas', t0) - .05),
             ('g16s3', 'di dalam sistem, ', at('dalam sistem', t0) - .15),
             ('g16s4', 'termasuk di sistem ', at('Termasuk', t0) - .05),
             ('g16s5', '<span class="hlw" id="g16h2"><i></i><b>pihak ketiga</b></span> ', at('pihak ketiga', t0) - .1),
             ('g16s6', 'yang terhubung ke layanan&nbsp;Mekari.', at('yang terhubung', t0) - .05)]
    b.el(''.join(f'<span id="{i}">{h}</span>' for i, h, _ in parts), X + 36, Y + 270, W - 80, cls='g16-tx')
    for i, _, tt in parts:
        b.js(f"IN('#{i}', {b.L(tt)}, {{y:14, blur:10, d:.32}});")
    b.js(f"HLW('#g16h1', {b.L(at('gak biasa', t0))}); HLW('#g16h2', {b.L(at('pihak ketiga', t0) + .15)});")
    sfx(b, at('pihak ketiga', t0) + .15, 'tik-ui-b.wav', -12)
    b.srcpill('Surat CEO 25 Nov · dikutip Inilah.com & Katadata', 170, 774, at('surat itu', t0) + .2)
    # kanan fase 2: grafik aktivitas sistem (ILUSTRASI) — lonjakan pas "gak biasa"
    tg0, tgb = at('timnya', t0), at('gak biasa', t0)
    gx, gy = 1270, 250
    pts = [(0, 150), (40, 140), (80, 154), (120, 136), (160, 148), (200, 132), (240, 150), (280, 138), (320, 146), (350, 140),
           (380, 30), (410, 150), (440, 138), (480, 146), (520, 140)]
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    b.el(f'<div class="g16-k" style="position:absolute;left:24px;top:24px">AKTIVITAS SISTEM</div>'
         f'<svg viewBox="0 0 520 200" style="width:520px;height:200px"><path id="g16ln" d="{d}"/></svg>',
         gx, gy, 570, 300, cls='g16-gr', t=tg0 - .2, a='IN', o={'y': 20, 'blur': 10, 'd': .36}, out=at('Termasuk', t0) - .15, i='g16gr')
    b.js(f"DRAW('#g16ln', {b.L(tg0)}, {tgb - tg0 + .1:.2f});")
    b.el('', gx + 24 + 380, gy + 70 + 30, cls='g16-dot', t=tgb + .05, a='POP', o={'from': .2}, out=at('Termasuk', t0) - .15)
    b.el(f'<span class="g16-bad">{icon("alert", 18, 2.4)}GAK BIASA</span>', gx + 24 + 250, gy + 230, t=tgb + .1, a='POP', o={'from': .6},
         out=at('Termasuk', t0) - .15)
    sfx(b, tgb + .05, 'beep-ui.wav', -12)
    b.ilus('GRAFIK = ILUSTRASI', t=tg0)
    # kanan fase 3: sistem Mekari ↔ sistem pihak ketiga, tersambung
    tt0 = at('Termasuk', t0)
    b.apptile('Mekari', 1450, 170, tt0 + .05, size=190, ic='app', sub='sistem utama')
    b.apptile('Pihak ketiga', 1450, 610, at('pihak ketiga', t0) - .05, size=190, ic='server', sub='sistem lain', cls='on')
    th = at('terhubung', t0)
    b.body.append('<svg class="g16-wr x" viewBox="0 0 1920 1080"><path id="g16w" d="M1545 395 V600"/></svg><div class="pulse x" id="g16p"></div>')
    b.js(f"DRAW('#g16w', {b.L(th - .05)}, .45); TRAVEL('#g16p', '#g16w', {b.L(th + .35)}, .6); TRAVEL('#g16p', '#g16w', {b.L(th + 1.1)}, .6);")
    sfx(b, th, 'whoosh-udara.wav', -13)
    b.build()


G17CSS = (
    '#g17km .k{font-size:22px}#g17km .p{font:700 46px/1.3 Inter;color:#fff;margin-top:12px;letter-spacing:-.012em}'
    '#g17km .p>span{display:inline}'
    '.g17-wr{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;z-index:3}'
    '.g17-wr path{fill:none;stroke:#FF991C;stroke-width:5;stroke-linecap:round;filter:drop-shadow(0 0 12px rgba(255,153,28,.6))}'
    '.g17-lb{font:400 20px Mono;letter-spacing:.18em;color:#FF991C;white-space:nowrap;text-align:center}'
    '.g17-nm{display:flex;align-items:center;justify-content:center;gap:22px;height:92px;border-radius:22px;background:rgba(255,255,255,.05);'
    'border:1.5px dashed rgba(255,255,255,.22);white-space:nowrap}'
    '.g17-nm>span{font:400 20px Mono;letter-spacing:.16em;color:rgba(255,255,255,.6)}'
    '.g17-nm>b{font:700 50px/1 Unbounded;color:#fff;letter-spacing:.08em}'
    '#g17t1 .apn,#g17t2 .apn{font-size:31px}#g17t1 .apsub,#g17t2 .apsub{font-size:20px}'
)


def g17():
    """Nah, pihak ketiga itu maksudnya sistem milik perusahaan lain yang nyambung ke Mekari.
    Dan sampai sekarang nama perusahaannya belum diumumkan."""
    t0, t1 = T('g17-pihak3')
    b = G('g17-pihak3', t0, t1)
    css(b)
    b.css.append(G17CSS)
    b.streak(t0 + .04)
    # kartu kamus: label dulu, definisinya nyusul sepotong-sepotong pas diucap
    tp = at('pihak', t0)
    defs = [('g17d1', 'sistem milik ', at('sistem', t0) - .08),
            ('g17d2', 'perusahaan lain ', at('perusahaan', t0) - .05),
            ('g17d3', 'yang nyambung ke Mekari', at('nyambung', t0) - .08)]
    kamus(b, 'PIHAK KETIGA · MAKSUDNYA', ''.join(f'<span id="{i}">{h}</span>' for i, h, _ in defs), 300, 70, 1320, tp - .12, i='g17km')
    for i, _, tt in defs:
        b.js(f"IN('#{i}', {b.L(tt)}, {{y:14, blur:10, d:.32}});")
    # diagram: Mekari kiri ↔ perusahaan lain kanan
    S, Y = 290, 320
    xl, xr = 430, 1200
    b.apptile('Mekari', xl, Y, t0 + .25, size=S, ic='app', sub='sistem Mekari', i='g17t1')
    b.el('', xr, Y, S, S, cls='slt', t=t0 + .35, a='IN', o={'y': 16, 'blur': 8, 'd': .3}, out=at('perusahaan', t0) - .05)
    b.apptile('Perusahaan lain', xr, Y, at('perusahaan', t0) - .08, size=S, ic='server', sub='pihak ketiga', i='g17t2')
    th = at('nyambung', t0)
    cy = Y + S // 2
    b.body.append(f'<svg class="g17-wr x" viewBox="0 0 1920 1080"><path id="g17w" d="M{xl + S + 14} {cy} H{xr - 14}"/></svg>'
                  '<div class="pulse x" id="g17p"></div>')
    b.js(f"DRAW('#g17w', {b.L(th - .1)}, .5); TRAVEL('#g17p', '#g17w', {b.L(th + .45)}, .7); TRAVEL('#g17p', '#g17w', {b.L(th + 1.35)}, .7);"
         f"TRAVEL('#g17p', '#g17w', {b.L(th + 2.25)}, .7);")
    b.el('NYAMBUNG', 760, cy - 54, 400, cls='g17-lb', t=th, a='IN', o={'y': 10, 'blur': 6, 'd': .28})
    sfx(b, th - .1, 'whoosh-udara.wav', -13)
    # nama perusahaannya: disamarkan (memang belum diumumkan)
    tn = at('nama', t0)
    b.el('<span>NAMA PERUSAHAANNYA</span><b>???</b>', xr - 95, Y + S + 50, S + 190, cls='g17-nm', t=tn - .12, a='IN',
         o={'y': 14, 'blur': 8, 'd': .3}, i='g17nm')
    b.pulse('#g17nm', at('perusahaannya', t0) + .1)
    b.stamp('BELUM DIUMUMKAN', xr - 128, Y + S + 130, at('belum', t0) - .06, rot=-6, cls='on', size=46)
    b.ilus('ILUSTRASI', t=t0 + .3)
    b.auto_out = False          # cap jatuh 0,8 dtk sebelum akhir → tahan sampai kilat ke a18
    b.flash_out()
    b.build()



# ═══════════════════════════ a18 · lewat Instagram Mekari mengaku: serangan siber dari pihak luar ═══════════════════════════
def a18():
    """Dan hari itu juga lewat Instagram, Mekari mengaku aktivitas tadi ternyata serangan cyber dari pihak luar."""
    t0, t1 = T('a18-ig')
    f = Face('a18-ig', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    tq = at('dari', t0) - .15                     # fase 1 keluar sebelum "dari pihak luar"
    # kiri kepala: kapan & lewat mana
    small(f, 'hari itu juga,', 70, 290, at('hari', t0) - .05, size=44, behind=False, out=tq)
    f.blok('lewat Instagram', 70, 362, at('Instagram', t0) - .1, size=54, out=tq)      # tanpa ikon: ikon kamera mirip logo IG
    # kanan kepala: isi pengakuannya
    small(f, 'Mekari mengaku,', 1250, 226, at('mengaku', t0) - .08, size=44, behind=False, out=tq)
    small(f, 'aktivitas tadi ternyata', 1250, 296, at('aktivitas', t0) - .05, size=44, behind=False, out=tq)
    small(f, 'serangan siber', 1250, 366, at('serangan', t0) - .06, size=70, behind=False, out=tq, color='#fff')
    f.srcpill('Inilah.com & Katadata · 26 Nov 2026', 1250, 492, at('mengaku', t0) + .25)
    # fase 2: dari PIHAK | LUAR mengapit kepala
    f.giant('PIHAK', 40, 122, at('pihak', t0) - .1, size=168, cls='chrome', w=695, align='right', letters=False,
            small='dari', small_t=at('dari', t0) - .06, small_size=46)
    f.giant('LUAR', 1215, 122, at('luar', t0) - .32, size=168, cls='chrome', w=665, align='left', letters=False, sfx=False)
    f.auto_out = False          # kata kunci jatuh di ujung beat → tahan sampai potong ke g19
    f.build()



# ═══════════════════════════ g19 · lima aplikasi ditutup sementara + CEO minta maaf ═══════════════════════════
def g19():
    """Lima aplikasi langsung ditutup sementara, yaitu Qontak, Talenta, Jurnal, Sign, dan Flex. CEO-nya juga udah minta maaf
    karena keputusan ini langsung ganggu operasional bisnis pelanggannya."""
    t0, t1 = T('g19-lima')
    b = G('g19-lima', t0, t1)
    css(b)
    # cap DITUTUP di atas kartu putih: latar terang pekat (logo gak tembus) + diangkat di sumbu-z biar gak kepotong kartu 3D
    b.css.append(','.join(f'#g19s{k}' for k in range(5)) + '{background:rgba(255,246,246,.96);translate:0 0 50px}')
    b.streak(t0 + .04)
    t2 = at('minta', t0) - .2                     # fase 2: surat CEO
    # judul: 5 aplikasi ditutup sementara
    b.giant('5', 560, 40, at('Lima', t0) - .1, size=240, cls='goldtxt', letters=False, out=t2)
    small(b, 'aplikasi langsung', 790, 92, at('aplikasi', t0) - .05, size=60, out=t2)
    small(b, 'ditutup sementara', 790, 170, at('ditutup', t0) - .08, size=60, out=t2)
    # deretan kartu produk ASLI, susunan sama dengan g06 (callback); muncul pas namanya diucap
    W, GAP, Y = 300, 30, 410
    x0 = 960 - (5 * W + 4 * GAP) / 2
    xs = [round(x0 + k * (W + GAP)) for k in range(5)]
    ty = at('yaitu', t0)
    for k, xx in enumerate(xs):
        b.el('', xx, Y, W, round(W * 271 / 231), cls='slt', t=ty - .1 + k * .06, a='IN', o={'y': 20, 'blur': 8, 'd': .3}, out=t2)
    order = [('talenta', 'Talenta'), ('qontak', 'kontak'), ('jurnal', 'Jurnal'), ('sign', 'Sain'), ('flex', 'Flag')]
    for k, (key, w_) in enumerate(order):
        tc = at(w_, t0) - .12
        app_card(b, key, xs[k], Y, W, t=tc, i=f'g19c{k}')
        b.stamp('DITUTUP', xs[k] + 50, Y + 190, tc + .32, rot=-8, cls='bad', size=36, i=f'g19s{k}')
    b.srcpill('Inilah.com & Katadata · 26 Nov 2026', xs[0], 800, at('kontak', t0), out=t2)
    # fase 2: kartu meredup, surat CEO (update 30 Nov: "kembali" minta maaf) masuk
    b.js(f"TO('#g19c0,#g19c1,#g19c2,#g19c3,#g19c4', {b.L(t2)}, {{opacity:.14, filter:'blur(6px)'}}, .5);"
         f"TO('#g19s0,#g19s1,#g19s2,#g19s3,#g19s4', {b.L(t2)}, {{opacity:0}}, .3);")
    key = 'permohonan maaf atas gangguan dan kendala yang Anda alami'
    w = b.window('pl-ceo-maaf', 260, 250, 1400, 560, t2, view=(950, 452, 1.6), light=True)
    w.focus(t2 + .35, key, z=2.5, d=.9)
    w.mark(at('maaf', t0) + .05, key)
    b.srcpill('Update CEO Mekari · 30 Nov 2026', 260, 836, t2 + .45)
    # atas: kenapa minta maaf
    tk = at('keputusan', t0)
    small(b, 'karena keputusan ini langsung', 160, 66, tk - .2, size=48, w=1600, align='center')
    b.blok('ganggu operasional bisnis pelanggan', 472, 140, at('ganggu', t0) - .08, size=52)
    b.auto_out = False
    b.glitch(t1 - .17)
    b.build()


ALL = [a07, g08, g10, a11, g12, a13, g15, g16, g17, a18, g19]
