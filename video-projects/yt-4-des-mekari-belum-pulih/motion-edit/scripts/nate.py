#!/usr/bin/env python3
"""Komponen 7 pola Nate Herk (video kantor AI 15 OCT 26) buat YT 15 NOV 26. SEMUA waktu = detik ABSOLUT di take (hasil at()).

  G(bid, t0, t1)            grafis penuh, latar Nate (busur amber, lantai grid jalan, haze, grain). Area x 80..1840, y 56..930.
                            Pita y 950..1060 = caption (KOSONGKAN).
  Face / A                  overlay di atas muka penuh (kit.Face). Sisi kosong: kiri x 40..560, kanan x 1360..1880.

Pola (dipanggil sebagai method beat, mis. b.numcards(...)):
  1 muka + kartu kaca samping : b.glass / b.chip / b.kw (Face)
  2 kartu kaca bernomor flip  : b.numcards
  3 hub orbit                 : b.hub
  4 lingkaran + garis ke pill : b.ringmap
  5 jendela 3D + punch-in     : w = b.window('plate', ...); w.focus(t, 'kalimat'); w.mark(t, 'kalimat')
  6 tumpukan lapis isometrik  : b.iso + b.iso_on
  7 kursor klik + chat/kartu  : b.chat, b.cursor/b.move/b.click
"""
import json
import math
import os
import re
from pathlib import Path

import kit
from kit import Beat, Board, esc, J
from core import P, write_comp
from icons import icon

PLATES = P / 'plates'
MEDIA_PLATES = P / 'assets/media/plates'
MEDIA_PLATES.mkdir(parents=True, exist_ok=True)
for f in PLATES.glob('*.png'):
    d = MEDIA_PLATES / f.name
    if not d.exists() or d.stat().st_ino != f.stat().st_ino:
        if d.exists():
            d.unlink()
        os.link(f, d)

SFX = []          # (detik absolut, nama file sfx, delta dB terhadap RMS suara) — dicatat helper, ditulis build.py (build penuh)


def sfx(self, t, name, delta=-5.0):
    SFX.append((round(float(t), 3), name, float(delta), self.bid))


NBG_HTML = ('<div class="nbg"><div class="haze"></div><div class="haze2"></div><div class="arc"></div><div class="floor"></div>'
            '<div class="dots"></div><div class="vg"></div></div>')
CUR_SVG = ('<svg class="cur x" id="{id}" viewBox="0 0 24 24"><path d="M3 2 L3 19 L7.6 14.6 L10.6 21.4 L13.4 20.2 L10.5 13.6 L17 13.4 Z" '
           'fill="#fff" stroke="#0A0A0A" stroke-width="1.4" stroke-linejoin="round"/></svg><div class="rip" id="{id}r"></div>')
LOCK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'


def _hl(text, bid):
    """'teks [kunci]' -> span stabilo HLW; balikin (html, jumlah)"""
    k = [0]

    def rep(m):
        k[0] += 1
        return f'<span class="hlw" id="{bid}h{k[0]}"><i></i><b>{esc(m.group(1))}</b></span>'
    return re.sub(r'\[(.+?)\]', rep, esc(text).replace('\n', '<br>')), k[0]


class G(Board):
    """Grafis penuh pola Nate (mode G)."""
    mode = 'G'

    def build(self):
        svg = (f'<svg class="wires" viewBox="0 0 1920 1080" style="width:1920px;height:1080px">{"".join(self.wires)}</svg>'
               if self.wires else '')
        body = NBG_HTML + f'<div class="g3 full"><div class="pl" id="pl">{svg}{"".join(self.body)}</div></div><div class="grain"></div>'
        js = ['NBG(T0, DUR);']
        if self.breathe:
            js.append("BREATHE('#pl', T0, DUR, {ry:1.1, rx:0.6, per:13});")
        js += self.code
        if self.auto_out:
            js.append(f"OUT('.x', {max(self.dur - 0.34, 0):.3f}, {{y:-14, d:0.26}});")
        return write_comp(self.bid, self.t0, self.dur, body, '\n'.join(js), ''.join(self.css), self.media)


# ═══════════════════════════ dasar ═══════════════════════════
def glass(self, x, y, w=None, h=None, inner='', t=None, cls='', a='IN3', o=None, out=None, style='', i=None):
    """kartu kaca (.gl). cls: solid | dark | on | bad | dim | pad"""
    return self.el(inner, x, y, w, h, cls=f'gl {cls}', t=t, a=a, o=o, out=out, style=style, i=i or self.nid('g'))


def tile(self, ic, x, y, size=112, t=None, cls='', a='POP', out=None, i=None, o=None):
    inner = icon(ic, int(size * 0.46), 1.9)
    return self.el(inner, x, y, size, size, cls=f'tile {cls}', t=t, a=a, o=o, out=out,
                   style=f'position:absolute;border-radius:{round(size * .27)}px', i=i or self.nid('ti'))


def chip(self, text, x, y, t=None, ic=None, cls='', a='IN', o=None, out=None, i=None):
    inner = (f'<span class="ci">{icon(ic, 28 if "sm" not in cls else 22, 2)}</span>' if ic else '') + f'<span>{text}</span>'
    if not ic:
        inner = f'<span style="padding-left:18px">{text}</span>'
    return self.el(inner, x, y, cls=f'chip {cls}', t=t, a=a, o=o or {'y': 20}, out=out, i=i or self.nid('ch'))


ZL = 90                     # pil diangkat translateZ biar di atas bayangan jendela 3D; posisi dikompensasi biar mendarat di x,y yang diminta


def _zfix(x, y):
    k = (2000 - ZL) / 2000      # .g3.full perspective 2000, origin 960 470
    return round(960 + (x - 960) * k), round(470 + (y - 470) * k)


def srcpill(self, text, x, y, t, out=None):
    x, y = _zfix(x, y)
    return self.el(f'<b>SUMBER</b>{esc(text)}', x, y, cls='srcp', t=t, a='IN', o={'y': -14}, out=out, i=self.nid('sp'),
                   style=f'translate:0 0 {ZL}px')      # di atas bayangan jendela 3D


def head(self, text, t, eyebrow=None, y=60, size=58, x=0, w=1920, align='center', hl=None, num=None, t_title=None):
    """judul chrome gaya Nate + eyebrow pil. '[kata]' = stabilo amber (teks jadi hitam)."""
    i = self.nid('hd')
    inner, k = _hl(text, i)
    if k == 0:
        inner = f'<span class="chrome">{inner}</span>'
    eb = (f'<div class="eyebrow" id="{i}eb">{f"<b>{esc(num)}</b>" if num else ""}{esc(eyebrow)}</div>' if eyebrow else '')
    self.body.append(f'<div class="abs x" id="{i}" style="left:{x}px;width:{w}px;top:{y}px;text-align:{align}">{eb}'
                     f'<div class="ttl" id="{i}tt" style="margin-top:{16 if eyebrow else 0}px;font-size:{size}px;text-shadow:0 0 30px rgba(255,255,255,.14)">{inner}</div></div>')
    if eyebrow:
        self.js(f"IN('#{i}eb', {self.L(t)}, {{y:18}});")
    tt = t_title if t_title is not None else t + (0.1 if eyebrow else 0)
    self.js(f"IN('#{i}tt', {self.L(tt)}, {{y:28, s:.9, blur:14, d:.5}});")
    hl = hl if isinstance(hl, (list, tuple)) else [hl if hl is not None else tt + 0.6] * k
    for n in range(k):
        self.js(f"HLW('#{i}h{n + 1}', {self.L(hl[min(n, len(hl) - 1)])});")
    return i


def bigt(self, text, x, y, t, size=120, cls='chrome', a='IN', o=None, out=None, w=None, align='left'):
    """teks besar kinetik (chrome/goldtxt). '[kata]' -> goldtxt"""
    inner = re.sub(r'\[(.+?)\]', lambda m: f'<span class="goldtxt">{esc(m.group(1))}</span>', esc(text).replace('\n', '<br>'))
    st = f'font-size:{size}px;text-align:{align};' + (f'width:{w}px;white-space:normal;' if w else '')
    i = self.nid('bt')
    self.body.append(f'<div id="{i}" class="bigt x" style="left:{x}px;top:{y}px;{st}"><span class="{cls}">{inner}</span></div>')
    self.js(f"{a}('#{i}', {self.L(t)}, {J(o or {'y': 40, 's': 0.9, 'blur': 18, 'd': 0.55})});")
    if out is not None:
        self.js(f"OUT('#{i}', {self.L(out)});")
    return i


def strike(self, x, y, w, t, rot=0, i=None):
    i = i or self.nid('sk')
    self.body.append(f'<div class="strike x" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div>')
    self.js(f"STRIKE('#{i}', {self.L(t)});")
    return i


def lit(self, sel, t, cls='on'):
    """nyalain kelas (on/dim/bad) di elemen pada detik t. sel = '#id' atau beberapa."""
    self.js(f"ON({json.dumps(sel)}, {self.L(t)}, {json.dumps(cls)});")


def unlit(self, sel, t):
    self.js(f"OFF({json.dumps(sel)}, {self.L(t)});")


def pulse(self, sel, t, k=1.07):
    self.js(f"PULSE({json.dumps(sel)}, {self.L(t)}, {k});")


# ═══════════════════════════ pola 2: kartu bernomor ═══════════════════════════
def numcards(self, items, cy=560, w=340, h=410, gap=46, tilt=8, flip=False, num=True, label_size=30, icon_size=60, x0=None):
    """items: dict(icon, label, sub?, t, on?, off?, back?) waktu absolut. id kartu: {sid}c{i}, tile {sid}i{i}."""
    sid = self.nid('nc')
    n = len(items)
    total = n * w + (n - 1) * gap
    x0 = 960 - total / 2 if x0 is None else x0
    for i, it in enumerate(items):
        k = i - (n - 1) / 2
        x = x0 + i * (w + gap)
        ry, z = -k * tilt, -abs(k) * 40
        numhtml = (f'<div class="abs" style="left:30px;top:22px;font:700 64px/1 Unbounded;transform:skewX(-9deg)"><span class="goldtxt">{it.get("n", i + 1)}</span></div>'
                   if num else '')
        sub = (f'<div class="abs" style="left:24px;right:24px;top:{h * .3 + 210:.0f}px;text-align:center;font:400 22px/1.35 Inter;color:rgba(255,255,255,.68)">{it["sub"]}</div>'
               if it.get('sub') else '')
        front = (f'<div class="gl solid face" id="{sid}c{i}" style="inset:0">{numhtml}'
                 f'<div class="tile abs" id="{sid}i{i}" style="left:{(w - 128) / 2:.0f}px;top:{h * .3 - 10:.0f}px;width:128px;height:128px;border-radius:34px">{icon(it["icon"], icon_size)}</div>'
                 f'<div class="abs" style="left:18px;right:18px;top:{h * .3 + 136:.0f}px;text-align:center;font:600 {label_size}px/1.18 Unbounded;letter-spacing:-.025em">{it["label"]}</div>{sub}</div>')
        if flip:
            back = (f'<div class="gl face" style="inset:0;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center">'
                    f'<div style="font:700 150px/1 Unbounded;transform:skewX(-9deg)"><span class="chrome" style="opacity:.55">{it.get("back", i + 1)}</span></div></div>')
            body = f'<div class="abs p3 x" id="{sid}f{i}" style="inset:0">{front}{back}</div>'
        else:
            body = f'<div class="abs x" id="{sid}w{i}" style="inset:0">{front}</div>'
        self.body.append(f'<div class="abs p3" style="left:{x:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px;transform:translateZ({z:.0f}px) rotateY({ry:.1f}deg)">{body}</div>')
        if flip:
            # TANPA filter blur: filter (walau blur 0) bikin preserve-3d rata → sisi belakang kebalik kelihatan
            # opacity < 1 juga bikin rata → muncul tanpa fade (visibility), cuma naik + membesar
            sfx(self, it['t'] + 0.05, 'pop.mp3', -7)
            self.js(f"tl.set('#{sid}f{i}', {{autoAlpha:0, rotationY:180}}, 0); tl.set('#{sid}f{i}', {{autoAlpha:1}}, F({self.L(it.get('t_in', it['t'] - .6))}));"
                    f"tl.fromTo('#{sid}f{i}', {{y:90, scale:.8}}, {{y:0, scale:1, duration:.55, ease:'back.out(1.5)', immediateRender:false}}, F({self.L(it.get('t_in', it['t'] - .6))}));"
                    f"tl.to('#{sid}f{i}', {{rotationY:0, duration:.7, ease:'back.out(1.3)'}}, F({self.L(it['t'])}));")
        else:
            self.js(f"IN3('#{sid}w{i}', {self.L(it['t'])}, {{ry:-24, rx:8, z:-200, y:70}});")
        if it.get('on') is not None:
            self.js(f"ON('#{sid}c{i}', {self.L(it['on'])}); ON('#{sid}i{i}', {self.L(it['on'])}); PULSE('#{sid}c{i}', {self.L(it['on'])});")
        if it.get('off') is not None:
            self.js(f"OFF('#{sid}c{i}', {self.L(it['off'])}); OFF('#{sid}i{i}', {self.L(it['off'])});")
        if it.get('dim') is not None:
            self.js(f"ON('#{sid}c{i}', {self.L(it['dim'])}, 'dim');")
    self.css.append('.face{backface-visibility:hidden;-webkit-backface-visibility:hidden}')
    return sid


# ═══════════════════════════ pola 3: hub orbit ═══════════════════════════
def hub(self, center, sats, cx=960, cy=500, rx=560, ry=270, a0=-90, csize=230, ssize=96, lbl=22, orbit=True):
    """center: dict(icon?, label, t, html?) ; sats: dict(icon, label, t, ang?, on?, cls?, pulse?, sub?). Id: {sid}ctr, {sid}s{i}, {sid}st{i}, garis {sid}l{i}"""
    sid = self.nid('hb')
    n = len(sats)
    pos = []
    for i, s in enumerate(sats):
        a = math.radians(s.get('ang', a0 + i * 360 / n))
        pos.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for i, (x, y) in enumerate(pos):
        self.wires.append(f'<path id="{sid}l{i}" class="x" d="M{cx:.0f} {cy:.0f} L{x:.0f} {y:.0f}"/>')
    if orbit:
        self.body.append(f'<div class="abs x" id="{sid}orb" style="left:{cx - rx:.0f}px;top:{cy - ry:.0f}px;width:{2 * rx}px;height:{2 * ry}px;border-radius:50%;'
                         f'border:1.5px dashed rgba(255,255,255,.14)"></div>')
        self.js(f"FADE('#{sid}orb', {self.L(center['t'])}, .6);")
    self.body += [f'<div class="pulse" id="{sid}p{i}"></div>' for i in range(n)]
    inner = center.get('html') or (
        (f'<div class="tile {center.get("cls", "on")}" style="width:{csize * .42:.0f}px;height:{csize * .42:.0f}px;border-radius:{csize * .13:.0f}px">'
         f'{icon(center["icon"], int(csize * .2))}</div>' if center.get('icon') else '') +
        f'<div style="font:700 {max(15, int(csize * .085))}px Unbounded;letter-spacing:.01em;text-align:center;line-height:1.15;padding:0 14px">{center.get("label", "")}</div>')
    self.body.append(f'<div class="abs x" id="{sid}ctr" style="left:{cx - csize / 2:.0f}px;top:{cy - csize / 2:.0f}px;width:{csize}px;height:{csize}px">'
                     f'<div class="gl solid {center.get("gcls", "on")}" id="{sid}cc" style="inset:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">{inner}</div></div>')
    self.js(f"IN('#{sid}ctr', {self.L(center['t'])}, {{s:.5, y:0, d:.6, ease:'back.out(1.6)'}});")
    for i, (s, (x, y)) in enumerate(zip(sats, pos)):
        sub = f'<div style="margin-top:6px;font:400 18px/1.3 Inter;color:rgba(255,255,255,.62)">{s["sub"]}</div>' if s.get('sub') else ''
        self.body.append(f'<div class="abs x" id="{sid}s{i}" style="left:{x - 130:.0f}px;top:{y - ssize / 2:.0f}px;width:260px;text-align:center">'
                         f'<div class="tile {s.get("cls", "")}" id="{sid}st{i}" style="margin:0 auto;width:{ssize}px;height:{ssize}px;border-radius:{ssize * .28:.0f}px">'
                         f'{icon(s["icon"], int(ssize * .46))}</div><div style="margin-top:12px;font:700 {lbl}px/1.2 Inter">{s["label"]}</div>{sub}</div>')
        self.js(f"DRAW('#{sid}l{i}', {self.L(s['t'])}, .45); POP('#{sid}s{i}', {self.L(s['t'] + .25)});")
        if s.get('on') is not None:
            self.js(f"ON('#{sid}st{i}', {self.L(s['on'])}); PULSE('#{sid}s{i}', {self.L(s['on'])});")
        for tp in ([s['pulse']] if isinstance(s.get('pulse'), (int, float)) else (s.get('pulse') or [])):
            self.js(f"TRAVEL('#{sid}p{i}', '#{sid}l{i}', {self.L(tp)}, .7);")
    return sid


# ═══════════════════════════ pola 4: lingkaran + garis ke pill ═══════════════════════════
def ringmap(self, big, small, items, t, cx=960, cy=520, r=200, colx=(150, 1390), rowy=None, pill_w=380):
    """lingkaran tengah (angka besar + label) dengan garis ke pill di kiri & kanan. items: dict(text, t, on?) (separuh pertama kiri)."""
    sid = self.nid('rm')
    n = len(items)
    left = items[:(n + 1) // 2]
    right = items[(n + 1) // 2:]
    rowy = rowy or (lambda k, m: cy - (m - 1) * 62 + k * 124)
    self.body.append(f'<div class="abs x" id="{sid}c" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;'
                     f'border:2px solid rgba(255,196,120,.7);box-shadow:0 0 40px rgba(255,153,28,.35),inset 0 0 50px rgba(255,153,28,.12);'
                     f'background:radial-gradient(circle,rgba(255,153,28,.10),rgba(10,10,10,.6) 70%);display:flex;flex-direction:column;align-items:center;justify-content:center">'
                     f'<div style="font:700 {int(r * .9)}px/1 Unbounded;letter-spacing:-.05em"><span class="goldtxt">{esc(big)}</span></div>'
                     f'<div style="margin-top:6px;font:700 {max(16, int(r * .1))}px Inter;letter-spacing:.2em;color:rgba(255,255,255,.75)">{esc(small)}</div></div>')
    self.js(f"IN('#{sid}c', {self.L(t)}, {{s:.6, y:0, d:.6, blur:16, ease:'back.out(1.5)'}});")
    sfx(self, t, 'impact-bass.mp3', -8)
    self.body.append(f'<div class="abs x" id="{sid}c2" style="left:{cx - r - 22}px;top:{cy - r - 22}px;width:{2 * r + 44}px;height:{2 * r + 44}px;border-radius:50%;border:1.5px dashed rgba(255,255,255,.18)"></div>')
    self.js(f"FADE('#{sid}c2', {self.L(t + .2)}, .5); SPIN('#{sid}c2', T0, DUR, 8);")
    k = 0
    for side, col in ((0, left), (1, right)):
        m = len(col)
        for j, it in enumerate(col):
            y = rowy(j, m)
            px = colx[side]
            ex = px + pill_w if side == 0 else px
            ang = math.atan2(y - cy, (ex - cx))
            sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
            mx = (sx + ex) / 2
            self.wires.append(f'<path id="{sid}l{k}" class="x" d="M{sx:.0f} {sy:.0f} C{mx:.0f} {sy:.0f} {mx:.0f} {y:.0f} {ex:.0f} {y:.0f}"/>')
            self.body.append(f'<div class="abs x" id="{sid}p{k}" style="left:{px}px;top:{y - 34}px;width:{pill_w}px;height:68px;display:flex;align-items:center;gap:14px;'
                             f'padding:0 22px 0 10px;border-radius:22px;background:linear-gradient(165deg,rgba(30,30,30,.94),rgba(12,12,12,.92));border:1.5px solid rgba(255,255,255,.15);'
                             f'box-shadow:0 16px 40px rgba(0,0,0,.5);font:700 24px Inter;white-space:nowrap">'
                             f'<span class="tile" id="{sid}n{k}" style="width:48px;height:48px;border-radius:14px;font:700 20px Unbounded">{it.get("n", k + 1)}</span>{it["text"]}</div>')
            self.js(f"DRAW('#{sid}l{k}', {self.L(it['t'])}, .4); IN('#{sid}p{k}', {self.L(it['t'] + .15)}, {{x:{-30 if side == 0 else 30}, y:0, blur:8}});")
            if it.get('on') is not None:
                self.js(f"ON('#{sid}n{k}', {self.L(it['on'])});")
            k += 1
    return sid


# ═══════════════════════════ pola 6: tumpukan isometrik ═══════════════════════════
def iso(self, layers, cx=700, cy=560, size=500, gapz=100, lx=1180, ly0=None, lstep=116):
    """layers (bawah→atas): dict(name, icon, t, sub?). Id plane {sid}L{i}, label {sid}T{i}. Aktifkan: b.iso_on(sid, i, t)."""
    sid = self.nid('is')
    n = len(layers)
    planes, labels = [], []
    for i, L in enumerate(layers):
        planes.append(f'<div class="abs p3" style="left:{-size / 2}px;top:{-size / 2}px;width:{size}px;height:{size}px;transform:translateZ({i * gapz}px)">'
                      f'<div class="gl isopl" id="{sid}L{i}" style="inset:0;border-radius:34px"><div class="isogrid"></div>'
                      f'<div class="abs" style="left:34px;bottom:28px;font:700 92px/1 Unbounded;opacity:.18">{i + 1}</div>'
                      f'<div class="tile abs" style="right:40px;top:40px;width:96px;height:96px">{icon(L["icon"], 46)}</div></div></div>')
    ly0 = ly0 if ly0 is not None else cy + (n - 1) * lstep / 2
    for i, L in enumerate(layers):
        ly = ly0 - i * lstep
        sub = f'<div style="font:400 20px Inter;color:rgba(255,255,255,.6);margin-top:4px">{L["sub"]}</div>' if L.get('sub') else ''
        labels.append(f'<div class="abs x" id="{sid}T{i}" style="left:{lx}px;top:{ly - 36}px;display:flex;align-items:center;gap:20px">'
                      f'<div class="lnum" style="width:62px;height:62px;border-radius:18px;display:flex;align-items:center;justify-content:center;font:700 28px Unbounded;'
                      f'background:rgba(255,255,255,.06);border:1.5px solid rgba(255,255,255,.14);flex:none">{i + 1}</div>'
                      f'<div><div style="font:600 34px Unbounded;letter-spacing:-.02em">{L["name"]}</div>{sub}</div></div>')
    self.body.append(f'<div class="abs p3" id="{sid}iso" style="left:{cx}px;top:{cy}px;width:0;height:0;transform:rotateX(58deg) rotateZ(-40deg)">{"".join(planes)}</div>'
                     + ''.join(labels))
    self.css.append(f'#{sid}iso .isogrid{{position:absolute;inset:0;border-radius:34px;background-image:linear-gradient(rgba(255,255,255,.07) 1.5px,transparent 1.5px),'
                    f'linear-gradient(90deg,rgba(255,255,255,.07) 1.5px,transparent 1.5px);background-size:52px 52px}}'
                    f'#{sid}iso .isopl{{background:linear-gradient(160deg,rgba(44,44,44,.96),rgba(18,18,18,.96))}}'
                    f'#{sid}iso .isopl.on{{background:linear-gradient(160deg,rgba(255,170,60,.94),rgba(200,110,10,.9))}}'
                    f'#{sid}iso .isopl.on .isogrid{{background-image:linear-gradient(rgba(0,0,0,.12) 1.5px,transparent 1.5px),linear-gradient(90deg,rgba(0,0,0,.12) 1.5px,transparent 1.5px)}}'
                    f'.labon .lnum{{background:#FF991C !important;color:#0A0A0A;border-color:#FFD08A !important}}')
    for i, L in enumerate(layers):
        self.js(f"IN('#{sid}L{i}', {self.L(L['t'])}, {{y:0, z:-300, s:.8, d:.6}}); IN('#{sid}T{i}', {self.L(L['t'] + .15)}, {{x:40, y:0}});")
    return sid


def iso_on(self, sid, k, t, n=None, lift=70, dim_others=True):
    """lapis k nyala amber + keangkat keluar; yang lain redup"""
    self.js(f"ON('#{sid}L{k}', {self.L(t)}); tl.to('#{sid}L{k}', {{x:-150, y:150, z:{lift}, duration:.6, ease:'back.out(1.4)'}}, F({self.L(t)}));"
            f"ON('#{sid}T{k}', {self.L(t)}, 'labon'); PULSE('#{sid}T{k}', {self.L(t)});")
    if dim_others and n:
        for i in range(n):
            if i != k:
                self.js(f"tl.to('#{sid}L{i}, #{sid}T{i}', {{opacity:.35, duration:.4}}, F({self.L(t)}));")


def iso_back(self, sid, k, t, n=None):
    """balikin lapis k ke tumpukan, semua terang lagi"""
    self.js(f"OFF('#{sid}L{k}', {self.L(t)}); tl.to('#{sid}L{k}', {{x:0, y:0, z:0, duration:.5, ease:'power2.inOut'}}, F({self.L(t)}));"
            f"tl.set('#{sid}T{k}', {{attr:{{class:'abs x'}}}}, F({self.L(t)}));")
    if n:
        self.js(f"tl.to('[id^={sid}L], [id^={sid}T]', {{opacity:1, duration:.4}}, F({self.L(t)}));")


# ═══════════════════════════ pola 7: chat + kursor ═══════════════════════════
def chat(self, msgs, x=300, y=120, w=1320, h=760, title='Claude', sub='Claude Code', ry=-6, rx=4, t=None, logo=True, label=None):
    """msgs: dict(who='me'|'ai', text, t, type?:bool, cps?, html?) ditumpuk dari atas. Id kotak {sid}box, pesan {sid}m{i}."""
    sid = self.nid('ct')
    rows = []
    for i, m in enumerate(msgs):
        me = m['who'] == 'me'
        bg = ('background:#2a2a2c;color:#fff;border:1.5px solid rgba(255,255,255,.12)' if me
              else 'background:rgba(255,255,255,.035);border:1.5px solid rgba(255,255,255,.08);color:#fff')
        txt = f'<span id="{sid}mt{i}"></span>' if m.get('type') else (m.get('html') or esc(m['text']))
        who = ('' if me else f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;font:700 17px Inter;color:rgba(255,255,255,.55)">'
               f'{kit.claude(30, 6)}Claude</div>')
        rows.append(f'<div class="cm" id="{sid}m{i}" style="align-self:{"flex-end" if me else "flex-start"};max-width:{m.get("mw", 78)}%;padding:18px 24px;border-radius:22px;'
                    f'{bg};font:{"700" if me else "400"} {m.get("size", 26)}px/1.42 {"Inter"}">{who}{txt}</div>')
    head_logo = kit.claude(56, 11) if logo else f'<div class="tile on" style="width:56px;height:56px;border-radius:16px">{icon("bot", 30)}</div>'
    lab = f'<div class="lab" style="position:absolute;right:30px;bottom:18px;color:rgba(255,255,255,.4)">{esc(label)}</div>' if label else ''
    self.body.append(
        f'<div class="abs p3" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotateY({ry}deg) rotateX({rx}deg)">'
        f'<div class="gl solid x" id="{sid}box" style="inset:0;overflow:hidden">'
        f'<div class="abs" style="left:0;right:0;top:0;height:92px;display:flex;align-items:center;gap:18px;padding:0 30px;border-bottom:1.5px solid rgba(255,255,255,.08)">'
        f'{head_logo}<div><div style="font:600 24px Unbounded">{esc(title)}</div><div style="font:400 17px Inter;color:rgba(255,255,255,.55);margin-top:4px">{esc(sub)}</div></div></div>'
        f'<div class="abs" id="{sid}col" style="left:34px;right:34px;top:120px;bottom:30px;display:flex;flex-direction:column;gap:18px">{"".join(rows)}</div>{lab}'
        f'</div></div>')
    self.js(f"IN3('#{sid}box', {self.L(t if t is not None else msgs[0]['t'] - .5)}, {{ry:-26, rx:8, z:-220, y:40}});")
    for i, m in enumerate(msgs):
        self.js(f"IN('#{sid}m{i}', {self.L(m['t'])}, {{y:24, s:.94, blur:8, d:.4}});")
        if m.get('type'):
            self.js(f"TYPE('#{sid}mt{i}', {self.L(m['t'] + .12)}, {json.dumps(m['text'])}, {m.get('cps', 30)});")
    return sid


def cursor(self, x0, y0, t=None):
    """kursor mac + riak. Balikin id. Pakai b.move(cid, t, x, y) & b.click(cid, t, target_sel)."""
    cid = self.nid('cu')
    self.body.append(CUR_SVG.format(id=cid))
    self.js(f"CPLACE('#{cid}', {x0}, {y0});")
    if t is not None:
        self.js(f"FADE('#{cid}', {self.L(t)}, .25);")
    return cid


def move(self, cid, t, x, y, d=0.55):
    self.js(f"CMOVE('#{cid}', {self.L(t)}, {x}, {y}, {d});")


def click(self, cid, t, target=None):
    sfx(self, t + 0.03, 'click-soft.mp3', -5)
    self.js(f"CCLICK('#{cid}', '#{cid}r', {json.dumps(target) if target else 'null'}, {self.L(t)});")


# ═══════════════════════════ pola 5: jendela browser 3D berisi plate asli ═══════════════════════════
class Win:
    """Jendela plate. Koordinat kamera/mark = px CSS plate (lihat plates/<nama>.json: w, h, marks)."""

    def __init__(self, beat, plate, x, y, w, h, t, url, ry, rx, light, view, a, drift, scale_fit):
        self.b, self.name = beat, plate
        self.meta = json.loads((PLATES / f'{plate}.json').read_text())
        self.pw, self.ph = self.meta['w'], self.meta['h']
        self.id = beat.nid('wn')
        self.vw, self.vh = w, h - 46
        self.k = self.vw / self.pw * scale_fit
        self.light = light if light is not None else plate.startswith(('hn-', 'epoch', 'asd', 'substack'))
        self.ann = []
        beat.media.append(f'plates/{plate}.png')
        url = url or re.sub(r'^https?://(www\.)?', '', self.meta.get('url', ''))
        self.z = 1.0
        cx, cy, z = view or (self.pw / 2, self.vh / (2 * self.k), 1.0)
        s_ = self.k * z
        hw, hh = self.vw / (2 * s_), self.vh / (2 * s_)
        cx = self.pw / 2 if 2 * hw >= self.pw else min(max(cx, hw), self.pw - hw)
        cy = hh if 2 * hh >= self.ph else min(max(cy, hh), self.ph - hh)
        self.html_pre = (f'<div class="abs p3" id="{self.id}s" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotateY({ry}deg) rotateX({rx}deg)">'
                         f'<div class="wwin x {"light" if self.light else ""}" id="{self.id}" style="inset:0">'
                         f'<div class="wtb"><i></i><i></i><i></i><div class="url">{LOCK}{esc(url)}</div></div>'
                         f'<div class="wbody"><div class="wpan" id="{self.id}p" style="width:{self.pw}px;height:{self.ph}px">'
                         f'<img src="assets/media/plates/{plate}.png" style="width:{self.pw}px;height:{self.ph}px">')
        beat.body.append(None)       # slot, diisi waktu build lewat _render
        self.slot = len(beat.body) - 1
        beat.js(f"WCAM('#{self.id}p', 0, 0, {self.k:.5f}, {self.vw}, {self.vh}, {cx:.1f}, {cy:.1f}, {z:.3f}, true);")
        beat.js(f"{a}('#{self.id}', {beat.L(t)}, {{ry:-30, rx:10, z:-320, y:60, d:.75}});")
        sfx(beat, t, 'whoosh-short.mp3', -9)
        if drift:
            beat.js(f"tl.fromTo('#{self.id}s', {{rotationY:{ry - 1.8}, rotationX:{rx + .6}}}, {{rotationY:{ry + 1.8}, rotationX:{rx - .6}, duration:DUR, ease:'sine.inOut', immediateRender:false}}, 0);")
        self.z = z
        beat._wins = getattr(beat, '_wins', []) + [self]

    def _render(self):
        return self.html_pre + ''.join(self.ann) + '</div></div><div class="glare"></div></div></div>'

    def rects(self, key, idx=None):
        r = [q for q in (self.meta['marks'].get(key) or []) if q[2] > 6]
        if not r:
            raise KeyError(f'mark {key!r} gak ada di plate {self.name}')
        return r if idx is None else [r[i] for i in ([idx] if isinstance(idx, int) else idx)]

    def bbox(self, key, idx=None):
        rs = self.rects(key, idx)
        x0, y0 = min(q[0] for q in rs), min(q[1] for q in rs)
        x1, y1 = max(q[0] + q[2] for q in rs), max(q[1] + q[3] for q in rs)
        return x0, y0, x1 - x0, y1 - y0

    def clamp(self, cx, cy, z):
        s = self.k * z
        hw, hh = self.vw / (2 * s), self.vh / (2 * s)
        cx = self.pw / 2 if 2 * hw >= self.pw else min(max(cx, hw), self.pw - hw)
        cy = hh if 2 * hh >= self.ph else min(max(cy, hh), self.ph - hh)
        return cx, cy

    def cam(self, t, cx, cy, z=1.0, d=0.9):
        self.z = z
        cx, cy = self.clamp(cx, cy, z)
        self.b.js(f"WCAM('#{self.id}p', {self.b.L(t)}, {d}, {self.k:.5f}, {self.vw}, {self.vh}, {cx:.1f}, {cy:.1f}, {z:.3f}, false);")

    def focus(self, t, key, z=1.6, d=0.9, idx=None, dy=0, dx=0):
        """punch-in: kalimat `key` ke tengah jendela"""
        x, y, w, h = self.bbox(key, idx)
        self.cam(t, x + w / 2 + dx, y + h / 2 + dy, z, d)

    def top(self, t, z=1.0, d=0.9, y=0):
        """balik ke tampilan atas (pas lebar)"""
        self.cam(t, self.pw / 2, y + self.vh / (2 * self.k * z), z, d)

    def mark(self, t, key, idx=None, d=0.45, out=None, pad=2, step=0.18):
        """stabilo nyapu per baris kalimat"""
        ids = []
        for j, (x, y, w, h) in enumerate(self.rects(key, idx)):
            i = self.b.nid('m')
            self.ann.append(f'<div id="{i}" class="mk {"mul" if self.light else ""}" style="left:{x - pad}px;top:{y - 1}px;width:{w + 2 * pad}px;height:{h + 2}px"></div>')
            self.b.js(f"MARK('#{i}', {self.b.L(t + j * step)}, {d});")
            if out is not None:
                self.b.js(f"FOUT('#{i}', {self.b.L(out)});")
            ids.append(i)
        return ids

    def box(self, t, key, idx=None, pad=6, out=None):
        x, y, w, h = self.bbox(key, idx)
        i = self.b.nid('bx')
        self.ann.append(f'<div id="{i}" class="hbox" style="left:{x - pad}px;top:{y - pad}px;width:{w + 2 * pad}px;height:{h + 2 * pad}px;border-width:{max(1.5, 3.2 / (self.k * max(self.z, 1))):.2f}px;border-radius:{8 / self.k:.1f}px"></div>')
        self.b.js(f"BOX('#{i}', {self.b.L(t)});")
        if out is not None:
            self.b.js(f"OUT('#{i}', {self.b.L(out)}, {{y:0}});")
        return i

    def rbox(self, t, x, y, w, h, pad=6, out=None):
        """kotak sorot di koordinat plate bebas"""
        i = self.b.nid('bx')
        self.ann.append(f'<div id="{i}" class="hbox" style="left:{x - pad}px;top:{y - pad}px;width:{w + 2 * pad}px;height:{h + 2 * pad}px;border-width:{max(1.5, 3.2 / (self.k * max(self.z, 1))):.2f}px;border-radius:{8 / self.k:.1f}px"></div>')
        self.b.js(f"BOX('#{i}', {self.b.L(t)});")
        if out is not None:
            self.b.js(f"OUT('#{i}', {self.b.L(out)}, {{y:0}});")
        return i

    def out(self, t):
        self.b.js(f"OUT3('#{self.id}', {self.b.L(t)}, {{ry:24, z:-260}});")


def window(self, plate, x, y, w, h, t, url=None, ry=-8, rx=3, light=None, view=None, a='IN3', drift=True, scale_fit=1.0):
    """jendela browser 3D berisi plate asli (screenshot halaman sumber). view=(cx,cy,z) px CSS plate."""
    return Win(self, plate, x, y, w, h, t, url, ry, rx, light, view, a, drift, scale_fit)


for _f in (sfx, glass, tile, chip, srcpill, head, bigt, strike, lit, unlit, pulse, numcards, hub, ringmap, iso, iso_on, iso_back, chat, cursor, move, click, window):
    setattr(Beat, _f.__name__, _f)

# build: isi slot jendela sebelum tulis komposisi
for _cls in (Board, G, kit.Face, kit.Screen):
    _orig = _cls.build

    def _wrap(self, _orig=_orig):
        for w in getattr(self, '_wins', []):
            self.body[w.slot] = w._render()
        self.body = [x for x in self.body if x is not None]
        return _orig(self)
    _cls.build = _wrap


# ═══════════════════════════ kartu bab /8 ═══════════════════════════
def chapter8(bid, t0, t1, n, title, t_title=None, hl=None, sub=None, label='KEBIASAAN', total=8):
    """Kartu bab: angka emas 3D besar + '/8', judul chrome + stabilo, rel 8 kotak. n='+' buat BONUS."""
    b = G(bid, t0, t1)
    sfx(b, t0 + 0.04, 'whoosh-short.mp3', -4)
    tt = t_title if t_title is not None else t0 + 0.7
    nn = str(n)
    wide = {1: 190, 7: 300, '+': 260}.get(n, 330)
    b.raw(f'<div class="eyebrow x" id="c8eb" style="position:absolute;left:96px;top:96px"><b>{"BONUS" if n == "+" else f"{n}/{total}"}</b>{esc(label)}</div>')
    b.js("IN('#c8eb', 0.15, {x:-30, y:0});")
    b.raw(f'<div id="c8n" class="c8n x" style="left:86px;top:190px"><span class="goldtxt">{esc(nn)}</span></div>')
    if n != '+':
        b.raw(f'<div id="c8of" class="c8of x" style="left:{86 + wide + 30}px;top:226px">/{total}</div>')
        b.js("IN('#c8of', 0.4, {x:-30, y:0, blur:10});")
    b.js("tl.set('#c8n', {autoAlpha:0}, 0);"
         "tl.fromTo('#c8n', {autoAlpha:0, rotationY:-62, rotationX:14, z:-500, scale:1.25, filter:'blur(26px)', transformPerspective:1500},"
         " {autoAlpha:1, rotationY:-9, rotationX:3, z:0, scale:1, filter:'blur(0px)', duration:0.85, ease:'power3.out', immediateRender:false}, F(0.08));"
         "tl.to('#c8n', {rotationY:7, rotationX:-2, duration:DUR, ease:'sine.inOut'}, F(0.93));")
    inner, k = _hl(title, 'c8t')
    b.raw(f'<div id="c8t" class="c8t x" style="left:92px;top:540px;max-width:1700px">{inner}</div>')
    b.js(f"IN('#c8t', {b.L(tt)}, {{y:34, blur:14, d:0.55}});")
    for j in range(k):
        b.js(f"HLW('#c8th{j + 1}', {b.L((hl if hl is not None else tt + 0.35) + j * 0.2)});")
    if sub:
        b.el(sub, 96, 760, cls='abs', t=tt + 0.45, o={'y': 16}, style='font:400 32px/1.4 Inter;color:rgba(255,255,255,.68);max-width:1500px')
    cells = ''.join(f'<span class="{"on" if (m == n) else ("done" if (n == "+" or (isinstance(n, int) and m < n)) else "")}">{m}</span>' for m in range(1, total + 1))
    if n == '+':
        cells += '<span class="on" style="width:120px;font-size:17px">BONUS</span>'
    b.raw(f'<div class="c8rail x" id="c8r" style="left:96px;top:860px">{cells}</div>')
    b.js("IN('#c8r span', 0.5, {y:14, s:0.9, blur:4, d:0.3, st:0.04});")
    b.js("tl.fromTo('#c8r span.on', {scale:1}, {scale:1.16, duration:0.18, yoyo:true, repeat:1, ease:'power2.out', immediateRender:false}, F(1.0));")
    # panel kaca dekor kanan: tumpukan 3 kartu miring (kedalaman)
    b.raw('<div class="abs p3" style="left:1260px;top:150px;width:560px;height:640px;transform:rotateY(-24deg) rotateX(6deg)">'
          '<div class="gl x" id="c8g1" style="left:60px;top:60px;width:440px;height:560px;transform:translateZ(-160px)"></div>'
          '<div class="gl x" id="c8g2" style="left:30px;top:30px;width:440px;height:560px;transform:translateZ(-80px)"></div>'
          f'<div class="gl solid on x" id="c8g3" style="left:0;top:0;width:440px;height:560px;display:flex;align-items:center;justify-content:center">'
          f'<div style="font:700 300px/1 Unbounded;transform:skewX(-9deg)"><span class="chrome" style="opacity:.9">{esc(nn)}</span></div></div></div>')
    b.js("IN3('#c8g1', 0.25, {ry:-40, z:-400}); IN3('#c8g2', 0.35, {ry:-40, z:-400}); IN3('#c8g3', 0.45, {ry:-50, z:-500, d:0.85});")
    return b


# ═══════════════════════════ 2 DES 26: jendela VIDEO cuplikan Nate (rekaman layar asli) ═══════════════════════════
import hashlib
import subprocess
from core import FPS

NATE_SRC = P / 'rec/out/default.mp4'          # 2 NOV VID 1 YT: sumber = rekaman layar ASLI di rec/out/<nama>.mp4 (b.vwin(..., src='nama'))
CLIP_DIR = P / 'assets/media/clips'
CLIP_DIR.mkdir(parents=True, exist_ok=True)
_VTRACK = [10]


def make_clip(spec):
    """spec: file, t0 (abs awal beat), dur (beat), segs [dict(t=abs mulai tayang, a=src, b=src, until=abs selesai?)], crop (x,y,w,h src px), outw.
    Sebelum seg pertama = beku di frame pertama; celah antar seg & sesudah seg terakhir = beku di frame terakhir seg itu.
    Seg tanpa `until` diputar 1x. Kecepatan = (b-a)/(until-t)."""
    out = P / 'assets/media' / spec['file']
    key = hashlib.md5(json.dumps(spec, sort_keys=True).encode()).hexdigest()
    side = out.with_suffix('.key')
    if out.exists() and side.exists() and side.read_text() == key:
        return out
    t0, dur, segs = spec['t0'], spec['dur'], spec['segs']
    cx, cy, cw, ch = spec.get('crop') or (0, 0, 1920, 1080)
    ow = int(spec['outw']) // 2 * 2
    oh = int(round(ow * ch / cw)) // 2 * 2
    nfr = int(round(dur * FPS))
    inp, fc, lab = [], [], []
    for i, s in enumerate(segs):
        a, b = float(s['a']), float(s['b'])
        play = (float(s['until']) - float(s['t'])) if s.get('until') else (b - a)
        nxt = float(segs[i + 1]['t']) if i + 1 < len(segs) else t0 + dur + 2
        gap = max(0.0, nxt - (float(s['t']) + play))
        assert float(s['t']) + play <= nxt + 0.05, f"seg {i} {spec['file']} numpuk sama seg berikutnya"
        inp += ['-ss', f'{a:.3f}', '-t', f'{b - a + 0.05:.3f}', '-i', str(P / spec['src']) if spec.get('src') else str(NATE_SRC)]
        k = play / (b - a)
        fc.append(f'[{i}:v]setpts=(PTS-STARTPTS)*{k:.5f},fps={FPS},trim=duration={play:.4f},setpts=PTS-STARTPTS,'
                  f'tpad=stop_mode=clone:stop_duration={gap:.4f}[s{i}]')
        lab.append(f'[s{i}]')
    lead = max(0.0, float(segs[0]['t']) - t0)
    fc.append(f'{"".join(lab)}concat=n={len(segs)}:v=1:a=0,tpad=start_mode=clone:start_duration={lead:.4f},'
              f'crop={cw}:{ch}:{cx}:{cy},scale={ow}:{oh}:flags=lanczos,unsharp=5:5:0.45:5:5:0,'
              f'tpad=stop_mode=clone:stop_duration=5,trim=end_frame={nfr},setpts=PTS-STARTPTS,format=yuv420p[v]')
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-an', '-r', str(FPS),
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p',
           '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"clip {spec['file']}: {r.stderr[-400:]}")
    side.write_text(key)
    return out


def _srcwh(src):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(P / src)],
                       capture_output=True, text=True).stdout.strip().split(',')
    return int(r[0]), int(r[1])


def vwin(self, name, x, y, w, segs, crop=None, t=None, title='', ry=-8, rx=3, out=None, pill='REKAMAN LAYAR · asli',
         pill_pos=None, a='IN3', drift=True, radius=22, src=None):
    """Jendela 3D berisi rekaman layar ASLI dari video Nate (tanpa muka). segs = [dict(t=detik ABSOLUT take mulai tayang, a, b = detik video Nate,
    until=abs opsional buat ngatur kecepatan)]. crop=(x,y,w,h) px sumber 1920x1080 (buang caption Inggris Nate di bawah!). Tinggi jendela ikut rasio crop.
    Id: {sid} (jendela), {sid}s (pembungkus 3D). Balikin sid. Video jalan sepanjang beat (beku sebelum/sesudah seg)."""
    sid = self.nid('vw')
    srcf = f'rec/out/{src}.mp4' if src and '/' not in src else src
    sw, sh = _srcwh(srcf) if srcf else (1920, 1080)
    cx, cy, cw, ch = crop or (0, 0, sw, sh)
    vh = round(w * ch / cw)
    h = vh + 46
    fn = f'clips/{self.bid}-{name}.mp4'
    make_clip(dict(file=fn, t0=self.t0, dur=self.dur, segs=segs, crop=[cx, cy, cw, ch], outw=min(2 * w, 3200), src=srcf))
    self.media.append(fn)
    _VTRACK[0] += 1
    vt = (f'<video id="{sid}v" src="assets/media/{fn}" muted playsinline data-start="0.000" data-duration="{self.dur:.3f}" '
          f'data-media-start="0.000" data-track-index="{_VTRACK[0]}" style="position:absolute;left:0;top:0;width:{w}px;height:{vh}px;object-fit:cover"></video>')
    tb = f'<div class="url">{esc(title)}</div>' if title else ''
    self.body.append(f'<div class="abs p3" id="{sid}s" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotateY({ry}deg) rotateX({rx}deg)">'
                     f'<div class="wwin x" id="{sid}" style="inset:0;border-radius:{radius}px"><div class="wtb"><i></i><i></i><i></i>{tb}</div>'
                     f'<div class="wbody" style="background:#000">{vt}<!--ann:{sid}--></div><div class="glare"></div></div></div>')
    self._vw = getattr(self, '_vw', {})
    self._vw[sid] = (w / cw, cx, cy)
    t = t if t is not None else self.t0 + 0.15
    self.js(f"{a}('#{sid}', {self.L(t)}, {{ry:-30, rx:10, z:-320, y:60, d:.75}});")
    sfx(self, t, 'whoosh-short.mp3', -9)
    if drift:
        self.js(f"tl.fromTo('#{sid}s', {{rotationY:{ry - 1.8}, rotationX:{rx + .6}}}, {{rotationY:{ry + 1.8}, rotationX:{rx - .6}, duration:DUR, ease:'sine.inOut', immediateRender:false}}, 0);")
    if pill:
        px, py = _zfix(*(pill_pos or (x + 10, y + h + 26)))
        self.el(f'<b>{esc(pill.split("·", 1)[0].strip())}</b>{esc(pill.split("·", 1)[-1].strip())}', px, py, cls='srcp', t=t + 0.4, a='IN', o={'y': -14}, i=f'{sid}p',
                style=f'translate:0 0 {ZL}px')      # di atas bayangan jendela 3D (tanpa ini separuh pil ketutup bayangan)
    if out is not None:
        self.js(f"OUT3('#{sid}', {self.L(out)}, {{ry:24, z:-260}});")
        if pill:
            self.js(f"OUT('#{sid}p', {self.L(out)});")
    return sid


def vbox(self, sid, t, x, y, w, h, out=None, pad=6, mark=False):
    """kotak sorot (atau stabilo kalau mark=True) DI ATAS video jendela `sid`, koordinat = px video sumber Nate (1920x1080, sebelum crop).
    Pastikan frame video di detik t memang nampilin benda itu (cek snapshot)."""
    k, cx, cy = self._vw[sid]
    L, T_, W_, H_ = (x - cx) * k - pad, (y - cy) * k - pad, w * k + 2 * pad, h * k + 2 * pad
    i = self.nid('vb')
    if mark:
        el = f'<div id="{i}" class="mk" style="left:{L:.0f}px;top:{T_:.0f}px;width:{W_:.0f}px;height:{H_:.0f}px;mix-blend-mode:multiply"></div>'
        self.js(f"MARK('#{i}', {self.L(t)}, .45);")
        if out is not None:
            self.js(f"FOUT('#{i}', {self.L(out)});")
    else:
        el = f'<div id="{i}" class="hbox" style="left:{L:.0f}px;top:{T_:.0f}px;width:{W_:.0f}px;height:{H_:.0f}px;border-width:3px;border-radius:10px"></div>'
        self.js(f"BOX('#{i}', {self.L(t)});")
        if out is not None:
            self.js(f"OUT('#{i}', {self.L(out)}, {{y:0}});")
    mk = f'<!--ann:{sid}-->'
    for j, part in enumerate(self.body):
        if part and mk in part:
            self.body[j] = part.replace(mk, el + mk)
            return i
    raise KeyError(sid)


setattr(Beat, 'vwin', vwin)
setattr(Beat, 'vbox', vbox)


def chapter4(bid, t0, t1, n, title, t_title=None, hl=None, sub=None):
    """Kartu bab n/4 (BAGIAN)."""
    return chapter8(bid, t0, t1, n, title, t_title=t_title, hl=hl, sub=sub, label='BAGIAN', total=4)


def face_check(path, fps=2):
    """cek muka (Haar) di klip hasil -> list detik yang ada muka"""
    import cv2
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vf', f'fps={fps},scale=640:-2', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True).stdout
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(path)],
                           capture_output=True, text=True).stdout.strip().split(',')
    w, h = 640, int(round(640 * int(probe[1]) / int(probe[0]))) // 2 * 2
    fr = np.frombuffer(raw, np.uint8)
    fr = fr[: len(fr) // (w * h) * w * h].reshape(-1, h, w)
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    hit = []
    for i, g in enumerate(fr):
        f = casc.detectMultiScale(g, 1.15, 5, minSize=(40, 40))
        if max([a * b for (_, _, a, b) in f], default=0) > 2000:
            hit.append(round(i / fps, 1))
    return hit
