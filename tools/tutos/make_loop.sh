#!/bin/bash
# Turn a screen recording into a silent web loop: MP4 (H.264) + WebM (VP9) + JPG poster.
#
# Usage: make_loop.sh input.mov output-basename [start_s] [duration_s] [crop]
#   input.mov        recording from EasyScreenRecord (any format ffmpeg reads)
#   output-basename  e.g. public/media/tutos/nc-obs-loop-select-source  (no extension)
#   start_s          where the loop starts in the recording (default 0)
#   duration_s       loop length, 5-10 s recommended (default 8)
#   crop             optional ffmpeg crop "w:h:x:y" in pixels of the recording, e.g. 1400:900:200:120
#
# Output: <basename>.mp4, <basename>.webm, <basename>.jpg (poster = first frame),
# 1280 px wide max (720p), no audio, faststart. Target ≤ 1.5 MB per file: the script
# lowers the quality and retries automatically if a file is too big.
set -euo pipefail
IN=${1:?input video}; OUT=${2:?output basename}; SS=${3:-0}; DUR=${4:-8}; CROP=${5:-}
MAX_BYTES=${MAX_BYTES:-1572864}   # 1.5 MB
FPS=${FPS:-30}
command -v ffmpeg >/dev/null || { echo "ffmpeg is required (brew install ffmpeg)"; exit 1; }
mkdir -p "$(dirname "$OUT")"

VF="fps=${FPS}"
[ -n "$CROP" ] && VF="crop=${CROP},${VF}"
# 720p box: at most 1280x720, keep aspect ratio, even dimensions.
VF="${VF},scale='min(1280,iw)':'min(720,ih)':force_original_aspect_ratio=decrease:flags=lanczos,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p"

size() { stat -f%z "$1" 2>/dev/null || stat -c%s "$1"; }

for CRF in 26 30 34 38; do
  ffmpeg -hide_banner -loglevel error -y -ss "$SS" -t "$DUR" -i "$IN" -an -vf "$VF" \
    -c:v libx264 -preset slow -profile:v high -crf "$CRF" -movflags +faststart "$OUT.mp4"
  [ "$(size "$OUT.mp4")" -le "$MAX_BYTES" ] && break
done
for CRF in 36 40 44 48; do
  ffmpeg -hide_banner -loglevel error -y -ss "$SS" -t "$DUR" -i "$IN" -an -vf "$VF" \
    -c:v libvpx-vp9 -b:v 0 -crf "$CRF" -row-mt 1 -deadline good -cpu-used 2 "$OUT.webm"
  [ "$(size "$OUT.webm")" -le "$MAX_BYTES" ] && break
done
ffmpeg -hide_banner -loglevel error -y -i "$OUT.mp4" -frames:v 1 -q:v 4 "$OUT.jpg"

for f in "$OUT.mp4" "$OUT.webm" "$OUT.jpg"; do
  printf '%-60s %7d KB\n' "$f" $(( $(size "$f") / 1024 ))
done
[ "$(size "$OUT.mp4")" -le "$MAX_BYTES" ] && [ "$(size "$OUT.webm")" -le "$MAX_BYTES" ] \
  || echo "WARNING: still above 1.5 MB: shorten the loop or crop tighter."
