#!/usr/bin/env python3
"""Beat koordinator YT 7 DES 26: kartu level (lv1–lv4), 39 kartu trik (k01–k39), jembatan level 3 (g0-awas).
Agen JANGAN ubah file ini — ini acuan gaya kartu."""
from core import at
from icons import icon
from nate import G
from timeline import T
from trik import trick_card, level_card

# n: (judul [stabilo], ikon, frasa judul masuk, after) — frasa = kata kunci trik yang diucap setelah "trik ke-n"
TRICKS = {
    1: ('Pakai [auto mode]', 'shield', 'auto mode', 66),
    2: ('Atur [effort]', 'gauge', 'atur effort', 119),
    3: ('Awas [context rot]', 'brain', 'context root', 150),
    4: ('Atur batas\n[auto compact]', 'layers', 'masih soal', 216),
    5: ('Cara nulis\n[larangan]', 'ban', 'cara nulis', 257),
    6: ('Satu kalimat,\n[efeknya besar]', 'code', 'cuma satu kalimat', 295),
    7: ('[Audit] instruksi\nyang basi', 'search', 'buat menemukan', 345),
    8: ('CLAUDE.md =\n[peta arah]', 'map', 'isi cloud.md', 367),
    9: ('Kasih [sumber data]\nyang bagus', 'db', 'sumber data', 398),
    10: ('Simpan [riwayat]\npercakapan', 'clock', 'ganti satu pengaturan', 421),
    11: ('Belajar dari\n[dokumentasi]', 'book', 'belajar cloud langsung', 452),
    12: ('Tanya sampai\n[95% yakin]', 'question', 'satu kalimat', 469),
    13: ('Minta\n[beberapa rencana]', 'compass', 'beberapa rencana', 499),
    14: ('[Be ambitious]', 'rocket', 'be ambitious', 519),
    15: ('Kalimat\n[pemilik kode]', 'crown', 'Satu kalimat dari panduan', 554),
    16: ('"Kenapa gak\n[ketemu]?"', 'help', 'Buat waktu', 596),
    17: ('Suruh dia\n[kerjain sendiri]', 'hand', 'ngerjain tugasnya sendiri', 623),
    18: ('Pakai [artifact]', 'link', 'pakai artifact', 647),
    19: ('Brief kayak ke\n[karyawan baru]', 'user', 'kasih brief', 686),
    20: ('Suruh dia\n[buktiin hasilnya]', 'check', 'Suruh dia', 710),
    21: ('Cara ngecek yang\n[gak bisa dibaca]', 'video', 'kasih cloud cara', 736),
    22: ('Pakai\n[/code-review]', 'eye', 'pakai slash code review', 758),
    23: ('Pakai [/ship]', 'send', 'pakai slice ship', 803),
    24: ('Bikin\n[panel penilai]', 'users', 'Bikin Panel Penilai', 836),
    25: ('Suruh dia\n[ngebobol]', 'lock', 'buat aplikasi', 860),
    26: ('Prompt\n[state machine]', 'sliders', 'satu prom', 880),
    27: ('[Batasi] aksesnya', 'key', 'untuk nutup celah', 910),
    28: ('Cek [skill]\nsebelum install', 'alert', 'soal skill', 951),
    29: ('Audit setup\n[3 bulan sekali]', 'calendar', 'Audit setup', 976),
    30: ('Satu [folder induk]', 'folder', 'bikin satu folder', 1027),
    31: ('Jaga [prompt cache]', 'zap', 'soal prom', 1052),
    32: ('Pakai [mod]', 'wrench', 'pakai mood', 1094),
    33: ('[Serah terima]\nsesi', 'refresh', 'serah terima', 1112),
    34: ('Sesi di\n[latar belakang]', 'term', 'Jalanin sesi', 1148),
    35: ('Pakai [/goal]', 'target', 'pakai slash goal', 1183),
    36: ('[Pecah] kerjaan\nbesar', 'graph', 'pecah kerjaan', 1197),
    37: ('Pakai [/advisor]', 'star', 'pakai slash advisor', 1220),
    38: ('[Fable] jadi\nmanajer', 'bot', 'kebalikan dari', 1253),
    39: ('Claude Code\n[Projects]', 'app', 'pakai cloud code project', 1289),
}

LEVEL = {
    1: ('Rapikan\n[setup] kamu', 'Tiap trik cuma butuh beberapa menit buat dipasang.', ('rapiin setupnya', 59)),
    2: ('Cara kamu\n[ngomong] ke Claude', None, ('ngomong ke cloud', 449)),
    3: ('Kelola kayak\n[karyawan baru]', None, ('level yang ketiga', 674)),
    4: ('Jalanin [banyak Claude]\nsekaligus', None, ('level keempat', 1001)),
}


def _try(ph, af, dflt):
    try:
        return at(ph, af)
    except KeyError:
        return dflt


def cards():
    for n, (title, ic, ph, af) in TRICKS.items():
        bid = f'k{n:02d}'
        t0, t1 = T(bid)
        tt = _try(ph, af, t0 + 0.6) - 0.1
        trick_card(bid, t0, t1, n, title, ic, t_title=tt).build()
    for L, (title, sub, (ph, af)) in LEVEL.items():
        t0, t1 = T(f'lv{L}')
        level_card(f'lv{L}', t0, t1, L, title, sub=sub, t_title=_try(ph, af, t0 + 0.7) - 0.1).build()


def g0_awas():
    """Jembatan level 3: 'trik tadi = Claude bagus selama kamu awasin; level 3 = berhenti ngawasin; kuncinya karyawan baru'."""
    t0, t1 = T('g0-awas')
    b = G('g0-awas', t0, t1)
    b.head('Level 3: kamu bisa [berhenti ngawasin]', t0 + 0.15, eyebrow='Level 3', y=70, size=56, t_title=t0 + 0.15, hl=at('berhenti', 680) - 0.05)
    tk = at('Kuncinya', 682)
    b.glass(360, 330, 520, 400,
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px;padding-top:34px">'
            f'<span class="tile" style="width:150px;height:150px;border-radius:40px">{icon("eye", 78)}</span>'
            f'<div class="h" style="font-size:34px;text-align:center">Level 1–2</div>'
            f'<div class="p" style="text-align:center;max-width:420px">Claude kerja bagus <b>selama kamu awasin</b></div></div>',
            t=t0 + 0.3, cls='dark pad', o={'ry': 26, 'rx': 6, 'z': -200}, i='g0l')
    b.glass(1040, 330, 520, 400,
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px;padding-top:34px">'
            f'<span class="tile on" style="width:150px;height:150px;border-radius:40px">{icon("user", 78)}</span>'
            f'<div class="h" style="font-size:34px;text-align:center">Level 3</div>'
            f'<div class="p" style="text-align:center;max-width:420px">Perlakukan Claude kayak <b>karyawan baru</b></div></div>',
            t=tk - 0.1, cls='solid pad', o={'ry': -26, 'rx': 6, 'z': -200}, i='g0r')
    b.to('#g0l', tk, {'opacity': 0.45}, 0.5)
    b.lit('#g0r', at('karyawan', 683))
    b.build()


ALL = [cards, g0_awas]
