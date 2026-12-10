/* Helper animasi panel (seek-safe: semua lewat GSAP timeline `tl`, waktu = detik lokal segmen). Diturunkan dari rig 15 OCT 26. */
const $ = (s) => (typeof s === 'string' ? document.querySelector(s) : s);
const $$ = (s) => Array.from(document.querySelectorAll(s));
const F = (t) => Math.round(Math.max(0, t) * 30) / 30;            // snap ke frame 30 fps
const EL = (sel) => (typeof sel === 'string' ? $$(sel) : [].concat(sel));

// masuk: blur + naik + skala
function IN(sel, t, o = {}) {
  const els = EL(sel);
  if (!els.length) return;
  tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, y: o.y ?? 30, x: o.x ?? 0, scale: o.s ?? 0.94, filter: `blur(${o.blur ?? 10}px)` },
    { autoAlpha: 1, y: 0, x: 0, scale: 1, filter: 'blur(0px)', duration: o.d ?? 0.45, ease: o.ease ?? 'power3.out', stagger: o.st ?? 0, immediateRender: false }, F(t));
}
// keluar
function OUT(sel, t, o = {}) {
  const els = EL(sel);
  if (!els.length) return;
  tl.to(els, { autoAlpha: 0, y: o.y ?? -20, scale: o.s ?? 0.97, filter: `blur(${o.blur ?? 8}px)`, duration: o.d ?? 0.3, ease: 'power2.in', stagger: o.st ?? 0 }, F(t));
}
// muncul tanpa gerak (cuma fade)
function FADE(sel, t, d = 0.35) { const els = EL(sel); tl.set(els, { autoAlpha: 0 }, 0); tl.to(els, { autoAlpha: 1, duration: d, ease: 'power1.out' }, F(t)); }
function FOUT(sel, t, d = 0.3) { tl.to(EL(sel), { autoAlpha: 0, duration: d, ease: 'power1.in' }, F(t)); }
// pop (skala dari kecil)
function POP(sel, t, o = {}) {
  const els = EL(sel);
  tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, scale: o.from ?? 0.5 }, { autoAlpha: 1, scale: 1, duration: o.d ?? 0.42, ease: o.ease ?? 'back.out(2)', stagger: o.st ?? 0, immediateRender: false }, F(t));
}
function PULSE(sel, t, k = 1.06) { tl.fromTo(EL(sel), { scale: 1 }, { scale: k, duration: 0.16, ease: 'power2.out', yoyo: true, repeat: 1, immediateRender: false }, F(t)); }
// kotak sorot: tergambar dari tengah (scale) + glow
function BOX(sel, t, o = {}) {
  const els = EL(sel);
  tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, scale: o.from ?? 1.25 }, { autoAlpha: 1, scale: 1, duration: o.d ?? 0.4, ease: 'power3.out', immediateRender: false }, F(t));
}
// kamera layar: keyframe {t, x, y, z} = titik tengah (koordinat video) + zoom; transform-origin 0 0
function camXY(cx, cy, z) { return { x: 960 - cx * z, y: 540 - cy * z, scale: z }; }
function CAMSET(sel, cx, cy, z) { tl.set(sel, camXY(cx, cy, z), 0); }
function CAMTO(sel, t, d, cx, cy, z, ease = 'power2.inOut') { tl.to(sel, Object.assign({ duration: d, ease }, camXY(cx, cy, z)), F(t)); }
// stabilo nyapu dari kiri
function MARK(sel, t, d = 0.4) { const els = EL(sel); tl.set(els, { scaleX: 0, transformOrigin: '0% 50%', autoAlpha: 1 }, 0); tl.to(els, { scaleX: 1, duration: d, ease: 'power2.out' }, F(t)); }
// ketik huruf demi huruf (tanpa tl.set textContent: GSAP ngubah "65.900" jadi 65.9)
function TYPE(sel, t, text, cps = 24) {
  const el = $(sel); const p = { n: 0 }; const d = text.length / cps;
  if (!el.dataset.c) { el.textContent = ''; el.dataset.c = 1; }
  tl.to(p, { n: text.length, duration: d, ease: 'none', onUpdate: () => { el.textContent = text.slice(0, Math.round(p.n)); } }, F(t));
  return d;
}
// hitung angka
function COUNT(sel, t, a, b, d, fmt) {
  const el = $(sel); const p = { v: a };
  if (!el.dataset.c) { el.textContent = fmt(a); el.dataset.c = 1; }
  tl.to(p, { v: b, duration: d, ease: 'power2.out', onUpdate: () => { el.textContent = fmt(p.v); } }, F(t));
}
// kamera kertas Excalidraw: tampilkan kotak (x,y,w,h koordinat SVG) memenuhi panel dengan margin
function PAPERFIT(box, pad) {
  const [x, y, w, h] = box; const W = 1920 - 2 * pad, H = 1080 - 2 * pad;
  const s = Math.min(W / w, H / h);
  return { x: pad + (W - w * s) / 2 - x * s, y: pad + (H - h * s) / 2 - y * s, scale: s };
}
function PCAMSET(sel, box, pad = 70) { tl.set(sel, PAPERFIT(box, pad), 0); }
function PCAMTO(sel, t, d, box, pad = 70, ease = 'power2.inOut') { tl.to(sel, Object.assign({ duration: d, ease }, PAPERFIT(box, pad)), F(t)); }

// garis SVG tergambar (stroke-dashoffset), seek-safe
function DRAW(sel, t, d = 0.6) {
  EL(sel).forEach((el) => { const L = el.getTotalLength(); el.style.strokeDasharray = L; el.style.strokeDashoffset = L;
    tl.set(el, { autoAlpha: 0 }, 0); tl.set(el, { autoAlpha: 1 }, F(t));
    tl.to(el, { strokeDashoffset: 0, duration: d, ease: 'power2.inOut' }, F(t)); });
}
// geser elemen ke posisi (x/y) — dipakai buat "aliran" chip
function MOVE(sel, t, d, x, y, ease = 'power2.inOut') { tl.to(EL(sel), { x, y, duration: d, ease }, F(t)); }

/* ===== tambahan 12 NOV: 3D + papan hidup ===== */
// masuk 3D: kartu jatuh dari miring (rotateY/rotateX + z) ke datar
function IN3(sel, t, o = {}) {
  const els = EL(sel);
  if (!els.length) return;
  tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, rotationY: o.ry ?? -32, rotationX: o.rx ?? 10, z: o.z ?? -260, y: o.y ?? 40, x: o.x ?? 0, transformPerspective: 1600, filter: `blur(${o.blur ?? 8}px)` },
    { autoAlpha: 1, rotationY: o.toRy ?? 0, rotationX: o.toRx ?? 0, z: 0, y: 0, x: 0, filter: 'blur(0px)', duration: o.d ?? 0.7, ease: o.ease ?? 'power3.out', stagger: o.st ?? 0, immediateRender: false }, F(t));
}
function OUT3(sel, t, o = {}) {
  const els = EL(sel);
  if (!els.length) return;
  tl.to(els, { autoAlpha: 0, rotationY: o.ry ?? 18, z: o.z ?? -180, y: o.y ?? -16, filter: 'blur(8px)', duration: o.d ?? 0.32, ease: 'power2.in', stagger: o.st ?? 0 }, F(t));
}
// balik kartu (flip Y)
function FLIP(sel, t, d = 0.6) { tl.fromTo(EL(sel), { rotationY: -90, autoAlpha: 0, transformPerspective: 1400 }, { rotationY: 0, autoAlpha: 1, duration: d, ease: 'back.out(1.4)', immediateRender: false }, F(t)); }
// "napas": goyang 3D pelan sepanjang beat (fungsi waktu ABSOLUT -> nyambung antar beat)
function BREATHE(sel, T0, DUR, o = {}) {
  const els = EL(sel); if (!els.length) return;
  const p = { t: 0 }; const ay = o.ry ?? 2.2, ax = o.rx ?? 1.2, per = o.per ?? 9;
  const upd = () => { const a = (T0 + p.t) * 2 * Math.PI / per;
    els.forEach((el, k) => gsap.set(el, { rotationY: (o.baseRy ?? 0) + ay * Math.sin(a + k * 0.7), rotationX: (o.baseRx ?? 0) + ax * Math.cos(a * 0.8 + k), transformPerspective: 1800 })); };
  upd();
  tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
// melayang naik-turun (fungsi waktu absolut)
function FLOAT(sel, T0, DUR, amp = 6, per = 5) {
  const els = EL(sel); if (!els.length) return;
  const p = { t: 0 };
  const upd = () => els.forEach((el, k) => { el.style.translate = `0px ${(amp * Math.sin((T0 + p.t) * 2 * Math.PI / per + k * 1.3)).toFixed(2)}px`; });
  upd();
  tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
// papan hidup: grid geser pelan + glow napas, fungsi waktu absolut (potongan antar beat nyambung)
function BOARD(T0, DUR) {
  const g = $('.board .grid'), pl = $('.board .plus'), gl = $('.board .glow'), g2 = $('.board .glow2');
  if (!g) return;
  const p = { t: 0 };
  const upd = () => { const T = T0 + p.t; const d = (T * 5) % 48, e = (T * 5) % 240;
    g.style.transform = `translate(${d.toFixed(2)}px,${d.toFixed(2)}px)`;
    pl.style.transform = `translate(${e.toFixed(2)}px,${e.toFixed(2)}px)`;
    gl.style.transform = `translate(${(60 * Math.sin(T / 7)).toFixed(1)}px,${(40 * Math.cos(T / 9)).toFixed(1)}px)`;
    g2.style.transform = `translate(${(80 * Math.cos(T / 8)).toFixed(1)}px,${(50 * Math.sin(T / 11)).toFixed(1)}px)`; };
  upd();
  tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
// stabilo judul: blok amber nyapu dari kiri di belakang kata, teks jadi hitam
function HLW(sel, t, d = 0.32) {
  EL(sel).forEach((el) => { const bg = el.querySelector('i'), tx = el.querySelector('b');
    tl.set(bg, { scaleX: 0 }, 0);
    tl.to(bg, { scaleX: 1, duration: d, ease: 'power2.out' }, F(t));
    tl.to(tx, { color: '#0A0A0A', duration: d * 0.6, ease: 'none' }, F(t + d * 0.25)); });
}
// kata muncul satu-satu (kinetik)
function WORDS(sel, times, o = {}) {
  const els = EL(sel);
  els.forEach((el, k) => { const t = times[Math.min(k, times.length - 1)];
    tl.set(el, { autoAlpha: 0 }, 0);
    tl.fromTo(el, { autoAlpha: 0, y: o.y ?? 26, filter: 'blur(8px)' }, { autoAlpha: 1, y: 0, filter: 'blur(0px)', duration: o.d ?? 0.34, ease: 'power3.out', immediateRender: false }, F(t)); });
}
// lebar/skala bar
function BARTO(sel, t, v, d = 0.6, ease = 'power2.out') { tl.to(EL(sel), { scaleX: v, duration: d, ease }, F(t)); }
function TO(sel, t, vars, d = 0.5, ease = 'power2.out') { tl.to(EL(sel), Object.assign({ duration: d, ease }, vars), F(t)); }

/* ===== 15 NOV 26: helper pola Nate (port 15 OCT) ===== */
function ON(sel, t, cls = 'on') { EL(sel).forEach((e) => { const base = (e.dataset.base ??= (e.getAttribute('class') || '').replace(/\s*\b(on|dim|bad)\b/g, '').trim()); tl.set(e, { attr: { class: (base + ' ' + cls).trim() } }, F(t)); }); }
function OFF(sel, t) { ON(sel, t, ''); }
// titik cahaya jalan di sepanjang path SVG
function TRAVEL(dotSel, pathSel, t, d = 0.9) {
  const dot = $(dotSel); const path = $(pathSel); if (!dot || !path) return; const L = path.getTotalLength(); const p = { k: 0 };
  const put = () => { const pt = path.getPointAtLength(L * p.k); dot.style.transform = `translate(${pt.x}px,${pt.y}px)`; };
  tl.set(dot, { autoAlpha: 0 }, 0);
  tl.set(dot, { autoAlpha: 1 }, F(t));
  tl.to(p, { k: 1, duration: d, ease: 'power1.inOut', immediateRender: false, onUpdate: put }, F(t));
  tl.set(dot, { autoAlpha: 0 }, F(t + d + 0.05));
}
// kursor: CPLACE (posisi awal), CMOVE (geser), CCLICK (tekan + riak + target mantul)
const CUR = {};
function CPLACE(cur, x, y) { CUR[cur] = [x, y]; tl.set(cur, { x, y }, 0); }
function CMOVE(cur, t, x, y, d = 0.55) { CUR[cur] = [x, y]; tl.to(cur, { x, y, duration: d, ease: 'power3.inOut' }, F(t)); }
function CCLICK(cur, rip, target, t, x, y) {
  const [cx, cy] = (x !== undefined) ? [x, y] : (CUR[cur] || [0, 0]);
  tl.to(cur, { scale: 0.82, duration: 0.07, ease: 'power4.in' }, F(t));
  if (target) tl.to(target, { scale: 0.95, duration: 0.07, ease: 'power4.in' }, F(t));
  tl.set(rip, { x: cx + 5, y: cy + 3, scale: 0, autoAlpha: 0.95 }, F(t + 0.07));
  tl.to(rip, { scale: 2.6, autoAlpha: 0, duration: 0.36, ease: 'power2.out' }, F(t + 0.07));
  tl.to(cur, { scale: 1, duration: 0.3, ease: 'back.out(3)' }, F(t + 0.1));
  if (target) { tl.to(target, { scale: 1.03, duration: 0.2, ease: 'elastic.out(1,0.4)' }, F(t + 0.1)); tl.to(target, { scale: 1, duration: 0.2, ease: 'power2.out' }, F(t + 0.3)); }
}
// garis coret
function STRIKE(sel, t, d = 0.35) { const els = EL(sel); tl.set(els, { scaleX: 0, autoAlpha: 1, transformOrigin: '0% 50%' }, 0); tl.to(els, { scaleX: 1, duration: d, ease: 'power3.out' }, F(t)); }
// latar Nate hidup — fungsi waktu ABSOLUT, jadi potongan antar beat nyambung
function NBG(T0, DUR) {
  const fl = $$('.nbg .floor'), ar = $$('.nbg .arc'), hz = $$('.nbg .haze'), dt = $$('.nbg .dots');
  if (!fl.length && !ar.length) return;
  const p = { t: 0 };
  const upd = () => { const T = T0 + p.t;
    fl.forEach((f) => { f.style.backgroundPosition = `0px ${((T * 22) % 110).toFixed(2)}px`; });
    ar.forEach((a) => { a.style.transform = `rotate(${(6 * Math.sin(T / 23)).toFixed(3)}deg)`; });
    hz.forEach((h) => { h.style.opacity = (0.86 + 0.14 * Math.sin(T / 3.1)).toFixed(3); });
    dt.forEach((d) => { d.style.transform = `translate(${(18 * Math.sin(T / 13)).toFixed(2)}px,${(12 * Math.cos(T / 17)).toFixed(2)}px)`; }); };
  upd();
  tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
// putar terus (orbit) — fungsi waktu absolut, derajat per detik
function SPIN(sel, T0, DUR, dps = 6, base = 0) {
  const els = EL(sel); if (!els.length) return; const p = { t: 0 };
  const upd = () => els.forEach((e) => gsap.set(e, { rotation: base + (T0 + p.t) * dps }));
  upd(); tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
// kamera jendela plate: pusat (cx,cy) dalam px CSS plate, zoom z relatif "pas lebar"
function WCAM(sel, t, d, k, vw, vh, cx, cy, z, set) {
  const s = k * z; const x = vw / 2 - cx * s, y = vh / 2 - cy * s;
  if (set) tl.set(sel, { x, y, scale: s }, 0); else tl.to(sel, { x, y, scale: s, duration: d, ease: 'power2.inOut' }, F(t));
}
/* ═══ gaya edit premium (4 DES VID 1) ═══ */
// K06/K18 kata raksasa: huruf masuk geser-x + blur + overshoot (st=0 → utuh, blur→tajam + skala 1,15→1)
function GIANT(sel, t, st = 0.034) {
  const els = EL(sel); if (!els.length) return;
  tl.set(els, { autoAlpha: 0 }, 0);
  if (st > 0) tl.fromTo(els, { autoAlpha: 0, x: 70, scale: 1.12, filter: 'blur(14px)' },
    { autoAlpha: 1, x: 0, scale: 1, filter: 'blur(0px)', duration: 0.42, ease: 'back.out(1.6)', stagger: st, immediateRender: false }, F(t));
  else tl.fromTo(els, { autoAlpha: 0, scale: 1.16, filter: 'blur(22px)' },
    { autoAlpha: 1, scale: 1, filter: 'blur(0px)', duration: 0.38, ease: 'back.out(1.5)', immediateRender: false }, F(t));
}
// keluar zoom-out menjauh + blur (K18)
function GOUT(sel, t) { tl.to(EL(sel), { autoAlpha: 0, scale: 0.45, filter: 'blur(14px)', duration: 0.24, ease: 'power2.in' }, F(t)); }
// K01 pil komentar: skala .9→1 + blur 8→0
function CMT(sel, t) { const els = EL(sel); tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, scale: 0.9, y: 14, filter: 'blur(8px)' }, { autoAlpha: 1, scale: 1, y: 0, filter: 'blur(0px)', duration: 0.32, ease: 'back.out(1.6)', immediateRender: false }, F(t)); }
// K19 blok: latar geser dari kiri 0,15 dtk, teks jadi hitam
function BLOK(sel, t) { EL(sel).forEach((el) => { const bg = el.querySelector('i'), tx = el.querySelector('b');
  tl.set(el, { autoAlpha: 0 }, 0); tl.set(bg, { scaleX: 0 }, 0);
  tl.to(el, { autoAlpha: 1, duration: 0.01 }, F(t)); tl.to(bg, { scaleX: 1, duration: 0.16, ease: 'power2.out' }, F(t));
  tl.fromTo(tx, { color: '#ffffff' }, { color: '#0A0A0A', duration: 0.12, ease: 'none', immediateRender: false }, F(t + 0.05)); }); }
// cap stempel
function STAMP(sel, t) { const els = EL(sel); tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 0, scale: 1.7, filter: 'blur(6px)' }, { autoAlpha: 1, scale: 1, filter: 'blur(0px)', duration: 0.22, ease: 'power3.in', immediateRender: false }, F(t));
  tl.fromTo(els, { x: 0 }, { x: 5, duration: 0.04, yoyo: true, repeat: 3, ease: 'none', immediateRender: false }, F(t + 0.22)); }
// K14 orb melengkung + riak
function ORB(sel, rip, t, d, x0, y0, x1, y1, click) {
  tl.set(sel, { autoAlpha: 0, x: x0, y: y0 }, 0); tl.set(rip, { autoAlpha: 0, x: x1, y: y1, scale: 0 }, 0);
  tl.to(sel, { autoAlpha: 1, duration: 0.12 }, F(t));
  tl.to(sel, { x: x1, duration: d, ease: 'power2.inOut' }, F(t)); tl.to(sel, { y: y1, duration: d, ease: 'back.out(1.1)' }, F(t));
  if (click) { tl.fromTo(rip, { autoAlpha: 1, scale: 0 }, { autoAlpha: 0, scale: 3, duration: 0.55, ease: 'power2.out', immediateRender: false }, F(t + d));
    tl.fromTo(sel, { scale: 1 }, { scale: 0.6, duration: 0.08, yoyo: true, repeat: 1, ease: 'power2.out', immediateRender: false }, F(t + d)); }
  tl.to(sel, { autoAlpha: 0, duration: 0.22 }, F(t + d + 0.3));   // orb gak nyangkut di tombol setelah klik
}
// K16 kotak piksel stepped (posisi baru tiap 2 frame, tanpa easing), PRNG ber-seed
function PIX(sel, t, d, spread, seed) {
  const g = $(sel); if (!g) return; const bx = Array.from(g.querySelectorAll('i'));
  let s = seed >>> 0; const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let q = s; q = Math.imul(q ^ (q >>> 15), q | 1); q ^= q + Math.imul(q ^ (q >>> 7), q | 61); return ((q ^ (q >>> 14)) >>> 0) / 4294967296; };
  tl.set(bx, { autoAlpha: 0 }, 0);
  const n = Math.max(1, Math.round(d * 15));
  for (let k = 0; k < n; k++) { const tt = F(t + k * 2 / 30);
    bx.forEach((b, j) => { const on = rnd() > 0.18; tl.set(b, { autoAlpha: on ? (0.4 + 0.6 * rnd()) : 0, x: Math.round((rnd() - 0.5) * spread / 18) * 18, y: Math.round((rnd() - 0.5) * spread / 18) * 18 }, tt); }); }
  tl.set(bx, { autoAlpha: 0 }, F(t + n * 2 / 30));
}
// K16 ring halftone mengembang
function HALF(sel, t) { const els = EL(sel); tl.set(els, { autoAlpha: 0 }, 0);
  tl.fromTo(els, { autoAlpha: 1, scale: 0.3 }, { autoAlpha: 0, scale: 1.6, duration: 0.5, ease: 'power2.out', immediateRender: false }, F(t)); }
// K17a light streak
function STREAK(sel, t) { const g = $(sel); if (!g) return; const [a, b] = g.querySelectorAll('i');
  tl.set([a, b], { autoAlpha: 0, x: -1400, y: 600 }, 0);
  tl.fromTo(a, { autoAlpha: 1, x: -1400, y: 600 }, { x: 900, y: -500, duration: 0.32, ease: 'power2.inOut', immediateRender: false }, F(t));
  tl.fromTo(b, { autoAlpha: 1, x: -1500, y: 680 }, { x: 800, y: -420, duration: 0.3, ease: 'power2.inOut', immediateRender: false }, F(t + 0.04));
  tl.set([a, b], { autoAlpha: 0 }, F(t + 0.4)); }
// K00 tirai: kilau geser pelan, lipatan napas — fungsi waktu ABSOLUT (nyambung antar beat)
function TIRAI(T0, DUR) {
  const sh = $$('.tirai .sheen'), fo = $('.tirai .fold'); if (!sh.length) return; const p = { t: 0 };
  const upd = () => { const T = T0 + p.t;
    sh.forEach((s, k) => { const sp = k ? 22 : 34, off = k ? 900 : 0; s.style.transform = `translateX(${(((T * sp + off) % 2700) - 560).toFixed(1)}px) skewX(-6deg)`; });
    if (fo) fo.style.transform = `translateX(${(8 * Math.sin(T / 9)).toFixed(2)}px)`; };
  upd(); tl.to(p, { t: DUR, duration: DUR, ease: 'none', onUpdate: upd }, 0);
}
