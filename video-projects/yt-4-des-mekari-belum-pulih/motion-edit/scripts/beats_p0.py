#!/usr/bin/env python3
"""Beat koordinator 4 DES VID 1 YT (insiden siber Mekari · gaya edit premium):
a01-hr, g02-gagal, g03-cs, a04-maint, g05-judul, g06-mekari (pembuka), g09-babak1, g14-babak2 (kartu babak + rel kronologi), g53-end.

ACUAN buat agen: pola pakai komponen gaya (giant di belakang kepala, blok, title3, daytrack, kartu produk asli, flash_out/glitch),
plus helper BENANG MERAH yang dipanggil ulang agen lain: admin_hr(), admin_cs(), app_card(), split_giant(), kamus()."""
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T
import gaya  # noqa: F401  (pasang komponen gaya ke Beat)

APPS = {'talenta': 'Talenta', 'qontak': 'Qontak', 'jurnal': 'Jurnal', 'sign': 'Sign', 'flex': 'Flex'}

P0CSS = (
    # kartu admin (benang merah pembuka ↔ g50)
    '.adm{border-radius:30px;overflow:hidden;background:linear-gradient(170deg,rgba(32,32,34,.92),rgba(14,14,15,.94));'
    'border:1.5px solid rgba(255,255,255,.13);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 40px 110px rgba(0,0,0,.75)}'
    '.adm .ah{display:flex;align-items:center;gap:16px;height:96px;padding:0 28px;border-bottom:1.5px solid rgba(255,255,255,.08);background:rgba(255,255,255,.035)}'
    '.adm .ah .tile{position:static;width:58px;height:58px;border-radius:17px;flex:none}'
    '.adm .at{font:700 30px Inter;color:#fff;white-space:nowrap}.adm .ag{font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);'
    'text-transform:uppercase;margin-top:4px;white-space:nowrap}'
    '.adm .ab{padding:22px 28px}'
    '.adm .rw{display:flex;align-items:center;gap:14px;height:66px;padding:0 18px;margin-bottom:12px;border-radius:16px;background:rgba(255,255,255,.045);'
    'border:1.5px solid rgba(255,255,255,.08);font:400 25px Inter;color:rgba(255,255,255,.86);white-space:nowrap}'
    '.adm .rw .st{margin-left:auto;font:400 17px Mono;letter-spacing:.1em;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.07);'
    'color:rgba(255,255,255,.6);position:relative}'
    '.adm .rw .st b{position:absolute;inset:0;border-radius:999px;background:#3a0f0c;border:1.5px solid #FF5A4E;color:#FF8A80;font-weight:400;'
    'display:flex;align-items:center;justify-content:center;opacity:0}'
    '.adm .go{margin-top:22px;height:84px;border-radius:20px;display:flex;align-items:center;justify-content:center;gap:14px;'
    'font:700 32px Inter;color:#0A0A0A;background:#FF991C;box-shadow:0 0 40px rgba(255,153,28,.35);position:relative;overflow:hidden}'
    '.adm .go i{position:absolute;inset:0;background:#B3261E;opacity:0;display:flex;align-items:center;justify-content:center;font:700 32px Inter;'
    'color:#fff;font-style:normal;gap:12px}'
    '.adm .bub{max-width:86%;padding:14px 18px;border-radius:20px 20px 20px 6px;background:rgba(255,255,255,.075);border:1.5px solid rgba(255,255,255,.11);'
    'font:400 25px/1.32 Inter;color:#fff;margin-bottom:12px}'
    '.adm .bub s{display:block;text-decoration:none;font:400 15px Mono;letter-spacing:.1em;color:rgba(255,255,255,.42);margin-bottom:4px}'
    '.adm .inp{position:absolute;left:28px;right:28px;bottom:24px;height:76px;border-radius:20px;display:flex;align-items:center;gap:14px;padding:0 22px;'
    'background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.12);font:400 24px Inter;color:rgba(255,255,255,.4)}'
    '.adm .inp .snd{margin-left:auto;width:52px;height:52px;border-radius:15px;background:#FF991C;color:#0A0A0A;display:flex;align-items:center;justify-content:center}'
    '.adm .badge2{position:absolute;right:26px;top:24px;min-width:56px;height:46px;padding:0 12px;border-radius:999px;background:#E0352B;color:#fff;'
    'font:700 26px Unbounded;display:flex;align-items:center;justify-content:center;box-shadow:0 0 24px rgba(224,53,43,.6)}'
    '.adm.small{transform-origin:0 0}'
    # kartu produk asli
    '.apc{border-radius:26px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1.5px rgba(255,255,255,.12)}'
    '.apc img{display:block;width:100%;height:100%}'
    '.apl{font:700 28px Inter;color:#fff;text-align:center;white-space:nowrap}'
    '.apl small{display:block;font:400 16px Mono;letter-spacing:.14em;color:rgba(255,255,255,.5);margin-bottom:6px;text-transform:uppercase}'
    # kartu kamus
    '.kms{padding:24px 30px;border-radius:24px;background:linear-gradient(170deg,rgba(30,30,32,.9),rgba(14,14,15,.92));border:1.5px solid rgba(255,153,28,.45);'
    'box-shadow:0 0 0 1px rgba(255,153,28,.12),0 30px 80px rgba(0,0,0,.6)}'
    '.kms .k{font:400 17px Mono;letter-spacing:.18em;color:#FF991C}.kms .p{font:400 30px/1.36 Inter;color:rgba(255,255,255,.88);margin-top:10px}'
    '.kms .p b{color:#fff}'
    # bar proses (pencairan macet → gagal)
    '.prs{padding:20px 26px;border-radius:22px;background:linear-gradient(170deg,rgba(30,30,32,.92),rgba(14,14,15,.94));border:1.5px solid rgba(255,255,255,.12);'
    'box-shadow:0 30px 80px rgba(0,0,0,.6)}'
    '.prs .pl1{position:relative;height:26px;font:400 19px Mono;letter-spacing:.12em;color:rgba(255,255,255,.66);text-transform:uppercase;white-space:nowrap}'
    '.prs .pl1>span{position:absolute;left:0;top:0}.prs .pl1>.pc{left:auto;right:0;color:#FF991C}'
    '.prs .pl1 .bad{color:#FF8A80;opacity:0}'
    '.prs .pbar{height:14px;border-radius:999px;background:rgba(255,255,255,.08);margin-top:14px;overflow:hidden}'
    '.prs .pbar i{display:block;height:100%;width:100%;transform-origin:0 50%;transform:scaleX(0);background:#FF991C;border-radius:999px}'
    # kartu admin mini (g05: dua admin → satu perusahaan)
    '.adm.mini .ah{height:84px}.adm.mini .ab{padding:16px 24px 20px}'
    '.adm .pil{display:inline-flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:#3a0f0c;border:1.5px solid #FF5A4E;'
    'color:#FF8A80;font:400 18px Mono;letter-spacing:.1em;white-space:nowrap}'
    '.cnx{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;z-index:4}'
    '.cnx path{fill:none;stroke:#FF991C;stroke-width:3;stroke-linecap:round;filter:drop-shadow(0 0 10px rgba(255,153,28,.6))}'
    '.cnx circle{fill:#FF991C;filter:drop-shadow(0 0 14px rgba(255,153,28,.9))}'
    # slot kosong kartu produk (g06)
    '.slt{border-radius:26px;border:2px dashed rgba(255,255,255,.16);background:rgba(255,255,255,.02)}'
    # end card
    '.g53lock img{display:block;height:150px}'
)


def css(b):
    if P0CSS not in b.css:
        b.css.append(P0CSS)


# ═══════════════════════════ helper BENANG MERAH (boleh di-import agen) ═══════════════════════════
def split_giant(f, left, right, t, t2=None, size=168, y=70, cls='chrome', cls2=None, out=None, gap=(735, 1205), small=None, small_t=None):
    """Dua kata raksasa di kiri & kanan kepala Dika (beat A): kiri rata kanan berakhir di x=gap[0], kanan mulai x=gap[1].
    Kepala nutup celah di antaranya → efek 'di belakang kepala' tapi dua-duanya kebaca."""
    a = f.giant(left, 40, y, t, size=size, cls=cls, w=gap[0] - 40, align='right', out=out,
                small=small, small_t=small_t, small_dy=round(size * 1.02))
    b_ = f.giant(right, gap[1], y, t2 if t2 is not None else t + 0.12, size=size, cls=cls2 or cls, w=1880 - gap[1], align='left', out=out,
                 sfx=False)
    return a, b_


def kamus(b, label, html_, x, y, w, t, out=None, i=None):
    """Kartu kamus: label mono kuning keemasan + definisi singkat (maknanya sama dengan ucapan)."""
    css(b)
    return b.el(f'<div class="k">{esc(label)}</div><div class="p">{html_}</div>', x, y, w, cls='kms', t=t, a='IN',
                o={'y': 24, 'blur': 12, 'd': .42}, out=out, i=i)


def app_card(b, key, x, y, w=260, t=None, out=None, i=None, a='IN3', o=None):
    """Kartu produk ASLI dari situs Mekari (assets/media/plates/app-<key>.png, rasio 231:271)."""
    css(b)
    h = round(w * 271 / 231)
    b.media.append(f'plates/app-{key}.png')
    return b.el(f'<img src="assets/media/plates/app-{key}.png">', x, y, w, h, cls='apc', t=t, a=a,
                o=o or {'ry': -24, 'z': -260, 'y': 40, 'd': .6}, out=out, i=i)


def admin_hr(b, x, y, w=720, t=None, rows=3, failed=None, i='admHR', click=None, ic_t=None):
    """Kartu Admin HR (ILUSTRASI): aplikasi penggajian, baris karyawan 'menunggu', tombol 'Cairkan gaji'.
    failed = detik semua jadi GAGAL (tombol merah + status baris merah)."""
    css(b)
    rws = ''.join(f'<div class="rw">{icon("user", 26, 2)}<span>Karyawan 0{k + 1}</span><span class="st">menunggu<b id="{i}s{k}">gagal</b></span></div>'
                  for k in range(rows))
    inner = (f'<div class="ah"><span class="tile on">{icon("users", 30, 2)}</span><div><div class="at">Admin HR</div>'
             f'<div class="ag">aplikasi penggajian</div></div></div>'
             f'<div class="ab">{rws}<div class="go" id="{i}go">{icon("coin", 32, 2.2)}Cairkan gaji<i id="{i}x">{icon("x", 32, 2.6)}GAGAL</i></div></div>')
    b.el(inner, x, y, w, cls='adm', t=t, a='IN3', o={'ry': 26, 'z': -320, 'y': 40, 'd': .7}, i=i)
    if failed is not None:
        b.js(f"tl.to('#{i}x', {{opacity:1, duration:.12}}, F({b.L(failed)}));"
             f"tl.to('#{i} .rw .st b', {{opacity:1, duration:.12, stagger:.08}}, F({b.L(failed + .1)}));"
             f"tl.fromTo('#{i}', {{x:-10}}, {{x:0, duration:.32, ease:'elastic.out(1,0.3)', immediateRender:false}}, F({b.L(failed)}));")
    return i


def admin_cs(b, x, y, w=720, h=640, t=None, msgs=None, t_msgs=None, badge=None, blocked=None, i='admCS'):
    """Kartu Admin CS (ILUSTRASI): aplikasi chat pelanggan toko online, gelembung numpuk, badge merah, kolom balas mati."""
    css(b)
    msgs = msgs or ['Kak, pesanan saya udah dikirim belum?', 'Min, bisa tukar ukuran?', 'Halo, kok belum dibalas ya?', 'Kak??']
    bub = ''.join(f'<div class="bub" id="{i}b{k}"><s>PELANGGAN {k + 1}</s>{esc(m)}</div>' for k, m in enumerate(msgs))
    inner = (f'<div class="ah"><span class="tile">{icon("chat", 30, 2)}</span><div><div class="at">Admin CS</div>'
             f'<div class="ag">chat pelanggan · toko online</div></div></div>'
             f'<div class="ab" style="height:{h - 96 - 120}px;overflow:hidden">{bub}</div>'
             f'<div class="inp" id="{i}in">{icon("chat", 26, 2)}<span id="{i}it">Tulis balasan…</span><span class="snd">{icon("send", 26, 2.2)}</span></div>'
             + (f'<div class="badge2" id="{i}bd">0</div>' if badge else ''))
    b.el(inner, x, y, w, h, cls='adm', t=t, a='IN3', o={'ry': -26, 'z': -320, 'y': 40, 'd': .7}, i=i)
    if t_msgs:
        for k, tt in enumerate(t_msgs[:len(msgs)]):
            b.js(f"IN('#{i}b{k}', {b.L(tt)}, {{y:30, s:.92, blur:8, d:.3}});")
            sfx(b, tt, 'pop-tinggi.wav', -15)
    if badge:
        b.js(f"tl.set('#{i}bd', {{opacity:0}}, 0); tl.fromTo('#{i}bd', {{opacity:0, scale:.4}}, "
             f"{{opacity:1, scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(badge[0])}));")
        b.count(f'#{i}bd', badge[0], 0, badge[1], badge[2] if len(badge) > 2 else 1.2, 'int')
    if blocked is not None:
        b.js(f"tl.to('#{i}in', {{borderColor:'#FF5A4E', background:'rgba(90,16,12,.55)', duration:.2}}, F({b.L(blocked)}));"
             f"tl.to('#{i}in .snd', {{background:'#5a1a16', color:'#FF8A80', duration:.2}}, F({b.L(blocked)}));")
        b.type(f'#{i}it', blocked + 0.05, 'Gak bisa kirim balasan', 40)
    return i


def proses(b, x, y, w, t, fail, label='memproses pencairan gaji…', bad='pencairan gagal', stall=.72, i='prs'):
    """Bar proses (ILUSTRASI): isi pelan lalu macet di `stall`, pas `fail` berubah merah + label gagal."""
    css(b)
    inner = (f'<div class="pl1"><span id="{i}a">{esc(label)}</span><span class="bad" id="{i}b">{icon("x", 18, 2.6)} {esc(bad)}</span>'
             f'<span class="pc"><span id="{i}p">0</span>%</span></div><div class="pbar"><i id="{i}f"></i></div>')
    b.el(inner, x, y, w, cls='prs', t=t, a='IN', o={'y': 24, 'blur': 10, 'd': .36}, i=i)
    b.js(f"tl.to('#{i}f', {{scaleX:{stall}, duration:1.5, ease:'power2.out'}}, F({b.L(t + .2)}));"
         f"tl.to('#{i}f', {{background:'#E0352B', duration:.12}}, F({b.L(fail)}));"
         f"tl.to('#{i}a', {{opacity:0, duration:.1}}, F({b.L(fail)})); tl.to('#{i}b', {{opacity:1, duration:.12}}, F({b.L(fail)}));"
         f"tl.to('#{i} .pc', {{color:'#FF8A80', duration:.12}}, F({b.L(fail)}));")
    b.count(f'#{i}p', t + .2, 0, round(stall * 100), 1.5, 'int')
    return i


def admin_mini(b, kind, x, y, w, t, i):
    """Kartu admin versi kecil (ILUSTRASI) buat callback: 'hr' = gaji gagal cair, 'cs' = chat gak bisa dibalas."""
    css(b)
    ic, nm, sub, st = {'hr': ('users', 'Admin HR', 'aplikasi penggajian', 'gaji gagal cair'),
                       'cs': ('chat', 'Admin CS', 'chat pelanggan', 'chat gak bisa dibalas')}[kind]
    tile = 'tile on' if kind == 'hr' else 'tile'
    inner = (f'<div class="ah"><span class="{tile}">{icon(ic, 30, 2)}</span><div><div class="at">{nm}</div><div class="ag">{sub}</div></div></div>'
             f'<div class="ab"><span class="pil">{icon("x", 18, 2.6)}{esc(st)}</span></div>')
    b.el(inner, x, y, w, cls='adm mini', t=t, a='IN3', o={'ry': 22 if kind == 'hr' else -22, 'z': -260, 'y': 30, 'd': .6}, i=i)
    sfx(b, t, 'kartu-mendarat.wav', -11)
    return i


# ═══════════════════════════ pembuka ═══════════════════════════
def a01():
    """Bayangin kamu admin HR di sebuah perusahaan. Hari ini tepat tanggal gajian."""
    t0, t1 = T('a01-hr')
    f = Face('a01-hr', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.5)
    # kepala Dika x ±750–1185 (matte) → ADMIN berakhir di 735, HR mulai 1205: kepala cuma nutup celah
    split_giant(f, 'ADMIN', 'HR', at('admin HR'), at('HR'), size=168, y=70, cls='goldtxt', gap=(735, 1205),
                small='bayangin kamu', small_t=at('Bayangin'))
    f.blok('tanggal gajian', 96, 400, at('tanggal gajian') - .05, size=40)
    f.build()


def g02():
    """Kamu buka aplikasi penggajian kayak biasanya, terus klik tombol buat nyairin gaji karyawan, dan hasilnya gagal total."""
    t0, t1 = T('g02-gagal')
    b = G('g02-gagal', t0, t1)
    tg = at('gagal', t0)
    admin_hr(b, 570, 110, 780, t=at('buka aplikasi penggajian', t0) - .15, failed=tg)
    b.chip('rutin tiap bulan', 300, 130, t=at('kayak biasanya', t0), ic='calendar', cls='sm')
    # tombol "Cairkan gaji": y = 110 + 96 + 22 + 3×78 + 22 + 42 ≈ 526
    b.orb(1560, 860, 960, 526, at('klik tombol', t0) - .3, d=.5)
    proses(b, 570, 640, 780, at('buat nyairin', t0) - .2, tg)
    b.stamp('GAGAL TOTAL', 1190, 90, tg + .1, rot=-9, size=46)
    b.glitch(tg)
    b.ilus()
    b.auto_out = False          # hard cut: layar GAGAL masih penuh pas pindah ke g03
    b.build()


def g03():
    """Di hari yang sama, di kantor lain, admin CS toko online buka aplikasi chat pelanggannya. Pesan numpuk, gak ada yang bisa dibalas."""
    t0, t1 = T('g03-cs')
    b = G('g03-cs', t0, t1)
    b.streak(t0 + .04)
    # Admin HR tetap kelihatan kecil di kiri (kantor pertama, sudah GAGAL)
    hr = admin_hr(b, 120, 250, 560, t=t0 + .05, failed=t0 + .06, i='g03hr')
    b.js(f"gsap.set('#{hr}', {{scale:.78, transformOrigin:'0% 0%'}}); tl.to('#{hr}', {{opacity:.55, filter:'blur(1.5px)', duration:.5}}, F({b.L(at('kantor lain', t0))}));")
    b.chip('kantor 1', 120, 180, t=t0 + .1, ic='pin', cls='sm')
    b.chip('kantor lain', 840, 120, t=at('kantor lain', t0), ic='pin', cls='sm on')
    ts = [at('cat', t0) + k * .38 for k in range(4)]
    admin_cs(b, 840, 190, 760, 690, t=at('admin CS', t0) - .1, t_msgs=ts, badge=(ts[0], 48, 1.7), blocked=at('nggak ada yang bisa', t0))
    b.stamp('GAK BISA DIBALAS', 1010, 470, at('dibalas', t0) + .05, rot=7, size=40)
    b.ilus()
    b.auto_out = False          # cap GAK BISA DIBALAS ditahan sampai kilat putih
    b.flash_out()
    b.build()


def a04():
    """Yang muncul di layar itu cuma satu kata, yaitu maintenance."""
    t0, t1 = T('a04-maint')
    f = Face('a04-maint', t0, t1)
    f.punch()
    f.lm_shade(t0, kind='full', strength=.55)
    f.blok('yang muncul cuma satu kata', 96, 330, at('Yang muncul'), size=36)
    # satu kata panjang: taruh DI ATAS kepala (puncak kepala y±85) → kepala cuma nyentuh kaki huruf tengah.
    # Masuk dari 'yaitu' biar udah tajam pas kata 'maintenance' diucap (21,22 dtk; beat habis 21,64).
    # Utuh (letters=False) biar tajam cepat; tanpa auto-out → hard cut ke g05 saat kata masih penuh di layar.
    f.giant('MAINTENANCE', 60, -6, at('yaitu') + .05, size=126, cls='chrome', w=1800, align='center', letters=False)
    f.auto_out = False
    f.build()


def g05():
    """Dua admin ini pakai aplikasi dari perusahaan yang sama, yaitu Mekari. Mungkin teman-teman sudah tahu case ini ya."""
    t0, t1 = T('g05-judul')
    b = G('g05-judul', t0, t1)
    ta = at('Dua admin', t0)
    admin_mini(b, 'hr', 300, 96, 540, ta, 'g05hr')
    admin_mini(b, 'cs', 1080, 96, 540, ta + .3, 'g05cs')
    tp = at('perusahaan yang sama', t0)
    b.body.append('<svg class="cnx x" id="g05cx" viewBox="0 0 1920 1080">'
                  '<path id="g05p1" d="M570 300 C 570 360 780 380 960 392"/><path id="g05p2" d="M1350 300 C 1350 360 1140 380 960 392"/>'
                  '<circle id="g05d" cx="960" cy="392" r="9"/></svg>')
    b.js(f"DRAW('#g05p1', {b.L(tp)}, .45); DRAW('#g05p2', {b.L(tp)}, .45);"
         f"tl.fromTo('#g05d', {{opacity:0, scale:0, transformOrigin:'50% 50%'}}, {{opacity:1, scale:1, duration:.3, ease:'back.out(3)', immediateRender:false}}, F({b.L(tp + .42)}));"
         f"gsap.set('#g05d', {{opacity:0}});")
    sfx(b, tp, 'whoosh-naik.wav', -14)
    b.title3('dua admin, satu perusahaan', 'MEKARI', 'mungkin kamu udah tahu kasus ini?', tp + .35, t2=at('Mekari', t0),
             t3=at('Mungkin', t0), y=410, size=220)
    b.build()


def g06():
    """Mekari = perusahaan Indonesia yang bikin software buat ngurus bisnis. Gaji → Talenta, chat pelanggan → Qontak, pembukuan → Jurnal, dan lainnya."""
    t0, t1 = T('g06-mekari')
    b = G('g06-mekari', t0, t1)
    b.streak(t0 + .04)
    b.head('Perusahaan Indonesia yang bikin [software buat ngurus bisnis]', at('Mekari itu', 26), eyebrow='MEKARI', y=70, size=52,
           hl=at('software', 28))
    W, GAP = 300, 30
    x0 = 960 - (5 * W + 4 * GAP) / 2
    xs = [round(x0 + k * (W + GAP)) for k in range(5)]
    y = 410
    tb = at('bisnis', t0)
    for k, xx in enumerate(xs):                       # 5 slot kosong: penonton tahu bakal ada 5 aplikasi
        b.el('', xx, y, W, round(W * 271 / 231), cls='slt', t=tb + k * .08, a='IN', o={'y': 20, 'blur': 8, 'd': .3})
    lab = [('Gaji karyawan', 'talenta', at('Gaji karyawan', t0), at('talenta', t0)),
           ('Chat pelanggan', 'qontak', at('cat pelengganya', t0), at('kontak', t0)),
           ('Pembukuan', 'jurnal', at('Pembukuan', t0), at('jurnal', t0))]
    for k, (txt, key, tl_, tc) in enumerate(lab):
        b.el(f'<small>{k + 1:02d}</small>{esc(txt)}', xs[k], y - 92, W, cls='apl', t=tl_, a='IN', o={'y': 18, 'blur': 10, 'd': .32})
        sfx(b, tl_, 'tik-ui.wav', -14)
        app_card(b, key, xs[k], y, W, t=tc - .1)
    to = at('masih ada beberapa', t0)
    for k, key in enumerate(['sign', 'flex']):
        app_card(b, key, xs[3 + k], y, W, t=to + k * .2, o={'ry': -24, 'z': -260, 'y': 40, 'd': .6})
    b.el('<small>DAN LAINNYA</small>…', xs[3], y - 92, 2 * W + GAP, cls='apl', t=to, a='IN', o={'y': 18, 'blur': 10, 'd': .32})
    b.srcpill('kartu produk · mekari.com', 1380, 880, to + .3)
    b.flash_out()
    b.build()


# ═══════════════════════════ kartu babak (rel kronologi K12) ═══════════════════════════
def g09():
    """Ceritanya dimulai di hari Selasa, tanggal 24 November kemarin."""
    t0, t1 = T('g09-babak1')
    b = G('g09-babak1', t0, t1)
    b.title3('babak 1 · selasa', '24 NOVEMBER', 'sehari sebelum gajian', at('Ceritanya', t0), t2=at('Tanggal 24'), t3=at('November', 50) + .3,
             y=150, size=190, cls='goldtxt')
    b.daytrack(t0 + .3, '24', '24', y=720)
    b.build()


def g14():
    """Kemudian di Rabu pagi jam 9 lewat, layanan belum juga balik."""
    t0, t1 = T('g14-babak2')
    b = G('g14-babak2', t0, t1)
    b.title3('babak 2 · rabu', '25 NOVEMBER', 'hari gajian', at('Rabu pagi', 79), t2=at('Rabu pagi', 79) + .3, t3=at('Jam 9', 80) - .2,
             y=110, size=190, cls='goldtxt')
    b.chip('09.00 lewat · layanan belum balik', 660, 560, t=at('layanan belum', 81), ic='clock', cls='bad')
    b.daytrack(t0 + .25, '25', '24', y=720)
    b.build()


# ═══════════════════════════ penutup ═══════════════════════════
def g53():
    """Jangan lupa subscribe. Sampai jumpa di video berikutnya. (ditahan ±3 dtk setelah suara habis)"""
    t0, t1 = T('g53-end')
    b = G('g53-end', t0, t1)
    css(b)
    ts = at('subscribe', 399)
    b.el(f'<span class="btn" id="g53sub" style="height:96px;padding:0 56px;font-size:36px;background:#FF991C;color:#0A0A0A">'
         f'{icon("bell", 36, 2.2)}<span>Subscribe</span></span>', 0, 320, 1920, t=t0 + .12, a='POP', style='display:flex;justify-content:center')
    b.el(f'<span class="btn ghost" style="height:96px;padding:0 52px;font-size:36px">{icon("bell", 36, 2.2)}Subscribed</span>', 0, 320, 1920,
         t=ts + .3, a='FADE', i='g53done', style='display:flex;justify-content:center')
    b.orb(1500, 860, 1000, 368, ts - .45, d=.5)
    tl_ = at('Sampai jumpa', 400)
    b.out('#g53sub', ts + .28)
    b.out('#g53done', tl_ - .1)
    b.media.append('digifana-logo.svg')
    b.el('<img src="assets/media/digifana-logo.svg">', 0, 300, 1920, cls='g53lock', t=tl_, a='IN', o={'y': 30, 'blur': 14, 'd': .6},
         style='display:flex;justify-content:center')
    b.el('<span style="font:400 26px Mono;letter-spacing:.16em;color:rgba(255,255,255,.72)">@DIKAWBO · AI AUTOMATION STRATEGIST</span>', 0, 500, 1920,
         t=tl_ + .3, a='FADE', style='text-align:center')
    b.giant('Sampai jumpa', 0, 600, tl_ + .35, size=72, cls='chrome', w=1920, align='center', sfx=False,
            small=None, track=-.02)
    b.auto_out = False
    b.build()


ALL = [a01, g02, g03, a04, g05, g06, g09, g14, g53]
