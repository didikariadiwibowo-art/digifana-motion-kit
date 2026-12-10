#!/usr/bin/env python3
"""Kit beat YT 12 NOV 26. SEMUA waktu yang dikasih ke helper = detik ABSOLUT di take (hasil at()); kit yang ubah ke lokal.

Mode:
  Board  (B)  papan gelap + grafis kiri (x 84..1250, y 60..930). Kanan x 1340..1880 = kartu muka (ditempel FFmpeg).
              Pita y 950..1050 = caption. Semua elemen keluar otomatis 0,34 dtk sebelum beat habis -> beat berikut mulai papan kosong.
  Screen (C)  rekaman layar / plate halaman penuh + kamera + sorotan. PiP muka kanan bawah x 1584..1888, y 508..1048.
  Face   (A)  overlay transparan di atas muka penuh (png-sequence).
"""
import html as H
import json
import re

from core import P, FPS, fr, write_comp, video_tag
from icons import icon  # noqa: F401

REG = []
CLAUDE_SVG = re.sub(r'<title>.*?</title>', '', (P / 'assets/img/claude.svg').read_text())

BOARD_BG = ('<div class="board"><div class="grid"></div><div class="plus"></div><div class="glow"></div><div class="glow2"></div>'
            '<div class="vig"></div></div>')
SLOT = ('<div class="abs" style="left:1340px;top:40px;width:540px;height:1000px;border-radius:24px;background:#050505;'
        'box-shadow:0 40px 90px rgba(0,0,0,.7),0 0 0 1px rgba(255,255,255,.10),0 0 70px rgba(255,153,28,.07)"></div>')
PIPSLOT = ('<div class="abs" style="left:1584px;top:508px;width:304px;height:540px;border-radius:18px;background:#050505;'
           'box-shadow:0 30px 70px rgba(0,0,0,.75),0 0 0 1.5px rgba(255,255,255,.16)"></div>')


def esc(s):
    return H.escape(str(s), quote=False)


def claude(size=44, pad=None):
    """logo Claude asli di ubin gelap"""
    pad = pad if pad is not None else round(size * 0.2)
    svg = CLAUDE_SVG.replace('<svg ', f'<svg width="{size - 2 * pad}" height="{size - 2 * pad}" ', 1)
    return f'<span class="claude" style="width:{size}px;height:{size}px;border-radius:{round(size * .28)}px">{svg}</span>'


def J(o):
    return json.dumps(o or {})


class Beat:
    mode = 'B'
    auto_out = True

    def __init__(self, bid, t0, t1):
        self.bid = bid
        self.f0, self.f1 = fr(t0), fr(t1)
        assert self.f1 > self.f0, bid
        self.t0, self.dur = self.f0 / FPS, (self.f1 - self.f0) / FPS
        self.t1 = self.f1 / FPS
        self.body, self.code, self.css, self.media = [], [], [], []
        self._n = 0
        self.fade_in = self.fade_out = 0.0     # crossfade whole-frame dari/ke muka penuh (detik), dipakai render_final
        REG.append(self)

    # --- waktu ---
    def L(self, t):
        # Penjaga: waktu di luar beat (±0,6 dtk) hampir selalu at('frasa') tanpa `after` yang nyangkut di beat lain.
        if t < self.t0 - 0.6 or t > self.t0 + self.dur + 0.6:
            import sys
            print(f'⚠ {self.bid}: waktu {t:.2f} di luar beat {self.t0:.2f}–{self.t0 + self.dur:.2f} '
                  f'(pakai at(frasa, t0)?)', file=sys.stderr)
        return round(min(max(t - self.t0, 0.0), self.dur), 3)

    def nid(self, p='e'):
        self._n += 1
        return f'{p}{self._n}'

    def js(self, code):
        self.code.append(code)

    def raw(self, html_):
        self.body.append(html_)

    # --- elemen generik (posisi absolut di bidang grafis) ---
    def el(self, inner='', x=None, y=None, w=None, h=None, cls='', t=None, a='IN', o=None, out=None, style='', tag='div', i=None):
        i = i or self.nid()
        st = 'position:absolute;'
        for k, v in (('left', x), ('top', y), ('width', w), ('height', h)):
            if v is not None:
                st += f'{k}:{v}px;'
        self.body.append(f'<{tag} id="{i}" class="{cls} x" style="{st}{style}">{inner}</{tag}>')
        if t is not None:
            self.js(f"{a}('#{i}', {self.L(t)}, {J(o) if (o or a != 'FADE') else '0.35'});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)});")
        return i

    def anim(self, fn, sel, t, *args):
        """panggil helper lib.js: fn(sel, tLokal, ...args)"""
        a = ''.join(', ' + (x if isinstance(x, str) and x.startswith('js:') else json.dumps(x)).replace('js:', '', 1) for x in args)
        self.js(f"{fn}({json.dumps(sel)}, {self.L(t)}{a});")

    def to(self, sel, t, vars_, d=0.5, ease='power2.out'):
        self.js(f"TO({json.dumps(sel)}, {self.L(t)}, {json.dumps(vars_)}, {d}, {json.dumps(ease)});")

    def out(self, sel, t, o=None):
        self.js(f"OUT({json.dumps(sel)}, {self.L(t)}, {J(o)});")

    def count(self, sel, t, a, b, d=1.0, fmt='id'):
        f = {'id': "v=>Math.round(v).toLocaleString('id-ID')", 'int': 'v=>String(Math.round(v))',
             'k': "v=>Math.round(v)+'k'", 'pct': "v=>Math.round(v)+'%'",
             'mmss': "v=>{v=Math.max(0,Math.round(v));return String(Math.floor(v/60)).padStart(2,'0')+':'+String(v%60).padStart(2,'0')}"}.get(fmt, fmt)
        self.js(f"COUNT({json.dumps(sel)}, {self.L(t)}, {a}, {b}, {d}, {f});")

    def type(self, sel, t, text, cps=26):
        self.js(f"TYPE({json.dumps(sel)}, {self.L(t)}, {json.dumps(text)}, {cps});")
        return len(text) / cps

    def meta(self):
        return {'id': self.bid, 'mode': self.mode, 'f0': self.f0, 'f1': self.f1, 't0': round(self.t0, 4), 'dur': round(self.dur, 4),
                'fade_in': self.fade_in, 'fade_out': self.fade_out}


class Board(Beat):
    """Papan + grafis kiri. Bidang grafis (#pl) 'napas' 3D pelan."""
    mode = 'B'

    def __init__(self, bid, t0, t1, breathe=True):
        super().__init__(bid, t0, t1)
        self.breathe = breathe
        self.wires = []

    # judul beat: '[kata kunci]' -> stabilo amber nyapu
    def title(self, text, t, hl=None, cls='', x=None, y=None, w=None, size=None):
        i = self.nid('t')
        k = [0]

        def rep(m):
            k[0] += 1
            return f'<span class="hlw" id="{i}h{k[0]}"><i></i><b>{esc(m.group(1))}</b></span>'
        inner = re.sub(r'\[(.+?)\]', rep, esc(text).replace('\n', '<br>'))
        st = ''.join(f'{a}:{v}px;' for a, v in (('left', x), ('top', y), ('max-width', w), ('font-size', size)) if v is not None)
        self.body.append(f'<div id="{i}" class="bt {cls} x" style="{st}">{inner}</div>')
        self.js(f"IN('#{i}', {self.L(t)}, {{y:24, blur:12, d:0.5}});")
        hl = hl if isinstance(hl, (list, tuple)) else [hl if hl is not None else t + 0.55] * k[0]
        for n in range(k[0]):
            self.js(f"HLW('#{i}h{n + 1}', {self.L(hl[min(n, len(hl) - 1)])});")
        return i

    def eyebrow(self, text, t, x=84, y=20):
        return self.el(f'<i></i>{esc(text)}', x, y, cls='eyb', t=t, o={'y': 14})

    def card(self, x, y, w, h=None, inner='', t=None, cls='pad', a='IN3', o=None, out=None, style=''):
        i = self.nid('c')
        return self.el(inner + f'<div class="ring" id="{i}r"></div>', x, y, w, h, cls=f'cd {cls}', t=t, a=a, o=o, out=out, style=style, i=i)

    def on(self, cid, t, t_off=None):
        """nyalain cincin amber kartu"""
        self.js(f"tl.to('#{cid}r', {{autoAlpha:1, duration:0.25}}, F({self.L(t)}));")
        if t_off is not None:
            self.js(f"tl.to('#{cid}r', {{autoAlpha:0, duration:0.25}}, F({self.L(t_off)}));")

    def pill(self, text, x, y, t=None, cls='', a='POP', o=None, out=None, ic=None):
        inner = (icon(ic, 22, 2) if ic else '') + text
        return self.el(inner, x, y, cls=f'pill {cls}', t=t, a=a, o=o, out=out)

    def lab(self, text, x, y, t=None, cls='', out=None):
        i = self.nid('l')
        self.body.append(f'<div id="{i}" class="lab {cls} x" style="left:{x}px;top:{y}px">{esc(text)}</div>')
        self.js(f"FADE('#{i}', {self.L(t if t is not None else self.t0 + 0.2)});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)});")
        return i

    def wire(self, d, t, cls='', dur=0.6):
        i = self.nid('w')
        self.wires.append(f'<path id="{i}" class="{cls} x" d="{d}"/>')
        self.js(f"FADE('#{i}', {self.L(t)}, {dur});" if 'dash' in cls else f"DRAW('#{i}', {self.L(t)}, {dur});")
        return i

    def ilus(self, text='ILUSTRASI CARA KERJA', t=None):
        return self.el(esc(text), cls='ilus', t=t if t is not None else self.t0 + 0.3, a='FADE', o=None)

    def build(self):
        svg = f'<svg class="wires" viewBox="0 0 1300 1080">{"".join(self.wires)}</svg>' if self.wires else ''
        body = BOARD_BG + SLOT + f'<div class="g3"><div class="pl" id="pl">{svg}{"".join(self.body)}</div></div>'
        js = ['BOARD(T0, DUR);']
        if self.breathe:
            js.append("BREATHE('#pl', T0, DUR, {ry:1.5, rx:0.8, per:11});")
        js += self.code
        if self.auto_out:
            js.append(f"OUT('.x', {max(self.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")
        return write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), ''.join(self.css), self.media)


def chapter(bid, t0, t1, n, title, t_title=None, hl=None, sub=None):
    """Kartu bab n/15: angka amber 3D masuk dari blur + miring, '/15' abu, judul + stabilo, rel 15 kotak."""
    b = Board(bid, t0, t1)
    tt = t_title if t_title is not None else t0 + 0.75
    wide = 215 if n == 1 else (385 if n < 10 else (455 if n == 11 else (640 if n == 10 else 590)))
    b.raw(f'<div id="chn" class="chn x"><span class="f">{n}</span></div>')
    b.raw(f'<div id="chof" class="chof x" style="left:{84 + wide + 26}px;top:112px">/15</div>')
    b.js("tl.set('#chn,#chof', {autoAlpha:0}, 0);")
    b.js("tl.fromTo('#chn', {autoAlpha:0, rotationY:-62, rotationX:14, z:-500, scale:1.25, filter:'blur(26px)', transformPerspective:1500},"
         " {autoAlpha:1, rotationY:-9, rotationX:3, z:0, scale:1, filter:'blur(0px)', duration:0.85, ease:'power3.out', immediateRender:false}, F(0.08));")
    b.js("tl.to('#chn', {rotationY:7, rotationX:-2, duration:DUR, ease:'sine.inOut'}, F(0.93));")
    b.js("IN('#chof', 0.42, {x:-30, y:0, blur:10});")
    k = [0]

    def rep(m):
        k[0] += 1
        return f'<span class="hlw" id="chh{k[0]}"><i></i><b>{esc(m.group(1))}</b></span>'
    inner = re.sub(r'\[(.+?)\]', rep, esc(title).replace('\n', '<br>'))
    b.raw(f'<div id="cht" class="cht x">{inner}</div>')
    b.js(f"IN('#cht', {b.L(tt)}, {{y:34, blur:14, d:0.55}});")
    for j in range(k[0]):
        b.js(f"HLW('#chh{j + 1}', {b.L((hl if hl is not None else tt + 0.35) + j * 0.2)});")
    if sub:
        b.el(sub, 86, 790, cls='abs', t=tt + 0.5, o={'y': 16}, style='font:400 30px/1.4 Inter;color:rgba(255,255,255,.66);max-width:1150px')
    # rel 15 kotak + tahap
    stage = 0 if n <= 5 else (1 if n <= 10 else 2)
    cells = ''
    for m in range(1, 16):
        st = 'on' if m == n else ('done' if m < n else '')
        gap = 'margin-left:22px;' if m in (6, 11) else ''
        cells += f'<span class="rc {st}" style="{gap}">{m:02d}</span>'
    names = ['DASAR', 'MENENGAH', 'MAHIR']
    b.css.append('.rail{position:absolute;left:86px;top:880px;display:flex;gap:8px;align-items:center}'
                 '.rc{display:inline-flex;align-items:center;justify-content:center;width:58px;height:44px;border-radius:12px;'
                 'border:1px solid rgba(255,255,255,.14);font:400 17px Mono;color:rgba(255,255,255,.38);background:rgba(255,255,255,.03)}'
                 '.rc.done{color:rgba(255,255,255,.8);border-color:rgba(255,255,255,.3);background:rgba(255,255,255,.07)}'
                 '.rc.on{background:#FF991C;color:#0A0A0A;border-color:#FFC27A;font-family:Inter;font-weight:700;box-shadow:0 0 26px rgba(255,153,28,.5)}'
                 '.stg{position:absolute;top:846px;font:400 14px Mono;letter-spacing:.2em;color:rgba(255,255,255,.4)}.stg.on{color:#FF991C}')
    b.raw(f'<div class="rail x" id="rail">{cells}</div>')
    for s, xx in enumerate((86, 86 + 5 * 66 + 22, 86 + 10 * 66 + 44)):
        b.raw(f'<div class="stg x {"on" if s == stage else ""}" style="left:{xx}px">{names[s]}</div>')
    b.js("IN('#rail .rc', 0.5, {y:14, s:0.9, blur:4, d:0.3, st:0.022}); FADE('.stg', 0.6);")
    b.js("tl.fromTo('#rail .rc.on', {scale:1}, {scale:1.16, duration:0.18, yoyo:true, repeat:1, ease:'power2.out', immediateRender:false}, F(1.05));")
    return b


class Screen(Beat):
    """Rekaman layar asli / plate halaman, penuh 1920x1080 + kamera. src = file di assets/media (mp4 / png / jpg).
    fly=True: layar terbang masuk 3D dari papan (awal) dan keluar (akhir) -> nyambung ke beat papan."""
    mode = 'C'

    def __init__(self, bid, t0, t1, src, media_start=0.0, cam0=(960, 540, 1.0), fly_in=True, fly_out=True, bg='#0c0c0d', free=False):
        super().__init__(bid, t0, t1)
        self.free = free          # kamera boleh keluar batas (terminal: latar = warna jendela, jadi mulus)
        self.src, self.media_start, self.bg = src, media_start, bg
        self.media.append(src)
        self.cams = [(0.0, 0.0) + self.clamp(*cam0)]
        self.ann, self.fly_in, self.fly_out = [], fly_in, fly_out
        if free:
            self.term(None)

    def clamp(self, cx, cy, z):
        if self.free:
            return cx, cy, z
        hw, hh = 960 / z, 540 / z
        return min(max(cx, hw), 1920 - hw), min(max(cy, hh), 1080 - hh), z

    def cam(self, t, cx, cy, z, d=0.9):
        self.cams.append((self.L(t), d) + self.clamp(cx, cy, z))

    def focus(self, t, x, y, w, h, z=None, d=0.9, sx=800, sy=440, maxw=1380):
        """kamera: kotak (x,y,w,h) koordinat layar jatuh di tengah area aman (kiri PiP). t=None -> posisi awal."""
        z = z or min(2.4, maxw / max(w, 1))
        cx, cy = x + w / 2 + (960 - sx) / z, y + h / 2 + (540 - sy) / z
        if t is None:
            self.cams[0] = (0.0, 0.0) + self.clamp(cx, cy, z)
        else:
            self.cam(t, cx, cy, z, d)

    def term(self, t, d=0.7):
        """tampilan jendela terminal utuh (skala 0,82) di area aman kiri-atas; PiP & caption jatuh di luar jendela"""
        self.focus(t, 0, 0, 1920, 1080, z=0.82, d=d, sx=800, sy=470)

    def zat(self, t):
        z = self.cams[0][4]
        for (ct, d, cx, cy, cz) in self.cams[1:]:
            if self.L(t) > ct:
                z = cz
        return z

    def box(self, t, x, y, w, h, out=None, pad=6):
        z = self.zat(t)
        i = self.nid('b')
        self.ann.append(f'<div id="{i}" class="hbox" style="left:{x - pad}px;top:{y - pad}px;width:{w + 2 * pad}px;height:{h + 2 * pad}px;'
                        f'border-width:{max(2.0, 4.5 / z):.2f}px;border-radius:{12 / z:.1f}px"></div>')
        self.js(f"BOX('#{i}', {self.L(t)});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)}, {{y:0}});")
        return i

    def mark(self, t, x, y, w, h, out=None, mul=False, d=0.45):
        """stabilo nyapu di koordinat layar (mul=True buat halaman terang)"""
        i = self.nid('m')
        self.ann.append(f'<div id="{i}" class="mk {"mul" if mul else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>')
        self.js(f"MARK('#{i}', {self.L(t)}, {d});")
        if out is not None:
            self.js(f"FOUT('#{i}', {self.L(out)});")
        return i

    def vtag(self, t, text, x, y, cls='', out=None, anchor='tl'):
        z = self.zat(t)
        i = self.nid('v')
        tx = {'tl': '', 'bl': ' translateY(-100%)', 'tr': ' translateX(-100%)', 'br': ' translate(-100%,-100%)'}[anchor]
        self.ann.append(f'<div class="abs" style="left:{x}px;top:{y}px;transform:scale({1 / z:.4f}){tx};transform-origin:0 0">'
                        f'<div id="{i}" class="tag {cls}" style="position:relative">{text}</div></div>')
        self.js(f"POP('#{i}', {self.L(t)}, {{from:0.7}});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)}, {{y:0}});")
        return i

    # elemen koordinat PANEL (nggak ikut kamera)
    def tag(self, t, text, x, y, cls='', out=None):
        return self.el(text, x, y, cls=f'tag {cls}', t=t, a='POP', o={'from': 0.7}, out=out)

    def source(self, t, text, x=40, y=40, out=None):
        return self.el(f'<b>SUMBER</b>{esc(text)}', x, y, cls='src', t=t, a='IN', o={'y': -16}, out=out)

    def keys(self, t, ks, x, y, out=None):
        inner = '<span class="plusk">+</span>'.join(f'<span class="key">{esc(k)}</span>' for k in ks)
        return self.el(inner, x, y, cls='keys', t=t, a='POP', o={'from': 0.6}, out=out)

    def dim(self, t, out=None, blur=7, br=0.42):
        self.js(f"tl.to('#cam', {{filter:'blur({blur}px) brightness({br})', duration:0.4, ease:'power1.inOut'}}, F({self.L(t)}));")
        if out is not None:
            self.js(f"tl.to('#cam', {{filter:'blur(0px) brightness(1)', duration:0.4, ease:'power1.inOut'}}, F({self.L(out)}));")

    def lift(self, t, inner, x, y, w, cls='', out=None, o=None):
        return self.el(inner, x, y, w, cls=f'lift {cls}', t=t, a='IN3', o=o or {'ry': -14, 'rx': 6, 'z': -120, 'y': 30}, out=out)

    def build(self):
        is_vid = self.src.endswith('.mp4')
        media = (video_tag('v', self.src, self.dur, self.media_start) if is_vid
                 else f'<img class="plate" src="assets/media/{self.src}">')
        c0 = self.cams[0]
        js = ['BOARD(T0, DUR);', f"CAMSET('#cam', {c0[2]:.1f}, {c0[3]:.1f}, {c0[4]:.3f});"]
        for (t, d, cx, cy, z) in self.cams[1:]:
            js.append(f"CAMTO('#cam', {t:.3f}, {d:.3f}, {cx:.1f}, {cy:.1f}, {z:.3f});")
        if self.fly_in:
            js.append("tl.fromTo('#winw', {autoAlpha:0, scale:0.56, rotationY:-30, rotationX:9, x:-150, y:30, borderRadius:44, transformPerspective:2200},"
                      " {autoAlpha:1, scale:1, rotationY:0, rotationX:0, x:0, y:0, borderRadius:0, duration:0.62, ease:'power3.out'}, 0);"
                      "FADE('#pipslot', 0.2, 0.3);")
        if self.fly_out:
            js.append(f"tl.to('#winw', {{autoAlpha:0, scale:0.6, rotationY:26, rotationX:-6, x:160, borderRadius:44, duration:0.36, ease:'power2.in'}}, F({max(self.dur - 0.38, 0):.3f}));"
                      f"FOUT('#pipslot', {max(self.dur - 0.3, 0):.3f}, 0.2);")
        js += self.code
        body = (BOARD_BG + f'<div id="winw" class="abs" style="left:0;top:0;width:1920px;height:1080px;overflow:hidden;background:{self.bg};'
                f'box-shadow:0 60px 140px rgba(0,0,0,.8)"><div class="cam" id="cam">{media}<div class="ann">{"".join(self.ann)}</div></div>'
                f'{"".join(self.body)}</div><div id="pipslot">{PIPSLOT}</div>')
        return write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), ''.join(self.css), self.media)


class Face(Beat):
    """Overlay transparan di atas muka penuh (render png-sequence)."""
    mode = 'A'

    def kw(self, parts, x, y, times, w=520, size=62, out=None, align='left'):
        """kata kinetik: parts = [('teks', amber?), ...] ; times = detik absolut per kata"""
        i = self.nid('k')
        spans = ''.join(f'<span class="{"a" if a else ""}">{esc(tx)} </span>' for tx, a in parts)
        self.body.append(f'<div id="{i}" class="kw x" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;text-align:{align}">{spans}</div>')
        self.js(f"WORDS('#{i} span', {json.dumps([self.L(t) for t in times])});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)});")
        return i

    def shade(self, css_bg, t=None, out=None):
        i = self.nid('s')
        self.body.insert(0, f'<div id="{i}" class="shade" style="background:{css_bg}"></div>')
        if t is not None:
            self.js(f"FADE('#{i}', {self.L(t)}, 0.5);")
        if out is not None:
            self.js(f"FOUT('#{i}', {self.L(out)}, 0.4);")
        return i

    def build(self):
        js = list(self.code)
        if self.auto_out:
            js.append(f"OUT('.x', {max(self.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")
        body = f'<div class="g3" style="width:1920px"><div class="pl" id="pl" style="width:1920px">{"".join(self.body)}</div></div>'
        return write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), ''.join(self.css), self.media)


def write_registry():
    (P / 'analysis/beats.json').write_text(json.dumps([b.meta() for b in REG], indent=1))
