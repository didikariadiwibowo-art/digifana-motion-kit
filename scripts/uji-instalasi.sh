#!/usr/bin/env bash
# Uji instalasi DIGIFANA Motion Kit — jalan di Mac, Linux, dan Windows (lewat WSL2).
#
#   bash scripts/uji-instalasi.sh            # cek alat + build, snapshot, dan render satu beat asli (±3–10 menit)
#   bash scripts/uji-instalasi.sh --lengkap  # + uji matte (potong latar badan) dan transkrip whisper
#
# Yang dipakai: beat g02-gagal dari rig video-projects/yt-4-des-mekari-belum-pulih (grafis penuh, 5,8 detik).
# Rig disalin ke folder .uji/ (gak ikut git), jadi rig aslinya gak berubah.
#
# Variabel opsional:
#   WHISPER_MODEL=/path/ggml-xxx.bin   model whisper (default ~/.cache/hyperframes/whisper/models/ggml-large-v3.bin)
#   MATTE_DEVICE=auto|cpu|coreml|cuda  mesin matte (default auto)
#   PW_CHANNEL=chromium                pakai Chromium bawaan Playwright kalau Google Chrome gak ada
#   W=2                                jumlah worker render (default 2)
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
LENGKAP=0; [ "${1:-}" = "--lengkap" ] && LENGKAP=1
LULUS=0; GAGAL=0; PERINGATAN=0
ok()   { echo "  ✅ $*"; LULUS=$((LULUS + 1)); }
gagal(){ echo "  ❌ $*"; GAGAL=$((GAGAL + 1)); }
warn() { echo "  ⚠️  $*"; PERINGATAN=$((PERINGATAN + 1)); }
judul(){ echo; echo "== $* =="; }

judul "Sistem"
OS="$(uname -s)"; ARCH="$(uname -m)"
if grep -qi microsoft /proc/version 2>/dev/null; then OS="$OS (WSL)"; fi
echo "  $OS · $ARCH"
case "$ROOT" in /mnt/[a-z]/*) warn "Repo ada di drive Windows ($ROOT). Pindahin ke home Linux (~/) biar render gak lambat dan izin file gak kacau." ;; esac
if [ -f scripts/uji-instalasi.sh ] && head -1 scripts/uji-instalasi.sh | grep -q $'\r'; then
  gagal "File skrip berakhiran CRLF (Windows). Clone ulang repo dari DALAM WSL, jangan dari Windows."
fi

judul "Alat"
if command -v node >/dev/null; then
  NV=$(node -p 'process.versions.node.split(".")[0]'); [ "$NV" -ge 20 ] && ok "node $(node --version)" || gagal "node $(node --version) terlalu lama, butuh 20+"
else gagal "node belum terpasang"; fi
command -v npm >/dev/null && ok "npm $(npm --version)" || gagal "npm belum terpasang"
command -v ffmpeg >/dev/null && ok "ffmpeg $(ffmpeg -version | head -1 | awk '{print $3}')" || gagal "ffmpeg belum terpasang"
command -v ffprobe >/dev/null && ok "ffprobe ada" || gagal "ffprobe belum terpasang (biasanya satu paket sama ffmpeg)"
if [ -x .venv/bin/python ]; then
  PY=.venv/bin/python; ok "python venv $($PY --version 2>&1 | awk '{print $2}')"
  if $PY -c "import numpy, scipy, PIL, cv2, imageio_ffmpeg" 2>/dev/null; then ok "paket python (numpy, scipy, pillow, opencv, imageio-ffmpeg)"
  else gagal "paket python belum lengkap → .venv/bin/pip install -r requirements.txt"; fi
else
  PY=""; gagal ".venv belum ada → python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"
fi
[ -d node_modules/playwright ] && ok "node_modules (playwright)" || gagal "node_modules belum ada → npm install"
command -v whisper-cli >/dev/null && ok "whisper-cli ada" || warn "whisper-cli belum ada (butuh buat transkrip take kamu)"
MODEL="${WHISPER_MODEL:-$HOME/.cache/hyperframes/whisper/models/ggml-large-v3.bin}"
[ -s "$MODEL" ] && ok "model whisper $(basename "$MODEL")" || warn "model whisper belum ada di $MODEL"
if [ "${PW_CHANNEL:-}" = "chromium" ]; then ok "snapshot pakai Chromium bawaan Playwright (PW_CHANNEL=chromium)"
elif command -v google-chrome >/dev/null || command -v google-chrome-stable >/dev/null || [ -d "/Applications/Google Chrome.app" ]; then ok "Google Chrome ada"
else warn "Google Chrome gak ketemu → pasang Chrome, atau jalanin dengan PW_CHANNEL=chromium"; fi

if [ "$GAGAL" -gt 0 ] || [ -z "$PY" ]; then
  echo; echo "Ada $GAGAL alat yang belum siap. Beresin dulu, lalu jalanin ulang skrip ini."; exit 1
fi

judul "Rig contoh: build → snapshot → render (beat g02-gagal)"
U="$ROOT/.uji/rig"; rm -rf "$ROOT/.uji"; mkdir -p "$U"
cp -R video-projects/yt-4-des-mekari-belum-pulih/motion-edit "$U/"
ln -s "$ROOT/.venv" "$U/motion-edit/.venv"
cd "$U/motion-edit"
if .venv/bin/python scripts/build.py g02-gagal >/tmp/uji-build.log 2>&1 && [ -s comps/g02-gagal/index.html ]; then ok "build beat (comps/g02-gagal/index.html)"
else gagal "build beat gagal:"; tail -5 /tmp/uji-build.log; fi

if node scripts/snap.mjs g02-gagal 1.5 4.6 >/tmp/uji-snap.log 2>&1 && [ -s renders/snap/g02-gagal-4_6.jpg ]; then
  ok "snapshot 2 frame ($(du -k renders/snap/g02-gagal-4_6.jpg | cut -f1) KB)"
else gagal "snapshot gagal:"; tail -5 /tmp/uji-snap.log; fi

T0=$(date +%s)
W="${W:-2}" bash scripts/render_segs.sh g02-gagal >/tmp/uji-render.log 2>&1
if [ -s renders/seg/g02-gagal.mp4 ]; then
  INFO=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height:format=duration -of csv=p=0 renders/seg/g02-gagal.mp4 | tr '\n' ' ')
  ok "render mp4 $INFO($(( $(date +%s) - T0 )) detik)"
  ffmpeg -v error -y -ss 4.6 -i renders/seg/g02-gagal.mp4 -frames:v 1 renders/snap/render-4_6.jpg 2>/dev/null
  BR=$(ffmpeg -v error -i renders/snap/render-4_6.jpg -vf "scale=64:36,format=gray" -f rawvideo - 2>/dev/null | od -An -tu1 | awk '{for(i=1;i<=NF;i++){s+=$i;n++}} END{print (n? int(s/n):0)}')
  [ "${BR:-0}" -gt 8 ] && ok "frame hasil render gak hitam (kecerahan rata-rata $BR)" || gagal "frame hasil render hitam/kosong (kecerahan $BR)"
else
  gagal "render gagal:"; tail -8 /tmp/uji-render.log; tail -15 analysis/rlog/g02-gagal.log 2>/dev/null
fi

if [ "$LENGKAP" = 1 ]; then
  judul "Matte: potong latar badan (hyperframes remove-background)"
  mkdir -p work
  ffmpeg -v error -y -f lavfi -i "testsrc2=size=640x360:rate=30:duration=1" -pix_fmt yuv420p work/uji-matte-src.mp4
  T0=$(date +%s)
  if npx -y hyperframes@0.8.159 remove-background work/uji-matte-src.mp4 -o work/uji-matte.mov --device "${MATTE_DEVICE:-auto}" >/tmp/uji-matte.log 2>&1 && [ -s work/uji-matte.mov ]; then
    ok "matte jadi ($(( $(date +%s) - T0 )) detik untuk 1 detik video, device ${MATTE_DEVICE:-auto})"
  else gagal "matte gagal:"; tail -8 /tmp/uji-matte.log; fi

  judul "Transkrip whisper (5 detik suara asli)"
  if command -v whisper-cli >/dev/null && [ -s "$MODEL" ]; then
    TXT=$(whisper-cli -m "$MODEL" -l id -nt -f "$ROOT/assets/uji/suara-5-detik.wav" 2>/dev/null | tr -s ' \n' ' ')
    echo "  → \"$TXT\""
    # Kalimat aslinya: "Bayangin kamu adalah admin HR di sebuah perusahaan. Hari ini adalah tepat tanggal gajian."
    if echo "$TXT" | grep -qi "HR" && echo "$TXT" | grep -qi "gajian"; then ok "whisper nangkep kalimatnya (ada \"HR\" dan \"gajian\")"
    else gagal "hasil transkrip gak sesuai (harusnya mirip: \"admin HR ... tanggal gajian\")"; fi
  else warn "dilewati: whisper-cli atau model belum ada"; fi
fi

echo; echo "== Hasil: $LULUS lulus · $GAGAL gagal · $PERINGATAN peringatan =="
echo "Snapshot & video uji: $U/motion-edit/renders/"
[ "$GAGAL" -eq 0 ]
