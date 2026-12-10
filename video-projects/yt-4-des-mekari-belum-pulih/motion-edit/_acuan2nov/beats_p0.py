#!/usr/bin/env python3
"""Beat koordinator (2 NOV VID 1 YT · 6 project AI): kartu bab n1..n6, g01-hook, rekaman asli (w19, w20, w23, w27, w38), g51-enam, g54-end."""
from core import at
from kit import Face, esc
from icons import icon
from nate import G, chapter8, sfx
from timeline import T

CHAPTERS = {
    1: ('Agen [customer service]', 'AI yang baca pertanyaan, nyari jawaban, terus bales sendiri', ('agen CS', 111)),
    2: ('Portal [data]', 'Halaman web buat lihat data bisnis di satu tempat', ('portal data', 208)),
    3: ('Pusat [otomasi]', 'Satu sistem pusat, aplikasi lain tinggal dicolokin', ('pusat otomasi', 339)),
    4: ('[Marketing] & sales', 'Otomasi proses jualan yang udah jalan', ('Semua yang berhubungan', 440)),
    5: ('Pengolahan [dokumen]', 'Bikin, ngecek, dan ngolah file Word atau PDF', ('pengolahan dokumen', 577)),
    6: ('Bikin ulang [satu aplikasi]', 'Sekaligus pengantar ke arah project AI ke depan', None),
}


def chapters():
    for n, (title, sub, cue) in CHAPTERS.items():
        bid = f'n{n}'
        t0, t1 = T(bid)
        tt = (at(*cue) - 0.1) if cue else t0 + 0.6
        tt = min(max(tt, t0 + 0.45), t1 - 1.2)
        chapter8(bid, t0, t1, n, title, t_title=tt, sub=sub, label='PROJECT', total=6)


DMARK = ('<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M26 12H16V52H28A20 20 0 0 0 46.79 25.16" fill="none" stroke="#0a0a0a" '
         'stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="41.19" cy="13.16" r="5.5" fill="#fff"/></svg>')


def g54():
    """End card: tombol Subscribe diklik kursor, lalu lockup DIGIFANA + handle. Ditahan ±4 dtk setelah suara habis."""
    t0, t1 = T('g54-end')
    b = G('g54-end', t0, t1)
    b.fade_in = 0.5
    ts = at('subscribe', 876)
    b.el(f'<span class="btn" id="g54sub" style="height:84px;padding:0 50px;font-size:32px;background:#FF991C">{icon("bell", 32, 2.2)}<span>Subscribe</span></span>',
         0, 330, 1920, t=t0 + 0.2, a='POP', style='display:flex;justify-content:center')
    b.el(f'<span class="btn ghost" style="height:84px;padding:0 46px;font-size:32px">{icon("bell", 32, 2.2)}Subscribed</span>', 0, 330, 1920,
         t=ts + .35, a='FADE', i='g54done', style='display:flex;justify-content:center')
    c = b.cursor(1400, 820, t=t0 + 0.25)
    b.move(c, t0 + 0.3, 1010, 380, d=.45)
    b.click(c, ts + .05, '#g54sub')
    tl_ = at('sampai jumpa', 877)
    b.out('#g54sub', ts + .33)
    b.out(f'#{c}, #g54done', tl_ - .1)
    b.el(f'<span class="g54tile">{DMARK.format(s=96)}</span><span class="g54word">digifana</span>', 0, 330, 1920, cls='g54lock', t=tl_, a='IN',
         o={'y': 30, 'blur': 14, 'd': .6})
    b.el('<span class="lab" style="position:static;font-size:24px;color:rgba(255,255,255,.72)">@dikawbo · AI Automation Strategist</span>', 0, 510, 1920,
         t=tl_ + .3, a='FADE', style='text-align:center')
    b.el('<span style="font:600 40px Unbounded;letter-spacing:-.02em">Sampai jumpa di video selanjutnya</span>', 0, 640, 1920, t=tl_ + .5, a='IN',
         style='text-align:center', o={'y': 20, 'blur': 10})
    b.css.append('.g54lock{display:flex;align-items:center;justify-content:center;gap:26px}'
                 '.g54tile{display:flex;align-items:center;justify-content:center;width:140px;height:140px;border-radius:36px;background:#FF991C;'
                 'box-shadow:0 0 60px rgba(255,153,28,.45)}'
                 '.g54word{font:500 128px/1 Outfit;letter-spacing:-.035em;color:#fff}'
                 '@font-face{font-family:Outfit;src:url(assets/fonts/Outfit-500.woff2) format("woff2");font-weight:500}')
    b.auto_out = False
    b.build()


PROJ = [('bot', 'Agen CS'), ('dash', 'Portal data'), ('zap', 'Pusat otomasi'), ('target', 'Marketing & sales'), ('file', 'Pengolahan dokumen'),
        ('app', 'Ganti satu aplikasi')]
OWN = 'REKAMAN LAYAR · kantor virtual 3D & Jarvis, project buatan saya'


def g01():
    """Hook: project yang keren buat sosmed (rekaman asli kantor virtual 3D + Jarvis punya Dika) vs yang dibayar = yang ngebosenin."""
    t0, t1 = T('g01-hook')
    b = G('g01-hook', t0, t1)
    b.el('<i></i>PROJECT AI', 96, 150, cls='eyb', t=t0 + 0.1, o={'y': 14}, out=at('Justru', 6) - 0.2)
    b.bigt('Yang paling\nbanyak [dibayar]\nbisnis?', 92, 210, t0 + 0.25, size=56, out=at('Justru', 6) - 0.2)
    t_bukan, t_keren = at('bukan project', 2.5), at('keren', 4)
    vo = b.vwin('office', 680, 130, 820, [dict(t=t_bukan, a=0.2, b=6.0, until=t1)], src='office3d', t=t_bukan - 0.1,
                title='Kantor virtual 3D', ry=-12, rx=4, pill=OWN, pill_pos=(650, 700), out=at('Justru', 6) - 0.1)
    vj = b.vwin('jarvis', 1490, 430, 350, [dict(t=t_keren, a=0.0, b=1.4, until=t_keren + 2.0)], src='jarvis', t=t_keren - 0.1,
                title='Jarvis', ry=-18, rx=4, pill=None, out=at('Justru', 6) - 0.1)
    b.chip('Keren buat dipamerin di sosmed', 96, 560, t=t_keren, ic='heart', out=at('Justru', 6) - 0.1)
    sfx(b, t_keren, 'pop.mp3', -8)
    t_j, t_bo = at('Justru', 6), at('ngebosenin', 8)
    b.el('<span class="eyb" style="position:static;display:inline-flex"><i></i>JUSTRU YANG PALING DICARI</span>', 0, 300, 1920, t=t_j + 0.05,
         o={'y': 14}, style='text-align:center')
    bt = b.bigt('Project yang kedengarannya\n[ngebosenin] dan sederhana', 0, 380, t_j + 0.45, size=72, w=1920, align='center')
    b.js(f"tl.fromTo('#{bt}', {{scale:1}}, {{scale:1.06, duration:.18, yoyo:true, repeat:1, ease:'power2.out', immediateRender:false}}, {b.L(t_bo):.3f});")
    sfx(b, t_bo, 'impact-bass.mp3', -9)
    b.build()


def w23():
    """Zapier · Make · n8n = plate halaman resmi; 'kotak-kotak alur' = kanvas alur asli di halaman n8n; sekarang sistem pusat sendiri lebih gampang."""
    t0, t1 = T('w23-nocode')
    b = G('w23-nocode', t0, t1)
    tz, tm_, tn = at('Zapier', 341), at('Make', 342), at('N8n', 343)
    t_kotak = at('kotak-kotak alur', 347)
    w1 = b.window('zapier', 90, 190, 560, 396, tz - 0.1, url='zapier.com', ry=14, rx=4, light=True)
    w2 = b.window('make', 680, 150, 560, 396, tm_ - 0.1, url='make.com', ry=0, rx=4, light=True)
    w3 = b.window('n8n', 1270, 190, 560, 396, tn - 0.1, url='n8n.io', ry=-14, rx=4, light=True)
    b.srcpill('halaman resmi zapier.com · make.com · n8n.io · 2 Des 2026', 640, 650, tn + 0.3, out=t_kotak - 0.4)
    b.chip('Nyambungin aplikasi lain tanpa coding', 640, 760, t=at('nyambungin aplikasi lain', 345) - 0.1, ic='plug', out=t_kotak - 0.4)
    for w in (w1, w2, w3):
        w.out(t_kotak - 0.45)
    # fase 2: kanvas alur asli n8n di-zoom
    wb = b.window('n8n', 90, 130, 1080, 700, t_kotak - 0.3, url='n8n.io', ry=8, rx=3, light=True, view=(590, 600, 1.25))
    wb.rbox(at('disambungin', 348), 110, 455, 930, 160, pad=10)
    b.el('<i></i>KOTAK-KOTAK ALUR', 1250, 180, cls='eyb', t=t_kotak, o={'y': 14})
    t_lalu, t_masih = at('satu atau dua tahun lalu', 349), at('masih kepake', 358)
    b.chip('1–2 tahun lalu: cara paling gampang', 1250, 290, t=t_lalu, ic='clock', cls='sm')
    b.chip('Masih kepakai sampai sekarang', 1250, 380, t=t_masih, ic='check', cls='on sm')
    t_tapi = at('tapi sekarang bikin', 360)
    wb.out(t_tapi - 0.05)
    b.out('.chip, .eyb', t_tapi - 0.05)
    b.tile('server', 380, 330, size=190, t=t_tapi + 0.25, cls='on')
    b.el('<div class="h" style="font-size:30px">Sistem pusat sendiri</div>', 300, 560, 350, t=t_tapi + 0.4, style='text-align:center')
    b.bigt('Sekarang jauh\nlebih [gampang]', 760, 330, at('gampang', 362.8) - 0.3, size=86)
    sfx(b, at('gampang', 362.8), 'impact-bass.mp3', -9)
    b.build()


def w27():
    """Namanya macam-macam (AI OS, platform AI, pusat otomasi, backend pusat) → satu tempat jadi pusat → aplikasi dicolokin → contoh asli: OS C-Founder."""
    t0, t1 = T('w27-aios')
    b = G('w27-aios', t0, t1)
    b.tile('zap', 865, 360, size=190, t=t0 + 0.3, cls='on', i='w27hub')
    names = [('AI OS', 'AIOS', 419, 360, 210), ('Platform AI', 'platform AI', 420, 1240, 210), ('Pusat otomasi', 'pusat otomasi', 421.5, 330, 640),
             ('Backend pusat', 'backend pusat', 423, 1240, 640)]
    for k, (lab, ph, af, x, y) in enumerate(names):
        b.chip(lab, x, y, t=at(ph, af) - 0.1, i=f'w27n{k}', a='POP')
        sfx(b, at(ph, af), 'pop.mp3', -10)
    t_gak = at('Nggak penting-penting', 424)
    b.to('#w27n0,#w27n1,#w27n2,#w27n3', t_gak + 0.1, {'opacity': 0.35}, d=0.4)
    b.chip('Namanya gak penting', 760, 150, t=t_gak + 0.2, ic='x', cls='bad sm', out=at('Yang penting adalah', 427) + 1.6)
    t_pusat = at('menjadi pusat', 429)
    b.pulse('#w27hub', t_pusat, 1.12)
    b.el('<div class="h" style="font-size:34px">Satu tempat jadi <span class="am">pusat</span></div>', 0, 600, 1920, t=t_pusat - 0.1, style='text-align:center', i='w27sat')
    t_colok = at('dicolokin', 432)
    b.out('#w27n0,#w27n1,#w27n2,#w27n3,#w27sat', at('aplikasi lain tinggal', 431.5) - 0.15)
    apps = [('coin', 'Pembayaran', 470, 250), ('users', 'CRM', 1330, 250), ('mail', 'Email', 400, 560), ('wa', 'WhatsApp', 1400, 560), ('book', 'Akuntansi', 865, 680)]
    t_app = at('aplikasi lain tinggal', 431.5)
    for k, (ic, lab, x, y) in enumerate(apps):
        tt = t_app + k * 0.2
        b.tile(ic, x, y, size=110, t=tt, i=f'w27a{k}')
        b.el(f'<div class="p" style="font-size:22px">{lab}</div>', x - 40, y + 118, 190, t=tt + 0.1, style='text-align:center', i=f'w27l{k}')
        b.wire(f'M{x + 55} {y + 55} L960 455', tt + 0.15)
    b.lit('#w27hub', t_colok + 0.1)
    # fase 3: contoh asli sistem pusat — OS C-Founder (rekaman layar Dika)
    t_dash = at('semua data itu terpusat', 433.5)
    b.out('.tile, .p, #w27hub', t_dash - 0.15)
    b.js(f"tl.to('svg.wires', {{opacity:0, duration:.25}}, {b.L(t_dash - 0.15):.3f});")
    b.vwin('home', 110, 140, 820, [dict(t=t_dash, a=0.0, b=2.0, until=t_dash + 2.6)], src='cf-home', t=t_dash,
           title='OS C-Founder · Home', ry=8, rx=3, pill='REKAMAN LAYAR · contoh sistem pusat: OS C-Founder punya saya', pill_pos=(120, 840))
    b.vwin('agents', 1000, 380, 820, [dict(t=t_dash + 1.4, a=0.0, b=3.4, until=t1 - 0.2)], src='cf-agents', t=t_dash + 1.3,
           title='OS C-Founder · agen & jadwal', ry=-12, rx=3, pill=None)
    b.chip('Semua data di satu dashboard', 1040, 220, t=at('satu dashboard', 435.5) - 0.1, ic='dash', cls='on')
    b.chip('Gak perlu mulai dari nol', 1040, 790, t=at('mulai dari nol', 437.5) - 0.2, ic='check', cls='sm')
    b.build()


def w38():
    """File Word = kumpulan kode XML: rekaman terminal ASLI (unzip + xmllint) file DATA CONTOH 3 halaman vs 50 halaman."""
    t0, t1 = T('w38-xml')
    b = G('w38-xml', t0, t1)
    b.fade_out = 0.5
    t_say = at("let's say", 620)
    segs = [dict(t=t_say + 0.05, a=0.6, b=5.9, until=at('XML itu format', 624) - 0.1),
            dict(t=at('XML itu format', 624) - 0.1, a=6.4, b=12.9, until=at('AI jago', 629.8) - 0.05),
            dict(t=at('Dokumen 3 halaman', 632.5) - 0.7, a=13.4, b=17.4, until=at('Tapi begitu', 635) - 0.05),
            dict(t=at('Tapi begitu', 635) - 0.05, a=17.4, b=22.0, until=at('tabel-tabel rumit', 638.5) - 0.9),
            dict(t=at('tabel-tabel rumit', 638.5) - 0.9, a=23.0, b=30.3, until=t1 - 0.2)]
    vw = b.vwin('term', 80, 150, 1100, segs, src='docx-xml', t=t_say - 0.1, title='Terminal · isi file Word', ry=7, rx=3,
                pill='REKAMAN LAYAR · file Word DATA CONTOH dibongkar di terminal', pill_pos=(90, 860))
    b.el('<i></i>FILE WORD = KUMPULAN KODE XML', 1240, 150, cls='eyb', t=at('kumpulan kode XML', 622.5), o={'y': 14}, i='w38eb')
    k1 = at('XML itu format', 624)
    b.glass(1240, 215, 600, 150, '<div class="lab" style="position:static">ARTINYA</div><div class="h" style="font-size:26px;line-height:1.3;margin-top:8px">XML = format teks yang nyimpen isi dan susunan dokumen</div>',
            t=k1, cls='dark pad', i='w38def', out=at('AI jago', 629.8) + 1.2)
    tags = [('Judul', '&lt;w:pStyle Title&gt;', at('judul', 628)), ('Paragraf', '&lt;w:p&gt;', at('paragraf', 628.6)), ('Tabel', '&lt;w:tbl&gt;', at('tabel', 629.3))]
    for k, (lab, code, tt) in enumerate(tags):
        b.el(f'<span class="h" style="font-size:24px">{lab}</span><span class="mono" style="font:400 20px JetBrains Mono,Menlo,monospace;color:#FF991C;margin-left:14px">{code}</span>',
             1250, 400 + k * 62, t=tt - 0.05, cls='chip', i=f'w38t{k}', out=at('AI jago', 629.8) + 1.2)
    b.chip('AI jago baca kode ini', 1250, 600, t=at('AI jago', 629.8), ic='sparkles', cls='sm', out=at('Dokumen 3 halaman', 632.5) - 0.3)
    b.media.extend(['plates/doc-kontrak.png', 'plates/doc-laporan.png'])
    t3, t50 = at('Dokumen 3 halaman', 632.5), at('50 halaman', 636)
    b.glass(1240, 300, 270, 420, '<img src="assets/media/plates/doc-kontrak.png" style="width:100%;border-radius:10px;display:block">'
            '<div class="h" style="font-size:24px;margin-top:12px">3 halaman</div><div class="p" style="font-size:20px">231 baris kode</div>',
            t=t3 - 0.1, cls='dark', style='padding:14px', i='w38k')
    b.chip('Lancar', 1250, 760, t=at('lancar', 634.5) - 0.1, ic='check', cls='on sm', i='w38ok')
    b.glass(1560, 300, 270, 420, '<img src="assets/media/plates/doc-laporan.png" style="width:100%;border-radius:10px;display:block">'
            '<div class="h" style="font-size:24px;margin-top:12px">50 halaman</div><div class="p" style="font-size:20px">28.426 baris kode</div>',
            t=t50 - 0.1, cls='dark', style='padding:14px', i='w38l')
    b.to('#w38k', t50 + 0.3, {'opacity': 0.45}, d=0.4)
    b.chip('Susunan kode ruwet', 1530, 760, t=at('ruwet', 641) - 0.1, ic='alert', cls='bad sm')
    b.chip('Hasil mulai berantakan', 1250, 840, t=at('berantakan', 642) - 0.25, ic='x', cls='bad sm')
    sfx(b, t50, 'impact-bass.mp3', -10)
    b.build()


def g51():
    """Penutup: 6 project kelihatan ngebosenin; callback rekaman asli kantor virtual 3D + Jarvis; tapi nyelesaiin masalah harian bisnis."""
    t0, t1 = T('g51-enam')
    b = G('g51-enam', t0, t1)
    b.fade_in = 0.5
    b.head('Kalau dilihat lagi, [6 project] tadi…', t0 + 0.15, y=70, size=50)
    for k, (ic, lab) in enumerate(PROJ):
        x = 130 + k * 280
        tt = t0 + 0.5 + k * 0.14
        b.glass(x, 640, 240, 200, f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px">{icon(ic, 52, 1.9)}'
                f'<div class="h" style="font-size:24px;text-align:center;line-height:1.2">{lab}</div></div>',
                t=tt, cls='dark pad', i=f'g51c{k}', o={'y': 30, 'ry': -20, 'z': -120})
    t_bos = at('ngebosenin dari luar', 844.5)
    b.to('#g51c0,#g51c1,#g51c2,#g51c3,#g51c4,#g51c5', t_bos, {'opacity': 0.5}, d=0.5)
    b.chip('Kelihatan ngebosenin dari luar', 730, 250, t=t_bos - 0.1, ic='eye', out=at('Gak ada yang kelihatan', 846) - 0.1)
    t_vo, t_ja = at('virtual office', 847), at('agen Jarvis', 848.5)
    tap = at('Tapi, semuanya itu', 850)
    b.to('#g51c0,#g51c1,#g51c2,#g51c3,#g51c4,#g51c5', t_vo - 0.3, {'opacity': 0.22}, d=0.4)
    b.vwin('office', 170, 150, 780, [dict(t=t_vo, a=6.5, b=10.0, until=tap)], src='office3d', t=t_vo - 0.3, title='Kantor virtual 3D',
           ry=10, rx=4, pill=OWN, pill_pos=(180, 575), out=tap - 0.1)
    b.vwin('jarvis', 1060, 160, 560, [dict(t=t_ja, a=0.0, b=1.4, until=tap - 0.1)], src='jarvis', t=t_ja - 0.3, title='Jarvis',
           ry=-12, rx=4, pill=None, out=tap - 0.1)
    for k in range(6):
        b.lit(f'#g51c{k}', tap + 0.35 + k * 0.16)
    b.to('#g51c0,#g51c1,#g51c2,#g51c3,#g51c4,#g51c5', tap + 0.3, {'opacity': 1}, d=0.4)
    b.bigt('Nyelesaiin masalah yang\n[tiap hari] dirasain bisnis', 0, 300, at('menyelesaikan masalah', 851) - 0.1, size=64, w=1920, align='center')
    sfx(b, at('menyelesaikan masalah', 851), 'chime.mp3', -9)
    b.build()


import json as _json
from core import P as _P

# detik VIDEO rekaman Claude Code (rec/out/claude-portal.mp4) — diukur dari gambar (kecerahan baris input & status per detik), BUKAN log drive.py:
# VHS sempat kehilangan frame waktu antrian render mulai, jadi log event gak lurus sama video.
CCV = {'prompt1': 0.9, 'prompt1-end': 17.2, 'kirim1': 17.6, 'tulis1': 115.6, 'selesai1': 118.6, 'prompt2': 124.6, 'prompt2-end': 128.2, 'kirim2': 128.6, 'selesai2': 145.6}


def _ev(path):
    d = _json.loads((_P / path).read_text())
    ev = d['ev'] if isinstance(d, dict) else d
    out = {}
    for e in ev:
        out.setdefault(e['e'], e['t'])
    return out


def w19():
    """Rekaman ASLI Claude Code (DATA CONTOH toko bangunan): perintah → Claude ngerjain (dipercepat) → aplikasi login Google/Microsoft."""
    t0, t1 = T('w19-claude')
    b = G('w19-claude', t0, t1)
    C = CCV
    A = _ev('rec/out/portal-app.json')
    t_jel, t_minta, t_akun = at('jelasin ke cloud', 275.5), at('Terus kamu minta', 280.3), at('loginnya pake akun', 285)
    segs = [dict(t=t0 + 0.2, a=max(0.0, C['prompt1'] - 0.6), b=C['prompt1'] + 2.0, until=t_jel - 0.1),
            dict(t=t_jel - 0.1, a=C['prompt1'] + 2.0, b=C['prompt1-end'] + 0.6, until=t_minta - 0.15),
            dict(t=t_minta - 0.15, a=C['kirim1'], b=C['tulis1'], until=t_akun - 0.5)]      # berhenti di 'Wrote 404 lines' (sebelum Claude coba buka browser & ditolak)
    vw = b.vwin('cc', 90, 130, 1060, segs, src='claude-portal', t=t0 + 0.1, title='Terminal · Claude Code', ry=8, rx=3,
                pill='REKAMAN LAYAR · Claude Code beneran, data contoh toko bangunan', pill_pos=(100, 770), out=t_akun - 0.3)
    b.chip('Jelasin bentuk datanya', 1240, 200, t=t_jel, ic='chat', cls='sm')
    b.chip('Bisa pakai Claude atau Codex', 1240, 290, t=at('kodek', 279) - 0.2, ic='sparkles', cls='sm')
    b.chip('Minta aplikasi web + halaman login', 1240, 380, t=t_minta + 0.2, ic='app', cls='on sm')
    b.el('<span class="eyb" style="position:static;display:inline-flex"><i></i>DIPERCEPAT</span>', 900, 150, t=t_minta + 0.1, i='w19fast',
         out=t_akun - 0.5, style='translate:0 0 90px')
    b.out('.chip', t_akun - 0.3)
    # aplikasi hasil Claude: halaman login (di-zoom ke kartu login) lalu dashboard
    t_pass, t_kunci = at('Jadi karyawan', 288.4), at('dikunci', 292.8)
    b.vwin('login', 520, 120, 760, [dict(t=t_akun - 0.4, a=0.2, b=A['klik'] + 0.4, until=t_pass - 0.1)], src='portal-app',
           crop=(560, 230, 800, 720), t=t_akun - 0.45, title='Portal Toko Bangunan · bikinan Claude', ry=-6, rx=3,
           pill='REKAMAN LAYAR · aplikasi hasil perintah tadi', pill_pos=(530, 900), out=t_pass)
    b.chip('Login pakai akun Google atau Microsoft kantor', 1330, 300, t=at('google', 286.5) - 0.1, ic='key', cls='on sm', out=t_pass + 0.1)
    b.vwin('dash', 240, 120, 1100, [dict(t=t_pass, a=A['dashboard'], b=A['gulir'] + 1.2, until=t1 - 0.2)], src='portal-app',
           t=t_pass - 0.05, title='Portal Toko Bangunan · dashboard', ry=6, rx=3, pill=None)
    b.chip('Gak perlu bikin password baru', 1390, 220, t=at('password baru', 289.8) - 0.2, ic='check', cls='sm')
    b.chip('Bisa dikunci: cuma dari jaringan kantor', 1390, 320, t=t_kunci - 0.1, ic='lock', cls='on sm')
    sfx(b, t_kunci, 'click-soft.mp3', -8)
    b.build()


def w20():
    """Gabungan dua data: dulu ekspor manual + Excel berjam-jam (ILUSTRASI) → sekarang satu perintah ke Claude (rekaman asli + grafik hasilnya)."""
    t0, t1 = T('w20-gabung')
    b = G('w20-gabung', t0, t1)
    C = CCV
    A = _ev('rec/out/portal-app.json')
    b.head('Atasan mau lihat [gabungan dua data]', t0 + 0.15, y=60, size=48)
    t_pj, t_st = at('penjualan percabang', 299.4), at('stok gudang', 301.5)
    b.glass(250, 220, 420, 130, f'<div class="row" style="gap:18px;align-items:center;height:100%">{icon("graph", 46, 2)}<div class="h" style="font-size:28px">Penjualan per cabang</div></div>',
            t=t_pj - 0.1, cls='dark pad', i='w20d1')
    b.el('<div style="font:700 60px Unbounded;color:#FF991C">×</div>', 720, 245, t=t_st - 0.3, a='POP', i='w20x')
    b.glass(820, 220, 420, 130, f'<div class="row" style="gap:18px;align-items:center;height:100%">{icon("box", 46, 2)}<div class="h" style="font-size:28px">Stok gudang</div></div>',
            t=t_st - 0.1, cls='dark pad', i='w20d2')
    t_ada, t_xl = at('Ada orang yang harus', 302.5), at('ngutak-atik Excel', 304.8)
    b.glass(250, 400, 990, 300,
            f'<div class="lab" style="position:static;color:#ff7b72">DULU · ILUSTRASI</div>'
            f'<div class="row" style="gap:20px;align-items:center;margin-top:22px">{icon("download", 48, 2)}<div class="h" style="font-size:30px">Ekspor data manual</div></div>'
            f'<div class="row" style="gap:20px;align-items:center;margin-top:22px" id="w20xl">{icon("clock", 48, 2)}<div class="h" style="font-size:30px">Ngutak-atik Excel <span style="color:#ff7b72">berjam-jam</span></div></div>',
            t=t_ada - 0.1, cls='dark pad', i='w20old')
    b.js(f"gsap.set('#w20xl', {{opacity:0}}); tl.to('#w20xl', {{opacity:1, duration:.3}}, {b.L(t_xl - 0.1):.3f});")
    t_now = at('Nah sekarang permintaan', 306.7)
    b.out('#w20d1,#w20d2,#w20x', t_now - 0.15)
    b.to('#w20old', t_now - 0.1, {'opacity': 0.3}, d=0.4)
    b.out('#w20old', t_now + 1.2)
    b.vwin('cc2', 1290, 200, 560, [dict(t=t_now, a=C['prompt2-end'] - 1.6, b=C['kirim2'] + 0.8, until=t_now + 1.6)], src='claude-portal',
           crop=(0, 0, 1920, 1080), t=t_now - 0.1, title='Claude Code · satu perintah', ry=-10, rx=3, pill=None)
    b.vwin('vs', 280, 330, 900, [dict(t=t_now + 1.4, a=A['vs'] - 0.2, b=A['vs'] + 1.6, until=t1 - 0.1)], src='portal-app',
           crop=(230, 250, 1460, 820), t=t_now + 1.3, title='Grafik penjualan vs stok gudang · hasil satu perintah', ry=6, rx=3,
           pill='REKAMAN LAYAR · hasil perintah kedua ke Claude', pill_pos=(290, 895))
    b.chip('Sekarang: satu perintah ke Claude', 1300, 620, t=at('satu perintah', 308.9) - 0.2, ic='sparkles', cls='on')
    b.build()


ALL = [chapters, g01, w19, w20, w23, w27, w38, g51, g54]
