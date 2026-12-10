#!/usr/bin/env python3
"""Agen 2 — Project 1 (agen CS) + awal Project 2 (portal data), 114,8–272,0 dtk:
g09-agen, g10-arah, g11-pintu, g12-tahap, g13-kb, g15-portal, a16-umkm, g17-kalender, g18-backend.
Semua waktu absolut dari at() (detik take, ejaan whisper). Gaya ikut beats_p0 (pola Nate Herk, brand DIGIFANA).
Contoh bisnis = toko online pakaian (karangan → label ILUSTRASI / DATA CONTOH). Merek (WhatsApp, Instagram, Shopee, Tokopedia,
Accurate, Jurnal) = nama teks + ikon generik, gak ada logo yang digambar."""
from core import at
from icons import icon
from kit import Face, esc
from nate import G, sfx
from timeline import T

# ═══════════════════════════ CSS bersama file ini (prefix p2) ═══════════════════════════
P2CSS = (
    # kartu kamus (BENANG MERAH: label mono ARTINYA + kalimat definisi)
    '.p2kh{display:flex;align-items:center;gap:14px}'
    '.p2kt{display:inline-flex;align-items:center;height:38px;padding:0 15px;border-radius:10px;background:#FF991C;color:#0A0A0A;'
    'font:700 19px Unbounded;letter-spacing:-.01em;white-space:nowrap;box-shadow:0 0 24px rgba(255,153,28,.4)}'
    '.p2kl{font:400 16px Mono;letter-spacing:.2em;color:rgba(255,255,255,.55)}'
    '.p2kd{margin-top:14px;font:700 30px/1.32 Inter;color:#fff}'
    # gelembung chat
    '.p2bub{position:absolute;display:inline-flex;align-items:center;gap:12px;padding:14px 22px 14px 14px;border-radius:22px 22px 22px 8px;'
    'background:linear-gradient(165deg,rgba(42,42,42,.96),rgba(20,20,20,.95));border:1.5px solid rgba(255,255,255,.14);'
    'box-shadow:inset 0 1.5px 0 rgba(255,255,255,.12),0 18px 40px rgba(0,0,0,.55);font:700 25px Inter;color:#fff;white-space:nowrap}'
    '.p2bub .bi{display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:12px;flex:none;'
    'background:rgba(255,255,255,.08);color:rgba(255,255,255,.75)}'
    '.p2bub.on{border-color:rgba(255,170,70,.9);background:linear-gradient(165deg,rgba(255,153,28,.20),rgba(30,20,10,.94));'
    'box-shadow:0 0 34px rgba(255,153,28,.32),0 18px 40px rgba(0,0,0,.55)}'
    '.p2bub.on .bi{background:#FF991C;color:#0A0A0A}'
    '.p2bub b{color:#FFC170;font-weight:700}'
    # label mono kecil
    '.p2lab{position:absolute;font:400 17px Mono;letter-spacing:.18em;text-transform:uppercase;color:rgba(255,255,255,.6);white-space:nowrap}'
    '.p2lab.am{color:#FF991C}'
    '.p2il{font:400 15px Mono;letter-spacing:.16em;color:rgba(255,255,255,.42);text-transform:uppercase}'
    # pil kecil centang
    '.p2ok{position:absolute;display:inline-flex;align-items:center;gap:9px;height:46px;padding:0 18px 0 9px;border-radius:999px;'
    'background:rgba(255,153,28,.12);border:1.5px solid rgba(255,170,70,.75);font:700 22px Inter;color:#fff;white-space:nowrap}'
    '.p2ok i{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:#FF991C;color:#0A0A0A}'
    # baris di dalam kartu
    '.p2row{display:flex;align-items:center;gap:18px}'
    '.p2h{font:600 30px/1.18 Unbounded;letter-spacing:-.025em;color:#fff}'
    '.p2s{font:400 22px/1.35 Inter;color:rgba(255,255,255,.66)}'
    '.p2n{font:700 50px/1 Unbounded;transform:skewX(-9deg)}'
    # jendela browser karangan
    '.p2win{position:absolute;inset:0;border-radius:22px;overflow:hidden;background:#0f0f10;border:1.5px solid rgba(255,255,255,.14);'
    'box-shadow:0 60px 140px rgba(0,0,0,.8),0 0 0 1px rgba(255,255,255,.04),0 0 90px rgba(255,153,28,.10)}'
    '.p2tb{position:absolute;left:0;right:0;top:0;height:54px;background:linear-gradient(#202022,#18181a);display:flex;align-items:center;gap:9px;'
    'padding:0 20px;border-bottom:1px solid rgba(255,255,255,.08)}'
    '.p2tb i{width:13px;height:13px;border-radius:50%;background:#3b3b3e;flex:none}'
    '.p2tb .u{margin-left:16px;flex:1;max-width:62%;height:32px;border-radius:9px;background:rgba(255,255,255,.06);font:400 16px Mono;'
    'color:rgba(255,255,255,.6);display:flex;align-items:center;gap:9px;padding:0 14px;white-space:nowrap;overflow:hidden}'
    '.p2bd{position:absolute;left:0;right:0;top:54px;bottom:0;overflow:hidden;background:linear-gradient(180deg,#151517,#0e0e10)}'
    '.p2kpi{border-radius:16px;background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.09);padding:14px 18px;min-width:0}'
    '.p2kpi .kl{font:400 15px Mono;letter-spacing:.1em;color:rgba(255,255,255,.52);white-space:nowrap}'
    '.p2kpi .kv{font:700 32px/1.1 Unbounded;letter-spacing:-.04em;margin-top:8px;white-space:nowrap;color:#fff}'
    '.p2kpi.hi{border-color:rgba(255,170,70,.8);background:rgba(255,153,28,.10)}.p2kpi.hi .kv{color:#FFB347}'
)

LOCK = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><rect x="5" y="11" width="14" height="10" rx="2"/>'
        '<path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>')
ARR = {'up': 'M12 20V5M5.5 11.5 12 5l6.5 6.5', 'down': 'M12 4v15M5.5 12.5 12 19l6.5-6.5', 'right': 'M4 12h15M12.5 5.5 19 12l-6.5 6.5'}
RP = "v=>'Rp'+(Math.round(v/1000)*1000).toLocaleString('id-ID')"


def arrow(d, size=46, sw=2.6):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{ARR[d]}"/></svg>')


def css(b):
    if P2CSS not in b.css:
        b.css.append(P2CSS)


# ═══════════════════════════ helper lokal ═══════════════════════════
def kamus(b, i, term, parts, times, x, y, w, t, out=None, size=30):
    """kartu kamus: istilah (pil emas) + label mono ARTINYA + definisi. parts muncul per potongan pas diucap (times absolut)."""
    css(b)
    spans = ' '.join(f'<span id="{i}d{k}">{esc(p)}</span>' for k, p in enumerate(parts))
    inner = (f'<div class="p2kh"><span class="p2kt">{esc(term)}</span><span class="p2kl">ARTINYA</span></div>'
             f'<div class="p2kd" style="font-size:{size}px">{spans}</div>')
    b.glass(x, y, w, None, inner, t=t, cls='dark pad', o={'ry': -18, 'rx': 6, 'z': -200, 'y': 30}, out=out, i=i)
    for k, tt in enumerate(times):
        b.js(f"FADE('#{i}d{k}', {b.L(tt)}, .3);")
    return i


def bubble(b, i, html_, x, y, t, ic='chat', cls='', out=None, size=25):
    """gelembung chat (teks boleh berisi <b>)."""
    css(b)
    inner = f'<span class="bi">{icon(ic, 22, 2)}</span><span>{html_}</span>'
    b.el(inner, x, y, cls=f'p2bub {cls}', t=t, a='IN', o={'y': 18, 's': .9, 'blur': 8, 'd': .35}, out=out, i=i, style=f'font-size:{size}px')
    sfx(b, t + 0.03, 'pop.mp3', -11)
    return i


def ilus_at(b, text, x, y, t, i=None):
    """label ILUSTRASI kecil nempel ke elemen karangan"""
    return b.el(esc(text), x, y, cls='ilus', t=t, a='FADE', style='bottom:auto', i=i or b.nid('il'))


def okpill(b, i, text, x, y, t, out=None):
    css(b)
    return b.el(f'<i>{icon("check", 16, 3)}</i>{esc(text)}', x, y, cls='p2ok', t=t, a='POP', o={'from': .6}, out=out, i=i)


def chiprow(b, i, chips, y, gap=36):
    """baris chip di tengah layar. chips = [(teks, ikon, cls, t)]. Id chip {i}{k}."""
    h = ''.join(f'<div class="chip {c} x" id="{i}{k}" style="position:relative"><span class="ci">{icon(ic, 28, 2)}</span><span>{tx}</span></div>'
                for k, (tx, ic, c, _) in enumerate(chips))
    b.raw(f'<div class="abs" style="left:0;top:{y}px;width:1920px;display:flex;justify-content:center;gap:{gap}px">{h}</div>')
    for k, (_, _, _, t) in enumerate(chips):
        b.js(f"IN('#{i}{k}', {b.L(t)}, {{y:20, blur:8}});")
    return [f'{i}{k}' for k in range(len(chips))]


ZC = 160              # kursor diangkat translateZ biar di depan jendela 3D; posisi dikompensasi (perspektif .g3.full 2000, origin 960 470)


def zlift(x, y, z=ZC):
    k = (2000 - z) / 2000
    return round(960 + (x - 960) * k, 1), round(470 + (y - 470) * k, 1)


G15BTN = (668, 560)   # tengah tombol 'Masuk' di layar (ukur dari snapshot)


# ═══════════════════════════ g09-agen ═══════════════════════════
def g09():
    """Kartu kamus 'AGEN CS = AI yang baca pertanyaan, nyari jawaban, terus bales sendiri' (definisi muncul per potongan) +
    3 kartu langkah sebaris (Baca pertanyaan · Cari jawaban · Bales sendiri) nyala tepat tiap kata, titik cahaya jalan antar kartu.
    Akhir: chip 'Paling gampang dipahami' + chip emas 'Hampir semua bisnis butuh'."""
    t0, t1 = T('g09-agen')
    b = G('g09-agen', t0, t1)
    css(b)
    t_ag, t_ai, t_baca = at('agent ini maksudnya', 114.8), at('AI yang bisa baca', 116), at('baca pertanyaan', 117)
    t_nyari, t_bales = at('nyari jawaban', 118.5), at('bales sendiri', 119.5)
    t_gamp, t_ham = at('paling gampang', 121.5), at('hampir semua', 122.8)
    kamus(b, 'g09k', 'AGEN CS', ['AI yang baca pertanyaan,', 'nyari jawaban,', 'terus bales sendiri.'],
          [t_ai - .1, t_nyari - .1, t_bales - .1], 360, 60, 1200, t_ag - .1)
    steps = [('eye', 'Baca pertanyaan', t_baca), ('search', 'Cari jawaban', t_nyari), ('send', 'Bales sendiri', t_bales)]
    W_, H_, Y_, X = 380, 340, 300, [270, 770, 1270]
    for k, (ic, lab, t) in enumerate(steps):
        inner = (f'<div class="abs p2n" style="left:26px;top:20px"><span class="goldtxt">{k + 1}</span></div>'
                 f'<div class="tile abs" id="g09s{k}t" style="left:{(W_ - 132) // 2}px;top:58px;width:132px;height:132px;border-radius:36px">{icon(ic, 62)}</div>'
                 f'<div class="abs p2h" style="left:16px;right:16px;top:216px;text-align:center;font-size:30px">{lab}</div>')
        b.glass(X[k], Y_, W_, H_, inner, t=t - .3, cls='solid', o={'ry': -24, 'rx': 8, 'z': -220, 'y': 60}, i=f'g09s{k}c')
        b.lit(f'#g09s{k}c, #g09s{k}t', t - .05)
        b.pulse(f'#g09s{k}c', t - .05, 1.05)
        sfx(b, t - .05, 'pop.mp3', -9)
        if k:
            xa, xb, yy = X[k - 1] + W_ + 10, X[k] - 10, Y_ + H_ / 2
            wid = b.wire(f'M{xa} {yy:.0f} L{xb} {yy:.0f}', t - .5, dur=.35)
            b.wire(f'M{xb - 16} {yy - 13:.0f} L{xb} {yy:.0f} L{xb - 16} {yy + 13:.0f}', t - .2, dur=.15)
            b.raw(f'<div class="pulse" id="g09p{k}"></div>')
            b.js(f"TRAVEL('#g09p{k}', '#{wid}', {b.L(t - .45)}, .4);")
    chiprow(b, 'g09c', [('Paling gampang dipahami', 'check', '', t_gamp - .12), ('Hampir semua bisnis butuh', 'users', 'on', t_ham - .1)], 730)
    sfx(b, t_ham - .05, 'chime.mp3', -11)
    b.ilus('ILUSTRASI CARA KERJA', t_baca)
    b.build()


# ═══════════════════════════ g10-arah ═══════════════════════════
def g10():
    """Ubin bot 'Agen CS' di tengah. Kiri: 'KE LUAR · Pelanggan' + gelembung harga & ongkir. Kanan: 'KE DALAM · Karyawan' +
    gelembung SOP retur / sisa cuti / cara pakai aplikasi kasir. Tiap gelembung muncul tepat kata. ILUSTRASI."""
    t0, t1 = T('g10-arah')
    b = G('g10-arah', t0, t1)
    css(b)
    t_ag, t_pel, t_ada = at('agent CS nggak', 124.7), at('pelanggan aja', 125.9), at('ada agent juga', 126.8)
    t_hd1, t_bal = at('menghadap keluar', 127.9), at('bales pertanyaan pelanggan', 129.5)
    t_harga, t_kirim = at('harga atau', 131), at('pengiriman', 131.5)
    t_hd2, t_jawab = at('menghadap ke dalam', 133.3), at('jawab pertanyaan karyawan', 136.3)
    t_sop, t_cuti, t_cara = at('SOP', 137.8), at('aturan cuti', 138.4), at('cara pakai aplikasi', 139.5)
    b.head('Agen CS gak harus buat [pelanggan] aja', t_ag - .1, y=52, size=56, hl=t_pel - .05)
    bot = (f'<div class="tile on" id="g10bt" style="width:200px;height:200px;border-radius:54px;margin:0 auto">{icon("bot", 100)}</div>'
           f'<div class="p2h" style="margin-top:20px;text-align:center;font-size:34px">Agen CS</div>')
    b.el(bot, 800, 410, 320, None, cls='abs', t=t_ag + .3, a='IN', o={'y': 0, 's': .6, 'blur': 14, 'd': .55}, i='g10b')
    sfx(b, t_ag + .3, 'whoosh-short.mp3', -10)
    b.pulse('#g10bt', t_ada, 1.08)

    def side(i, x, ic, k, name, t):
        inner = (f'<div class="p2row"><span class="tile on" id="{i}t" style="width:96px;height:96px;border-radius:28px">{icon(ic, 48)}</span>'
                 f'<div><div class="p2lab am" style="position:static">{k}</div><div class="p2h" style="font-size:38px;margin-top:6px">{name}</div></div></div>')
        b.el(inner, x, 330, cls='abs', t=t, a='IN', o={'y': 20, 'blur': 10}, i=i)

    # ke luar (kiri)
    wl = b.wire('M856 510 C740 510 640 378 506 378', t_hd1 - .25, dur=.45)
    b.wire('M524 366 L506 378 L524 390', t_hd1 + .1, dur=.15)
    side('g10L', 100, 'users', 'KE LUAR', 'Pelanggan', t_hd1 - .05)
    b.raw('<div class="pulse" id="g10p0"></div><div class="pulse" id="g10p1"></div>')
    b.js(f"TRAVEL('#g10p0', '#{wl}', {b.L(t_bal)}, .55);")
    bubble(b, 'g10q0', 'Harganya berapa, Kak?', 100, 470, t_harga - .15, size=28)
    bubble(b, 'g10q1', 'Ongkir ke Medan berapa hari?', 100, 572, t_kirim - .1, size=28)
    # ke dalam (kanan)
    wr = b.wire('M1064 510 C1180 510 1190 378 1272 378', t_hd2 - .25, dur=.45)
    b.wire('M1254 366 L1272 378 L1254 390', t_hd2 + .1, dur=.15)
    side('g10R', 1290, 'user', 'KE DALAM', 'Karyawan', t_hd2 - .05)
    b.js(f"TRAVEL('#g10p1', '#{wr}', {b.L(t_jawab)}, .55);")
    b.to('#g10L, #g10q0, #g10q1', t_hd2 - .1, {'opacity': .42}, .4)
    bubble(b, 'g10r0', 'SOP retur gimana?', 1290, 470, t_sop - .15, size=28)
    bubble(b, 'g10r1', 'Sisa cuti saya berapa?', 1290, 572, t_cuti - .15, size=28)
    bubble(b, 'g10r2', 'Cara pakai aplikasi kasir?', 1290, 674, t_cara - .15, size=28)
    b.ilus('ILUSTRASI', t_harga)
    b.build()


# ═══════════════════════════ g11-pintu ═══════════════════════════
def g11():
    """Fase 1: 'Langkah 1 · Cari tahu pelanggan nanya lewat mana' + 6 pintu (ubin kaca berdiri) muncul tepat nama:
    Email CS (pil 'Udah rapi' / 'Dibantu AI') · WhatsApp · DM Instagram · Chat Shopee · Chat Tokopedia · Telepon.
    Fase 2: 'Pelanggan gak nanya lewat satu pintu aja' → semua pintu nyala pas 'semua platform'.
    Fase 3: pintu naik, garis dari tiap pintu ke kartu 'Admin CS', gelembung terbang, notifikasi 3 → 47;
    'pindah-pindah aplikasi' = sorotan loncat antar pintu + chip merah. ILUSTRASI."""
    t0, t1 = T('g11-pintu')
    b = G('g11-pintu', t0, t1)
    css(b)
    t_lang, t_lewat = at('Langkah pertama', 141.2), at('lewat mana', 145)
    t_email, t_rapi, t_bant = at('email CS-nya', 146.5), at('rapi', 147.5), at('dibantu', 148.5)
    t_tapi, t_wa, t_dm = at('Tapi pelanggan juga', 149.9), at('WhatsApp', 151.8), at('DM Instagram', 152.4)
    t_shop, t_toko, t_nelf = at('Shopee', 154), at('Tokopedia', 154.8), at('nelfon', 156.5)
    t_skrg, t_satu = at('Sekarang pelanggan', 157.4), at('satu pintu', 159.4)
    t_semua, t_akib = at('semua platform', 161.4), at('akibatnya', 162.4)
    t_pert, t_arah, t_adm = at('pertanyaan juga datang', 163.2), at('semua arah', 164.6), at('Admin CS', 165.2)
    t_pind, t_hari = at('pindah-pindah', 166.2), at('seharian', 167.3)
    # ── fase 1: judul + pintu
    h1 = b.head('Cari tahu pelanggan nanya [lewat mana]', t_lang - .1, eyebrow='Langkah pertama', num='1', y=50, size=56, hl=t_lewat - .05)
    DW, DH, DG, DY = 260, 360, 24, 300
    X0 = 960 - (6 * DW + 5 * DG) // 2
    doors = [('mail', 'Email CS', t_email), ('wa', 'WhatsApp', t_wa), ('insta', 'DM Instagram', t_dm),
             ('box', 'Chat Shopee', t_shop), ('box', 'Chat Tokopedia', t_toko), ('phone', 'Telepon', t_nelf)]
    b.raw(f'<div class="abs p3" id="g11row" style="left:0;top:0;width:1920px;height:1080px;transform-origin:960px {DY}px">')
    for k, (ic, name, t) in enumerate(doors):
        inner = (f'<div class="tile" id="g11d{k}t" style="position:absolute;left:{(DW - 124) // 2}px;top:52px;width:124px;height:124px;border-radius:34px">{icon(ic, 60)}</div>'
                 f'<div class="abs p2h" style="left:14px;right:14px;top:206px;text-align:center;font-size:28px;line-height:1.2">{name}</div>')
        b.glass(X0 + k * (DW + DG), DY, DW, DH, inner, t=t - .2, cls='solid', o={'ry': -26, 'rx': 8, 'z': -220, 'y': 50}, i=f'g11d{k}')
        b.pulse(f'#g11d{k}t', t + .1, 1.1)
        sfx(b, t - .15, 'pop.mp3', -9)
    b.raw('</div>')
    b.lit('#g11d0, #g11d0t', t_email)
    b.unlit('#g11d0, #g11d0t', t_tapi - .1)
    okpill(b, 'g11ok0', 'Udah rapi', X0 + 18, DY + DH + 26, t_rapi - .1, out=t_skrg - .25)
    okpill(b, 'g11ok1', 'Dibantu AI', X0 + 18, DY + DH + 84, t_bant - .1, out=t_skrg - .25)
    b.to('#g11ok0, #g11ok1', t_tapi - .1, {'opacity': .5}, .35)
    b.out(f'#{h1}', t_skrg - .25)
    # ── fase 2: bukan satu pintu
    h2 = b.head('Pelanggan gak nanya lewat [satu pintu] aja', t_skrg - .05, y=78, size=56, hl=t_satu - .05)
    ids = ', '.join(f'#g11d{k}, #g11d{k}t' for k in range(6))
    for k in range(6):
        b.lit(f'#g11d{k}, #g11d{k}t', t_semua - .25 + k * .07)
    sfx(b, t_semua - .2, 'chime.mp3', -11)
    b.out(f'#{h2}', t_akib - .2)
    # ── fase 3: dari semua arah ke Admin CS
    b.unlit(ids, t_akib)
    S, DYN = .78, -190
    b.to('#g11row', t_akib - .1, {'y': DYN, 'scale': S}, .7, 'power3.inOut')
    bot_y = DY + DH * S + DYN                      # bawah pintu setelah naik
    AX, AY = 960, 660                              # tengah kartu Admin CS
    adm = (f'<div class="p2row" style="height:100%;justify-content:center"><span class="tile" id="g11at" style="width:96px;height:96px;border-radius:28px">{icon("user", 48)}</span>'
           f'<div class="p2h" style="font-size:34px;white-space:nowrap">Admin CS</div></div>'
           f'<div class="abs" id="g11nb" style="right:-18px;top:-20px;min-width:60px;height:60px;padding:0 14px;border-radius:30px;background:#FF5A4E;'
           f'display:flex;align-items:center;justify-content:center;font:700 26px Unbounded;color:#fff;box-shadow:0 0 0 5px #0A0A0A,0 0 28px rgba(255,90,78,.7)">'
           f'<span id="g11n">3</span></div>')
    b.glass(AX - 200, AY - 80, 400, 160, adm, t=t_pert - .35, cls='solid', o={'ry': 0, 'rx': -20, 'z': -200, 'y': 50}, i='g11a', style='padding:0 26px')
    b.count('#g11n', t_pert, 3, 47, 1.7, 'int')
    for k in range(6):
        cx = 960 + (X0 + k * (DW + DG) + DW / 2 - 960) * S
        wid = b.wire(f'M{cx:.0f} {bot_y + 8:.0f} C{cx:.0f} {bot_y + 110:.0f} {AX} {AY - 190} {AX} {AY - 84}', t_pert - .25 + k * .05, dur=.45)
        b.raw(f'<div class="abs" id="g11f{k}" style="left:-21px;top:-21px;width:42px;height:42px;border-radius:14px;background:#FF991C;color:#0A0A0A;'
              f'display:flex;align-items:center;justify-content:center;box-shadow:0 0 20px rgba(255,153,28,.7)">{icon("chat", 22, 2.2)}</div>')
        for j, base in enumerate((t_pert + .1, t_arah - .25)):
            b.js(f"TRAVEL('#g11f{k}', '#{wid}', {b.L(base + ((k * 37 + j * 23) % 6) * .09)}, .55);")
    b.pulse('#g11a', t_adm, 1.06)
    b.lit('#g11at', t_adm)
    # sorotan loncat antar pintu
    RW, RH = DW * S, DH * S
    rx0 = 960 + (X0 - 960) * S
    b.raw(f'<div class="abs x" id="g11hl" style="left:{rx0 - 7:.0f}px;top:{DY + DYN - 7}px;width:{RW + 14:.0f}px;height:{RH + 14:.0f}px;border-radius:30px;'
          f'border:3px solid #FF991C;box-shadow:0 0 36px rgba(255,153,28,.6),inset 0 0 24px rgba(255,153,28,.18)"></div>')
    b.js(f"FADE('#g11hl', {b.L(t_pind - .15)}, .12);")
    for j, d in enumerate([3, 1, 5, 0, 4, 2, 5, 1]):
        b.js(f"tl.to('#g11hl', {{x:{d * (DW + DG) * S:.1f}, duration:.09, ease:'power2.out'}}, F({b.L(t_pind - .05 + j * .15)}));")
    b.lit('#g11at', t_pind, 'bad')
    chiprow(b, 'g11c', [('Pindah-pindah aplikasi seharian', 'refresh', 'bad', t_pind - .1)], 792)
    sfx(b, t_pind - .05, 'click-soft.mp3', -8)
    b.ilus('ILUSTRASI', t_email)
    b.build()


# ═══════════════════════════ g12-tahap ═══════════════════════════
def g12():
    """'Mulai dari yang terkecil' + 3 kartu anak tangga naik 3D: 1 Email CS (paling jelas, centang 'Udah jalan') ·
    2 Chat marketplace · 3 Telepon → pil emas 'Dipegang AI suara' (ikon telepon berubah jadi mic). ILUSTRASI."""
    t0, t1 = T('g12-tahap')
    b = G('g12-tahap', t0, t1)
    css(b)
    t_mak, t_kecil = at('Makanya', 168), at('terkecil', 170.7)
    t_email, t_jelas, t_jalan = at('email CS', 172.9), at('paling jelas', 174.4), at('Setelah jalan', 175) + .26
    t_tamb, t_kew, t_tel = at('tambahin chat', 176), at('kewalahan', 177.8), at('telepon', 178.5)
    t_dip = at('dipegang', 180.4)
    b.head('Mulai dari yang [terkecil]', t_mak, eyebrow='Proyek agen CS', y=50, size=60, hl=t_kecil - .05)
    W_, H_ = 540, 236
    pos = [(110, 612), (690, 456), (1270, 300)]
    steps = [('mail', 'Email CS', 'karena paling jelas', t_email, t_jelas),
             ('box', 'Chat marketplace', 'ditambah setelah email jalan', t_tamb, t_tamb + .5),
             ('phone', 'Telepon', 'kalau CS-nya kewalahan', t_tel - .5, t_kew)]
    for k, (ic, lab, sub, t, ts) in enumerate(steps):
        x, y = pos[k]
        if k == 2:
            tile = (f'<div class="tile" id="g12s2t" style="position:relative;width:112px;height:112px;border-radius:32px">'
                    f'<span class="abs" id="g12ph" style="display:flex">{icon("phone", 54)}</span>'
                    f'<span class="abs" id="g12mc" style="display:flex">{icon("mic", 54)}</span></div>')
        else:
            tile = f'<div class="tile" id="g12s{k}t" style="width:112px;height:112px;border-radius:32px">{icon(ic, 54)}</div>'
        inner = (f'<div class="p2row" style="height:100%;gap:26px">{tile}'
                 f'<div style="min-width:0"><div class="p2lab am" style="position:static">LANGKAH {k + 1}</div>'
                 f'<div class="p2h" style="margin-top:8px;font-size:32px">{lab}</div>'
                 f'<div class="p2s" id="g12s{k}s" style="margin-top:8px">{sub}</div></div></div>')
        b.glass(x, y, W_, H_, inner, t=t - .25, cls='solid', o={'ry': -22, 'rx': 10, 'z': -240, 'y': 90}, i=f'g12s{k}', style='padding:0 32px')
        b.js(f"IN('#g12s{k}s', {b.L(ts - .1)}, {{y:12, blur:6}});")
        b.lit(f'#g12s{k}, #g12s{k}t', t - .05)
        sfx(b, t - .2, 'whoosh-short.mp3', -11)
        if k:
            px, py = pos[k - 1]
            wid = b.wire(f'M{px + W_ + 4} {py + H_ / 2:.0f} C{px + W_ + 30} {py + H_ / 2:.0f} {x - 30} {y + H_ / 2:.0f} {x - 4} {y + H_ / 2:.0f}', t - .45, dur=.35)
            b.raw(f'<div class="pulse" id="g12p{k}"></div>')
            b.js(f"TRAVEL('#g12p{k}', '#{wid}', {b.L(t - .4)}, .4);")
        if k == 1:
            b.unlit('#g12s0, #g12s0t', t - .05)
        if k == 2:
            b.unlit('#g12s1, #g12s1t', t - .05)
    okpill(b, 'g12ok', 'Udah jalan', 110 + W_ - 206, 612 - 24, t_jalan - .1)
    # telepon → AI suara
    b.js(f"gsap.set('#g12mc', {{autoAlpha:0}}); FOUT('#g12ph', {b.L(t_dip - .1)}, .2); POP('#g12mc', {b.L(t_dip - .05)}, {{from:.4}});")
    b.pulse('#g12s2', t_dip - .05, 1.05)
    b.chip('Dipegang AI suara', 1290, 300 + H_ + 24, t=t_dip - .1, ic='mic', cls='on', i='g12ch')
    sfx(b, t_dip - .05, 'chime.mp3', -11)
    b.ilus('ILUSTRASI', t_email)
    b.build()


# ═══════════════════════════ g13-kb ═══════════════════════════
def g13():
    """'Semua agen pakai knowledge base yang sama': kotak KNOWLEDGE BASE di tengah + kartu kamus; 4 isi (Daftar harga · SOP ·
    Kebijakan retur · Pertanyaan yang sering ditanya) muncul tepat kata; kiri 'AI chat', kanan 'AI telepon'; jawaban SAMA
    'Kemeja L: Rp149.000' di keduanya; 'harganya berubah' → KB Rp149.000 → Rp159.000, dua jawaban ikut berubah serentak;
    akhir 'Itu contoh integrasi'. ILUSTRASI · DATA CONTOH."""
    t0, t1 = T('g13-kb')
    b = G('g13-kb', t0, t1)
    css(b)
    t_tapi, t_semua, t_kb = at('Tapi kuncinya', 182.3), at('semua agent', 183.3), at('knowledge base yang sama', 184.3)
    t_kb2, t_kump, t_peg = at('Knowledge base itu', 185.5), at('kumpulan informasi', 186.2), at('pegangan', 187.6)
    t_daf, t_sop, t_ret, t_pert = at('daftar harga', 189.5), at('SOP', 190.3), at('kebijakan retur', 190.8), at('pertanyaan yang paling sering', 192.3)
    t_jadi, t_bal, t_ngg = at('Jadi AI', 195), at('bales cat', 195.8), at('ngangkat telepon', 197)
    t_jaw, t_harg, t_ganti, t_satu = at('jawaban yang sama', 197.9), at('harganya berubah', 199.5), at('ganti di satu', 200.6), at('satu tempat', 201.2)
    t_int = at('integrasi', 202.5)
    b.head('Semua agen pakai [knowledge base yang sama]', t_tapi + .05, eyebrow='Kuncinya', y=46, size=52, hl=t_kb + .2)
    # kotak knowledge base
    rows = [('tag', 'Daftar harga', t_daf), ('rule', 'SOP', t_sop), ('undo', 'Kebijakan retur', t_ret), ('help', 'Pertanyaan yang sering ditanya', t_pert)]
    rh = ''
    for k, (ic, lab, _) in enumerate(rows):
        val = '<span class="g13pv">Kemeja L · <b id="g13v">Rp149.000</b></span>' if k == 0 else ''
        rh += f'<div class="g13rw" id="g13r{k}"><span class="g13ri">{icon(ic, 24, 2)}</span><span>{lab}</span>{val}</div>'
    kb = (f'<div class="p2row"><span class="tile on" style="width:72px;height:72px;border-radius:22px">{icon("db", 38)}</span>'
          f'<div class="p2h" style="font-size:28px">KNOWLEDGE BASE</div></div>{rh}')
    b.glass(630, 232, 660, None, kb, t=t_kb - .15, cls='solid on', o={'ry': 0, 'rx': 16, 'z': -260, 'y': 60}, i='g13kb', style='padding:26px 28px 24px')
    b.css.append('.g13rw{display:flex;align-items:center;gap:16px;height:70px;margin-top:12px;padding:0 18px 0 12px;border-radius:16px;'
                 'background:rgba(255,255,255,.045);border:1.5px solid rgba(255,255,255,.09);font:700 25px Inter;color:#fff;white-space:nowrap}'
                 '.g13ri{display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:12px;flex:none;'
                 'background:rgba(255,153,28,.14);border:1.5px solid rgba(255,153,28,.5);color:#FF991C}'
                 '.g13pv{margin-left:auto;font:400 21px Inter;color:rgba(255,255,255,.7)}.g13pv b{font-weight:700;color:#FFC170}'
                 '.g13rw.on{border-color:rgba(255,170,70,.95);background:rgba(255,153,28,.14);box-shadow:0 0 30px rgba(255,153,28,.3)}')
    for k, (_, _, t) in enumerate(rows):
        b.js(f"IN('#g13r{k}', {b.L(t - .12)}, {{x:-24, y:0, blur:8, d:.35}});")
        sfx(b, t - .1, 'pop.mp3', -11)
    # agen kiri & kanan
    def agent(i, x, ic, name, sub):
        inner = (f'<div class="p2row"><span class="tile" id="{i}t" style="width:92px;height:92px;border-radius:26px">{icon(ic, 46)}</span>'
                 f'<div><div class="p2h">{name}</div><div class="p2s" style="margin-top:4px">{sub}</div></div></div>')
        b.glass(x, 262, 380, 184, inner, t=t_semua - .1, cls='dark', o={'ry': 0, 'rx': 14, 'z': -200, 'y': 40}, i=i, style='padding:0 26px;display:flex;align-items:center')
    agent('g13a0', 90, 'chat', 'AI chat', 'bales chat')
    agent('g13a1', 1450, 'phone', 'AI telepon', 'ngangkat telepon')
    wl = b.wire('M626 354 L474 354', t_kb, dur=.35)
    wr = b.wire('M1294 354 L1446 354', t_kb, dur=.35)
    b.raw('<div class="pulse" id="g13p0"></div><div class="pulse" id="g13p1"></div>')
    kamus(b, 'g13k', 'KNOWLEDGE BASE', ['Kumpulan informasi', 'yang jadi pegangan AI buat jawab.'], [t_kump - .1, t_peg - .1],
          380, 762, 1160, t_kb2 - .1, out=t_jadi - .2)
    # jawaban yang sama
    b.lit('#g13a0, #g13a0t', t_bal - .1)
    b.lit('#g13a1, #g13a1t', t_ngg - .05)
    for k, w_ in enumerate((wl, wr)):
        b.js(f"TRAVEL('#g13p{k}', '#{w_}', {b.L(t_jaw - .35)}, .4); TRAVEL('#g13p{k}', '#{w_}', {b.L(t_ganti + .05)}, .4);")
    bubble(b, 'g13b0', 'Kemeja L: <b id="g13b0v">Rp149.000</b>', 90, 482, t_jaw - .05, ic='chat', cls='on', size=27)
    bubble(b, 'g13b1', 'Kemeja L: <b id="g13b1v">Rp149.000</b>', 1450, 482, t_jaw - .05, ic='mic', cls='on', size=27)
    b.el('JAWABANNYA SAMA', 94, 572, cls='p2lab am', t=at('sama', 198.5) - .1, a='FADE', i='g13sm0')
    b.el('JAWABANNYA SAMA', 1454, 572, cls='p2lab am', t=at('sama', 198.5) - .1, a='FADE', i='g13sm1')
    b.pulse('#g13b0, #g13b1', at('sama', 198.5) - .05, 1.06)
    # harga berubah: ganti di satu tempat
    b.out('#g13sm0, #g13sm1', t_harg - .1)
    b.lit('#g13r0', t_harg - .1)
    b.count('#g13v', t_harg + .2, 149000, 159000, .6, RP)
    b.pulse('#g13r0', t_harg + .3, 1.05)
    sfx(b, t_harg + .25, 'click-soft.mp3', -8)
    b.count('#g13b0v', t_satu, 149000, 159000, .45, RP)
    b.count('#g13b1v', t_satu, 149000, 159000, .45, RP)
    b.pulse('#g13b0, #g13b1', t_satu + .2, 1.08)
    b.el('BERUBAH SERENTAK', 94, 572, cls='p2lab am', t=t_satu + .1, a='FADE', i='g13sr0')
    b.el('BERUBAH SERENTAK', 1454, 572, cls='p2lab am', t=t_satu + .1, a='FADE', i='g13sr1')
    sfx(b, t_satu + .05, 'chime.mp3', -11)
    b.bigt('Itu contoh [integrasi] yang saya maksud', 0, 790, t_int - .3, size=52, w=1920, align='center')
    b.ilus('ILUSTRASI · DATA CONTOH', t_daf)
    b.build()


# ═══════════════════════════ g15-portal ═══════════════════════════
def g15():
    """Jendela browser 3D karangan: form login ('Masuk' diklik kursor pas 'login') → dashboard satu halaman (Penjualan hari ini ·
    Pesanan · Stok menipis · Piutang + grafik). Kanan: kartu kamus 'PORTAL DATA' (per potongan) + chip Pemilik bisnis / Karyawan.
    DATA CONTOH. fade_out ke muka (a16)."""
    t0, t1 = T('g15-portal')
    b = G('g15-portal', t0, t1)
    css(b)
    b.fade_out = 0.5
    t_yai, t_hal, t_temp = at('Yaitu halaman', 211.4), at('halaman web', 211.6), at('Tempat pemilik', 212.7)
    t_pem, t_kar, t_login = at('pemilik bisnis', 213), at('karyawan', 214), at('login', 214.9)
    t_ter, t_lih, t_data = at('Terus lihat', 215.4), at('lihat data', 215.8), at('data bisnisnya', 216.1)
    WX, WY, WW, WH = 150, 140, 980, 660
    login = (f'<div class="abs" id="g15lg" style="left:{(WW - 470) // 2}px;top:70px;width:470px">'
             f'<div class="p2h" style="font-size:30px;text-align:center">Masuk ke portal</div>'
             f'<div class="g15fl">EMAIL</div><div class="g15in">••••••••@••••••</div>'
             f'<div class="g15fl">KATA SANDI</div><div class="g15in">••••••••••</div>'
             f'<div class="btn" id="g15btn" style="display:flex;width:100%;height:60px;margin-top:28px;font-size:24px">Masuk</div></div>')
    kp = [('PENJUALAN HARI INI', 'Rp4.250.000', 'g15v0', True), ('PESANAN', '38', 'g15v1', False),
          ('STOK MENIPIS', '5 produk', 'g15v2', False), ('PIUTANG', 'Rp12.400.000', 'g15v3', False)]
    cells = ''.join(f'<div class="p2kpi{" hi" if hi else ""}" id="g15k{k}"><div class="kl">{lab}</div><div class="kv" id="{vid}">{v}</div></div>'
                    for k, (lab, v, vid, hi) in enumerate(kp))
    bars = [62, 80, 54, 96, 72, 110, 128]
    bh = ''.join(f'<div class="g15bar" id="g15b{k}" style="height:{h}px"></div>' for k, h in enumerate(bars))
    dash = (f'<div class="abs" id="g15db" style="inset:0;padding:24px 28px">'
            f'<div class="p2row" style="gap:14px"><span class="tile on" style="width:48px;height:48px;border-radius:14px">{icon("dash", 26)}</span>'
            f'<span style="font:700 25px Inter">Portal data · Toko kamu</span><span class="p2il" style="margin-left:auto">DATA CONTOH</span></div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px">{cells}</div>'
            f'<div class="p2kpi" style="margin-top:14px;padding-bottom:12px"><div class="kl">PENJUALAN 7 HARI TERAKHIR</div>'
            f'<div style="display:flex;align-items:flex-end;gap:18px;height:132px;margin-top:10px">{bh}</div></div></div>')
    win = (f'<div class="p2win x" id="g15w"><div class="p2tb"><i></i><i></i><i></i><div class="u">{LOCK}portal data · toko kamu</div></div>'
           f'<div class="p2bd">{login}{dash}</div></div>')
    b.raw(f'<div class="abs p3" id="g15ws" style="left:{WX}px;top:{WY}px;width:{WW}px;height:{WH}px;transform:rotateY(6deg) rotateX(3deg)">{win}</div>')
    b.css.append('.g15fl{margin-top:22px;font:400 15px Mono;letter-spacing:.16em;color:rgba(255,255,255,.5)}'
                 '.g15in{margin-top:8px;height:58px;border-radius:14px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.14);'
                 'display:flex;align-items:center;padding:0 18px;font:400 24px Mono;letter-spacing:.08em;color:rgba(255,255,255,.8)}'
                 '.g15bar{flex:1;border-radius:8px 8px 3px 3px;background:linear-gradient(180deg,#FFB347,#FF991C);transform-origin:50% 100%;'
                 'box-shadow:0 0 18px rgba(255,153,28,.3)}')
    b.js(f"IN3('#g15w', {b.L(max(t_yai - .2, t0 + .12))}, {{ry:-28, rx:10, z:-320, y:60, d:.7}});"
         f"tl.fromTo('#g15ws', {{rotationY:4.5, rotationX:3.4}}, {{rotationY:7.5, rotationX:2.6, duration:DUR, ease:'sine.inOut', immediateRender:false}}, 0);")
    sfx(b, max(t_yai - .2, t0 + .12), 'whoosh-short.mp3', -9)
    b.js(f"gsap.set('#g15lg, #g15db', {{autoAlpha:0}}); IN('#g15lg', {b.L(t_temp - .15)}, {{y:24, blur:8}});")
    # kursor klik Masuk
    c = b.cursor(*zlift(1060, 760), t=t_kar - .5)
    b.css.append(f'#{c}, #{c}r{{translate:0 0 {ZC}px}}')       # di depan jendela 3D (tanpa ini kursor ketutup jendela)
    b.move(c, t_kar - .3, *zlift(*G15BTN), d=.7)
    b.click(c, t_login - .05, '#g15btn')
    b.out(f'#{c}', t_ter - .2)
    b.js(f"OUT('#g15lg', {b.L(t_ter - .25)}, {{y:-20}}); FADE('#g15db', {b.L(t_ter - .1)}, .3);"
         f"IN('#g15k0, #g15k1, #g15k2, #g15k3', {b.L(t_ter)}, {{y:18, blur:6, st:.08, d:.35}});"
         f"gsap.set('.g15bar', {{scaleY:0}}); tl.to('.g15bar', {{scaleY:1, duration:.4, ease:'power2.out', stagger:.05}}, F({b.L(t_data - .1)}));")
    b.count('#g15v0', t_lih - .1, 0, 4250000, .8, RP)
    b.count('#g15v1', t_lih - .1, 0, 38, .8, 'int')
    b.count('#g15v3', t_lih - .1, 0, 12400000, .8, RP)
    ilus_at(b, 'ILUSTRASI · DATA CONTOH', WX + 10, WY + WH + 28, t_temp)
    # kamus + peran
    kamus(b, 'g15k', 'PORTAL DATA', ['Halaman web sederhana', 'buat login,', 'terus lihat data bisnis di satu tempat.'],
          [t_hal - .1, t_login - .1, t_lih - .1], 1230, 190, 610, t_yai - .1, size=30)
    b.chip('Pemilik bisnis', 1230, 560, t=t_pem - .12, ic='user', i='g15c0')
    b.chip('Karyawan', 1230, 652, t=t_kar - .12, ic='users', i='g15c1')
    b.build()


# ═══════════════════════════ a16-umkm (muka) ═══════════════════════════
SHADE = ('linear-gradient(90deg,rgba(6,6,6,.74) 0%,rgba(6,6,6,.3) 21%,rgba(6,6,6,0) 30%,rgba(6,6,6,0) 70%,'
         'rgba(6,6,6,.34) 76%,rgba(6,6,6,.78) 100%)')


def _shade(f, i, t):
    """bayangan sisi muka, didorong ke belakang (translateZ) biar kartu yang masuk miring gak 'tenggelam' di belakangnya (port acuan 2 DES)."""
    f.body.insert(0, f'<div id="{i}" class="shade" style="background:{SHADE};transform-origin:650px 480px;transform:translateZ(-700px) scale(1.42)"></div>')
    f.js(f"FADE('#{i}', {f.L(t)}, 0.5); FOUT('#{i}', {round(f.dur - 0.4, 3)}, 0.35);")


def a16():
    """Muka. Kiri: kartu 'Perusahaan besar → hal yang udah biasa' (redup pas 'tapi'), diganti kartu 'ALASANNYA' (data kepisah-pisah,
    aplikasinya gak saling nyambung). Kanan: kartu emas 'Bisnis kecil dan menengah → salah satu permintaan paling sering muncul'."""
    t0, t1 = T('a16-umkm')
    f = Face('a16-umkm', t0, t1)
    css(f)
    _shade(f, 'a16sh', t0 + .05)
    t_per, t_udah, t_tapi = at('perusahaan besar', 219.2), at('udah biasa', 222), at('Tapi buat', 223.3)
    t_pem, t_perm, t_ser = at('pemilik bisnis kecil', 224), at('permintaan', 226.3), at('paling sering', 227)
    t_alas, t_kep, t_apl, t_nyam = at('Alasannya', 228), at('kepisah-pisah', 229.6), at('aplikasinya gak', 230.7), at('nyambung', 231.8)
    big = (f'<span class="tile" id="a16t0" style="width:84px;height:84px;border-radius:24px">{icon("server", 42)}</span>'
           f'<div class="p2h" style="margin-top:20px;font-size:31px">Perusahaan besar</div>'
           f'<div class="p2s" id="a16s0" style="margin-top:12px;font-size:25px">Ini hal yang udah biasa</div>')
    f.glass(48, 262, 392, None, big, t=t_per - .2, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a16c0', out=t_alas - .2)
    f.js(f"IN('#a16s0', {f.L(t_udah - .12)}, {{y:12, blur:6}});")
    f.to('#a16c0', t_tapi - .05, {'opacity': .42}, .4)
    small = (f'<span class="tile on" id="a16t1" style="width:84px;height:84px;border-radius:24px">{icon("box", 42)}</span>'
             f'<div class="p2h" style="margin-top:20px;font-size:31px">Bisnis kecil dan menengah</div>'
             f'<div style="height:1.5px;background:rgba(255,255,255,.1);margin:20px 0 16px"></div>'
             f'<div class="p2s" id="a16s1" style="font-size:25px;color:#fff">Salah satu permintaan yang '
             f'<span class="hlw" id="a16h"><i></i><b>paling sering muncul</b></span></div>')
    f.glass(1462, 214, 418, None, small, t=t_pem - .2, cls='dark pad on', o={'ry': 26, 'rx': 6, 'z': -200, 'y': 30}, i='a16c1')
    f.js(f"IN('#a16s1', {f.L(t_perm - .15)}, {{y:12, blur:6}}); HLW('#a16h', {f.L(t_ser - .05)});")
    sfx(f, t_pem - .15, 'whoosh-short.mp3', -11)
    sfx(f, t_ser, 'chime.mp3', -12)
    why = (f'<div class="p2lab am" style="position:static">ALASANNYA</div>'
           f'<div class="a16rw" id="a16r0"><span class="xk">{icon("x", 20, 2.6)}</span><span>Data kepisah-pisah</span></div>'
           f'<div class="a16rw" id="a16r1"><span class="xk">{icon("x", 20, 2.6)}</span><span>Aplikasinya gak saling nyambung</span></div>')
    f.glass(48, 300, 392, None, why, t=t_alas - .05, cls='dark pad', o={'ry': -26, 'rx': 6, 'z': -200, 'y': 30}, i='a16c2')
    f.css.append('.a16rw{display:flex;align-items:flex-start;gap:14px;margin-top:18px;font:700 26px/1.3 Inter;color:#fff}'
                 '.a16rw .xk{margin-top:2px}')
    f.js(f"IN('#a16r0', {f.L(t_kep - .15)}, {{y:14, blur:6}}); IN('#a16r1', {f.L(t_apl - .12)}, {{y:14, blur:6}});")
    f.pulse('#a16r1', t_nyam - .05, 1.04)
    sfx(f, t_kep - .1, 'pop.mp3', -11)
    f.build()


# ═══════════════════════════ g17-kalender ═══════════════════════════
def g17():
    """Kalender 3D satu bulan (30 hari, karangan): hari-hari jadi '?' berurutan pas 'dari hari ke hari'; tanggal 30 nyala emas
    'Laporan bulanan'. Kanan fase A: baru tahu angka lengkapnya waktu Laporan bulanan · Laporan tahunan · Ngobrol sama orang
    keuangan (beberapa bulan sekali). Fase B 'minggu ini': Lagi naik ↑ · Lagi turun ↓ · Jalan di tempat → semua '?' +
    chip merah 'Pemiliknya gak tahu'. fade_in dari muka. ILUSTRASI."""
    t0, t1 = T('g17-kalender')
    b = G('g17-kalender', t0, t1)
    css(b)
    b.fade_in = 0.5
    t_keb, t_pem, t_dari = at('kebanyakan bisnis', 232.6), at('pemiliknya', 233.7), at('dari hari ke hari', 236.2)
    t_baru, t_lap, t_lap2 = at('baru tahu', 237.6), at('laporan bulanan', 239.2), at('laporan tahunan', 240.3)
    t_ngob, t_bbul = at('ngobrol', 242), at('beberapa bulan sekali', 243.4)
    t_ming, t_naik, t_tur, t_jal, t_dia = at('Minggu ini', 244.7), at('naik', 245.7), at('turun', 246.4), at('jalan di tempat', 247), at('dia itu nggak', 247.8)
    b.head('Pemiliknya gak tahu kondisi bisnisnya [dari hari ke hari]', t_keb - .1, eyebrow='Di kebanyakan bisnis kecil', y=44, size=44,
           t_title=t_pem - .1, hl=t_dari - .05)
    # kalender
    CW, CH, GX, GY = 100, 80, 110, 90
    cells = ''
    for d in range(1, 31):
        r, c = divmod(d - 1, 7)
        last = d == 30
        cells += (f'<div class="g17c" id="g17c{d}" style="left:{c * GX}px;top:{r * GY}px">'
                  f'<span class="{"g17n" if not last else ""}" id="g17n{d}">{d}</span>'
                  f'{"" if last else f"<span class=g17q id=g17q{d}>?</span>"}</div>')
    wk = ''.join(f'<span style="width:{CW}px;text-align:center">{d}</span>' for d in ('SEN', 'SEL', 'RAB', 'KAM', 'JUM', 'SAB', 'MIN'))
    tag = (f'<div class="tag" id="g17tg" style="left:{2 * GX + 6}px;top:{4 * GY + 13}px;height:54px;font-size:24px">'
           f'<span style="display:flex;transform:rotate(180deg)">{arrow("right", 28, 3)}</span>Laporan bulanan</div>')
    cal = (f'<div class="p2row" style="gap:14px"><span class="tile" style="width:52px;height:52px;border-radius:16px">{icon("calendar", 28)}</span>'
           f'<span class="p2h" style="font-size:26px">Bulan ini</span><span class="p2il" style="margin-left:auto">ILUSTRASI</span></div>'
           f'<div style="display:flex;gap:10px;margin-top:20px;font:400 15px Mono;letter-spacing:.12em;color:rgba(255,255,255,.45)">{wk}</div>'
           f'<div class="abs" style="left:36px;top:150px;width:{7 * GX}px;height:{5 * GY}px">{cells}{tag}</div>')
    b.raw(f'<div class="abs p3" style="left:110px;top:226px;width:842px;height:640px;transform:rotateY(12deg) rotateX(4deg)">'
          f'<div class="gl solid x" id="g17cal" style="inset:0;padding:30px 36px">{cal}</div></div>')
    b.css.append(f'.g17c{{position:absolute;width:{CW}px;height:{CH}px;border-radius:16px;background:rgba(255,255,255,.04);border:1.5px solid rgba(255,255,255,.09);'
                 'display:flex;align-items:center;justify-content:center;font:700 26px Unbounded;color:rgba(255,255,255,.8)}'
                 '.g17c span{position:absolute}.g17q{color:#FF991C;font-size:34px}'
                 '.g17c.on{background:radial-gradient(circle at 50% 25%,#FFD08A,#FF991C 60%,#E9860F);color:#0A0A0A;border-color:#FFD08A;'
                 'box-shadow:0 0 40px rgba(255,153,28,.6)}'
                 '.g17rw{display:flex;align-items:center;gap:20px;font:700 30px Inter;color:#fff}'
                 '.g17rw .tile{width:72px;height:72px;border-radius:22px}'
                 '.g17qm{margin-left:auto;font:700 58px/1 Unbounded}')
    b.js(f"IN3('#g17cal', {b.L(t_keb)}, {{ry:-30, rx:10, z:-300, y:60, d:.75}});")
    sfx(b, t_keb, 'whoosh-short.mp3', -9)
    b.js(f"tl.set('.g17q', {{autoAlpha:0}}, 0);"
         f"tl.to('.g17n', {{autoAlpha:0, scale:.6, duration:.18, ease:'power2.in', stagger:.032}}, F({b.L(t_dari - .1)}));"
         f"tl.fromTo('.g17q', {{autoAlpha:0, scale:.4}}, {{autoAlpha:1, scale:1, duration:.25, ease:'back.out(2)', stagger:.032, immediateRender:false}}, F({b.L(t_dari + .02)}));")
    b.lit('#g17c30', t_lap - .1)
    b.js(f"POP('#g17tg', {b.L(t_lap)}, {{from:.6}});")
    sfx(b, t_lap, 'pop.mp3', -9)
    # kanan fase A
    tA = t_ming - .25
    b.el('BARU TAHU ANGKA LENGKAPNYA WAKTU', 1050, 262, cls='p2lab am', t=t_baru - .1, a='FADE', out=tA, i='g17la')

    def row(i, y, inner, t, out=None):
        b.glass(1050, y, 780, 112, f'<div class="g17rw" style="height:100%">{inner}</div>', t=t, cls='dark', a='IN3',
                o={'ry': -22, 'rx': 6, 'z': -180, 'y': 30}, out=out, i=i, style='padding:0 26px')
    row('g17a0', 304, f'<span class="tile on">{icon("file", 36)}</span>Laporan bulanan', t_lap - .1, tA)
    row('g17a1', 432, f'<span class="tile">{icon("calendar", 36)}</span>Laporan tahunan', t_lap2 - .1, tA)
    row('g17a2', 560, f'<span class="tile">{icon("users", 36)}</span><div>Ngobrol sama orang keuangan'
        f'<div class="p2s" id="g17bb" style="font-size:22px;margin-top:4px">beberapa bulan sekali</div></div>', t_ngob - .1, tA)
    b.js(f"IN('#g17bb', {b.L(t_bbul - .1)}, {{y:10, blur:6}});")
    # kanan fase B
    b.el('MINGGU INI BISNISNYA LAGI…', 1050, 262, cls='p2lab am', t=t_ming - .05, a='FADE', i='g17lb')
    for k, (d, lab, t) in enumerate([('up', 'Lagi naik', t_naik), ('down', 'Lagi turun', t_tur), ('right', 'Jalan di tempat', t_jal)]):
        row(f'g17b{k}', 304 + k * 128, f'<span class="tile">{arrow(d, 38)}</span>{lab}<span class="g17qm"><span class="goldtxt">?</span></span>', t - .12)
        sfx(b, t - .1, 'pop.mp3', -10)
    b.pulse('#g17b0, #g17b1, #g17b2', t_dia + .05, 1.04)
    b.chip('Pemiliknya gak tahu', 1050, 708, t=t_dia - .1, ic='question', cls='bad', i='g17ch')
    b.build()


# ═══════════════════════════ g18-backend ═══════════════════════════
def g18():
    """Alur kiri→kanan: kolom sumber (slot abu 'aplikasi bisnis' pas 'ngambil data dari aplikasi', terisi tepat nama: Accurate ·
    Spreadsheet · Jurnal (aplikasi akuntansi) · Marketplace · CRM) → kartu 'Sistem pusat · di belakang layar' + pil BACKEND +
    pil 'Tiap beberapa jam' (ikon refresh muter) → 'Database' pas 'satu database' → 'Halaman admin' DI ATAS database pas 'atasnya'.
    Kartu kamus bawah: BACKEND lalu CRM. ILUSTRASI."""
    t0, t1 = T('g18-backend')
    b = G('g18-backend', t0, t1)
    css(b)
    t_nah, t_sis, t_bel, t_back = at('Nah cara', 249), at('sistem pusat', 251.5), at('belakang layar', 252.2), at('backend', 253.9)
    t_tiap, t_ngam, t_apl = at('Tiap beberapa jam', 254.4), at('ngambil data', 255.9), at('aplikasi yang dipakai', 256.8)
    t_akt, t_acc, t_sp, t_jur = at('akutansi', 260), at('Accurate', 260.9), at('Spreadsheet', 261.5), at('Jurnal', 262.4)
    t_penj, t_mp, t_crm = at('data penjualan', 263.6), at('marketplace', 264.5), at('CRM', 265.7)
    t_sem, t_kump, t_db = at('Semua data itu', 266.3), at('dikumpulkan', 267), at('database', 268.1)
    t_atas, t_hal = at('atasnya', 269.2), at('halaman admin', 270.2)
    b.el('<i></i>Cara bikinnya', 90, 50, cls='eyb', t=t_nah + .1, o={'y': 14})
    # ── backend
    BX, BY, BW, BH = 640, 340, 360, 310
    MID = BY + 155
    be = (f'<div class="tile on" id="g18bt" style="margin:0 auto;width:110px;height:110px;border-radius:32px">{icon("server", 54)}</div>'
          f'<div class="p2h" style="margin-top:18px;text-align:center">Sistem pusat</div>'
          f'<div class="p2lab" id="g18bl" style="position:static;text-align:center;margin-top:10px">DI BELAKANG LAYAR</div>'
          f'<div style="display:flex;justify-content:center;margin-top:16px"><span class="g18be" id="g18be">BACKEND</span></div>')
    b.glass(BX, BY, BW, BH, be, t=t_sis - .2, cls='solid on', o={'ry': -20, 'rx': 8, 'z': -260, 'y': 50}, i='g18b', style='padding:30px 20px')
    b.css.append('.g18be{display:inline-flex;align-items:center;height:40px;padding:0 18px;border-radius:12px;background:#FF991C;color:#0A0A0A;'
                 'font:700 20px Unbounded;letter-spacing:.04em;box-shadow:0 0 26px rgba(255,153,28,.5)}'
                 '.g18gh{position:absolute;display:flex;align-items:center;justify-content:center;width:360px;height:74px;border-radius:24px;'
                 'border:2px dashed rgba(255,255,255,.22);font:400 16px Mono;letter-spacing:.16em;color:rgba(255,255,255,.38)}')
    sfx(b, t_sis - .2, 'whoosh-short.mp3', -9)
    b.js(f"FADE('#g18bl', {b.L(t_bel - .1)}, .3); gsap.set('#g18be', {{autoAlpha:0}}); POP('#g18be', {b.L(t_back - .1)}, {{from:.5}});")
    sfx(b, t_back - .05, 'pop.mp3', -9)
    # jam: tiap beberapa jam
    clk = (f'<div class="chip sm on x" id="g18ck" style="position:relative"><span class="ci" id="g18rf">{icon("refresh", 22, 2.2)}</span>'
           f'<span>Tiap beberapa jam</span></div>')
    b.raw(f'<div class="abs" style="left:{BX}px;top:{BY - 82}px;width:{BW}px;display:flex;justify-content:center">{clk}</div>')
    b.js(f"IN('#g18ck', {b.L(t_tiap - .1)}, {{y:16, blur:6}}); SPIN('#g18rf svg', T0, DUR, 140);")
    # ── sumber
    SX, SW = 90, 360
    slots = [('book', 'Accurate', t_acc, 290), ('graph', 'Spreadsheet', t_sp, 378), ('book', 'Jurnal', t_jur, 466),
             ('box', 'Marketplace', t_mp, 606), ('users', 'CRM', t_crm, 708)]
    b.el('APLIKASI AKUNTANSI', SX + 4, 254, cls='p2lab am', t=t_akt - .1, a='FADE', i='g18l0')
    b.el('DATA PENJUALAN', SX + 4, 570, cls='p2lab am', t=t_penj - .1, a='FADE', i='g18l1')
    for k, (ic, name, t, y) in enumerate(slots):
        sy = y + 37
        path = f'M{SX + SW + 6} {sy} C{SX + SW + 100} {sy} {BX - 100} {MID} {BX - 4} {MID}'
        b.wire(path, t_apl - .1 + k * .06, cls='dim dash')
        b.el('APLIKASI BISNIS', SX, y, cls='g18gh', t=t_apl - .1 + k * .06, a='FADE', out=t - .1, i=f'g18g{k}')
        b.el(f'<span class="ci">{icon(ic, 28, 2)}</span><span>{name}</span>', SX, y, SW, None, cls='chip', t=t - .12, a='IN',
             o={'x': -30, 'y': 0, 'blur': 8}, i=f'g18s{k}')
        wid = b.wire(path, t - .05, dur=.4)
        b.raw(f'<div class="pulse" id="g18p{k}"></div>')
        b.js(f"TRAVEL('#g18p{k}', '#{wid}', {b.L(t + .2)}, .45); TRAVEL('#g18p{k}', '#{wid}', {b.L(t_sem + k * .1)}, .55);")
        sfx(b, t - .08, 'pop.mp3', -11)
    b.pulse('#g18b', t_kump, 1.05)
    # ── database
    DX, DY_, DW, DH = 1190, 450, 240, 200
    dbh = (f'<div class="tile" id="g18dt" style="margin:0 auto;width:96px;height:96px;border-radius:28px">{icon("db", 48)}</div>'
           f'<div class="p2h" style="margin-top:16px;text-align:center;font-size:26px">Database</div>')
    wdb = b.wire(f'M{BX + BW + 4} {MID} C{BX + BW + 100} {MID} {DX - 100} {DY_ + 100} {DX - 4} {DY_ + 100}', t_db - .55, dur=.4)
    b.raw('<div class="pulse" id="g18pd"></div>')
    b.js(f"TRAVEL('#g18pd', '#{wdb}', {b.L(t_db - .45)}, .45);")
    b.glass(DX, DY_, DW, DH, dbh, t=t_db - .15, cls='solid', o={'ry': -20, 'rx': 8, 'z': -220, 'y': 40}, i='g18d', style='padding:26px 16px')
    b.lit('#g18d, #g18dt', t_db + .05)
    b.el('SEMUA DATA DI SINI', DX - 8, DY_ + DH + 18, cls='p2lab am', t=t_db + .1, a='FADE', i='g18dl')
    sfx(b, t_db - .1, 'impact-bass.mp3', -10)
    # ── halaman admin di atas database
    AXL, AYT, AW, AH = 1060, 92, 680, 290
    b.wire(f'M{DX + DW / 2:.0f} {DY_ - 6} L{DX + DW / 2:.0f} {AYT + AH + 8}', t_atas - .1, dur=.3)
    kp = [('PENJUALAN', 'Rp4.250.000', 'g18v0'), ('PESANAN', '38', 'g18v1'), ('PIUTANG', 'Rp12.400.000', 'g18v2')]
    cells = ''.join(f'<div class="p2kpi{" hi" if k == 0 else ""}"><div class="kl">{lab}</div><div class="kv" id="{vid}" style="font-size:25px">{v}</div></div>'
                    for k, (lab, v, vid) in enumerate(kp))
    adm = (f'<div class="p2win x" id="g18aw"><div class="p2tb"><i></i><i></i><i></i><div class="u" style="font-family:Inter;font-weight:700;color:#fff">'
           f'{icon("dash", 18, 2)}Halaman admin</div><span class="p2il" style="margin-left:auto">DATA CONTOH</span></div>'
           f'<div class="p2bd" style="padding:20px 22px"><div style="display:grid;grid-template-columns:1.2fr .7fr 1.25fr;gap:12px">{cells}</div>'
           f'<div style="display:flex;align-items:flex-end;gap:12px;height:74px;margin-top:16px">'
           + ''.join(f'<div class="g18br" style="height:{h}px"></div>' for h in (30, 46, 38, 58, 50, 66, 74, 60, 70)) + '</div></div></div>')
    b.raw(f'<div class="abs p3" style="left:{AXL}px;top:{AYT}px;width:{AW}px;height:{AH}px;transform:rotateY(7deg) rotateX(4deg)">{adm}</div>')
    b.css.append('.g18br{flex:1;border-radius:6px 6px 2px 2px;background:linear-gradient(180deg,#FFB347,#FF991C);transform-origin:50% 100%}')
    b.js(f"IN3('#g18aw', {b.L(t_hal - .2)}, {{ry:-26, rx:12, z:-300, y:50, d:.6}});"
         f"gsap.set('.g18br', {{scaleY:0}}); tl.to('.g18br', {{scaleY:1, duration:.35, ease:'power2.out', stagger:.04}}, F({b.L(t_hal + .2)}));")
    b.count('#g18v0', t_hal + .1, 0, 4250000, .7, RP)
    b.count('#g18v1', t_hal + .1, 0, 38, .7, 'int')
    b.count('#g18v2', t_hal + .1, 0, 12400000, .7, RP)
    sfx(b, t_hal - .2, 'whoosh-short.mp3', -9)
    # ── kamus bawah: BACKEND lalu CRM
    kamus(b, 'g18k0', 'BACKEND', ['Sistem pusat di belakang layar.'], [t_back], 560, 770, 940, t_back - .15, out=t_crm - .25)
    kamus(b, 'g18k1', 'CRM', ['Aplikasi buat nyatet data pelanggan dan penjualan.'], [t_crm], 560, 770, 940, t_crm - .1)
    b.ilus('ILUSTRASI', t_apl)
    b.build()


ALL = [g09, g10, g11, g12, g13, g15, a16, g17, g18]
