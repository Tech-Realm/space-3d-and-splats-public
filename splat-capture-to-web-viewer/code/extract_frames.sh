#!/usr/bin/env bash
# usage: extract_frames.sh input.mp4 OUTDIR [fps]   -> OUTDIR/f_00001.jpg ... (drops near-duplicate frames)
set -euo pipefail
IN="$1"; OUT="$2"; FPS="${3:-3}"
mkdir -p "$OUT"
ffmpeg -hide_banner -loglevel error -i "$IN" -vf "fps=$FPS,mpdecimate,scale='min(1920,iw)':-2" -vsync vfr -q:v 2 "$OUT/f_%05d.jpg"
ls "$OUT" | wc -l | tr -d ' '
