#!/usr/bin/env bash
# Pasang semua yang dibutuhin kit ini di Ubuntu — termasuk Ubuntu di dalam WSL2 (Windows).
# Jalanin dari folder repo:   bash scripts/pasang-ubuntu.sh
#
# Yang dipasang: ffmpeg, Python + venv, Node.js 22, Google Chrome (atau Chromium di ARM),
# whisper.cpp (perintah whisper-cli), model whisper, paket Python & Node repo ini.
# Aman dijalanin ulang: yang udah terpasang dilewati.
#
# Variabel opsional:
#   MODEL_WHISPER=large-v3   model yang di-download (large-v3 ±3 GB, paling akurat; small ±470 MB buat coba-coba)
#   LEWATI_MODEL=1           jangan download model
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
MODEL_WHISPER="${MODEL_WHISPER:-large-v3}"
langkah() { echo; echo "==> $*"; }
SUDO=""; [ "$(id -u)" -ne 0 ] && SUDO="sudo"
export DEBIAN_FRONTEND=noninteractive

case "$ROOT" in /mnt/[a-z]/*)
  echo "⚠️  Repo ada di drive Windows ($ROOT)."
  echo "    Pindahin dulu ke home Linux, misalnya:  cd ~ && git clone <url-repo>"
  echo "    Di /mnt/c render jauh lebih lambat dan izin file sering kacau."
  exit 1 ;;
esac

langkah "1/6 Program dasar (ffmpeg, python, git, alat build)"
$SUDO apt-get update -qq
$SUDO apt-get install -y -qq ffmpeg python3 python3-venv python3-pip git curl wget ca-certificates \
  build-essential cmake unzip fontconfig >/dev/null
echo "ffmpeg $(ffmpeg -version | head -1 | awk '{print $3}') · $(python3 --version)"

langkah "2/6 Node.js (minimal versi 20)"
if command -v node >/dev/null && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 20 ]; then
  echo "node $(node --version) udah ada"
else
  curl -fsSL https://deb.nodesource.com/setup_22.x | $SUDO -E bash - >/dev/null
  $SUDO apt-get install -y -qq nodejs >/dev/null
  echo "node $(node --version) terpasang"
fi

langkah "3/6 Browser buat snapshot & render"
ARCH="$(dpkg --print-architecture)"
if [ "$ARCH" = "amd64" ]; then
  if command -v google-chrome >/dev/null; then echo "Google Chrome udah ada"
  else
    wget -q -O /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    $SUDO apt-get install -y -qq /tmp/chrome.deb >/dev/null && rm -f /tmp/chrome.deb
    echo "$(google-chrome --version) terpasang"
  fi
else
  echo "Google Chrome gak tersedia buat Linux $ARCH. Pakai Chromium bawaan Playwright."
  echo "Tambahin ke ~/.bashrc:  export PW_CHANNEL=chromium"
fi

langkah "4/6 whisper.cpp (perintah whisper-cli)"
if command -v whisper-cli >/dev/null; then echo "whisper-cli udah ada"
else
  W="$HOME/.local/src/whisper.cpp"
  [ -d "$W" ] || git clone -q --depth 1 https://github.com/ggml-org/whisper.cpp "$W"
  cmake -S "$W" -B "$W/build" -DCMAKE_BUILD_TYPE=Release -DWHISPER_BUILD_TESTS=OFF >/dev/null
  cmake --build "$W/build" -j"$(nproc)" --target whisper-cli >/dev/null
  mkdir -p "$HOME/.local/bin"
  ln -sf "$W/build/bin/whisper-cli" "$HOME/.local/bin/whisper-cli"
  case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *)
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.bashrc"; export PATH="$HOME/.local/bin:$PATH" ;; esac
  echo "whisper-cli terpasang di ~/.local/bin"
fi

langkah "5/6 Model whisper ($MODEL_WHISPER)"
M="$HOME/.cache/hyperframes/whisper/models/ggml-$MODEL_WHISPER.bin"
if [ "${LEWATI_MODEL:-0}" = 1 ]; then echo "dilewati (LEWATI_MODEL=1)"
elif [ -s "$M" ]; then echo "udah ada: $M"
else
  mkdir -p "$(dirname "$M")"
  curl -fL --progress-bar -o "$M.part" "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-$MODEL_WHISPER.bin"
  mv "$M.part" "$M"; echo "tersimpan: $M ($(du -h "$M" | cut -f1))"
fi

langkah "6/6 Paket Python & Node repo ini"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r requirements.txt
npm install --no-fund --no-audit --loglevel=error
if [ "$ARCH" != "amd64" ]; then npx playwright install --with-deps chromium >/dev/null; fi

echo
echo "Beres. Sekarang uji:  bash scripts/uji-instalasi.sh --lengkap"
[ "$MODEL_WHISPER" != "large-v3" ] && echo "(model kamu bukan large-v3 → jalanin dengan WHISPER_MODEL=$M)"
exit 0
