#!/usr/bin/env bash
# Jalankan perintah di panduan persis kayak murid: dipakai CI supaya yang dites = yang ditulis di docs.
#
#   bash scripts/ci/jalankan-panduan.sh docs/mulai-dari-nol.md
#
# Yang dijalankan: tiap blok ```bash yang tepat di atasnya ada baris <!-- uji-ci -->, urut dari atas.
# Tiap blok jalan di shell login baru yang mulai dari folder home (~), sama kayak murid buka jendela
# Terminal/Ubuntu baru. Jadi blok yang butuh ada di folder repo harus `cd` sendiri, persis yang harus
# dilakukan murid. Kalau satu perintah gagal, skrip berhenti dengan exit ≠ 0.
#
# Opsional: KIT_REPO (owner/nama) + KIT_SHA → baris `git clone ...digifana-motion-kit.git` diganti clone
# repo itu lalu checkout commit yang sedang dites (biar CI ngetes commit ini, bukan isi main saat itu).
set -euo pipefail
DOC="$1"
[ -f "$DOC" ] || { echo "panduan gak ketemu: $DOC"; exit 2; }
TMP="$(mktemp -d)"
awk -v out="$TMP/blok" '
  /<!-- uji-ci -->/ { siap = 1; next }
  siap && /^```bash/ { n++; f = sprintf("%s-%02d.sh", out, n); dalam = 1; siap = 0; next }
  dalam && /^```/ { dalam = 0; close(f); next }
  dalam { print > f; next }
  NF { siap = 0 }
' "$DOC"
ls "$TMP"/blok-*.sh >/dev/null 2>&1 || { echo "gak ada blok <!-- uji-ci --> di $DOC"; exit 2; }
for B in "$TMP"/blok-*.sh; do
  if [ -n "${KIT_REPO:-}" ] && [ -n "${KIT_SHA:-}" ]; then
    sed -i.bak -E "s#^git clone https://github.com/[^ ]*/digifana-motion-kit\.git\$#git clone -q https://github.com/${KIT_REPO}.git digifana-motion-kit \&\& git -C digifana-motion-kit checkout -q ${KIT_SHA}#" "$B"
  fi
  echo "::group::$(basename "$B") dari $DOC"
  cat "$B"
  echo "----"
  # set -e ditaruh di blok (bukan flag bash) supaya .bashrc bawaan gak bikin shell berhenti.
  { echo 'set -e'; cat "$B"; } > "$B.jalan"
  # -l = shell login (baca .profile), -i = interaktif (baca .bashrc), mulai dari ~ kayak jendela baru
  ( cd ~ && bash -li "$B.jalan" ) </dev/null
  echo "::endgroup::"
done
echo "Semua blok di $DOC jalan tanpa error."
