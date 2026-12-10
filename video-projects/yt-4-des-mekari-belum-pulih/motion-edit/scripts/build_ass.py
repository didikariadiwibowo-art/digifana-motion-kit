#!/usr/bin/env python3
"""Caption bahasa lisan Dika -> assets/captions.ass + analysis/subtitle-id.srt (kanvas 3840x2160). Turunan rig 26 OKT.
Mode B (papan): 1 baris di pita bawah area grafis (tengah x1340, y1990). Mode C (layar): bawah kiri-tengah, kotak gelap. Mode A (muka): bawah tengah, kotak gelap."""
import json, math, re, sys
from pathlib import Path
from PIL import ImageFont

P = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P / 'scripts'))
from core import WORDS, TOTAL  # noqa: E402

BEATS = json.loads((P / 'analysis/beats.json').read_text())
_MODE = sorted((b['t0'], b['mode']) for b in BEATS)


def mode_at(t):
    m = _MODE[0][1]
    for t0, md in _MODE:
        if t0 <= t + 1e-6:
            m = md
        else:
            break
    return m


def crossing(a, b):
    return mode_at(a) != mode_at(b)


KASS = 0.691
FS_PANEL, FS_FACE = 84, 84
F_INTER = ImageFont.truetype(str(P / 'assets/fonts/Inter-700-latin.ttf'), FS_PANEL)
MAXW = 2500                       # lebar baris maks (px) — kanvas 3840, caption di tengah
LEAD = 0.12                       # DTW telat ±0,1–0,25 dtk dari onset suara

FIX = [   # video Mekari 4 DES: koreksi salah dengar whisper (kata tunggal; frasa ada di PHRASES)
    (r'\bcat\b', 'chat'), (r'\bpelengganya\b', 'pelanggannya'), (r'(?<!daftar )\bkontak\b', 'Qontak'), (r'\btalenta\b', 'Talenta'),
    (r'\bjurnal\b', 'Jurnal'), (r'\bsain\b', 'Sign'), (r'\bsign\b', 'Sign'), (r'\bflag\b', 'Flex'), (r'\b(makari|macari|mekarim)\b', 'Mekari'),
    (r'\bswadiswa\b', 'Suwandi Soh'), (r'\bpenelayan\b', 'layanan'), (r'\bcyber\b', 'siber'), (r'\bindependent\b', 'independen'),
    (r'\bwhatsapp\b', 'WhatsApp'), (r'\bchancel\b', 'cache'), (r'\bbrowseware\b', 'browser'), (r'\bgue\b', 'saya'), (r'\bgua\b', 'saya'),
    (r'\btemen-temen\b', 'teman-teman'), (r'\bberesiko\b', 'berisiko'), (r'\bsatupun\b', 'satu pun'), (r'\bpertanggal\b', 'per tanggal'),
    (r'\bklik pajak\b', 'Klikpajak'), (r'\bkamis pagi\b', 'Kamis pagi'), (r'\bsampai flag\b', 'sampai Flex'),
]
GOLD = [r'gagal total', r'maintenance', r'serangan siber', r'malware', r'infrastruktur baru', r'pindah rumah baru', r'BSSN', r'3 alasannya',
        r'bangun ulang dari nol', r'forensik digital', r'3 pertanyaan', r'3 hal', r'cek ulang semua transaksi', r'hati-hati sama penipuan',
        r'satu jalan', r'rencana cadangan', r'kabari pelanggan lebih awal', r'keterbukaan', r'mati 3 hari', r'nggak punya rencana']


def fix(t):
    for a, b in FIX:
        t = re.sub(a, b, t, flags=re.I)
    return t.replace('Artifact', 'artifact') if False else t


def gold(t):
    for g in GOLD:
        t = re.sub(rf'(?<![\w-])({g})(?![\w-])', r'{\\c&H1C99FF&}\1{\\c&HFFFFFF&}', t, flags=re.I)
    return t


# ── kalimat: tanda baca, huruf kapital (bukan nama diri), jeda panjang
PROPER = {'Indonesia', 'Mekari', 'Mekari,', 'Mekari.', 'Talenta', 'Talenta,', 'Qontak', 'Qontak,', 'Jurnal', 'Jurnal,', 'Sign', 'Sign,', 'Flex', 'Flex.', 'Flex,',
          'Klikpajak', 'Klikpajak,', 'Suwandi', 'Soh', 'Soh,', 'BSSN', 'BSSN,', 'DJP', 'DJP,', 'WhatsApp', 'WhatsApp,', 'Instagram', 'Instagram,', 'X', 'X,',
          'Threads', 'Threads.', 'CEO', 'CEO-nya', 'HR', 'HR,', 'CS', 'OTP', 'November', 'Desember', 'Desember,', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Jumat,',
          'Senin', 'Senin,', 'Badan', 'Siber', 'Sandi', 'Negara', 'Negara.', 'UMKM', 'UMKM.', 'DM', 'DM.', 'Direktorat', 'Jenderal', 'Pajak', 'I', 'A', 'B'}
STARTERS = {'nah', 'dan', 'terus', 'kemudian', 'jadi', 'tapi', 'kalau', 'misalkan', 'pertama', 'kedua', 'ketiga', 'contohnya',
            'bahkan', 'oke', 'coba', 'misalnya', 'terakhir', 'sekarang', 'karena', 'habis'}
words = [dict(w) for w in WORDS]

# ── pinjam tanda baca dari naskah teleprompter (Dika baca naskah, whisper sering gak kasih titik/koma di beberapa potongan)
def _punct_from_script():
    import difflib
    lines = [l.strip() for l in (P.parent / 'script.md').read_text().splitlines()]
    toks = []
    for l in lines:
        if not l or l.startswith(('(', '[', '===', 'TELEPROMPTER')) or re.match(r'^\d+ kata', l):
            continue
        toks += l.split()
    nz = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    a = [nz(w['w']) for w in words]
    b = [nz(t) for t in toks]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = 0
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            i, j = blk.a + k, blk.b + k
            tp = re.sub(r'^.*?([.,?!:]*)$', r'\1', toks[j])
            ww = words[i]['w']
            if tp and ww[-1:] not in '.,?!:' and i + 1 < len(words):
                words[i]['w'] = ww + ('.' if tp == ':' else tp[-1]); n += 1
    return n
print('tanda baca dari naskah:', _punct_from_script())

# ── koreksi level KATA sebelum dipecah per baris (frasa yang kepotong antar caption gak kena regex FIX)
PHRASES = [
    ('cat pelengganya', 'chat pelanggannya'), ('pencarian gaji', 'pencairan gaji'), ('jadwal sayatnya', 'jadwal cairnya'),
    ('X dan T', 'X dan Threads.'), ('Mekari Swadiswa', 'Mekari, Suwandi Soh,'), ('Jurnal Kontak', 'Jurnal, Qontak,'),
    ('Direktural General Pajak', 'Direktorat Jenderal Pajak'), ('marketing place', 'marketplace'), ('change browser', 'cache browser'),
    ('password chancel itu', 'password. Cache itu'), ('di Browseware setelah', 'di browser. Setelah'), ('Klik pajak', 'Klikpajak'),
    ('Badan Cyber', 'Badan Siber'), ('di Tweet, X,', 'di X'), ('Pertanggal 3', 'Per tanggal 3'), ('menurut gua', 'menurut saya,'),
    ('yang gue kumpulkan', 'yang saya kumpulkan,'), ('pembukaan kamu', 'pembukuan kamu'), ('sign sampai flag', 'Sign, sampai Flex'),
    ('resminya Mekari kedua,', 'resminya Mekari. Kedua,'), ('cyber independent', 'siber independen.'), ('yaitu kontak Talenta,', 'yaitu Qontak, Talenta,'),
    ('Sain, dan Flag.', 'Sign, dan Flex.'), ('talenta dan flag', 'Talenta dan Flex.'), ('Kontak, dan Sain', 'Qontak, dan Sign'),
    ('cyber Dan sampai', 'siber. Dan sampai'), ('sore ini Belum', 'sore ini, belum'), ('yang statusnya kembali normal', 'yang statusnya kembali normal.'),
    ('pelanggan Mekari udah nyatain', 'pelanggan. Mekari udah nyatain'), ('penipuan penipu itu', 'penipuan. Penipu itu'),
    ('dua kali kemudian', 'dua kali. Kemudian'), ('password kode OTP', 'password, kode OTP,'), ('Kamis Pagi,', 'Kamis pagi,'), ('aplikasi cat', 'aplikasi chat'),
    ('hasilnya gagal total', 'hasilnya gagal total.'), ('bisa dibalas satupun', 'bisa dibalas satu pun.'),
    ('24 November kemarin Hari itu', '24 November kemarin. Hari itu,'), ('Isinya adalah', 'Isinya adalah'),
    ('besok harinya Tapi masalahnya kemudian muncul Besoknya tanggal 25', 'besok harinya. Tapi masalahnya kemudian muncul. Besoknya tanggal 25,'),
    ('yang mikir Ini cuma', 'yang mikir, ini cuma'), ('Nah pihak ketiga', 'Nah, pihak ketiga'), ('dunia digital ya teman-teman', 'dunia digital, ya teman-teman.'),
    ('3 alasannya teman-teman Pertama', '3 alasannya, teman-teman. Pertama,'), ('pengumuman resminya Tolong jangan', 'pengumuman resminya, tolong jangan'),
    ('seperti ini Mekari udah nyatain', 'seperti ini. Mekari udah nyatain,'), ('Pelajaran pertama adalah', 'Pelajaran pertama adalah'),
    ('pelajaran kedua adalah', 'pelajaran kedua adalah'), ('bingung dan kesel makanya', 'bingung dan kesel. Makanya'),
    ('Instagram Nah, untungnya', 'Instagram. Nah, untungnya'), ('atau didiamkan Sekarang', 'atau didiamkan. Sekarang'),
    ('Pelanggan biasanya', 'pelanggan biasanya'),
]


def _n(w):
    return re.sub(r'[^\w\-\.]', '', w.lower()).strip('.')


for src, dst in PHRASES:
    a_, b_ = src.split(), dst.split()
    i = 0
    while i <= len(words) - len(a_):
        if [_n(w['w']) for w in words[i:i + len(a_)]] == [_n(x) for x in a_] and \
                all(x.rstrip('?') == x or words[i + k]['w'].endswith('?') for k, x in enumerate(a_)):
            tail = re.sub(r'^.*?([.,?!]*)$', r'\1', words[i + len(a_) - 1]['w']) if not dst.endswith('?') else ''
            s0, e0 = words[i]['s'], words[i + len(a_) - 1]['e']
            step = (e0 - s0) / len(b_)
            new = [{'w': x, 's': round(s0 + k * step, 3), 'e': round(s0 + (k + 1) * step, 3)} for k, x in enumerate(b_)]
            if words[i]['w'][:1].islower() and new[0]['w'][:1].isupper() and b_[0] not in ('NotebookLM', 'ChatGPT', 'Andrej', 'Claude', 'Master', 'CEO-nya'):
                new[0]['w'] = new[0]['w'][0].lower() + new[0]['w'][1:]
            if new[-1]['w'][-1] not in '.,?!':
                new[-1]['w'] += tail
            words[i:i + len(a_)] = new
            i += len(b_)
        else:
            i += 1
# kapital nyasar dari whisper di tengah kalimat → kecilin (kata sebelumnya gak berakhir .?! dan jedanya pendek)
for i in range(1, len(words)):
    w, pw = words[i], words[i - 1]
    bare = w['w'].strip('.,?!"')
    if (w['w'][:1].isupper() and bare not in PROPER and w['w'] not in PROPER and not bare.isupper() and not re.match(r'^[A-Z]{2,}', bare) and pw['w'][-1:] not in '.?!'
            and w['s'] - pw['e'] < 0.9):
        w['w'] = w['w'][0].lower() + w['w'][1:]
sents, cur = [], []
for w in words:
    bare = w['w'].strip('.,?!"')
    cap = w['w'][:1].isupper() and bare not in PROPER and w['w'] not in PROPER and cur and cur[-1]['w'][-1] not in ',' and len(cur) >= 3
    if bare == 'Wiki' and cur and cur[-1]['w'].strip('.,') != 'LLM' and len(cur) >= 3:
        cap = True
    ioi = w['s'] - cur[-1]['s'] if cur else 0
    lw = w['w'].lower().strip('.,?!"')
    pause = ioi > 0.9 or (ioi > 0.55 and lw in STARTERS and len(cur) >= 3)
    crosses = cur and crossing(cur[-1]['s'], w['s'])
    endp = cur and cur[-1]['w'][-1] in '.?!' and not cur[-1]['w'].endswith('...')
    if cur and (pause or endp or cap or crosses):
        sents.append(cur); cur = []
    cur.append(w)
if cur:
    sents.append(cur)
bk = []
for st in sents:          # kalimat 1-2 kata nyambung ke kalimat SEBELUMNYA kalau yang sebelumnya belum selesai (gak ada .?!)
    if bk and len(st) <= 2 and bk[-1][-1]['w'][-1] not in '.?!' and st[0]['s'] - bk[-1][-1]['e'] < 1.0 and not crossing(bk[-1][-1]['s'], st[0]['s']):
        bk[-1] = bk[-1] + st
    else:
        bk.append(st)
sents = bk
m = []
for st in sents:          # kalimat 1-2 kata nempel ke berikutnya kalau dekat
    if m and len(m[-1]) <= 2 and m[-1][-1]['w'][-1] not in '.?!' and st[0]['s'] - m[-1][-1]['e'] < 1.4 \
            and not crossing(m[-1][-1]['s'], st[0]['s']):
        m[-1] = m[-1] + st
    else:
        m.append(st)
sents = m
CONJ = {'yang', 'dan', 'terus', 'kemudian', 'tapi', 'untuk', 'karena', 'jadi', 'atau', 'biar', 'kalau', 'sampai', 'misalkan',
        'misalnya', 'cuma', 'tanpa', 'seperti', 'dengan', 'di', 'ke', 'dari', 'itu', 'sama', 'buat', 'pakai', 'adalah'}
NOBREAK = {'serangan cyber', 'serangan siber', 'admin hr', 'admin cs', 'pihak ketiga', 'infrastruktur baru', 'cache browser', 'kode otp',
           'rencana cadangan', 'internet banking', 'nomor whatsapp', 'whatsapp cadangan', 'tanggal 24', 'tanggal 25', 'tanggal 27', 'tanggal 30', 'tanggal 3',
           '3 desember', 'jam 9', 'satu jalan', 'badan siber', 'sandi negara', 'pemeliharaan darurat', 'gagal total', 'forensik digital', 'chat pelanggannya',
           'chat pelanggan', 'teman-teman ya', 'pindah rumah', 'rumah baru', 'ganti gembok', 'mati 3', '3 hari', 'kolom komentar', 'operasinya terbatas',
           'malam itu', 'ini cuma', 'evaluasi keamanan', 'dipasang ulang', 'nggak pernah', 'gangguan aja', 'punya rencana', 'hari yang', 'sama mekari'}


def wtxt(ws):
    return fix(' '.join(x['w'] for x in ws))


def width(t):
    return F_INTER.getlength(t)


def split(ws):
    n = len(ws); INF = 1e18
    best = [INF] * (n + 1); prv = [0] * (n + 1); best[0] = 0
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            seg = ws[i:j]; wd = width(wtxt(seg))
            if wd > MAXW and j - i > 1:
                break
            if seg[-1]['e'] - seg[0]['s'] > 4.2 and j - i > 1:
                break
            c = (MAXW * 0.72 - wd) ** 2 / 1e4
            if j < n:
                last, nxt = seg[-1]['w'], ws[j]['w'].lower().strip(',.')
                gap = ws[j]['s'] - seg[-1]['e']
                if last.lower().strip(',.') in CONJ: c += 45
                if (last.lower().strip(',.') + ' ' + nxt) in NOBREAK: c += 900
                if last[-1] == ',': c -= 40
                elif nxt in CONJ: c -= 25
                if gap > 0.25: c -= 30
                if j - i <= 2: c += 120
                if n - j <= 2: c += 120
            if best[i] + c < best[j]:
                best[j] = best[i] + c; prv[j] = i
    cuts, j = [], n
    while j > 0:
        cuts.append((prv[j], j)); j = prv[j]
    return [ws[a:b] for a, b in reversed(cuts)]


MIDLOW = {'Kamu', 'Tapi', 'Terus', 'Tiap', 'Makanya', 'Dia', 'Pernah', 'Misalkan', 'Nah', 'Gak', 'Kemudian', 'Jadi', 'Dan', 'Atau',
          'Ini', 'Itu', 'Buat', 'Yang', 'Karena', 'Kalau', 'Simpan', 'Sama', 'Satu', 'Ke', 'Untuk', 'Ada', 'Nyimpen', 'Seperti', 'Juga', 'Habis'}
lines, first = [], []
for s_ in sents:
    for j, part in enumerate(split(s_)):
        lines.append(part); first.append(j == 0)


def ts(t):
    cs = int(round(max(0.0, t) * 100)); return f'{cs // 360000}:{cs // 6000 % 60:02}:{cs // 100 % 60:02}.{cs % 100:02}'


def srt_ts(t):
    ms = int(round(max(0.0, t) * 1000)); return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


HEAD = f'''[Script Info]
Title: DIGIFANA / Kenapa Mekari belum pulih juga?
ScriptType: v4.00+
PlayResX: 3840
PlayResY: 2160
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Panel,Inter,{round(FS_PANEL / KASS)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Face,Inter,{round(FS_FACE / KASS)},&H00FFFFFF,&H00FFFFFF,&H50101010,&H50101010,-1,0,0,0,100,100,0,0,3,30,0,2,0,0,0,1
Style: Screen,Inter,{round(FS_PANEL / KASS)},&H00FFFFFF,&H00FFFFFF,&H30101010,&H30101010,-1,0,0,0,100,100,0,0,3,26,0,2,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''

if __name__ == '__main__':
    ev, srt, caps = [], [], []
    for k, c in enumerate(lines):
        a = max(0.0, c[0]['s'] - LEAD)
        nxt = lines[k + 1][0]['s'] - LEAD if k + 1 < len(lines) else TOTAL + 2.4
        b = min(max(c[-1]['e'] + 0.3, a + 0.9), nxt - 0.03)
        t = wtxt(c)
        t = re.sub(r'\s+([,.?!])(?=\s|$)', r'\1', t).strip()
        tk = t.split(' ')
        for j in range(1, len(tk)):                # kapital nyasar di tengah baris
            if tk[j].rstrip('.,?!') in MIDLOW:
                tk[j] = tk[j][0].lower() + tk[j][1:]
        t = ' '.join(tk)
        t = re.sub(r',$', '', t)
        prev_t = caps[-1]['text'] if caps else ''
        gap_prev = (c[0]['s'] - lines[k - 1][-1]['e']) if k else 99
        if first[k] and (not prev_t or prev_t[-1] in '.?!' or gap_prev > 1.5):
            t = t[0].upper() + t[1:]
        elif re.match(r'^[A-Z]{2,}', t):
            pass
        elif first[k] and t.split()[0].rstrip('.,?!') not in PROPER and not re.match(r'^(Claude|ChatGPT|AI|Anthropic|Install|Google|Microsoft|OpenAI|Excel|CRM|BigQuery|WhatsApp|GitHub|Docs|Slides|Sheets|Motion|Data|SOP)', t):
            t = t[0].lower() + t[1:]
        elif t.split()[0] not in PROPER and not re.match(r'^(Claude|ChatGPT|Obsidian|GitHub|AI|LLM|CLAUDE|Dika|Finder|File|Web|PDF|HP|WhatsApp|Instagram|NotebookLM|Andrej)', t):
            t = t[0].lower() + t[1:]
        md = mode_at(c[0]['s'])
        style = {'A': 'Face'}.get(md, 'Panel')
        pos = {'A': '{\\an2\\pos(1920,2072)}'}.get(md, '{\\an2\\pos(1920,2066)}')
        ev.append(f'Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{pos}{gold(t)}')
        srt.append(f'{len(srt) + 1}\n{srt_ts(a)} --> {srt_ts(b)}\n{t}\n')
        caps.append({'start': round(a, 3), 'end': round(b, 3), 'text': t})
    (P / 'assets/captions.ass').write_text(HEAD + '\n'.join(ev) + '\n')
    (P / 'analysis/subtitle-id.srt').write_text('\n'.join(srt))
    (P / 'analysis/captions.json').write_text(json.dumps(caps, ensure_ascii=False, indent=0))
    print(len(ev), 'caption')
