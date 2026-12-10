# KIT — motion graphic YT 7 DES 26 "39 Trik Claude Code dari Setup sampai Kerja Kayak Tim Anthropic"

Video YouTube 16:9 Dika (DIGIFANA), raw `../RAW YT 7 DES.mp4` 22:47 (1367,1 dtk), 3840×2160, take talking head penuh dari awal sampai akhir
(gak ada rekaman layar di take). Saduran video Nate Herk "39 Essential Claude Code Tricks" — kredit cuma di deskripsi YouTube, JANGAN di layar.
Gaya = 7 pola Nate Herk (sama kayak YT 15 NOV, lihat `_acuan15nov/`), warna/font DIGIFANA. Mesin = rig YT 15 NOV (fork).
Naskah + cek fakta + URL sumber: `../script-doc.txt` (bagian "Cek fakta" & "Sumber" di bawah). **Ucapan ASLI di take = otoritas**
(Dika banyak improvisasi): `analysis/transcript-l3.txt`, kata per kata `scripts/w.py`.

Whisper salah dengar (layar & caption pakai versi benar): "cloud/Cloudy/Cloud-D/kloider/kloje/klub/claudia" = Claude · "cloud code/cloud health" = Claude Code ·
"antropik/Antopic/tropik" = Anthropic · "kodec/Codec/kodek" = Codex · "slice/slash" = slash (/) · "auto mood" = auto mode · "mood" = mod ·
"chace/charge/saatnya(cache)" = cache · "context root" = context rot · "raqcloud.md/cloud.md" = CLAUDE.md · "dr.rom audit" = /doctor prompt-audit ·
"prom/from" = prompt · "APK" = API key · "ultaco" = ultracode · "Fible" = Fable · "cloud agent" = claude agents · "tantri video" = transkrip video ·
"state mesin" = state machine · "EA" = AI · "D2 kali" = dua kali · "trik ke 30 adalah soal prom chace" = TRIK 31 · "Suruh dia bikin hasil kerjanya" = buktiin ·
"ngebo-bo" = ngebobol · "Login itu bisa tambahkan fitur" = Plugin itu tambahan fitur · "sonet" = Sonnet · "cloud.ai/code" = claude.ai/code.

## Wajib baca dulu
1. File ini. 2. `PLAN.md` (bagian kamu + daftar sumber). 3. `scripts/beats_p0.py` + `scripts/trik.py` (kartu koordinator = acuan gaya).
4. `_acuan15nov/beats_p1.py` .. `beats_p4.py` = contoh beat jadi dari video sebelumnya (gaya yang Dika suka). 5. `scripts/nate.py` (semua helper pola Nate).

## Cara kerja rig
- Timeline = gabungan `scripts/tl_p0.py` (koordinator: kartu lvN/kNN, JANGAN diubah) + `scripts/tl_pN.py` (punya kamu, N = nomor agen).
  Isi `tl_pN.py`: `S = [(id, mode, 'frasa pembuka persis whisper', after), ...]` — awal beat = detik frasa itu − 0,18. Beat berakhir otomatis di awal
  beat berikutnya (bisa beat kamu, kartu koordinator, atau beat agen lain). Cek: `.venv/bin/python scripts/timeline.py` (jalan dari `motion-edit/`).
- **Kartu trik `kNN` mulai PAS "trik ke-n" diucap. Beat konten pertama kamu sesudah kartu harus mulai 2,5–4 dtk setelah kartu mulai**
  (biasanya di kalimat kedua trik itu). Kartu level `lvN` sama: 5–8 dtk.
- id: beat muka (A) WAJIB diawali `a`, grafis (G) JANGAN diawali `a`. Kasih prefix nomor agen biar gak bentrok: `g3-larangan`, `a3-kapital`, `w3-paper`.
- `scripts/timeline.py` → `T('id')` = (t0, t1). Di kode: `at('frasa persis whisper', after)` = detik ABSOLUT.
- Satu file kode per agen: `scripts/beats_pN.py`, ekspor `ALL = [fungsi, ...]`; tiap fungsi bikin 1 beat lalu `b.build()`.
- Build modul sendiri SAJA: `MODS=beats_pN .venv/bin/python scripts/build.py` (dari folder `motion-edit/`).
- Preview grafis (G): `.venv/bin/python scripts/sheetsnap.py renders/snap/_pN-xxx.jpg <beat-id> t1 t2 ...` (t = detik LOKAL beat).
- Preview muka (A): `.venv/bin/python scripts/facesnap.py renders/snap/_pN-xxx.jpg <beat-id> t1 t2 ...` (overlay di atas frame raw).
- BUKA gambarnya (Read) dan periksa. Frame tunggal ukuran penuh ada di `renders/snap/<beat-id>-<t>.jpg`.
- JANGAN ubah file bersama: `core.py kit.py nate.py trik.py timeline.py build.py tl_p0.py beats_p0.py assets/lib.css assets/lib.js icons.py`.
  Butuh CSS baru → `b.css.append('...')` (awali selector dengan prefix unik beat-mu, mis. `.g3l-…`). Butuh helper baru → bikin di file beats-mu sendiri.
- JANGAN render video (`render_segs.sh`, `render_final.py`) — itu tugas koordinator.

## Plate bukti (halaman sumber asli)
- Tangkap sendiri: tulis `plates/jobs-pN.json` lalu `node scripts/cap.mjs plates/jobs-pN.json` (Playwright channel Chrome; lihat kepala `scripts/cap.mjs`
  buat opsi: w,h,dpr,scheme,scroll,marks,hide,kill,full,clipSel). Nama plate WAJIB diawali `pN-` (mis. `p3-arxiv`). Hasil: `plates/<nama>.png` + `.json`
  (koordinat `marks` = kalimat yang mau distabilo). Kalimat marks harus PERSIS ada di halaman. Halaman terang → `b.window(..., light=True)`.
- Catat di `analysis/plates-pN.md`: nama, url, ukuran, kunci kalimat. Kalau halaman gagal dibuka/nolak bot, pakai sumber resmi lain atau grafis tanpa plate
  (JANGAN bikin tiruan halaman resmi seolah screenshot asli).
- Sumber resmi docs Claude Code bisa dibuka versi HTML (tanpa `.md`), mis. `https://code.claude.com/docs/en/goal`.
- Setelah plate baru ditangkap, build ulang (nate.py nautin plate ke `assets/media/plates` waktu import).

## Jenis beat
- **G (grafis penuh)**: `b = G('id', t0, t1)` dari `nate`. Latar Nate otomatis (busur amber, lantai grid, haze, grain, napas 3D).
  Area grafis x 80..1840, y 56..930. **Pita y 940..1080 = caption → KOSONG.** Transisi muka↔grafis (fade 0,5 dtk) diurus komposit otomatis.
- **A (muka penuh + overlay)**: `f = Face('id', t0, t1)` dari `kit`. Take ini: kepala Dika x ±760..1190, badan x ±460..1460, mic di tengah bawah.
  Sisi kosong: **kiri x 40..560** (gorden hitam; strip lampu kuning di x ±560..640), **kanan x 1420..1880** (rak baju). y 110..920.
  JANGAN tutup muka/badan. Boleh `f.shade('linear-gradient(...)')` tipis di sisi. Maks 2–3 elemen sekaligus, muka bersih lebih bagus.
- Target porsi: ±20–30% durasi bagian kamu mode A (momen ngomong ke kamera: cerita, penegasan, analogi), sisanya G.

## Helper (semua waktu = detik ABSOLUT dari at())
Dasar (kit): `b.el(html, x, y, w, h, cls=, t=, a='IN'|'IN3'|'POP'|'FADE'|'FLIP', o={..}, out=, i='id')`, `b.out('#a,#b', t)`,
`b.to(sel, t, {css}, d, ease)`, `b.count('#id', t, a, b, durasi, 'id'|'int'|'pct')`, `b.type('#id', t, 'teks', cps)`, `b.anim('IN3', '#a', t, {..})`,
`b.js('gsap mentah; waktu lokal = b.L(t_abs)')`, `b.wire('M.. path', t, cls=''|'dim'|'dim dash')` (G), `f.kw([...])` & `f.shade(...)` (Face).
Pola Nate (nate.py, method beat):
1. muka + kartu kaca samping → `b.glass(x, y, w, h, inner, t=, cls='dark pad'|'solid pad'|'on')`, `b.chip(teks, x, y, t=, ic='nama', cls='on'|'sm'|'bad')`, `b.tile(ic, x, y, size, t=, cls='on')`
2. kartu kaca bernomor (flip) → `b.numcards([dict(icon, label, sub, t, on, dim)], cy, w, h, gap, flip=True)`
3. hub orbit → `b.hub(center, sats, cx, cy, rx, ry)` (center dict(html|icon,label,t); sats dict(icon,label,sub,t,on,pulse,ang,cls))
4. lingkaran + garis ke pill → `b.ringmap('39', 'TRIK', [dict(text, t, on)], t)`
5. jendela browser 3D + plate ASLI → `w = b.window('pN-nama', x, y, w, h, t, url=, ry=, rx=, light=)`; `w.focus(t, 'kalimat', z=1.6)`,
   `w.mark(t, 'kalimat')` (stabilo nyapu), `w.box(t, 'kalimat')`, `w.cam(t, cx, cy, z)`, `w.top(t)`, `w.out(t)`; `b.srcpill('situs · tanggal', x, y, t)`.
   Kalimat = kunci `marks` di plates/<nama>.json (persis). Koordinat cam = px CSS plate. Punch-in z 1,4–2 cuma sebentar, lalu balik `w.top(t)`.
   Jendela miring (ry ±8–12) bikin tepi bawah turun ±20 px: pil sumber taruh ≥30 px di bawah jendela, tetap < y 940.
6. tumpukan lapis isometrik → `sid = b.iso([dict(name, icon, t, sub)], cx, cy, size, gapz, lx)`; `b.iso_on(sid, k, t, n=len)`, `b.iso_back(sid, k, t, n)`
7. kursor klik + chat → `b.chat([dict(who='me'|'ai', text, t, type=True)], x, y, w, h, title, sub)`; `c = b.cursor(x, y, t)`, `b.move(c, t, x, y)`, `b.click(c, t, '#target')`
Lain: `b.head('teks [stabilo]', t, eyebrow='LABEL', t_title=)` judul tengah; `b.bigt('teks [emas]', x, y, t, size)` teks besar kinetik;
`b.strike(x, y, w, t, rot)` coret; `b.lit('#id', t)` / `b.unlit('#id', t)`; `b.pulse('#id', t)`; `b.ilus('ILUSTRASI')` label kecil kiri bawah
(wajib kalau UI/contoh karangan); `b.sfx(t, 'nama.mp3', delta)` (lihat `assets/sfx/`, renggang: maks ±1 per 4–6 dtk, delta −4..−8).
Ikon: `scripts/icons.py` (IC). Logo Claude asli: `kit.claude(size)`. Kelas CSS siap: `.gl .gl.solid .gl.dark .gl.on .gl.dim .gl.pad .k .h .p .tile .tile.on
.chip .chip.on .chrome .goldtxt .eyebrow .pill .lab .am .hatch .bar>i .chk .xk .prompt .row .mono .hl .claude .srcp`.

**Terminal / Claude Code mockup**: boleh bikin jendela terminal gelap (Mono, prompt `>`), perintah slash diketik `b.type`. Tampilan UI karangan
WAJIB `b.ilus('ILUSTRASI')`. Nama perintah harus persis resmi: `/clear`, `/rewind`, `/autocompact`, `/doctor prompt-audit`, `/auto-mode-setup`, `Shift+Tab`,
`/code-review`, `/codex:review`, `/ship`, `/background`, `claude agents`, `/fork`, `/goal`, `/advisor fable`, setting `cleanupPeriodDays`, `autoCompactWindow`.

## Aturan waktu & gerak
- Tiap elemen muncul PAS (atau 0,1–0,3 dtk sebelum) kata yang bersangkutan diucapkan. Jangan muncul semua di awal.
- Perubahan visual tiap ±3–5 detik (elemen baru, sorotan, hitungan, kamera jendela, ganti fase). Beat panjang = beberapa fase:
  `b.out('#id1,#id2', t)` dulu, baru fase berikut masuk. Beat ideal 6–20 dtk; lebih dari 25 dtk → pecah jadi 2 beat.
- 0,34 dtk terakhir beat semua elemen `.x` keluar otomatis → jangan taruh animasi penting di 0,5 dtk terakhir. Frame lokal 0,05 dan (dur−0,05) bersih.
- Seek-safe: semua lewat timeline `tl`. DILARANG `tl.call`, `Math.random`, `Date.now`, CSS animation/transition, `tl.set` di detik 0 (pakai `gsap.set`),
  `tl.set` textContent angka. "Acak" pakai hash: `abs(sin(i*12.9898)*43758.5453) % 1`.
- Kartu flip: `filter` (blur 0 pun) & `opacity<1` di container preserve-3d bikin muka belakang kelihatan → masuk pakai visibility + gerak.
- Elemen 3D: kartu masuk miring (IN3), kedalaman (translateZ), objek melayang, garis tergambar, titik cahaya jalan (pulse/TRAVEL), angka menghitung.

## Gaya (wajib)
- Brand: latar Ink #0A0A0A, kaca gelap, teks putih / sekunder rgba(255,255,255,.62), aksen kuning keemasan #FF991C dengan teks HITAM di atasnya.
  Aksen hemat (satu fokus per layar). Unbounded (judul/angka), Inter (isi), Mono (label kecil). Merah (`.bad`, `b.strike`) cuma buat coret/salah.
- Nate: gelap, kaca, cahaya, 3D, satu ide per layar, objek besar & berani. Teks minimal 22 px (label mono 15–17 boleh), judul 46–66 px.
- Sudut frame bersih: tanpa HUD kamera (siku pojok, timecode, REC, penggaris).
- Jangan gambar orang / foto manusia (ikon user boleh). Jangan pakai logo/visual milik kreator sumber.

## Bahasa & fakta
- Teks layar Bahasa Indonesia lisan rapi (kamu, gak, udah, aja) dan pakai "saya", bukan "gue/gua". Kalimat utuh yang maknanya SAMA dengan ucapan Dika.
- Angka/klaim di layar = yang ada di naskah cek fakta / plate. Jangan ngarang angka, tanggal, kutipan, nama orang. Kalau ucapan beda sumber, layar ikut sumber.
- Bukti asli > ilustrasi: klaim angka (89%, 79/80, 91%, 9%, 75%, 2.500→30.000, 1 jam cache, 400 ribu token) → plate halaman sumber + stabilo PAS diucap + `srcpill`.
- UI/contoh karangan WAJIB label `ILUSTRASI` / `CONTOH`. Jangan pakai IP/email/nama asli. Contoh bisnis: jangan klinik/kecantikan, jangan nama klien asli.
- Nama orang Anthropic gak disebut di layar (naskah sengaja nyebut jabatan).

## Cek sebelum lapor selesai (tiap beat)
1. `timeline.py` jalan tanpa assert. 2. Build modulmu tanpa error. 3. Snapshot minimal 3–5 frame per beat (tiap fase) → BUKA dan periksa.
4. Gak ada teks kepotong / numpuk / keluar area; gak ada elemen di pita caption y>940; muka (A) gak ketutup.
5. Tiap elemen nempel ke kata yang benar (cek `w.py`). 6. Frame lokal 0,05 dan dur−0,05 bersih.
