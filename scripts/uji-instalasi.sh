#!/usr/bin/env bash
# Uji instalasi DIGIFANA Motion Kit — jalan di Mac, Linux, dan Windows (lewat WSL2).
#
#   bash scripts/uji-instalasi.sh            # cek alat + build, snapshot, dan render satu beat asli (±3–10 menit)
#   bash scripts/uji-instalasi.sh --lengkap  # + uji matte (potong latar) dan transkrip whisper — ini yang wajib buat murid
#
# Yang dipakai: beat g02-gagal dari rig video-projects/yt-4-des-mekari-belum-pulih (grafis penuh, 5,8 detik).
# Rig disalin bersih ke folder .uji/ (gak ikut git), jadi rig aslinya gak berubah.
#
# Tiap cek di sini udah dibuktikan bisa GAGAL waktu hasilnya rusak (latar kosong, font cadangan, stempel hilang,
# resolusi salah, render lama, CRLF, matte tanpa alfa, audio salah). Jangan longgarin batasnya tanpa uji ulang.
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
# Kalau di --lengkap, alat yang belum ada = gagal (murid butuh semuanya). Tanpa --lengkap cukup peringatan.
wajib(){ if [ "$LENGKAP" = 1 ]; then gagal "$*"; else warn "$*"; fi; }

rm -rf "$ROOT/.uji"; LOG="$ROOT/.uji/log"; mkdir -p "$LOG"

judul "Sistem"
OS="$(uname -s)"; ARCH="$(uname -m)"
if grep -qi microsoft /proc/version 2>/dev/null; then OS="$OS (WSL)"; fi
echo "  $OS · $ARCH"
case "$ROOT" in /mnt/[a-z]/*) warn "Repo ada di drive Windows ($ROOT). Pindahin ke home Linux (~/) biar render gak lambat dan izin file gak kacau." ;; esac
if command -v git >/dev/null && git -C "$ROOT" rev-parse >/dev/null 2>&1; then
  CRLF=$(git -C "$ROOT" ls-files -z | xargs -0 grep -lI $'\r' 2>/dev/null | head -3)
else
  CRLF=$(grep -rlI $'\r' scripts video-projects templates 2>/dev/null | head -3)
fi
if [ -n "$CRLF" ]; then
  gagal "File berakhiran baris Windows (CRLF): $(echo $CRLF). Clone ulang repo dari DALAM Ubuntu/Terminal, jangan dari Windows."
else ok "akhir baris file repo format Linux/Mac (LF)"; fi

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
  PY=""; gagal ".venv belum ada → python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt"
fi
[ -d node_modules/playwright ] && ok "node_modules (playwright)" || gagal "node_modules belum ada → npm install"
command -v whisper-cli >/dev/null && ok "whisper-cli ada" || wajib "whisper-cli belum ada (butuh buat transkrip take kamu). Mac: brew install whisper-cpp · Windows/Ubuntu: bash scripts/pasang-ubuntu.sh, lalu buka jendela baru"
MODEL="${WHISPER_MODEL:-$HOME/.cache/hyperframes/whisper/models/ggml-large-v3.bin}"
if [ ! -s "$MODEL" ]; then wajib "model whisper belum ada di $MODEL"
elif [ "$(head -c 4 "$MODEL")" != "lmgg" ]; then gagal "model whisper rusak/setengah jadi ($MODEL). Hapus file itu, lalu download ulang"
else ok "model whisper $(basename "$MODEL") ($(du -h "$MODEL" | cut -f1))"; fi
if [ "${PW_CHANNEL:-}" = "chromium" ]; then ok "snapshot pakai Chromium bawaan Playwright (PW_CHANNEL=chromium)"
elif command -v google-chrome >/dev/null || command -v google-chrome-stable >/dev/null || [ -d "/Applications/Google Chrome.app" ]; then ok "Google Chrome ada"
else warn "Google Chrome gak ketemu → pasang Chrome, atau jalanin dengan PW_CHANNEL=chromium"; fi

if [ "$GAGAL" -gt 0 ] || [ -z "$PY" ]; then
  echo; echo "Ada $GAGAL hal yang belum siap (lihat baris ❌ di atas). Beresin dulu, lalu jalanin ulang skrip ini."; exit 1
fi

# Bandingin frame video dengan gambar acuan (render Mac yang benar). Dua gambar dikecilin jadi grid 160×90,
# lalu diambil selisih terbesar satu kotak (0–255). Hasil ukur: render Windows/WSL2 yang benar 17;
# font Inter cadangan 85; font Unbounded cadangan 105; stempel "GAGAL TOTAL" hilang 108; pill hilang 149;
# latar kosong 157. Batas 40 = jauh di atas beda wajar antar-mesin, jauh di bawah kerusakan terkecil.
BATAS_BEDA=40
beda_frame(){ # beda_frame <video> <detik> <acuan.png> → angka selisih terbesar (999 kalau gagal dibaca)
  local png="renders/snap/render-${2/./_}.png"
  ffmpeg -v error -y -ss "$2" -i "$1" -frames:v 1 -vf scale=960:540 "$png" || { echo 999; return; }
  ffmpeg -v error -i "$png" -i "$3" -lavfi "[0]scale=160:90:flags=area,format=gray[a];[1]scale=160:90:flags=area,format=gray[b];[a][b]blend=all_mode=difference,format=gray" -f rawvideo - 2>/dev/null \
    | od -An -v -tu1 | awk 'BEGIN{m=-1} {for(i=1;i<=NF;i++){v=$i+0; if(v>m)m=v}} END{print (m<0 ? 999 : m)}'
}

judul "Rig contoh: build → snapshot → render (beat g02-gagal)"
U="$ROOT/.uji/rig"; mkdir -p "$U"
cp -R video-projects/yt-4-des-mekari-belum-pulih/motion-edit "$U/"
# Buang hasil lama yang mungkin ikut tersalin, biar render beneran dikerjain ulang (bukan "skip").
rm -rf "$U/motion-edit/renders" "$U/motion-edit/comps" "$U/motion-edit/work" "$U/motion-edit/.venv"
ln -s "$ROOT/.venv" "$U/motion-edit/.venv"
cd "$U/motion-edit"; mkdir -p renders/snap
if .venv/bin/python scripts/build.py g02-gagal >"$LOG/build.log" 2>&1 && [ -s comps/g02-gagal/index.html ]; then ok "build beat (comps/g02-gagal/index.html)"
else gagal "build beat gagal:"; tail -5 "$LOG/build.log"; fi

if node scripts/snap.mjs g02-gagal 1.5 4.6 >"$LOG/snap.log" 2>&1 && [ -s renders/snap/g02-gagal-4_6.jpg ]; then
  if grep -q PAGEERROR "$LOG/snap.log"; then gagal "snapshot jadi, tapi halamannya error (biasanya font/skrip gagal dimuat):"; grep PAGEERROR "$LOG/snap.log" | head -3
  else ok "snapshot 2 frame, halaman tanpa error"; fi
else gagal "snapshot gagal:"; tail -5 "$LOG/snap.log"; fi

T0=$(date +%s)
W="${W:-2}" bash scripts/render_segs.sh g02-gagal >"$LOG/render.log" 2>&1
V=renders/seg/g02-gagal.mp4
if grep -q "^skip " "$LOG/render.log"; then
  gagal "render dilewati (skip) padahal harusnya dikerjain ulang — hasilnya gak bisa dipercaya"
elif [ -s "$V" ] && grep -q " ok$" "$LOG/render.log"; then
  ok "render mp4 jadi ($(( $(date +%s) - T0 )) detik)"
  UKURAN=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 "$V")
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
  [ "$UKURAN" = "3840x2160" ] && ok "resolusi $UKURAN" || gagal "resolusi $UKURAN, harusnya 3840x2160"
  awk -v d="${DUR:-0}" 'BEGIN{exit !(d>=5.7 && d<=5.95)}' && ok "durasi ${DUR} detik" || gagal "durasi ${DUR:-?} detik, harusnya ±5,83"
  for T in 4.6 5.6; do
    B=$(beda_frame "$V" "$T" "$ROOT/assets/uji/acuan-render-${T/./_}.png")
    if [ "$B" -le "$BATAS_BEDA" ]; then ok "isi frame detik $T sama dengan acuan (selisih $B, batas $BATAS_BEDA)"
    else gagal "isi frame detik $T beda dari acuan (selisih $B, batas $BATAS_BEDA) → buka $U/motion-edit/renders/snap/render-${T/./_}.png: font, elemen, atau animasi gak muncul"; fi
  done
else
  gagal "render gagal:"; tail -8 "$LOG/render.log"; tail -15 analysis/rlog/g02-gagal.log 2>/dev/null
fi

if [ "$LENGKAP" = 1 ]; then
  judul "Matte: potong latar (hyperframes remove-background)"
  mkdir -p work
  ffmpeg -v error -y -f lavfi -i "testsrc2=size=640x360:rate=30:duration=1" -pix_fmt yuv420p work/uji-matte-src.mp4
  T0=$(date +%s)
  if npx -y hyperframes@0.8.159 remove-background work/uji-matte-src.mp4 -o work/uji-matte.mov --device "${MATTE_DEVICE:-auto}" >"$LOG/matte.log" 2>&1 && [ -s work/uji-matte.mov ]; then
    ok "matte jadi ($(( $(date +%s) - T0 )) detik untuk 1 detik video, device ${MATTE_DEVICE:-auto})"
    PIX=$(ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt -of csv=p=0 work/uji-matte.mov 2>/dev/null)
    if [ -z "$PIX" ]; then gagal "file matte bukan video yang bisa dibaca:"; tail -5 "$LOG/matte.log"
    elif ! echo "$PIX" | grep -Eq '^(yuva|rgba|argb|bgra|abgr|gbrap|ya)'; then gagal "hasil matte gak transparan ($PIX)"
    else
      # Alfa harus bervariasi: kalau semuanya 0 atau semuanya 255, matte-nya gak motong apa-apa.
      RENTANG=$(ffmpeg -v error -ss 0.5 -i work/uji-matte.mov -frames:v 1 -vf "alphaextract,format=gray,scale=160:90" -f rawvideo - 2>/dev/null \
        | od -An -v -tu1 | awk 'BEGIN{lo=999;hi=-1} {for(i=1;i<=NF;i++){v=$i+0; if(v<lo)lo=v; if(v>hi)hi=v}} END{print (hi<0 ? 0 : hi-lo)}')
      [ "${RENTANG:-0}" -ge 32 ] && ok "hasil matte transparan dan bervariasi ($PIX, rentang alfa $RENTANG)" \
        || gagal "alfa matte rata (rentang $RENTANG) — latar gak kepotong sama sekali"
    fi
  else gagal "matte gagal:"; tail -8 "$LOG/matte.log"; fi

  judul "Transkrip whisper (5 detik suara asli)"
  if command -v whisper-cli >/dev/null && [ "$(head -c 4 "$MODEL" 2>/dev/null)" = "lmgg" ]; then
    TXT=$(whisper-cli -m "$MODEL" -l id -nt -f "$ROOT/assets/uji/suara-5-detik.wav" 2>"$LOG/whisper.log" | tr -s ' \n' ' ')
    echo "  → \"$TXT\""
    # Kalimat aslinya: "Bayangin kamu adalah admin HR di sebuah perusahaan. Hari ini adalah tepat tanggal gajian."
    if echo "$TXT" | grep -Eqiw "HRD?" && echo "$TXT" | grep -qi "gajian"; then ok "whisper nangkep kalimatnya (ada \"HR\" dan \"gajian\")"
    elif [ -z "$(echo "$TXT" | tr -d ' ')" ]; then gagal "whisper gak ngeluarin teks:"; tail -5 "$LOG/whisper.log"
    else gagal "hasil transkrip gak sesuai (harusnya mirip: \"admin HR ... tanggal gajian\")"; fi
  else gagal "transkrip gak bisa diuji: whisper-cli atau model belum siap (lihat bagian Alat)"; fi
fi

echo; echo "== Hasil: $LULUS lulus · $GAGAL gagal · $PERINGATAN peringatan =="
echo "Snapshot & video uji: $U/motion-edit/renders/ · log: $LOG/"
[ "$GAGAL" -eq 0 ]
