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

FIX = [
    (r'\bcloud agent\b', 'claude agents'), (r'\bcloud ?code\b', 'Claude Code'), (r'\bcloud\.md\b', 'CLAUDE.md'), (r'\braqcloud\.md\b', 'CLAUDE.md'), (r'\bclaude\.md\b', 'CLAUDE.md'),
    (r'\bCloud-D\b', 'Claude'), (r'\bcloudnya\b', 'Claude-nya'), (r'\bCloudy\b', 'Claude'), (r'\bcloud\b', 'Claude'), (r'\bclaude\b', 'Claude'),
    (r'\bslash kode kodec review\b', '/codex:review'), (r'\bslash kodec review\b', '/codex:review'), (r'\bslash code review\b', '/code-review'),
    (r'\bslash auto mood setup\b', '/auto-mode setup'), (r'\bslash auto compact\b', '/autocompact'), (r'\bslash dr\.rom audit\b', '/doctor prompt-audit'),
    (r'\b(slash|slice) (ship|clear|rewind|background|fork|goal|advisor)\b', r'/\2'),
    (r'\bclaudia\b', 'Claude'), (r'\b8 cent\b', '8 sen'), (r'\bstate mesin\b', 'state machine'), (r'\bsonet\b', 'Sonnet'),
    (r'\bcodec\b', 'Codex'), (r'\bkodek\b', 'Codex'), (r'\bkodec\b', 'Codex'),
    (r'\bauto mood\b', 'auto mode'), (r'\bmood\b', 'mod'), (r'\bprom chace\b', 'prompt cache'), (r'\bchacenya\b', 'cache-nya'), (r'\bchace\b', 'cache'),
    (r'\bcharge-nya\b', 'cache-nya'), (r'\bcharge\b', 'cache'), (r'\bcontext root\b', 'context rot'), (r'\bpromnya\b', 'prompt-nya'), (r'\bprom\b', 'prompt'),
    (r'\bAPK\b', 'API key'), (r'\bultaco\b', 'ultracode'), (r'\bFible\b', 'Fable'), (r'\bfabel\b', 'Fable'), (r'\bfable\b', 'Fable'),
    (r'\btriket\b', 'trik ke'), (r'\btrick\b', 'trik'), (r'\bkota paket\b', 'kuota paket'), (r'\bD2 kali\b', 'dua kali'),
    (r'\bantropik\b', 'Anthropic'), (r'\bopus\b', 'Opus'), (r'\bsonnet\b', 'Sonnet'), (r'\bgithub\b', 'GitHub'), (r'\bgemini\b', 'Gemini'),
    (r'\bGrill with Doc\b', 'Grill With Docs'), (r'\bgrill me\b', 'Grill Me'), (r'\bsub-agent\b', 'sub agent'), (r'\bcloud agent\b', 'claude agents'),
    (r'\binggris\b', 'Inggris'), (r'\bindonesia\b', 'Indonesia'), (r'\bwhatsapp\b', 'WhatsApp'), (r'\byoutube\b', 'YouTube'),
    (r'\bprojectnya\b', 'project-nya'), (r'\beffortnya\b', 'effort-nya'), (r'\bdisini\b', 'di sini'), (r'\bdimana\b', 'di mana'),
    (r'\bkedepannya\b', 'ke depannya'), (r'\bbikinkan\b', 'bikinin'), (r'\bprojek\b', 'project'),
    (r'\bkloider\b', 'Claude'), (r'\bkloje\b', 'Claude'), (r'\bklub\b', 'Claude'), (r'\bantopic\b', 'Anthropic'), (r'\bClaude health\b', 'Claude Code'),
    (r'\bkemana\b', 'ke mana'), (r'\bnyembongin\b', 'nyambungin'), (r'\bpenelianya\b', 'penilainya'), (r'\bngebo-bo\b', 'ngebobol'),
    (r'\blogin itu bisa tambahkan fitur\b', 'plugin itu tambahan fitur'), (r'\bmoodnya\b', 'mod-nya'), (r'\bsengambil\b', 'ngambil'),
    (r'\bkerapiin\b', 'ngerapiin'), (r'\bapapun\b', 'apa pun'), (r'\bpersatu\b', 'per satu'), (r'\bperbagi\b', 'perbaiki'), (r'\bnovember\b', 'November'),
    (r'\bmax,', 'Max,'), (r'\bijinei\b', 'AI'), (r'\brom ini\b', 'prompt ini'), (r'\bkerja bekerja\b', 'kerja'), (r'\bClaude AI\b', 'claude.ai'),
    (r'\bClaude\.ai/code\b', 'claude.ai/code'), (r'/Advisor\b', '/advisor'), (r'\bClaude\.md\b', 'CLAUDE.md'),
]
GOLD = [r'Claude Code', r'auto mode', r'effort', r'context rot', r'auto ?compact', r'CLAUDE\.md', r'/doctor prompt-audit', r'/code-review', r'/codex:review',
        r'/ship', r'/goal', r'/advisor', r'/background', r'/fork', r'/autocompact', r'/clear', r'/rewind', r'prompt cache', r'artifact', r'state machine',
        r'Grill Me', r'Grill With Docs', r'95%', r'be ambitious', r'karyawan baru', r'panel penilai', r'ultracode', r'agent view', r'39 trik', r'4 level',
        r'serah terima', r'folder induk']


def fix(t):
    for a, b in FIX:
        t = re.sub(a, b, t, flags=re.I)
    return t


def gold(t):
    for g in GOLD:
        t = re.sub(f'({g})', r'{\\c&H1C99FF&}\1{\\c&HFFFFFF&}', t, flags=re.I)
    return t


# ── kalimat: tanda baca, huruf kapital (bukan nama diri), jeda panjang
PROPER = {'Claude', 'Cloud', 'Cloudy', 'Code', 'Code.', 'Code,', 'CLAUDE.md', 'Codex', 'Codec', 'OpenAI', 'ChatGPT', 'Anthropic', 'Antropik', 'Opus', 'Sonnet',
          'Fable', 'Fible', 'Haiku', 'GitHub', 'Gemini', 'Google', 'Docs', 'WhatsApp', 'YouTube', 'Instagram', 'Grill', 'Me', 'With', 'Doc', 'API', 'AI', 'MCP',
          'Mac', 'Windows', 'Pro', 'Max', 'Ultra', 'Team', 'Enterprise', 'Projects', 'Project', 'Oktober', 'September', 'Mei', 'Matt', 'Pocock', 'Kent', 'Dodds',
          'Dika', 'I', 'Slice', 'Advisor', 'Artifact', 'Trick', 'Shift', 'Escape', 'Enter'}
STARTERS = {'nah', 'dan', 'terus', 'kemudian', 'jadi', 'tapi', 'kalau', 'misalkan', 'pertama', 'kedua', 'ketiga', 'contohnya',
            'bahkan', 'oke', 'coba', 'misalnya', 'terakhir', 'sekarang', 'karena', 'habis'}
words = [dict(w) for w in WORDS]

# ── koreksi level KATA sebelum dipecah per baris (frasa yang kepotong antar caption gak kena regex FIX)
PHRASES = [
    ('uji cobaan tropik', 'uji coba Anthropic'), ('ngoreksi kalau', 'ngoreksi Claude'), ('ketika slash', 'ketik slash'), ('kasih tahu bagaimana', 'kasih tahu bagian mana'),
    ('tantri video', 'transkrip video'), ('web secara itu', 'web, cara itu'), ('google drives', 'Google Drive,'), ('terus lu', 'terus suruh'),
    ('terus jalanin hasil lengkapnya', 'terus jelasin hasil lengkapnya'), ('waktu cloud ngelewatin', 'waktu Claude ngelewatin'), ('dari eA', 'dari AI'),
    ('user a', 'user A'), ('user b', 'user B'), ('kode selalu bisa akses', 'Claude selalu bisa akses'), ('cloud code project', 'Claude Code Projects'),
    ('level 1 sampai level pertama', 'level 1 sampai level 4. Pertama,'),
    ('atau kita Chang ya tulis kata ultaco di from kamu', 'atau tulis kata ultracode di prompt kamu'), ('Suruh dia bikin hasil kerjanya', 'Suruh dia buktiin hasil kerjanya'),
    ('dibaca Cloud-D tiap kali mulai kena', 'dibaca Claude tiap kali mulai kerja'), ('jangan reset,', 'jangan riset,'),
    ('bertentangan itu adalah kebiasaan', 'bertentangan, ikuti kebiasaan'), ('pilihan agenya', 'pilihan agennya'), ('tahu bagaimana dari instruksi', 'tahu bagian mana dari instruksi'),
    ('kalau saatnya masih ada', 'kalau cache-nya masih ada'), ('masalah-masalah seperti seperti itu', 'masalah-masalah seperti itu'),
    ('trik ke 30 adalah soal prom chace', 'trik ke 31 adalah soal prompt cache'),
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
    if (w['w'][:1].isupper() and bare not in PROPER and w['w'] not in PROPER and not bare.isupper() and pw['w'][-1:] not in '.?!'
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
NOBREAK = {'claude code', 'cloud code', 'auto mode', 'auto mood', 'context root', 'prom chace', 'sub agent', 'pull request', 'grill me', 'agent view',
           'state machine', 'panel penilai', 'karyawan baru', 'teman-teman ya', 'api key', 'prompt cache', 'code projects'}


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
                if (last.lower().strip(',.') + ' ' + nxt) in NOBREAK: c += 400
                if last.lower() in ('slash', 'slice'): c += 600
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
Title: DIGIFANA / 39 trik Claude Code 7 Des 2026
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
        elif first[k] and t.split()[0].rstrip('.,?!') not in PROPER and not re.match(r'^(Claude|CLAUDE|ChatGPT|AI|API|Opus|Sonnet|Fable|YouTube|Codex|OpenAI|Anthropic|GitHub|Gemini|Grill|/)', t):
            t = t[0].lower() + t[1:]
        elif t.split()[0] not in PROPER and not re.match(r'^(Claude|CLAUDE|ChatGPT|GitHub|AI|API|Dika|WhatsApp|Instagram|Anthropic|Codex|Fable|Opus|Sonnet|Grill|Gemini|/)', t):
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
