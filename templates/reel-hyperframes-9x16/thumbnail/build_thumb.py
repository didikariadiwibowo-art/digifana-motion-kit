"""Thumbnail 9:16 (1080×1920) — cover Reels/TikTok. Snapshot pakai `hyperframes snapshot --at 0.5`."""
import ast, json
from pathlib import Path
P = Path(__file__).parent
src = (P.parent / "build.py").read_text()
tree = ast.parse(src)
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("monty", "clawd", "esc")]
ns = {"html": __import__("html")}
exec(compile(ast.Module(body=keep, type_ignores=[]), "build.py", "exec"), ns)
monty, clawd = ns["monty"], ns["clawd"]

S = 0.60                          # skala foto 2160² (rambut y560 · dagu y1430 · tengah x1015)
# foto pilihan Dika 5-Okt: frame 12,667 dtk take 4K (rambut y540 · dagu y1450 · tengah x1034)
L, T = 540 - 1034 * S, 1010 - 540 * S

HTML = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Thumbnail OpenMontage</title>
<script src="assets/vendor/gsap.min.js"></script><style>
@font-face{{font-family:Unbounded;src:url(assets/fonts/Unbounded-600.woff2);font-weight:600}}
@font-face{{font-family:Unbounded;src:url(assets/fonts/Unbounded-700.woff2);font-weight:700}}
@font-face{{font-family:Inter;src:url(assets/fonts/Inter-400-latin.woff2);font-weight:400}}
@font-face{{font-family:Inter;src:url(assets/fonts/Inter-700-latin.woff2);font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:100%;height:100%;overflow:hidden;background:#0A0A0A}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;background:#0A0A0A;color:#fff;font-family:Inter,sans-serif}}
.glow{{position:absolute;left:-200px;top:-260px;width:1480px;height:1000px;background:radial-gradient(ellipse at 50% 40%,rgba(255,153,28,.20),rgba(255,153,28,0) 62%)}}
.arch{{position:absolute;top:0;width:64px;height:520px;border-radius:0 0 64px 64px;background:linear-gradient(rgba(255,255,255,.035),transparent)}}
.brand{{position:absolute;left:64px;top:84px;display:flex;align-items:center;gap:16px;font:700 34px Unbounded}}
.dt{{width:56px;height:56px;border-radius:13px;background:#FF991C;color:#0A0A0A;display:flex;align-items:center;justify-content:center;font:700 32px Unbounded}}
.os{{position:absolute;right:64px;top:92px;font:700 24px Inter;letter-spacing:.14em;color:rgba(255,255,255,.62);border:2px solid rgba(255,255,255,.14);border-radius:999px;padding:10px 20px}}
.eyebrow{{position:absolute;left:64px;top:300px;font:700 30px Inter;letter-spacing:.14em;color:rgba(255,255,255,.62)}}
h1{{position:absolute;left:64px;top:350px;width:960px;font:700 96px/1.13 Unbounded;letter-spacing:-.035em}}
h1 .hl{{display:inline-block;background:#FF991C;color:#0A0A0A;border-radius:12px;padding:0 .14em .05em;margin-top:8px}}
.logos{{position:absolute;left:64px;top:790px;display:flex;align-items:center;gap:22px}}
.tile{{width:150px;height:150px;border-radius:30px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.10);display:flex;align-items:center;justify-content:center}}
.tile svg{{width:118px;height:118px;overflow:visible}}
.x{{font:700 44px Unbounded;color:rgba(255,255,255,.5)}}
.meta b{{display:block;font:700 44px Unbounded;letter-spacing:-.02em}}
.meta span{{display:flex;align-items:center;gap:10px;margin-top:8px;font:700 30px Inter;color:#FF991C}}
.lamp{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.dika{{position:absolute;left:{L:.0f}px;top:{T:.0f}px;width:{2160*S:.0f}px;height:{2160*S:.0f}px}}
.floor{{position:absolute;left:0;bottom:0;width:1080px;height:420px;background:linear-gradient(rgba(10,10,10,0),rgba(10,10,10,.92) 70%)}}
.cta{{position:absolute;left:0;width:1080px;top:1690px;display:flex;justify-content:center}}
.cta span{{display:flex;align-items:center;gap:16px;background:#F0953C;color:#0A0A0A;font:700 50px Unbounded;padding:22px 46px;border-radius:999px;box-shadow:0 14px 50px rgba(0,0,0,.5)}}
</style></head><body>
<div id="root" data-composition-id="thumb" data-start="0" data-width="1080" data-height="1920" data-duration="1">
<div class="glow"></div>
{''.join(f'<div class="arch" style="left:{x}px;top:{(i%2)*70}px"></div>' for i,x in enumerate(range(40,1080,128)))}
<svg class="lamp" viewBox="0 0 1080 1920"><defs><linearGradient id="cone" gradientUnits="userSpaceOnUse" x1="150" y1="1030" x2="520" y2="1380"><stop offset="0" stop-color="#FFE2A0" stop-opacity=".55"/><stop offset="1" stop-color="#FFE2A0" stop-opacity="0"/></linearGradient></defs>
<polygon points="190,1000 700,1100 560,1500 120,1060" fill="url(#cone)"/></svg>
<img class="dika" src="assets/dika-cut-1267.png" alt="Dika">
<svg class="lamp" viewBox="0 0 1080 1920"><line x1="150" y1="960" x2="150" y2="990" stroke="#2a2a2a" stroke-width="8"/>
<g transform="rotate(-48 155 1030)"><rect x="118" y="985" width="74" height="96" rx="12" fill="#1b1b1b" stroke="#3a3a3a" stroke-width="3"/><rect x="108" y="1064" width="94" height="22" rx="6" fill="#2b2b2b"/><rect x="118" y="1078" width="74" height="6" rx="3" fill="#FFD98A"/></g></svg>
<div class="floor"></div>
<div class="brand"><span class="dt">D</span>DIGIFANA</div>
<div class="os">OPEN SOURCE</div>
<div class="eyebrow">TOOL AI GRATIS · 1 PROMPT</div>
<h1>Claude Code kamu jadi studio video. <span class="hl">Gratis.</span></h1>
<div class="logos"><div class="tile">{clawd()}</div><span class="x">×</span><div class="tile">{monty("tm", dark=True)}</div>
<div class="meta"><b>OpenMontage</b><span>★ 63.533 bintang GitHub</span></div></div>
<div class="cta"><span>Komen VIDEO</span></div>
</div>
<script>const tl=gsap.timeline({{paused:true}});gsap.set('#tm-jaw',{{rotation:-22,svgOrigin:'46 88'}});tl.set({{}},{{}},1);window.__timelines['thumb']=tl;</script>
</body></html>'''
(P / "index.html").write_text(HTML)
(P / "meta.json").write_text(json.dumps({"id": "thumb", "name": "Thumbnail 5 OCT 26", "width": 1080, "height": 1920, "fps": 30, "duration": 1}, indent=2))
(P / "hyperframes.json").write_text(json.dumps({"fps": 30, "media": {"autoProxy": False}}, indent=2))
print("thumbnail html ok")
