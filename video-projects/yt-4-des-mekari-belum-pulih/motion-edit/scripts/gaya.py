#!/usr/bin/env python3
"""Komponen GAYA EDIT PREMIUM (skill gaya-edit-premium, 3 Des 2026) buat YT 16:9 4 DES VID 1. SEMUA waktu = detik ABSOLUT take.

Import di beats: `import gaya` (otomatis nempel method ke Beat + ganti latar G jadi tirai krom K00).

  K00  latar tirai krom (otomatis di semua G)          K12  b.daytrack(t, cur, prev)   rel kronologi 24 Nov → 3 Des, playhead geser
  K01  b.comment(nama, teks, x, y, t)  pil notif/komen K13  b.silhouette(t)            kilat siluet putih (beat A ber-matte)
  K02  b.title3(kecil, besar, miring, t, ...)          K14  b.orb(x0,y0,x1,y1,t)       kursor orb terbang + riak klik
  K06  b.giant(teks, x, y, t, ...) kata raksasa         K16  b.pixels(x,y,t) / b.halftone(x,y,t)
       (di beat A otomatis DI BELAKANG kepala Dika)     K17  b.glitch(t) / b.flash_out() / b.streak(t)
  K07  b.lower3(nama, jabatan, x, y, t) kaca + panah    K19  b.blok(teks, x, y, t)       blok kuning keemasan teks hitam
  K11  b.apptile(nama, x, y, t, size)  ubin aplikasi (nama teks + ikon generik, BUKAN logo)

Lapis belakang badan (beat A): elemen ber-kelas `Lm` dirender di komposisi terpisah `<id>__m` lalu ditaruh DI BAWAH Dika
(matte per frame, assets/matte/<id>.mkv). Elemen lain = lapis depan. Pakai `behind=True/False` di giant/el (kwarg `cls='Lm'`).
"""
import json
import math
import random

import kit
import nate
from kit import Beat, esc, J
from core import FPS, write_comp
from icons import icon

SFX = nate.sfx


# ═══════════════════════════ K00 tirai krom (latar G) ═══════════════════════════
def _folds(seed=11):
    rnd = random.Random(seed)
    x, stops = 0, []
    while x < 1960:
        w = rnd.randint(42, 92)
        hi = rnd.choice(['#161616', '#1a1a1a', '#1e1e1e', '#222222', '#191919'])
        stops += [f'#090909 {x}px', f'{hi} {x + round(w * rnd.uniform(.38, .55))}px', f'#0b0b0b {x + w}px']
        x += w
    return 'linear-gradient(90deg,' + ','.join(stops) + ')'


TIRAI_HTML = ('<div class="tirai"><div class="fold"></div><div class="sheen"></div><div class="sheen s2"></div>'
              '<div class="tshade"></div><div class="floorglow"></div><div class="vg"></div></div>')
TIRAI_CSS = ('.tirai{position:absolute;inset:0;background:#0A0A0A;overflow:hidden}'
             f'.tirai .fold{{position:absolute;left:-40px;top:0;width:2000px;height:1080px;background:{_folds()}}}'
             '.tirai .sheen{position:absolute;top:-60px;left:0;width:520px;height:1200px;mix-blend-mode:screen;'
             'background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.075) 38%,rgba(255,200,140,.09) 52%,rgba(255,153,28,.05) 64%,rgba(255,255,255,0));'
             'transform:skewX(-6deg)}'
             '.tirai .sheen.s2{width:300px;opacity:.55}'
             '.tirai .tshade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.62),rgba(0,0,0,0) 26%,rgba(0,0,0,0) 62%,rgba(0,0,0,.78))}'
             '.tirai .floorglow{position:absolute;left:260px;top:700px;width:1400px;height:520px;border-radius:50%;'
             'background:radial-gradient(ellipse at center,rgba(255,153,28,.13),rgba(255,153,28,0) 62%)}'
             '.flsh{position:absolute;inset:0;z-index:50;pointer-events:none;mix-blend-mode:screen;opacity:0;'
             'background:radial-gradient(ellipse at 50% 48%,#ffffff 0%,#FFF1DC 35%,#FFC067 75%,#FF991C 100%)}'
             '.tirai .vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 48%,rgba(0,0,0,.72) 100%)}')


def _g_build(self):
    for w in getattr(self, '_wins', []):
        self.body[w.slot] = w._render()
    self.body = [x for x in self.body if x is not None]
    svg = (f'<svg class="wires" viewBox="0 0 1920 1080" style="width:1920px;height:1080px">{"".join(self.wires)}</svg>'
           if self.wires else '')
    fl = '<div class="flsh" id="flsh"></div>' if getattr(self, '_flash_out', False) else ''
    body = TIRAI_HTML + f'<div class="g3 full"><div class="pl" id="pl">{svg}{"".join(self.body)}</div></div><div class="grain"></div>{fl}'
    js = ['TIRAI(T0, DUR);']
    if self.breathe:
        js.append("BREATHE('#pl', T0, DUR, {ry:1.1, rx:0.6, per:13});")
    js += self.code
    if self.auto_out:
        js.append(f"OUT('.x', {max(self.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")
    if getattr(self, '_flash_out', False):
        k = max(self.dur - 0.22, 0)
        js.append(f"tl.set('#flsh', {{opacity:0}}, 0); tl.to('#flsh', {{opacity:0.92, duration:0.22, ease:'power2.in'}}, F({k:.3f}));"
                  f"tl.to('#pl', {{filter:'blur(16px)', scale:1.06, duration:0.22, ease:'power2.in'}}, F({k:.3f}));")
    return write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), TIRAI_CSS + ''.join(self.css), self.media)


nate.G.build = _g_build


# ═══════════════════════════ Face: lapis belakang badan (matte) ═══════════════════════════
def _face_build(self):
    for w in getattr(self, '_wins', []):
        self.body[w.slot] = w._render()
    self.body = [x for x in self.body if x is not None]
    js = list(self.code)
    if self.auto_out:
        js.append(f"OUT('.x', {max(self.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")
    body = f'<div class="g3" style="width:1920px"><div class="pl" id="pl" style="width:1920px">{"".join(self.body)}</div></div>'
    css = ''.join(self.css)
    has_lm = any(' Lm' in b or '"Lm' in b for b in self.body)
    self.lm = has_lm
    d = write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), css + '.Lm{opacity:0!important}', self.media)
    if has_lm:
        write_comp(self.bid + '__m', self.t0, self.dur, body, '\n'.join(js),
                   css + '#pl>*:not(.Lm){opacity:0!important}', self.media)
    return d


kit.Face.build = _face_build
_meta0 = Beat.meta


def _meta(self):
    m = _meta0(self)
    m['lm'] = bool(getattr(self, 'lm', False))
    m['fx'] = getattr(self, 'fx', [])
    return m


Beat.meta = _meta


def _fx(self, kind, t, **kw):
    if not hasattr(self, 'fx'):
        self.fx = []
    self.fx.append(dict(kind=kind, f=max(0, round((t - self.t0) * FPS)), **kw))


# ═══════════════════════════ K06 / K18 kata raksasa ═══════════════════════════
def giant(self, text, x, y, t, size=230, cls='goldtxt', letters=True, out=None, behind=None, w=None, align='left',
          small=None, small_t=None, small_dy=None, small_size=None, sfx=True, i=None, track=-0.045):
    """Kata kunci RAKSASA (Unbounded 700). Masuk huruf per huruf: geser-x + blur + overshoot (K18), atau utuh blur→tajam (K06).
    cls: 'goldtxt' (kuning keemasan) | 'chrome' (krom perak). small = kata penghubung kecil (Inter 700, ±0,22× ukuran) di atasnya.
    Di beat A: behind=None → otomatis DI BELAKANG kepala Dika (kelas Lm). Keluar (out): zoom-out menjauh + blur (K18)."""
    i = i or self.nid('gn')
    behind = (self.mode == 'A') if behind is None else behind
    lm = ' Lm' if behind else ''
    if letters:
        inner = ''.join(f'<span class="lt"><span class="{cls}">{esc(ch) if ch != " " else "&nbsp;"}</span></span>' for ch in text)
    else:
        inner = f'<span class="lt"><span class="{cls}">{esc(text)}</span></span>'
    st = f'left:{x}px;top:{y}px;font-size:{size}px;text-align:{align};letter-spacing:{track}em;' + (f'width:{w}px;' if w else '')
    self.body.append(f'<div id="{i}" class="gnt x{lm}" style="{st}">{inner}</div>')
    if letters:
        self.js(f"GIANT('#{i} .lt', {self.L(t)}, 0.034);")
    else:
        self.js(f"GIANT('#{i} .lt', {self.L(t)}, 0);")
    if sfx:
        SFX(self, t, 'kata-hentak.wav', -4)
    if small:
        ss = small_size or max(28, round(size * 0.2))
        sy = y - ss * 1.35 if small_dy is None else y + small_dy
        si = self.el(esc(small), x, round(sy), cls=f'gsm{lm}', t=small_t if small_t is not None else t - 0.25, a='IN',
                     o={'y': 16, 'blur': 10, 'd': .32}, style=f'font-size:{ss}px;' + (f'width:{w}px;text-align:{align};' if w else ''))
        if out is not None:
            self.js(f"OUT('#{si}', {self.L(out)});")
    if out is not None:
        self.js(f"GOUT('#{i}', {self.L(out)});")
        SFX(self, out, 'whoosh-turun.wav', -7)
    return i


def lm_shade(self, t=None, out=None, kind='top', strength=.62):
    """Peredup kamar DI BELAKANG Dika (lapis Lm) biar kata raksasa kebaca; Dika tetap terang (di atasnya). kind: top | full | left | right"""
    g = {'top': f'linear-gradient(180deg,rgba(6,6,6,{strength}) 0%,rgba(6,6,6,{strength * .8:.2f}) 40%,rgba(6,6,6,0) 72%)',
         'full': f'rgba(6,6,6,{strength})',
         'left': f'linear-gradient(90deg,rgba(6,6,6,{strength}) 0%,rgba(6,6,6,{strength * .7:.2f}) 30%,rgba(6,6,6,0) 55%)',
         'right': f'linear-gradient(270deg,rgba(6,6,6,{strength}) 0%,rgba(6,6,6,{strength * .7:.2f}) 30%,rgba(6,6,6,0) 55%)'}[kind]
    i = self.nid('ls')
    self.body.insert(0, f'<div id="{i}" class="shade Lm" style="background:{g}"></div>')
    self.js(f"FADE('#{i}', {self.L(t if t is not None else self.t0)}, 0.35);")
    if out is not None:
        self.js(f"FOUT('#{i}', {self.L(out)}, 0.3);")
    return i


# ═══════════════════════════ K01 pil komentar / notifikasi ═══════════════════════════
def comment(self, name, text, x, y, t, meta='baru saja', ic='user', w=None, out=None, cls='', i=None, light=False):
    """Pil kaca gelap (K01): avatar ikon, 'nama · meta' abu, kalimat tebal. Konten karangan → pasang b.ilus()."""
    i = i or self.nid('cm')
    st = f'width:{w}px;' if w else ''
    inner = (f'<div class="cmav">{icon(ic, 26, 2)}</div><div class="cmtx"><div class="cmn">{esc(name)} · {esc(meta)}</div>'
             f'<div class="cmb">{esc(text)}</div></div>')
    self.el(inner, x, y, cls=f'cmt {"light" if light else ""} {cls}', t=None, style=st, i=i)
    self.js(f"CMT('#{i}', {self.L(t)});")
    SFX(self, t, 'tik-ui.wav', -13)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


# ═══════════════════════════ K02 judul tiga font ═══════════════════════════
def title3(self, small, big, ital, t, t2=None, t3=None, y=250, size=210, x=0, w=1920, cls='chrome', out=None):
    """3 baris: kata kecil (Inter 700) → nama raksasa krom (Unbounded 700) → pertanyaan miring (Inter 400 italic)."""
    i = self.nid('t3')
    self.body.append(f'<div class="abs x t3" id="{i}" style="left:{x}px;top:{y}px;width:{w}px">'
                     f'<div class="t3s" id="{i}a">{esc(small)}</div>'
                     f'<div class="t3b" id="{i}b" style="font-size:{size}px"><span class="lt"><span class="{cls}">{esc(big)}</span></span></div>'
                     f'<div class="t3i" id="{i}c">{esc(ital)}</div></div>')
    self.js(f"IN('#{i}a', {self.L(t)}, {{y:18, blur:10, d:.32}});")
    self.js(f"GIANT('#{i}b .lt', {self.L(t2 if t2 is not None else t + 0.3)}, 0);")
    self.js(f"IN('#{i}c', {self.L(t3 if t3 is not None else t + 0.75)}, {{y:22, blur:12, d:.4}});")
    SFX(self, t2 if t2 is not None else t + 0.3, 'kata-hentak.wav', -3)
    if out is not None:
        self.js(f"GOUT('#{i}', {self.L(out)});")
    return i


# ═══════════════════════════ K07 lower third kaca + panah tangan ═══════════════════════════
def lower3(self, name, role, x, y, t, w=560, arrow='left', out=None):
    i = self.nid('l3')
    arr = {'left': ('M-10 70 C -70 60 -120 20 -130 -40', -150, -70),
           'up': ('M 60 -8 C 70 -60 40 -110 -10 -140', 0, -160)}[arrow]
    self.body.append(
        f'<div class="l3 x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px"><div class="l3n">{esc(name)}</div><div class="l3r">{esc(role)}</div>'
        f'<svg class="l3a" viewBox="-200 -200 400 400" style="left:-200px;top:-200px;width:400px;height:400px"><path id="{i}p" d="{arr[0]}"/>'
        f'<path id="{i}h" d="M -140 -28 L -130 -40 L -114 -32"/></svg></div>')
    self.js(f"IN('#{i}', {self.L(t)}, {{y:20, blur:14, d:.42}});")
    self.js(f"DRAW('#{i}p', {self.L(t + 0.3)}, 0.4); DRAW('#{i}h', {self.L(t + 0.62)}, 0.15);")
    SFX(self, t, 'kartu-mendarat.wav', -10)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


# ═══════════════════════════ K11 ubin aplikasi (tanpa logo) ═══════════════════════════
def apptile(self, name, x, y, t=None, size=150, ic='app', sub=None, cls='', out=None, i=None, a='POP'):
    """Ubin aplikasi: ikon generik + NAMA (teks). Logo merek JANGAN digambar ulang. Id kartu = return; '#<id>' bisa di-lit('bad'/'on'/'dim')."""
    i = i or self.nid('ap')
    sub_h = f'<div class="apsub">{esc(sub)}</div>' if sub else ''
    inner = f'<div class="apic">{icon(ic, round(size * .38), 1.9)}</div><div class="apn">{esc(name)}</div>{sub_h}'
    self.el(inner, x, y, size, None, cls=f'aptile {cls}', t=t, a=a, o={'from': 0.4, 'ease': 'back.out(1.7)'} if a == 'POP' else None,
            out=out, i=i, style=f'min-height:{size}px')
    if t is not None:
        SFX(self, t, 'tink-kaca.wav' if (hash(i) % 2) else 'tink-kaca-b.wav', -11)
    return i


# ═══════════════════════════ K12 rel kronologi ═══════════════════════════
DAYS = [('24', 'SEL', 'NOV'), ('25', 'RAB', 'NOV'), ('26', 'KAM', 'NOV'), ('27', 'JUM', 'NOV'), ('28', 'SAB', 'NOV'), ('29', 'MIN', 'NOV'),
        ('30', 'SEN', 'NOV'), ('1', 'SEL', 'DES'), ('2', 'RAB', 'DES'), ('3', 'KAM', 'DES')]
EVENT = {'24': 'email pemeliharaan', '25': 'serangan siber', '26': 'malware + infrastruktur baru', '27': 'lapor BSSN',
         '30': 'pulih bertahap', '3': 'status hari ini'}


def daytrack(self, t, cur, prev=None, x=160, y=700, w=1600, label=True, out=None):
    """Rel kronologi (K12 versi timeline editor): 10 hari 24 Nov → 3 Des, 6 hari ber-kejadian punya klip, playhead kuning keemasan
    geser dari `prev` ke `cur` (tanggal sebagai string, mis. '25'). Klip hari aktif nyala; yang lewat abu."""
    i = self.nid('dt')
    n = len(DAYS)
    step = w / (n - 1)
    ks = [d[0] for d in DAYS]
    ci = ks.index(cur)
    pi = ks.index(prev) if prev in ks else ci
    cells = ''
    for k, (d, dn, mo) in enumerate(DAYS):
        cx = round(k * step)
        ev = d in EVENT
        st = 'on' if k == ci else ('done' if k < ci else '')
        cells += (f'<div class="dtc {st} {"ev" if ev else ""}" style="left:{cx}px"><div class="dtk"></div>'
                  f'<div class="dtd">{dn}</div><div class="dtn">{d}</div><div class="dtm">{mo}</div></div>')
        if ev and label and k == ci:
            cells += f'<div class="dtl" id="{i}l" style="left:{cx}px">{esc(EVENT[d])}</div>'
    self.body.append(f'<div class="dtr x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px"><div class="dtline"></div>'
                     f'<div class="dtfill" id="{i}f" style="width:{w}px"></div>{cells}'
                     f'<div class="dtph" id="{i}p" style="left:0px"><i></i></div></div>')
    self.js(f"IN('#{i}', {self.L(t)}, {{y:24, blur:10, d:.4}});")
    self.js(f"tl.set('#{i}p', {{x:{round(pi * step)}}}, 0); tl.set('#{i}f', {{scaleX:{(pi * step + 0.01) / w:.4f}}}, 0);")
    self.js(f"tl.to('#{i}p', {{x:{round(ci * step)}, duration:0.7, ease:'power3.inOut'}}, F({self.L(t + 0.3)}));"
            f"tl.to('#{i}f', {{scaleX:{(ci * step + 0.01) / w:.4f}, duration:0.7, ease:'power3.inOut'}}, F({self.L(t + 0.3)}));")
    if label and DAYS[ci][0] in EVENT:
        self.js(f"IN('#{i}l', {self.L(t + 0.85)}, {{y:12, blur:8, d:.3}});")
    SFX(self, t + 0.3, 'whoosh-udara.wav', -6)
    SFX(self, t + 1.0, 'tik-ui.wav', -13)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


# ═══════════════════════════ K14 kursor orb ═══════════════════════════
def orb(self, x0, y0, x1, y1, t, d=0.6, click=True, out=None):
    """Titik cahaya terbang melengkung (x0,y0)→(x1,y1) lalu 'klik' (riak kuning keemasan). Balikin id."""
    i = self.nid('ob')
    self.body.append(f'<div class="orbw x" id="{i}" style="left:0;top:0"><div class="orb"></div></div><div class="orbr x" id="{i}r"></div>')
    self.js(f"ORB('#{i}', '#{i}r', {self.L(t)}, {d}, {x0}, {y0}, {x1}, {y1}, {1 if click else 0});")
    if click:
        SFX(self, t + d, 'ping-orb.wav', -10)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)}, {{y:0}});")
    return i


# ═══════════════════════════ K16 kotak piksel + ring halftone ═══════════════════════════
_PX = [0]


def pixels(self, x, y, t, d=1.2, n=4, spread=150, size=18, seed=None, behind=False):
    """Gugus kotak piksel kuning keemasan yang loncat posisi tiap 2 frame (tanpa easing) di sekitar (x,y)."""
    _PX[0] += 1
    i = self.nid('px')
    lm = ' Lm' if behind else ''
    boxes = ''.join(f'<i style="width:{size}px;height:{size}px"></i>' for _ in range(n))
    self.body.append(f'<div class="pxg x{lm}" id="{i}" style="left:{x}px;top:{y}px">{boxes}</div>')
    self.js(f"PIX('#{i}', {self.L(t)}, {d}, {spread}, {seed if seed is not None else _PX[0] * 7 + 3});")
    SFX(self, t, 'piksel-taburan.wav', -14)
    return i


def halftone(self, x, y, t, r=420, behind=False):
    """Ring halftone mengembang dari (x,y): titik kuning keemasan, skala 0,3→1,6, pudar 0,45 dtk."""
    i = self.nid('ht')
    dots = []
    for ring in range(1, 9):
        rr = r * ring / 8
        k = 8 + ring * 7
        rad = 2.2 + ring * 0.75
        for j in range(k):
            a = 2 * math.pi * j / k + ring * .4
            dots.append(f'<circle cx="{r + rr * math.cos(a):.1f}" cy="{r + rr * math.sin(a):.1f}" r="{rad:.1f}"/>')
    lm = ' Lm' if behind else ''
    self.body.append(f'<svg class="htn x{lm}" id="{i}" viewBox="0 0 {2 * r} {2 * r}" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px">'
                     f'{"".join(dots)}</svg>')
    self.js(f"HALF('#{i}', {self.L(t)});")
    SFX(self, t, 'ledakan-halftone.wav', -7)
    return i


# ═══════════════════════════ K17 transisi ═══════════════════════════
def glitch(self, t):
    """Glitch negatif 5 frame mulai detik t (RGB split → overexpose → negatif ×2 → blur). Dikerjain di komposit FFmpeg."""
    _fx(self, 'glitch', t)
    SFX(self, t - 1 / FPS, 'glitch-negatif.wav', -5)


def silhouette(self, t, times=2):
    """Kilat siluet (K13): badan Dika putih penuh 1 frame, `times` kali jeda 6 frame. Cuma beat A (pakai matte)."""
    for k in range(times):
        _fx(self, 'sil', t + k * 0.2)
    SFX(self, t, 'kilat-siluet.wav', -7)


def flash_out(self):
    """Overexposure (K17b) di 0,2 dtk terakhir beat G → cut ke beat berikut."""
    self._flash_out = True
    SFX(self, self.t1 - 0.25, 'whoosh-udara.wav', -5)


def streak(self, t, behind=False):
    """Light streak (K17a): pita kuning keemasan + putih nyapu diagonal 0,3 dtk."""
    i = self.nid('sk')
    lm = ' Lm' if behind else ''
    self.body.append(f'<div class="stk x{lm}" id="{i}"><i class="a"></i><i class="b"></i></div>')
    self.js(f"STREAK('#{i}', {self.L(t)});")
    SFX(self, t, 'garis-cahaya.wav', -6)
    return i


def punch(self, t=None):
    """Zoom kecil 1,035→1 di awal beat A (gerak kamera, dikerjain FFmpeg)."""
    _fx(self, 'punch', t if t is not None else self.t0)


# ═══════════════════════════ K19 blok highlight ═══════════════════════════
def blok(self, text, x, y, t, size=34, out=None, behind=False, i=None):
    """Blok kuning keemasan geser masuk dari kiri di belakang kata kecil; teks hitam (aturan brand)."""
    i = i or self.nid('bk')
    lm = ' Lm' if behind else ''
    self.body.append(f'<div class="blk x{lm}" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px"><i></i><b>{esc(text)}</b></div>')
    self.js(f"BLOK('#{i}', {self.L(t)});")
    SFX(self, t, 'tik-ui-b.wav', -14)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


def stamp(self, text, x, y, t, rot=-8, cls='bad', size=40, out=None, i=None):
    """Cap stempel (mis. DITUTUP / GAGAL / BELUM DIJAWAB) jatuh dari skala 1,6 + sedikit getar. cls: bad (merah) | on (kuning keemasan)"""
    i = i or self.nid('st')
    self.body.append(f'<div class="stp {cls} x" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:rotate({rot}deg)">{esc(text)}</div>')
    self.js(f"STAMP('#{i}', {self.L(t)});")
    SFX(self, t, 'kartu-mendarat.wav', -9)
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


for _f in (giant, lm_shade, comment, title3, lower3, apptile, daytrack, orb, pixels, halftone, glitch, silhouette, flash_out, streak,
           punch, blok, stamp):
    setattr(Beat, _f.__name__, _f)
