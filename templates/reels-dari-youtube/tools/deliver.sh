#!/bin/bash
# Rakit folder serahan 5 reel YT 10 DES → "../YT 10 DES REELS FINAL <stamp>" (mp4 1440×2560 + cover PNG/JPG 1080×1920 + caption.txt)
set -e
cd "$(dirname "$0")/.."
STAMP=$(date +%Y-%m-%d_%H%M); DST="../YT 10 DES REELS FINAL $STAMP"; mkdir -p "$DST"
for cid in r1-enam-agen r2-phk-80-ribu r3-empat-kotak r4-bahasa-inggris r5-bukan-cv; do
  i=${cid:1:1}; s=${cid#r?-}
  cp "out/$cid.mp4" "$DST/reel-$i-$s-pengungkit.mp4"
  cp "overlay/cover-$cid.png" "$DST/cover-reel-$i-$s.png"
  ffmpeg -v error -y -i "overlay/cover-$cid.png" -q:v 2 "$DST/cover-reel-$i-$s.jpg"
done
cp caption.txt "$DST/caption.txt"
cd "$DST" && pwd > "$OLDPWD/analysis/final-dir.txt" && ls -la
