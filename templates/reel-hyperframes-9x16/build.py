"""5 OCT 26 — OpenMontage: Claude Code jadi studio produksi.

Clone Reverence (reel "Comment VIDEO to get this AI production studio") ke format DIGIFANA:
struktur, mode layar & ritme ikut sumber; warna/font ikut brand final (#FF991C, Unbounded + Inter).
Jalankan:  .venv/bin/python build.py  → index.html + assets/mix.wav
"""
from pathlib import Path
import html, json, subprocess

P = Path(__file__).parent
W, H, D = 1080, 1920, 38.3
SEAM = 1262                      # tepi atas kartu presenter (sumber y850/1280 = 66 %)
GOLD, INK, BG = "#FF991C", "#0A0A0A", "#0A0A0A"

# ── geometri presenter (file 2160², kepala: rambut y≈560 · dagu y≈1430 · tengah x≈1015) ──
SPLIT = dict(x=-69, y=654 - SEAM, scale=0.60)      # rambut di y≈990 kanvas, 270 px nembus di atas kartu
CUT = dict(x=-69, y=654, scale=0.60 * 2160 / 1440)  # cutout 1440² di koordinat kanvas
FULL0 = dict(x=-556, y=-400, scale=1.08)            # muka penuh: rambut y≈205, dagu y≈1144
FULL1 = dict(x=-607, y=-450, scale=1.13)            # push pelan, titik muka (1015,1000) diam

# ── segmen: (mulai, selesai, mode, scene id) — S split · G grafis penuh · F muka penuh ──
SEGS = [
    (0.00, 0.94, "S", "s1"), (0.94, 3.86, "G", "s2"), (3.86, 4.78, "F", None),
    (4.78, 6.30, "G", "s4"), (6.30, 9.75, "S", "s5"), (9.75, 11.65, "F", None),
    (11.65, 15.80, "S", "s7"), (15.80, 17.40, "F", None), (17.40, 19.25, "G", "s9"),
    (19.25, 26.17, "S", "s10"), (26.17, 28.76, "G", "s12"), (28.76, 30.42, "F", None),
    (30.42, 34.90, "G", "s14"), (34.90, 38.30, "F", "cta"),
]

# ── caption: (mulai, selesai, gaya, teks) — kata kunci [[...]] = blok emas teks hitam ──
# gaya: gd/gl = grafis penuh gelap/terang (Unbounded caps) · sd/sl = split (di atas kepala) · f = muka penuh
CAPS = [
    (0.04, 0.62, "sd", "TOOLS AI INI"), (0.62, 0.94, "sd", "BIKIN"),
    (0.94, 1.59, "gl", "CLAUDE CODE"), (1.59, 2.13, "gl", "KAMU JADI"),
    (2.13, 3.06, "gl", "[[STUDIO PRODUKSI]]"), (3.06, 3.86, "gl", "VIDEO LENGKAP"),
    (3.86, 4.06, "f", "dan"), (4.06, 4.78, "fx", "[[GRATIS]]"),
    (6.34, 7.06, "sl", "ini open source"), (7.06, 7.93, "sl", "udah lebih dari"),
    (7.93, 8.90, "sl", "60 ribu bintang"), (8.90, 9.75, "sl", "di GitHub"),
    (9.84, 10.41, "f", "kerjaannya kayak"), (10.41, 10.96, "f", "[[tim produksi]]"), (10.96, 11.65, "f", "beneran."),
    (11.72, 12.63, "sl", "ada si tukang riset"), (12.63, 13.59, "sl", "penulis naskah"),
    (13.59, 14.49, "sl", "pengisi suara"), (14.49, 15.80, "sl", "sampai ke editor"),
    (15.90, 16.52, "f", "dan semuanya itu"), (16.52, 16.87, "f", "adalah"), (16.87, 17.40, "fx", "[[AI]]"),
    (17.54, 17.97, "gd", "KAMU TINGGAL"), (17.97, 18.61, "gd", "KASIH SATU"), (18.61, 19.25, "gd", "[[PROMPT]] AJA"),
    (19.30, 20.00, "sl", "AI-nya langsung"), (20.00, 20.96, "sl", "riset di internet"),
    (20.96, 21.80, "sl", "nulis naskah"), (21.80, 22.67, "sl", "bikin visual"), (22.67, 23.52, "sl", "nyari b-roll"),
    (23.52, 23.99, "sl", "musik"), (23.99, 24.73, "sl", "voice over"), (24.73, 26.17, "sl", "sama sound effect"),
    (26.22, 26.79, "gd", "TERUS DIRAKIT"), (26.79, 27.19, "gd", "SENDIRI"), (27.19, 27.81, "gd", "SAMPAI JADI"),
    (27.81, 28.76, "gd", "[[VIDEO UTUH]]"),
    (28.82, 29.26, "f", "formatnya ini"), (29.26, 29.66, "f", "bisa apa aja"), (29.66, 30.42, "f", "ya temen-temen"),
    (30.46, 30.65, "gd", "DARI"), (30.65, 31.88, "gd", "EXPLAINER ANIMASI"), (31.88, 32.68, "gd", "IKLAN PRODUK"),
    (32.68, 32.99, "gd", "UGC"), (32.99, 33.49, "gd", "SAMPAI"), (33.49, 34.90, "gd", "[[TRAILER]] SINEMATIK"),
    (34.94, 35.14, "f", "kamu mau"), (35.14, 35.95, "f", "coba sendiri?"),
]

# ── SFX: renggang (jarak min ±1,8 dtk), volume BESAR — angka = dB di atas RMS suara sekitar (jendela 50 ms) ──
SFX = [
    (0.94, "pop.mp3", 3), (4.06, "chime.mp3", 2), (5.86, "clap.wav", 4), (8.55, "pop.mp3", 3),
    (12.18, "pop.mp3", 2), (15.01, "pop.mp3", 2), (16.87, "impact-bass.mp3", 7), (18.70, "click-soft.mp3", 1),
    (20.96, "whoosh-short.mp3", 3), (23.52, "click-soft.mp3", 1), (25.34, "whoosh-short.mp3", 4),
    (28.25, "chime.mp3", 2), (30.50, "whoosh-short.mp3", 3), (33.49, "impact-bass.mp3", 6), (35.98, "pop.mp3", 3),
]


def esc(s):
    return html.escape(s, quote=False)


def fmt_caption(text):
    """[[kata]] → span emas. Sisanya teks biasa."""
    out, rest = "", text
    while "[[" in rest:
        a, b = rest.split("[[", 1)
        k, rest = b.split("]]", 1)
        out += esc(a) + f'<span class="hl">{esc(k)}</span>'
    return out + esc(rest)


def cap_size(text, style):
    plain = text.replace("[[", "").replace("]]", "")
    n = len(plain)
    if style in ("gd", "gl", "sd"):
        base = {"gd": 78, "gl": 78, "sd": 64}[style]
        est = sum(0.46 if c == " " else 0.92 for c in plain)
        return int(min(base, 930 / max(est, 1)))
    if style == "fx":
        return 150
    base = {"sl": 62, "f": 68}[style]
    return int(min(base, 930 / max(n * 0.56, 1)))


# ── maskot Monty (SVG resmi OpenMontage, SMIL dibuang biar seekable; rahang dianimasi GSAP) ──
def monty(mid, dark=False, extra=""):
    stripe, base, stroke = ("#241d15", "#f2ecdf", "#f2ecdf") if dark else ("#f2ecdf", "#241d15", "#241d15")
    return f'''<svg class="monty" id="{mid}" viewBox="-14 -8 248 206" aria-label="Monty the Clapper">
<defs><pattern id="{mid}-str" width="22" height="22" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><rect width="11" height="22" fill="{stripe}"/></pattern></defs>
<g id="{mid}-all">
<rect x="74" y="156" width="16" height="26" rx="8" fill="#3a2f26" stroke="{stroke}" stroke-width="3"/>
<rect x="112" y="156" width="16" height="26" rx="8" fill="#3a2f26" stroke="{stroke}" stroke-width="3"/>
<g id="{mid}-jaw"><rect x="42" y="64" width="120" height="24" rx="10" fill="{base}"/><rect x="42" y="64" width="120" height="24" rx="10" fill="url(#{mid}-str)"/></g>
<rect x="42" y="88" width="120" height="76" rx="14" fill="#241d15" stroke="{stroke}" stroke-width="3.5"/>
<rect x="42" y="88" width="120" height="20" rx="10" fill="{base}"/><rect x="42" y="88" width="120" height="20" rx="10" fill="url(#{mid}-str)"/>
<rect x="24" y="116" width="24" height="14" rx="7" fill="#3a2f26" stroke="{stroke}" stroke-width="3" transform="rotate(24 36 123)"/>
<rect x="156" y="116" width="24" height="14" rx="7" fill="#3a2f26" stroke="{stroke}" stroke-width="3" transform="rotate(-24 168 123)"/>
<g id="{mid}-eyes"><circle cx="79" cy="132" r="13" fill="#f2ecdf"/><circle cx="123" cy="132" r="13" fill="#f2ecdf"/>
<circle cx="81" cy="133" r="5.5" fill="#241d15"/><circle cx="121" cy="133" r="5.5" fill="#241d15"/></g>
<circle cx="61" cy="146" r="5" fill="#e0704f" opacity=".85"/><circle cx="141" cy="146" r="5" fill="#e0704f" opacity=".85"/>
<path d="M93 148 Q101 155 109 148" stroke="#f2ecdf" stroke-width="4" stroke-linecap="round" fill="none"/>
{extra}
</g></svg>'''


ROLE_EXTRA = {
    # kaca pembesar di depan mata kanan (sumber: Researcher)
    "riset": '<line x1="146" y1="152" x2="176" y2="182" stroke="#3a2f26" stroke-width="10" stroke-linecap="round"/>'
             '<circle cx="128" cy="132" r="26" fill="rgba(170,210,255,.45)" stroke="#3a2f26" stroke-width="8"/>',
    # lembar naskah di samping (sumber: Scriptwriter)
    "naskah": '<rect x="168" y="70" width="58" height="76" rx="6" fill="#fff" stroke="#241d15" stroke-width="3.5"/>'
              '<line x1="178" y1="88" x2="214" y2="88" stroke="#241d15" stroke-width="3"/><line x1="178" y1="100" x2="216" y2="100" stroke="#9a9a9a" stroke-width="3"/>'
              '<line x1="178" y1="112" x2="210" y2="112" stroke="#9a9a9a" stroke-width="3"/><line x1="178" y1="124" x2="204" y2="124" stroke="#9a9a9a" stroke-width="3"/>',
    # mic berdiri (sumber: Voice artist)
    "suara": '<line x1="196" y1="132" x2="196" y2="186" stroke="#3a2f26" stroke-width="5"/><line x1="180" y1="186" x2="212" y2="186" stroke="#3a2f26" stroke-width="6" stroke-linecap="round"/>'
             '<rect x="182" y="78" width="28" height="56" rx="14" fill="#2b2b2b" stroke="#111" stroke-width="3"/>'
             '<line x1="186" y1="94" x2="206" y2="94" stroke="#777" stroke-width="2.5"/><line x1="186" y1="104" x2="206" y2="104" stroke="#777" stroke-width="2.5"/><line x1="186" y1="114" x2="206" y2="114" stroke="#777" stroke-width="2.5"/>',
    # papan timeline (sumber: Editor)
    "editor": '<rect x="150" y="150" width="84" height="44" rx="7" fill="#1d1d1d"/><rect x="157" y="157" width="36" height="8" rx="3" fill="#FF991C"/>'
              '<rect x="196" y="157" width="30" height="8" rx="3" fill="#9a9a9a"/><rect x="157" y="169" width="54" height="8" rx="3" fill="#e9e9e9"/>'
              '<rect x="164" y="181" width="40" height="8" rx="3" fill="#5f5f5f"/><line x1="183" y1="150" x2="183" y2="194" stroke="#FF991C" stroke-width="2.5"/>',
}


def clawd():
    """Maskot piksel Claude Code (sumber: maskot di bawah lampu sorot)."""
    cells = [(x, y) for x in range(2, 11) for y in range(0, 5)] + [(1, 2), (1, 3), (11, 2), (11, 3)]
    cells += [(x, y) for x in (3, 5, 7, 9) for y in (5, 6)]
    body = "".join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for x, y in cells)
    return (f'<svg id="clawd" viewBox="0 0 13 7" shape-rendering="crispEdges"><g fill="#D97757">{body}</g>'
            f'<g id="clawd-eyes" fill="#141414"><rect x="4" y="1" width="1" height="1.3"/><rect x="8" y="1" width="1" height="1.3"/></g></svg>')


GH_MARK = ('<svg viewBox="0 0 16 16" class="ghmark"><path fill="#0d1117" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
STAR = '<svg viewBox="0 0 24 24" class="star"><path id="star-path" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z" fill="none" stroke="#57606a" stroke-width="1.6" stroke-linejoin="round"/></svg>'


def readme_card(cid, name, top, width, video, vstart, vdur, vmedia, extra="", track=3):
    """Kartu README GitHub (tangkapan sendiri @3x) + video demo asli di slot-nya."""
    meta = json.loads((P / "assets/img/cards.json").read_text())[name]
    x0, y0, x1, y1 = meta["crop"]
    s = width / (x1 - x0)
    h = (y1 - y0) * s
    left = (W - width) / 2
    vx, vy, vw, vh = [v * s for v in meta["vid"]]
    lines = "".join(
        f'<i class="sel" style="left:{lx*s:.1f}px;top:{ly*s:.1f}px;width:{lw*s:.1f}px;height:{lh*s:.1f}px"></i>'
        for lx, ly, lw, lh in meta["lines"])
    return (f'<div class="rcard" id="{cid}" style="left:{left:.1f}px;top:{top:.1f}px;width:{width:.1f}px;height:{h:.1f}px">'
            f'<img src="assets/img/card-{name}.png" alt="README OpenMontage" style="width:{width:.1f}px;height:{h:.1f}px">'
            f'<div class="vslot" style="left:{vx:.1f}px;top:{vy:.1f}px;width:{vw:.1f}px;height:{vh:.1f}px">'
            f'<video id="{cid}-v" src="assets/clips/{video}" muted playsinline data-start="{vstart}" data-duration="{vdur}" '
            f'data-media-start="{vmedia}" data-track-index="{track}"></video></div>'
            f'<div class="sels">{lines}</div>{extra}</div>'), h


# ═════════════════════════ scene HTML ═════════════════════════
scenes = {}

scenes["s1"] = f'''<div class="scene dark zS" id="s1">
<div class="glow" style="left:240px;top:170px;width:600px;height:600px"></div>
<div id="s1-m" class="mwrap" style="left:300px;top:230px;width:480px;height:400px">{monty("m1", dark=True)}</div>
</div>'''

scenes["s2"] = f'''<div class="scene light zG" id="s2"><div id="s2-cam" class="rig">
<svg id="s2-stage" viewBox="0 0 1080 1920" width="1080" height="1920">
 <defs><linearGradient id="cone" gradientUnits="userSpaceOnUse" x1="322" y1="428" x2="585" y2="877">
  <stop offset="0" stop-color="#FFE2A0" stop-opacity=".95"/><stop offset="1" stop-color="#FFE2A0" stop-opacity="0"/></linearGradient>
  <radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD98A" stop-opacity=".55"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs>
 <g id="s2-frame" fill="none" stroke="#0A0A0A" stroke-width="7" stroke-linecap="square">
  <path d="M120 380 V300 H200"/><path d="M880 300 H960 V380"/><path d="M120 1040 V1120 H200"/><path d="M960 1040 V1120 H880"/></g>
 <circle id="s2-rec" cx="166" cy="348" r="10" fill="#E5484D"/>
 <text x="186" y="358" class="rec">REC</text>
 <text id="s2-tc" x="914" y="358" text-anchor="end" class="tc">00:00:00:00</text>
 <ellipse id="s2-pool" cx="560" cy="905" rx="250" ry="60" fill="url(#pool)"/>
 <g id="s2-lamp">
  <line x1="302" y1="190" x2="302" y2="352" stroke="#0A0A0A" stroke-width="7"/>
  <polygon id="s2-cone" points="348,413 783,761 387,993 296,443" fill="url(#cone)"/>
  <g transform="rotate(-30.4 302 393)"><rect x="268" y="340" width="68" height="96" rx="12" fill="#0A0A0A"/><rect x="258" y="420" width="88" height="22" rx="6" fill="#222"/></g>
 </g>
 <g id="s2-boom">
  <g transform="translate(70,-110)"><line x1="1200" y1="420" x2="800" y2="590" stroke="#2a2a2a" stroke-width="9" stroke-linecap="round"/>
  <g transform="rotate(-23 740 615)"><rect x="660" y="590" width="170" height="54" rx="27" fill="#3a3a3a"/>
  <line x1="690" y1="600" x2="690" y2="634" stroke="#5c5c5c" stroke-width="4"/><line x1="712" y1="600" x2="712" y2="634" stroke="#5c5c5c" stroke-width="4"/><line x1="734" y1="600" x2="734" y2="634" stroke="#5c5c5c" stroke-width="4"/></g></g>
 </g>
</svg>
<div id="s2-clawd" class="mwrap" style="left:345px;top:622px;width:390px;height:210px">{clawd()}</div>
</div></div>'''

scenes["s4"] = f'''<div class="scene zG" id="s4" style="background:radial-gradient(circle at 50% 44%,#ffffff 0,#ffffff 30%,#ececec 58%,#cfcfcf 100%)">
<div class="namechip" id="s4-chip"><span>NAMANYA</span></div>
<div id="s4-m" class="mwrap" style="left:160px;top:540px;width:760px;height:630px">{monty("m4")}</div>
<svg id="s4-burst" viewBox="0 0 200 120" style="position:absolute;left:700px;top:610px;width:300px;height:180px">
 <line x1="40" y1="70" x2="86" y2="36" stroke="#0A0A0A" stroke-width="7" stroke-linecap="round"/>
 <line x1="30" y1="52" x2="48" y2="6" stroke="#0A0A0A" stroke-width="7" stroke-linecap="round"/>
 <line x1="48" y1="90" x2="104" y2="84" stroke="#0A0A0A" stroke-width="7" stroke-linecap="round"/></svg>
<div class="omtitle"><span class="mask"><span id="s4-w1">Open</span></span><span class="mask"><span id="s4-w2">Montage</span></span></div>
<div class="omurl" id="s4-url">github.com/calesthio/OpenMontage</div>
</div>'''

scenes["s5"] = f'''<div class="scene light zS" id="s5">
<div id="s5-gh" class="abs" style="left:480px;top:140px;width:120px;height:120px">{GH_MARK}</div>
<div id="s5-repo" class="row center" style="top:298px"><svg viewBox="0 0 16 16" class="book"><path fill="#57606a" d="M2 2.5A2.5 2.5 0 014.5 0h8.75a.75.75 0 01.75.75v12.5a.75.75 0 01-.75.75h-2.5a.75.75 0 010-1.5h1.75v-2h-8a1 1 0 00-.714 1.7.75.75 0 11-1.072 1.05A2.495 2.495 0 012 11.5zm10.5-1h-8a1 1 0 00-1 1v6.708A2.486 2.486 0 014.5 9h8z"/></svg>
<span class="owner">calesthio</span><span class="slash">/</span><span class="repo">OpenMontage</span><span class="pub">Public</span></div>
<div id="s5-os" class="row center" style="top:392px"><span class="oschip">OPEN SOURCE</span><span class="lic">Lisensi AGPL-3.0</span></div>
<div id="s5-star" class="abs" style="left:498px;top:462px;width:84px;height:84px">{STAR}</div>
<div id="s5-num" class="bignum center" style="top:548px">0</div>
<div id="s5-lbl" class="center numlbl" style="top:712px">bintang di GitHub</div>
<div id="s5-stats" class="row center" style="top:782px"><span class="stat" id="s5-st1"><svg viewBox="0 0 16 16"><path fill="#57606a" d="M5 5.372v.878c0 .414.336.75.75.75h4.5a.75.75 0 00.75-.75v-.878a2.25 2.25 0 111.5 0v.878a2.25 2.25 0 01-2.25 2.25h-1.5v2.128a2.251 2.251 0 11-1.5 0V8.5h-1.5A2.25 2.25 0 013.5 6.25v-.878a2.25 2.25 0 111.5 0zM5 3.25a.75.75 0 10-1.5 0 .75.75 0 001.5 0zm6.75.75a.75.75 0 100-1.5.75.75 0 000 1.5zm-3 8.75a.75.75 0 10-1.5 0 .75.75 0 001.5 0z"/></svg><b>8.085</b> fork</span>
<span class="stat" id="s5-st2"><svg viewBox="0 0 16 16"><path fill="#57606a" d="M8 2c1.981 0 3.671.992 4.933 2.078 1.27 1.091 2.187 2.345 2.637 3.023a1.62 1.62 0 010 1.798c-.45.678-1.367 1.932-2.637 3.023C11.67 13.008 9.981 14 8 14c-1.981 0-3.671-.992-4.933-2.078C1.797 10.83.88 9.576.43 8.898a1.62 1.62 0 010-1.798c.45-.677 1.367-1.931 2.637-3.022C4.33 2.992 6.019 2 8 2zM8 4a4 4 0 100 8 4 4 0 000-8zm0 2a2 2 0 110 4 2 2 0 010-4z"/></svg><b>347</b> watching</span>
<span class="stat date">data 5 Okt 2026</span></div>
</div>'''

roles = [("riset", "Tukang riset", 290, 140), ("naskah", "Penulis naskah", 790, 140),
         ("suara", "Pengisi suara", 290, 500), ("editor", "Editor", 790, 500)]
cells = ""
for key, label, cx, top in roles:
    cells += (f'<div class="role" id="r-{key}" style="left:{cx-150}px;top:{top}px">'
              f'<div class="rm" id="r-{key}-m">{monty("m-" + key, extra=ROLE_EXTRA[key])}</div>'
              f'<div class="rlabel" id="r-{key}-l">{label}</div></div>')
scenes["s7"] = f'''<div class="scene light zS" id="s7">
<div class="kicker center" id="s7-k" style="top:70px">TIM PRODUKSI · SEMUANYA AI</div>{cells}</div>'''

card9, h9 = readme_card("c9", "imagine", 230, 1000, "imagine.mp4", 17.40, 1.85, 0.0)
scenes["s9"] = f'''<div class="scene gh zG" id="s9"><div class="rig" id="s9-rig">{card9}</div></div>'''

# ── s10 pipeline: kartu langkah + timeline editor ──
steps = [("Riset di internet", 19.30), ("Nulis naskah", 20.96), ("Bikin visual", 21.80), ("Nyari b-roll", 22.67),
         ("Musik", 23.52), ("Voice over", 23.99), ("Sound effect", 24.73)]
heads = "".join(f'<span class="sttl" id="st{i}">{esc(t)}</span>' for i, (t, _) in enumerate(steps))


def bars(prefix, n, x0, w, gap, hmax, seed):
    import random
    r = random.Random(seed)
    out = ""
    for i in range(n):
        hgt = int(hmax * (0.25 + 0.75 * r.random()))
        out += f'<i class="wbar {prefix}" style="left:{x0 + i*(w+gap)}px;width:{w}px;height:{hgt}px;margin-top:{-hgt/2:.0f}px"></i>'
    return out


body = f'''
<div class="sb" id="sb0"><div class="search"><svg viewBox="0 0 24 24"><circle cx="10" cy="10" r="7" fill="none" stroke="#57606a" stroke-width="2.6"/><line x1="15.5" y1="15.5" x2="21" y2="21" stroke="#57606a" stroke-width="2.6" stroke-linecap="round"/></svg><span id="q-text"></span><i class="caret" id="q-caret"></i></div>
 <div class="res" id="res1"><i style="background:#E5484D"></i><div><b></b><em></em></div></div>
 <div class="res" id="res2"><i style="background:#3E63DD"></i><div><b style="width:62%"></b><em style="width:80%"></em></div></div>
 <div class="res" id="res3"><i style="background:#30A46C"></i><div><b style="width:48%"></b><em style="width:66%"></em></div></div></div>
<div class="sb" id="sb1"><div class="paper"><pre id="script-text"></pre></div></div>
<div class="sb" id="sb2"><div class="tiles2"><div class="tile" id="vt1"><img src="assets/img/vis-greenhouse.jpg" alt=""><i class="shim"></i></div><div class="tile" id="vt2"><img src="assets/img/vis-sphere.jpg" alt=""><i class="shim"></i></div></div><div class="note">gambar &amp; klip AI</div></div>
<div class="sb" id="sb3"><div class="tiles4"><div class="tile" id="bt1"><img src="assets/img/broll-road.jpg" alt=""></div><div class="tile" id="bt2"><img src="assets/img/broll-space.jpg" alt=""></div><div class="tile" id="bt3"><img src="assets/img/broll-world.jpg" alt=""></div><div class="tile" id="bt4"><img src="assets/img/broll-car.jpg" alt=""></div></div><div class="note">footage asli: arsip &amp; stok gratis</div></div>
<div class="sb" id="sb4"><div class="track"><span class="note-ic">♪</span><div><b>Northern Drift</b><em>musik latar bebas royalti</em></div></div><div class="wave" id="wave-m">{bars("wm", 46, 0, 12, 7, 70, 5)}</div></div>
<div class="sb" id="sb5"><div class="track"><span class="rec-ic"></span><div><b>Rekam voice over</b><em>narasi otomatis</em></div></div><div class="wave" id="wave-v">{bars("wv", 46, 0, 12, 7, 96, 11)}</div></div>
<div class="sb" id="sb6"><div class="chips"><span class="chip" id="fx1">Whoosh</span><span class="chip" id="fx2">Impact</span><span class="chip" id="fx3">Klik</span></div><div class="note">efek suara di titik penting</div></div>
'''
rows = ["Video", "Visual", "B-roll", "Musik", "VO", "SFX"]
tl_rows = "".join(f'<div class="trow" style="top:{18 + i*44}px"><span>{r}</span></div>' for i, r in enumerate(rows))
clips = (
    '<i class="tclip k-dark" id="tc-v1" style="left:160px;top:62px;width:200px"></i>'
    '<i class="tclip k-dark" id="tc-v2" style="left:370px;top:62px;width:170px"></i>'
    '<i class="tclip k-mid" id="tc-b1" style="left:200px;top:106px;width:110px"></i><i class="tclip k-mid" id="tc-b2" style="left:320px;top:106px;width:130px"></i>'
    '<i class="tclip k-mid" id="tc-b3" style="left:460px;top:106px;width:100px"></i><i class="tclip k-mid" id="tc-b4" style="left:570px;top:106px;width:150px"></i>'
    '<i class="tclip k-light" id="tc-m" style="left:160px;top:150px;width:700px"></i>'
    '<i class="tclip k-dark" id="tc-vo" style="left:180px;top:194px;width:640px"></i>'
    '<i class="tdia" id="tc-s1" style="left:260px;top:241px"></i><i class="tdia" id="tc-s2" style="left:430px;top:241px"></i><i class="tdia" id="tc-s3" style="left:640px;top:241px"></i>'
    '<i class="tclip k-gold" id="tc-final" style="left:160px;top:18px;width:740px"></i>'
)
scenes["s10"] = f'''<div class="scene light zS" id="s10">
<div class="stepcard" id="s10-card"><div class="sthead"><svg class="spin" id="s10-spin" viewBox="0 0 40 40"><circle cx="20" cy="20" r="15" fill="none" stroke="#e8e8e8" stroke-width="5"/><path d="M20 5 A15 15 0 0 1 35 20" fill="none" stroke="#FF991C" stroke-width="5" stroke-linecap="round"/></svg>
<div class="sttls">{heads}</div><span class="stnum" id="s10-num">1/7</span></div>{body}</div>
<div class="tline" id="s10-tl">{tl_rows}{clips}<i class="phead" id="s10-ph"></i></div>
</div>'''

badge = '<div class="donebadge" id="c12-badge">✓ Video jadi</div>'
card12, h12 = readme_card("c12", "world", 250, 1000, "world.mp4", 26.17, 2.59, 0.2, badge)
scenes["s12"] = f'''<div class="scene gh zG" id="s12"><div class="rig" id="s12-rig">{card12}</div></div>'''

cA, hA = readme_card("c14a", "banana", 150, 700, "banana.mp4", 30.42, 1.43 + 0.3, 0.2, track=4)
cB, hB = readme_card("c14b", "products", 250, 1000, "keyboard.mp4", 31.70, 1.75 + 0.3, 0.0, track=5)
cC, hC = readme_card("c14c", "signal", 280, 1000, "trailer.mp4", 33.30, 1.60, 0.25, track=6)
scenes["s14"] = f'''<div class="scene gh zG" id="s14"><img id="s14-bg" src="assets/img/readme-blur.jpg" alt=""><div class="dim"></div>
<div class="rig" id="s14-a">{cA}</div><div class="rig" id="s14-b">{cB}</div><div class="rig" id="s14-c">{cC}</div></div>'''

scenes["cta"] = '''<div class="scene zC" id="cta">
<div class="ctablock" id="cta-blk"><div class="cta1" id="cta-1"><svg class="bubble" viewBox="0 0 48 44"><path d="M6 4h36a4 4 0 014 4v20a4 4 0 01-4 4H22l-10 9v-9H6a4 4 0 01-4-4V8a4 4 0 014-4z" fill="#FF991C"/><circle cx="16" cy="18" r="3" fill="#0A0A0A"/><circle cx="24" cy="18" r="3" fill="#0A0A0A"/><circle cx="32" cy="18" r="3" fill="#0A0A0A"/></svg>KOMEN</div>
<div class="cta2" id="cta-2"><span class="hl">VIDEO</span></div>
<div class="cta3" id="cta-3">nanti gue kirim link-nya</div></div>
<div class="sign" id="cta-sign"><span class="dtile">B</span><span>BRAND KAMU</span><em>@handlekamu</em></div>
</div>'''

# ── caption HTML ──
cap_html = ""
for i, (a, b, st, txt) in enumerate(CAPS):
    fs = cap_size(txt, st)
    cap_html += (f'<div class="cap clip c-{st}" id="cap{i}" data-start="{a}" data-duration="{b - a:.3f}" data-track-index="40" '
                 f'style="--fs:{fs}px"><span class="t" id="cap{i}-t">{fmt_caption(txt)}</span></div>\n')

# ═════════════════════════ CSS ═════════════════════════
CSS = r'''
@font-face{font-family:Unbounded;src:url(assets/fonts/Unbounded-600.woff2) format("woff2");font-weight:600}
@font-face{font-family:Unbounded;src:url(assets/fonts/Unbounded-700.woff2) format("woff2");font-weight:700}
@font-face{font-family:Inter;src:url(assets/fonts/Inter-400-latin.woff2) format("woff2");font-weight:400}
@font-face{font-family:Inter;src:url(assets/fonts/Inter-700-latin.woff2) format("woff2");font-weight:700}
@font-face{font-family:JBMono;src:url(assets/fonts/JetBrainsMono-400.woff2) format("woff2");font-weight:400}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100%;height:100%;overflow:hidden;background:#0A0A0A}
#root{position:relative;width:100%;height:100%;overflow:hidden;background:#0A0A0A;font-family:Inter,sans-serif;color:#fff}
#card{position:absolute;left:0;top:1262px;width:1080px;height:658px;overflow:hidden;border-radius:60px 60px 0 0;z-index:10;background:#151515;box-shadow:0 -14px 46px rgba(0,0,0,.22)}
#presinner{position:absolute;left:0;top:0;width:2160px;height:2160px;transform-origin:0 0}
#presinner video{display:block;width:2160px;height:2160px}
#cutwrap{position:absolute;left:0;top:0;width:1080px;height:1262px;overflow:hidden;z-index:21;pointer-events:none}
#cutinner{position:absolute;left:0;top:0;width:1440px;height:1440px;transform-origin:0 0}
#cutinner video{display:block;width:1440px;height:1440px}
.scene{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;opacity:0}
#s1{opacity:1}
.zS{z-index:5}.zG{z-index:30}.zC{z-index:35}
.light{background:#ffffff;color:#0A0A0A}.dark{background:#0A0A0A;color:#fff}.gh{background:#0d1117}
.mwrap{position:absolute}.mwrap svg{width:100%;height:100%;display:block;overflow:visible}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,153,28,.30) 0,rgba(255,153,28,0) 68%)}
.center{position:absolute;left:0;width:1080px;display:flex;justify-content:center;align-items:center}
.abs{position:absolute}
.row{gap:16px}
/* s2 */
#s2-stage{position:absolute;left:0;top:0}
.rec{font:700 30px Inter;fill:#0A0A0A}.tc{font:400 28px JBMono;fill:#0A0A0A}
#clawd{width:100%;height:100%}
/* s4 */
.namechip{position:absolute;left:0;width:1080px;top:440px;display:flex;justify-content:center}
.namechip span{display:block;background:#FF991C;color:#0A0A0A;font:700 54px Unbounded;padding:10px 26px 14px;border-radius:10px;letter-spacing:.01em}
.omtitle{position:absolute;left:0;width:1080px;top:1195px;display:flex;justify-content:center;gap:0;font:700 112px/1.25 Unbounded;color:#0A0A0A;letter-spacing:-.035em}
.omtitle .mask{display:block;overflow:hidden;padding:0 2px}
.omtitle .mask span{display:block}
.omurl{position:absolute;left:0;width:1080px;top:1362px;text-align:center;font:700 34px Inter;color:#57606a}
/* s5 */
.ghmark{width:120px;height:120px;display:block}
.book{width:40px;height:40px}
.owner{font:400 46px Inter;color:#0969DA}.slash{font:400 46px Inter;color:#57606a}.repo{font:700 46px Inter;color:#0969DA}
.pub{font:700 24px Inter;color:#57606a;border:2px solid #d0d7de;border-radius:999px;padding:4px 16px;margin-left:6px}
.oschip{background:#FF991C;color:#0A0A0A;font:700 28px Unbounded;padding:8px 18px 10px;border-radius:8px}
.lic{font:700 30px Inter;color:#57606a}
.star{width:84px;height:84px;display:block}
.bignum{font:700 150px/1 Unbounded;color:#0A0A0A;letter-spacing:-.04em;height:160px}
.bignum i{display:inline-block;width:.74em;text-align:center;font-style:normal}.bignum i.dot{width:.32em}
.numlbl{font:700 36px Inter;color:#57606a}
.stat{display:flex;align-items:center;gap:10px;font:400 30px Inter;color:#57606a;background:#f6f8fa;border:2px solid #d0d7de;border-radius:14px;padding:10px 18px}
.stat b{color:#0A0A0A}.stat svg{width:30px;height:30px}.stat.date{font-size:24px;background:none;border:none;padding:10px 4px}
/* s7 */
.kicker{font:700 30px Inter;letter-spacing:.14em;color:#8a8a8a}
.role{position:absolute;width:300px;height:340px}
.rm{position:absolute;left:10px;top:0;width:280px;height:240px}.rm svg{width:100%;height:100%;overflow:visible}
.rlabel{position:absolute;left:0;top:252px;width:300px;text-align:center;font:700 38px Inter;color:#0A0A0A}
.rlabel::after{content:"";display:block;margin:10px auto 0;width:70px;height:7px;border-radius:4px;background:#FF991C;transform:scaleX(var(--u,0))}
/* README cards */
.rig{position:absolute;left:0;top:0;width:1080px;height:1920px}
.rcard{position:absolute}
.rcard img{position:absolute;left:0;top:0;display:block}
.vslot{position:absolute;overflow:hidden;border-radius:0 0 10px 10px;background:#000}
.vslot video{width:100%;height:100%;object-fit:cover;display:block}
.sels{position:absolute;inset:0}.sel{position:absolute;background:rgba(255,153,28,.42);transform-origin:0 50%;transform:scaleX(0);border-radius:3px}
.donebadge{position:absolute;right:36px;top:110px;background:#FF991C;color:#0A0A0A;font:700 34px Unbounded;padding:12px 22px;border-radius:999px;box-shadow:0 8px 30px rgba(0,0,0,.45)}
#s14-bg{position:absolute;left:0;top:0;width:1080px}
.dim{position:absolute;inset:0;background:rgba(13,17,23,.55)}
/* s10 */
.stepcard{position:absolute;left:60px;top:84px;width:960px;height:450px;background:#fff;border:2px solid #e7e7e7;border-radius:30px;box-shadow:0 22px 60px rgba(0,0,0,.10);overflow:hidden}
.sthead{position:absolute;left:34px;top:26px;right:34px;height:60px;display:flex;align-items:center;gap:18px}
.spin{width:46px;height:46px;flex:none}
.sttls{position:relative;flex:1;height:60px;overflow:hidden}
.sttl{position:absolute;left:0;top:0;font:700 44px/60px Inter;color:#0A0A0A;white-space:nowrap;opacity:0}
.stnum{font:700 28px Inter;color:#9a9a9a}
.sb{position:absolute;left:34px;right:34px;top:112px;bottom:26px;opacity:0}
.search{height:88px;border:2px solid #d0d7de;border-radius:44px;display:flex;align-items:center;gap:16px;padding:0 28px;font:400 36px Inter;color:#0A0A0A}
.search svg{width:36px;height:36px;flex:none}
.caret{display:inline-block;width:3px;height:40px;background:#0A0A0A;margin-left:-12px}
.res{display:flex;gap:18px;align-items:center;margin-top:22px;opacity:0}
.res>i{width:44px;height:44px;border-radius:10px;flex:none}
.res div{flex:1}.res b{display:block;height:18px;width:72%;background:#2b2b2b;border-radius:9px}.res em{display:block;height:12px;width:90%;background:#d9d9d9;border-radius:6px;margin-top:10px}
.paper{height:100%;background:#f6f6f4;border-radius:18px;padding:26px 30px}
.paper pre{font:400 31px/1.5 JBMono;color:#1a1a1a;white-space:pre-wrap}
.tiles2{display:flex;gap:22px;height:230px}.tiles2 .tile{flex:1}
.tiles4{display:flex;gap:16px;height:150px;margin-top:20px}.tiles4 .tile{flex:1}
.tile{position:relative;overflow:hidden;border-radius:16px;background:#ececec}
.tile img{width:100%;height:100%;object-fit:cover;display:block}
.shim{position:absolute;inset:0;background:linear-gradient(100deg,#ececec 0,#f8f8f8 45%,#ececec 70%);}
.note{font:700 28px Inter;color:#8a8a8a;margin-top:18px}
.track{display:flex;align-items:center;gap:22px}
.track b{display:block;font:700 40px Inter;color:#0A0A0A}.track em{display:block;font:400 28px Inter;color:#8a8a8a;font-style:normal;margin-top:4px}
.note-ic{width:76px;height:76px;border-radius:50%;background:#FF991C;color:#0A0A0A;font:700 42px Inter;display:flex;align-items:center;justify-content:center;flex:none}
.rec-ic{width:76px;height:76px;border-radius:50%;background:#fde8e8;flex:none;position:relative}
.rec-ic::after{content:"";position:absolute;left:24px;top:24px;width:28px;height:28px;border-radius:50%;background:#E5484D}
.wave{position:relative;height:130px;margin-top:22px}
.wbar{position:absolute;top:50%;border-radius:6px;transform-origin:50% 50%}
.wm{background:#cfcfcf}.wv{background:#0A0A0A}
.chips{display:flex;gap:18px;margin-top:30px}
.chip{display:flex;align-items:center;gap:12px;font:700 38px Inter;color:#0A0A0A;background:#f3f3f3;border:2px solid #e2e2e2;border-radius:999px;padding:16px 30px;opacity:0}
.chip::before{content:"";width:22px;height:22px;border-radius:50%;background:#FF991C}
.tline{position:absolute;left:60px;top:570px;width:960px;height:290px;background:#f7f7f7;border:2px solid #ececec;border-radius:26px;overflow:hidden}
.trow{position:absolute;left:0;width:960px;height:40px;border-bottom:1px solid #ececec}
.trow span{position:absolute;left:22px;top:6px;font:700 22px Inter;color:#8a8a8a}
.tclip{position:absolute;height:32px;border-radius:8px;transform-origin:0 50%;transform:scaleX(0)}
.k-dark{background:#1d1d1d}.k-mid{background:#5f5f5f}.k-light{background:#b9b9b9}.k-gold{background:#FF991C}
.tdia{position:absolute;width:24px;height:24px;background:#FF991C;transform:rotate(45deg) scale(0)}
.phead{position:absolute;left:150px;top:0;width:4px;height:290px;background:#FF991C;box-shadow:0 0 12px rgba(255,153,28,.7)}
/* CTA */
.ctablock{position:absolute;left:0;width:1080px;top:1170px;text-align:center}
.cta1{display:flex;justify-content:center;align-items:center;gap:20px;font:700 92px Unbounded;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.25),0 8px 34px rgba(0,0,0,.6)}
.bubble{width:92px;height:84px}
.cta2{margin-top:8px;font:700 160px/1.1 Unbounded;letter-spacing:-.03em}
.cta2 .hl{display:inline-block;background:#FF991C;color:#0A0A0A;border-radius:18px;padding:0 .14em .06em;box-shadow:0 14px 50px rgba(0,0,0,.45)}
.cta3{display:inline-block;margin-top:26px;font:700 38px Inter;color:#fff;background:rgba(10,10,10,.72);padding:14px 30px;border-radius:999px}
.sign{position:absolute;left:300px;width:480px;top:1792px;height:76px;border-radius:999px;background:rgba(10,10,10,.82);display:flex;justify-content:center;align-items:center;gap:14px;font:700 30px Unbounded;color:#fff}
.sign em{font:700 28px Inter;font-style:normal;opacity:.85;margin-left:6px}
.dtile{width:46px;height:46px;border-radius:11px;background:#FF991C;color:#0A0A0A;display:flex;align-items:center;justify-content:center;font:700 28px Unbounded;text-shadow:none}
/* caption */
.cap{position:absolute;left:0;width:1080px;text-align:center;z-index:40;pointer-events:none;font-size:var(--fs)}
.cap .t{display:inline-block;transform-origin:50% 60%}
.cap .hl{display:inline-block;background:#FF991C;color:#0A0A0A;border-radius:.14em;padding:0 .16em .05em;text-shadow:none}
.c-gd,.c-gl,.c-sd{font-family:Unbounded;font-weight:700;letter-spacing:-.01em;line-height:1.15}
.c-gd{top:calc(1415px - var(--fs)*.6);color:#fff;text-shadow:0 4px 22px rgba(0,0,0,.55)}
.c-gl{top:calc(1300px - var(--fs)*.6);color:#0A0A0A}
.c-sd{top:calc(930px - var(--fs)*.6);color:#fff}
.c-sl{top:calc(930px - var(--fs)*.6);font-family:Inter;font-weight:700;color:#0A0A0A;letter-spacing:-.015em;line-height:1.15}
.c-sl .hl,.c-f .hl{font-family:Unbounded}
.c-f{top:calc(1400px - var(--fs)*.6);font-family:Inter;font-weight:700;color:#fff;letter-spacing:-.015em;line-height:1.15;text-shadow:0 3px 0 rgba(0,0,0,.3),0 6px 28px rgba(0,0,0,.6)}
.c-fx{top:calc(1360px - var(--fs)*.6);font-family:Unbounded;font-weight:700;line-height:1.1;letter-spacing:-.03em}
.c-fx .hl{border-radius:20px;box-shadow:0 14px 50px rgba(0,0,0,.45)}
.ring{position:absolute;left:390px;width:300px;height:300px;border-radius:50%;border:10px solid #FF991C;z-index:39;opacity:0;pointer-events:none}
'''

# ═════════════════════════ timeline JS ═════════════════════════
def jsnum(v):
    return json.dumps(v)


seg_js = json.dumps([[a, b, m, s] for a, b, m, s in SEGS])
JS = r'''
const tl = gsap.timeline({paused:true});
const SPLIT=__SPLIT__, CUT=__CUT__, FULL0=__FULL0__, FULL1=__FULL1__, SEAM=__SEAM__, H=1920;
const SEGS=__SEGS__;
gsap.set('#presinner',SPLIT); gsap.set('#cutinner',CUT);
gsap.set('#m1-jaw',{rotation:-22,svgOrigin:'46 88'}); gsap.set('#m4-jaw',{rotation:-22,svgOrigin:'46 88'});
['riset','naskah','suara','editor'].forEach(k=>gsap.set('#m-'+k+'-jaw',{rotation:-22,svgOrigin:'46 88'}));
gsap.set('#s2-clawd',{scale:0}); gsap.set(['#s2-cone','#s2-pool','#s2-frame'],{opacity:0}); gsap.set('#s2-boom',{x:520}); gsap.set('#s2-lamp',{rotation:-38,svgOrigin:'302 190'});
gsap.set('#s4-m',{opacity:0}); gsap.set('#s4-chip span',{scaleX:0}); gsap.set(['#s4-w1','#s4-w2'],{yPercent:110}); gsap.set(['#s4-url','#s4-burst'],{opacity:0});
gsap.set(['#s5-gh','#s5-star'],{scale:0}); gsap.set(['#s5-repo','#s5-os','#s5-num','#s5-lbl','#s5-st1','#s5-st2','#s5-stats .date','#s7-k'],{opacity:0});
gsap.set(['#r-riset-m','#r-naskah-m','#r-suara-m','#r-editor-m'],{scale:0}); gsap.set(['#r-riset-l','#r-naskah-l','#r-suara-l','#r-editor-l'],{opacity:0});
gsap.set(['#s10-card','#s10-tl'],{opacity:0}); gsap.set(['#bt1','#bt2','#bt3','#bt4'],{scale:0,opacity:0}); gsap.set(['#vt1 img','#vt2 img'],{opacity:0}); gsap.set('#c12-badge',{scale:0});

// ── mode layar per segmen (cut kering ikut sumber) ──
SEGS.forEach(([a,b,m,s])=>{
  if(m==='S'){
    tl.set('#card',{top:SEAM,height:H-SEAM,borderRadius:'60px 60px 0 0'},a);
    tl.set('#presinner',SPLIT,a); tl.set('#cutwrap',{opacity:1},a);
  } else if(m==='F'){
    tl.set('#card',{top:0,height:H,borderRadius:0},a); tl.set('#cutwrap',{opacity:0},a);
    tl.fromTo('#presinner',{x:FULL0.x,y:FULL0.y,scale:FULL0.scale},{x:FULL1.x,y:FULL1.y,scale:FULL1.scale,duration:b-a,ease:'none',immediateRender:false},a);
  } else { tl.set('#cutwrap',{opacity:0},a); }
  if(s){ if(a>0) tl.set('#'+s,{opacity:1},a); tl.set('#'+s,{opacity:0},b); }
});
// punch kecil tiap cut ke grafis (scene "hidup" dari frame pertama)
SEGS.forEach(([a,b,m,s])=>{ if(s && s!=='cta' && a>0) tl.fromTo('#'+s,{scale:1.035},{scale:1,duration:.4,ease:'expo.out',immediateRender:false},a); });

// ── caption pop ──
document.querySelectorAll('.cap').forEach(c=>{
  const a=parseFloat(c.dataset.start), t=c.querySelector('.t');
  tl.fromTo(t,{scale:.82,y:12,opacity:0},{scale:1,y:0,opacity:1,duration:.16,ease:'back.out(2.2)',immediateRender:false},a);
});
// GRATIS / AI: ring burst
[['#ring1',4.06],['#ring2',16.87]].forEach(([r,t])=>{
  tl.fromTo(r,{scale:.3,opacity:.95},{scale:1.9,opacity:0,duration:.6,ease:'power2.out',immediateRender:false},t);
});

// ── s1: Monty rack-focus di panel gelap ──
tl.fromTo('#s1-m',{filter:'blur(22px)',scale:.86,opacity:.55},{filter:'blur(0px)',scale:1,opacity:1,duration:.75,ease:'power3.out'},0);
tl.fromTo('#s1-m',{y:0},{y:-14,duration:.47,ease:'sine.inOut',yoyo:true,repeat:1,immediateRender:false},0);
tl.to('#m1-jaw',{rotation:-4,duration:.07,ease:'power2.in'},.62); tl.to('#m1-jaw',{rotation:-22,duration:.22,ease:'power2.out'},.69);

// ── s2: studio Claude Code ──
tl.fromTo('#s2-frame',{scale:1.18,opacity:0,svgOrigin:'540 710'},{scale:1,opacity:1,duration:.32,ease:'power3.out',immediateRender:false},.94);
tl.fromTo('#s2-clawd',{scale:0,y:40},{scale:1,y:0,duration:.42,ease:'back.out(2.4)',immediateRender:false},.98);
tl.to('#s2-clawd',{y:-36,duration:.16,ease:'power2.out',yoyo:true,repeat:1},1.62);
tl.to('#clawd-eyes',{scaleY:.1,transformOrigin:'50% 50%',duration:.06,yoyo:true,repeat:1},2.7);
tl.fromTo('#s2-lamp',{rotation:-38,svgOrigin:'302 190'},{rotation:0,duration:.7,ease:'elastic.out(1,.55)',immediateRender:false},1.2);
tl.fromTo('#s2-cone',{opacity:0},{opacity:.9,duration:.05},1.7);
tl.to('#s2-cone',{opacity:.15,duration:.04},1.8); tl.to('#s2-cone',{opacity:1,duration:.05},1.88);
tl.fromTo('#s2-pool',{opacity:0},{opacity:1,duration:.25},1.88);
tl.fromTo('#s2-boom',{x:520},{x:0,duration:.5,ease:'power3.out',immediateRender:false},1.85);
tl.to('#s2-boom',{y:10,duration:.5,ease:'sine.inOut',yoyo:true,repeat:2},2.35);
tl.to('#s2-rec',{opacity:.15,duration:.25,ease:'none',yoyo:true,repeat:5},1.0);
const tc={f:0}; tl.to(tc,{f:87,duration:2.92,ease:'none',onUpdate:()=>{const f=Math.floor(tc.f),s=Math.floor(f/30);document.getElementById('s2-tc').textContent='00:00:'+String(s).padStart(2,'0')+':'+String(f%30).padStart(2,'0');}},.94);
tl.fromTo('#s2-cam',{scale:1},{scale:1.05,transformOrigin:'540px 760px',duration:2.92,ease:'none',immediateRender:false},.94);
tl.fromTo('#s2-clawd',{scale:1},{scale:1.08,duration:.9,ease:'power2.out',immediateRender:false},2.13);

// ── s4: nama OpenMontage, Monty clap ──
tl.fromTo('#s4-m',{filter:'blur(16px)',scale:.9,opacity:0},{filter:'blur(0px)',scale:1,opacity:1,duration:.38,ease:'power2.out',immediateRender:false},4.78);
tl.fromTo('#s4-chip span',{scaleX:0},{scaleX:1,duration:.28,ease:'expo.out',immediateRender:false},4.82);
tl.fromTo('#s4-w1',{yPercent:110},{yPercent:0,duration:.32,ease:'power3.out',immediateRender:false},5.35);
tl.fromTo('#s4-w2',{yPercent:110},{yPercent:0,duration:.32,ease:'power3.out',immediateRender:false},5.54);
tl.fromTo('#s4-url',{opacity:0,y:14},{opacity:1,y:0,duration:.3,ease:'power2.out',immediateRender:false},5.7);
tl.to('#m4-jaw',{rotation:-34,duration:.25,ease:'power2.out'},5.5);
tl.to('#m4-jaw',{rotation:-2,duration:.07,ease:'power3.in'},5.79);
tl.to('#m4-jaw',{rotation:-20,duration:.3,ease:'power2.out'},5.95);
tl.fromTo('#m4-all',{scaleY:1},{scaleY:.93,transformOrigin:'50% 100%',duration:.06,yoyo:true,repeat:1,immediateRender:false},5.85);
tl.fromTo('#s4-burst',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.08,immediateRender:false},5.86);
tl.to('#s4-burst',{opacity:0,duration:.2},6.02);

// ── s5: kartu repo + counter bintang ──
tl.fromTo('#s5-gh',{scale:0,rotation:-20},{scale:1,rotation:0,duration:.4,ease:'back.out(2.2)',immediateRender:false},6.34);
tl.fromTo('#s5-repo',{y:30,opacity:0},{y:0,opacity:1,duration:.32,ease:'power3.out',immediateRender:false},6.48);
tl.fromTo('#s5-os',{y:24,opacity:0},{y:0,opacity:1,duration:.3,ease:'back.out(1.8)',immediateRender:false},6.56);
tl.fromTo('#s5-star',{scale:0},{scale:1,duration:.32,ease:'back.out(2)',immediateRender:false},6.95);
tl.fromTo(['#s5-num','#s5-lbl'],{opacity:0,y:20},{opacity:1,y:0,duration:.25,stagger:.06,immediateRender:false},7.0);
const cnt={v:0}; const numEl=document.getElementById('s5-num');
const fmtN=v=>String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g,'.').split('').map(ch=>ch==='.'?'<i class="dot">.</i>':'<i>'+ch+'</i>').join('');
numEl.innerHTML=fmtN(0);
tl.to(cnt,{v:63533,duration:1.5,ease:'power3.out',onUpdate:()=>{numEl.innerHTML=fmtN(cnt.v);}},7.05);
tl.to('#star-path',{attr:{fill:'#FF991C',stroke:'#FF991C'},duration:.12},8.48);
tl.fromTo('#s5-star',{scale:1},{scale:1.35,duration:.14,ease:'power2.out',yoyo:true,repeat:1,immediateRender:false},8.48);
tl.fromTo('#s5-num',{scale:1},{scale:1.06,duration:.12,yoyo:true,repeat:1,immediateRender:false},8.55);
tl.fromTo(['#s5-st1','#s5-st2','#s5-stats .date'],{opacity:0,y:18},{opacity:1,y:0,duration:.28,stagger:.1,ease:'power2.out',immediateRender:false},8.7);
tl.fromTo('#s5-gh',{y:0},{y:-8,duration:.6,ease:'sine.inOut',yoyo:true,repeat:3,immediateRender:false},6.8);

// ── s7: 4 peran ──
gsap.set(['#r-riset','#r-naskah','#r-suara','#r-editor'],{opacity:0});
tl.fromTo('#s7-k',{opacity:0,y:-12},{opacity:1,y:0,duration:.3,immediateRender:false},11.72);
[['riset',12.18],['naskah',12.63],['suara',13.59],['editor',15.01]].forEach(([k,t])=>{
  tl.set('#r-'+k,{opacity:1},t);
  tl.fromTo('#r-'+k+'-m',{scale:0,rotation:-14},{scale:1,rotation:0,duration:.45,ease:'back.out(2.4)',transformOrigin:'50% 80%',immediateRender:false},t);
  tl.fromTo('#r-'+k+'-l',{opacity:0,y:16},{opacity:1,y:0,duration:.28,ease:'power2.out',immediateRender:false},t+.1);
  tl.fromTo('#r-'+k+'-l',{'--u':0},{'--u':1,duration:.3,ease:'power2.out',immediateRender:false},t+.15);
  tl.to('#m-'+k+'-jaw',{rotation:-2,duration:.07,ease:'power3.in'},t+.32); tl.to('#m-'+k+'-jaw',{rotation:-22,duration:.25},t+.42);
});
tl.to(['#r-riset-m','#r-naskah-m','#r-suara-m','#r-editor-m'],{y:-26,duration:.16,ease:'power2.out',yoyo:true,repeat:1,stagger:.07},15.45);

// ── s9: README + seleksi teks = "satu prompt" ──
tl.fromTo('#s9-rig',{scale:1,y:0},{scale:1.05,y:-30,duration:1.85,ease:'none',transformOrigin:'50% 40%',immediateRender:false},17.40);
document.querySelectorAll('#c9 .sel').forEach((e,i)=>tl.to(e,{scaleX:1,duration:.16,ease:'none'},17.62+i*.16));

// ── s10: pipeline langkah ──
const STEPS=__STEPS__;
STEPS.forEach(([name,t],i)=>{
  if(i>0){ tl.to('#st'+(i-1),{yPercent:-100,opacity:0,duration:.22,ease:'power2.in'},t); tl.to('#sb'+(i-1),{opacity:0,x:-40,duration:.2},t); }
  tl.fromTo('#st'+i,{yPercent:100,opacity:0},{yPercent:0,opacity:1,duration:.26,ease:'power3.out',immediateRender:false},t+(i>0?.08:0));
  tl.fromTo('#sb'+i,{opacity:0,x:40},{opacity:1,x:0,duration:.26,ease:'power3.out',immediateRender:false},t+(i>0?.1:0));
});
const stp={t:19.25}, stNum=document.getElementById('s10-num');
tl.fromTo(stp,{t:19.25},{t:26.17,duration:6.92,ease:'none',immediateRender:false,onUpdate:()=>{let k=0;STEPS.forEach(([n,t])=>{if(stp.t>=t)k++;});stNum.textContent=Math.max(1,k)+'/7';}},19.25);
tl.fromTo('#s10-card',{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:'power3.out',immediateRender:false},19.25);
tl.fromTo('#s10-tl',{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:'power3.out',immediateRender:false},19.33);
tl.fromTo('#s10-spin',{rotation:0},{rotation:360*9,duration:6.9,ease:'none',transformOrigin:'50% 50%',immediateRender:false},19.25);
tl.fromTo('#s10-ph',{x:0},{x:780,duration:6.85,ease:'none',immediateRender:false},19.3);
// 1 riset
const q='cara kerja aurora?', qo={n:0}; const qEl=document.getElementById('q-text');
tl.to(qo,{n:q.length,duration:.7,ease:'none',onUpdate:()=>{qEl.textContent=q.slice(0,Math.round(qo.n));}},19.4);
tl.to('#q-caret',{opacity:0,duration:.01,yoyo:true,repeat:5,repeatDelay:.12},19.4);
['#res1','#res2','#res3'].forEach((r,i)=>tl.fromTo(r,{opacity:0,y:18},{opacity:1,y:0,duration:.22,ease:'power2.out',immediateRender:false},20.2+i*.18));
// 2 naskah
const sc='EKST. LANGIT KUTUB – MALAM\n\nNARATOR (V.O.)\nTiap malam, langit utara\nmenyala hijau...', so={n:0}; const sEl=document.getElementById('script-text');
tl.to(so,{n:sc.length,duration:.78,ease:'none',onUpdate:()=>{sEl.textContent=sc.slice(0,Math.round(so.n));}},21.04);
// 3 visual
[['#vt1',21.88],['#vt2',22.1]].forEach(([v,t])=>{tl.fromTo(v+' .shim',{xPercent:-100},{xPercent:100,duration:.35,ease:'none',immediateRender:false},t);tl.fromTo(v+' img',{opacity:0,scale:1.15},{opacity:1,scale:1,duration:.3,ease:'power2.out',immediateRender:false},t+.25);});
tl.set(['#vt1 .shim','#vt2 .shim'],{opacity:0},22.75);
// 4 b-roll
['#bt1','#bt2','#bt3','#bt4'].forEach((b,i)=>tl.fromTo(b,{scale:0,opacity:0},{scale:1,opacity:1,duration:.26,ease:'back.out(2)',immediateRender:false},22.72+i*.1));
// 5 musik & 6 VO: waveform
document.querySelectorAll('.wm').forEach((e,i)=>{tl.fromTo(e,{scaleY:.1},{scaleY:1,duration:.18,ease:'power2.out',immediateRender:false},23.56+i*.006);});
document.querySelectorAll('.wv').forEach((e,i)=>{tl.fromTo(e,{scaleY:.08},{scaleY:1,duration:.12,ease:'none',immediateRender:false},24.02+i*.012);
  tl.to(e,{scaleY:.35+((i*37)%60)/100,duration:.14,ease:'sine.inOut',yoyo:true,repeat:3},24.6+((i*13)%7)*.02);});
// 7 SFX chips
[['#fx1',25.34],['#fx2',25.62],['#fx3',25.85]].forEach(([c,t])=>tl.fromTo(c,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.24,ease:'back.out(2.4)',immediateRender:false},t));
// timeline klip masuk sesuai langkah
[['#tc-v1',21.3],['#tc-v2',21.5],['#tc-b1',22.75],['#tc-b2',22.85],['#tc-b3',22.95],['#tc-b4',23.05],['#tc-m',23.6],['#tc-vo',24.1],['#tc-final',25.95]].forEach(([c,t])=>tl.to(c,{scaleX:1,duration:.3,ease:'power3.out'},t));
[['#tc-s1',25.34],['#tc-s2',25.62],['#tc-s3',25.85]].forEach(([c,t])=>tl.to(c,{scale:1,duration:.2,ease:'back.out(3)'},t));

// ── s12: README dunia 3D = video utuh ──
tl.fromTo('#s12-rig',{scale:1.06,y:20},{scale:1,y:0,duration:2.59,ease:'power1.out',transformOrigin:'50% 40%',immediateRender:false},26.17);
tl.fromTo('#c12-badge',{scale:0,rotation:-8},{scale:1,rotation:0,duration:.35,ease:'back.out(2.4)',immediateRender:false},28.2);

// ── s14: format — kartu README ganti cepat ──
tl.fromTo('#s14-bg',{y:-600},{y:-3200,duration:4.48,ease:'power1.inOut',immediateRender:false},30.42);
gsap.set(['#s14-b','#s14-c'],{y:1700});
tl.fromTo('#s14-a',{y:0,scale:1.04},{y:0,scale:1,duration:.5,ease:'expo.out',immediateRender:false},30.42);
tl.to('#s14-a',{y:-1700,duration:.32,ease:'power3.in'},31.70);
tl.fromTo('#s14-b',{y:1700,rotation:3},{y:0,rotation:0,duration:.36,ease:'power3.out',immediateRender:false},31.74);
tl.to('#s14-b',{y:-1700,duration:.32,ease:'power3.in'},33.30);
tl.fromTo('#s14-c',{y:1700,rotation:3},{y:0,rotation:0,duration:.36,ease:'power3.out',immediateRender:false},33.34);
tl.fromTo('#s14-c',{scale:1},{scale:1.05,duration:1.4,ease:'none',transformOrigin:'50% 35%',immediateRender:false},33.6);

// ── CTA ──
tl.fromTo('#cta-1',{opacity:0,y:40,scale:.9},{opacity:1,y:0,scale:1,duration:.3,ease:'back.out(2)',immediateRender:false},35.98);
tl.fromTo('#cta-2',{opacity:0,scale:.4},{opacity:1,scale:1,duration:.38,ease:'back.out(2.2)',immediateRender:false},36.17);
tl.fromTo('#cta-3',{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:'power2.out',immediateRender:false},36.54);
tl.fromTo('#cta-sign',{opacity:0,y:16},{opacity:1,y:0,duration:.35,ease:'power2.out',immediateRender:false},36.9);
tl.fromTo('#cta-1 .bubble',{rotation:0},{rotation:-10,duration:.18,ease:'sine.inOut',yoyo:true,repeat:5,transformOrigin:'50% 90%',immediateRender:false},36.3);
tl.fromTo('#cta-2 .hl',{scale:1},{scale:1.05,duration:.35,ease:'sine.inOut',yoyo:true,repeat:3,immediateRender:false},36.8);
gsap.set(['#cta-1','#cta-2','#cta-3','#cta-sign'],{opacity:0});

tl.set({}, {}, __D__);
window.__timelines['oct5-openmontage']=tl;
'''
JS = (JS.replace("__SPLIT__", json.dumps(SPLIT)).replace("__CUT__", json.dumps(CUT))
        .replace("__FULL0__", json.dumps(FULL0)).replace("__FULL1__", json.dumps(FULL1))
        .replace("__SEAM__", str(SEAM)).replace("__SEGS__", seg_js)
        .replace("__STEPS__", json.dumps(steps)).replace("__D__", str(D)))

scene_html = "\n".join(scenes[k] for k in ["s1", "s2", "s4", "s5", "s7", "s9", "s10", "s12", "s14", "cta"])
HTML = f'''<!doctype html>
<html lang="id"><head><meta charset="utf-8"><title>OpenMontage — Claude Code jadi studio produksi</title>
<script src="assets/vendor/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="oct5-openmontage" data-start="0" data-width="{W}" data-height="{H}" data-duration="{D}" data-fps="30">
<div id="card"><div id="presinner"><video id="presenter" src="assets/presenter.mp4" muted playsinline data-start="0" data-duration="{D}" data-track-index="0"></video></div></div>
<div id="cutwrap"><div id="cutinner"><video id="presenter-cut" src="assets/presenter-cut.webm" muted playsinline data-start="0" data-duration="{D}" data-track-index="1"></video></div></div>
{scene_html}
<div class="ring" id="ring1" style="top:1210px"></div><div class="ring" id="ring2" style="top:1210px"></div>
{cap_html}
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{D}" data-track-index="50" data-volume="1"></audio>
</div>
<script>{JS}</script>
</body></html>'''
(P / "index.html").write_text(HTML)
(P / "meta.json").write_text(json.dumps(dict(id="oct5-openmontage", name="5 OCT 26 · OpenMontage studio produksi", width=W, height=H, fps=30, duration=D), indent=2))
(P / "hyperframes.json").write_text(json.dumps({"fps": 30, "media": {"autoProxy": False}}, indent=2))


# ═════════════════════════ audio mix ═════════════════════════
def _unused_peak_db(path):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "astats=measure_perchannel=none", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    vals = [float(l.split()[-1]) for l in out.splitlines() if "Peak level dB" in l]
    return vals[-1]


def _load(path):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def _rms_peak(x, win=2400):
    import numpy as np
    return max(20 * np.log10(np.sqrt(np.mean(x[i:i + win] ** 2)) + 1e-9) for i in range(0, max(1, len(x) - win), win // 2))


def build_mix():
    vo = _load(P / "assets/voice-clean.wav")
    ins = ["-i", str(P / "assets/voice-clean.wav")]
    chains, labels, report = [], [], []
    for i, (t, f, delta) in enumerate(SFX):
        src = P / "assets/sfx" / f
        s_rms = _rms_peak(_load(src))
        a = int(t * 48000)
        v_rms = _rms_peak(vo[max(0, a - 24000):a + 24000])
        g = (v_rms + delta) - s_rms
        pk = 20 * __import__("numpy").log10(float(abs(_load(src)).max()) + 1e-9)
        g = min(g, 2.0 - pk)          # maks ±3 dB kena limiter per-SFX, biar nada (chime) nggak pecah
        ins += ["-i", str(src)]
        ms = int(round(t * 1000))
        chains.append(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g:.2f}dB,"
                      f"alimiter=limit=0.89:attack=1:release=40:level=disabled,adelay={ms}|{ms}[s{i}]")
        labels.append(f"[s{i}]")
        report.append(f"{t:5.2f} {f:16s} +{g:5.1f} dB  (suara {v_rms:5.1f} · target {v_rms+delta:5.1f})")
    chains.append(f"{''.join(labels)}amix=inputs={len(SFX)}:normalize=0[sfx]")
    chains.append("[0:a]aformat=channel_layouts=stereo[vo]")
    chains.append(f"[vo][sfx]amix=inputs=2:normalize=0,apad=whole_dur={D},atrim=0:{D}[pre]")
    pre = P / "analysis/mix-pre.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", *ins, "-filter_complex", ";".join(chains),
                    "-map", "[pre]", "-c:a", "pcm_s24le", "-ar", "48000", "-y", str(pre)], check=True)
    # master: suara dikunci −15,5 LUFS (stabil), limiter −1,6 dBFS; SFX ikut naik relatif
    g = 0.5   # voice-clean −16 LUFS → +0,5 dB
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(pre), "-af",
                    f"volume={g:.2f}dB,alimiter=limit=0.79:attack=1.5:release=60:level=disabled", "-c:a", "pcm_s24le", "-ar", "48000",
                    "-y", str(P / "assets/mix.wav")], check=True)
    st = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(P / "assets/mix.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    summ = [l.strip() for l in st.splitlines() if l.strip().startswith(("I:", "Peak:"))]
    (P / "analysis/sfx-levels.txt").write_text("\n".join(report) + "\n" + " ".join(summ[-2:]) + "\n")
    print("\n".join(report)); print("mix:", summ[-2:])


if __name__ == "__main__":
    build_mix()
    gaps = [round(b[0] - a[0], 2) for a, b in zip(SFX, SFX[1:])]
    print(f"index.html: {len(scenes)} scene, {len(CAPS)} caption, {len(SFX)} SFX (jarak min {min(gaps)} dtk)")
