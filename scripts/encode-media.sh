#!/usr/bin/env bash
set -euo pipefail
in="$1"
name="$2"
fps="${3:-30}"
heights="${4:-1080 720}"
poster_at="${5:-0}"
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/media/video"
limit=2621440
mkdir -p "$out"
if [ -d "$in" ]; then src=(-framerate "$fps" -i "$in/f_%05d.jpg"); else src=(-i "$in"); fi
for h in $heights; do
  vf="scale=-2:${h}:flags=lanczos,format=yuv420p"
  ffmpeg -y -loglevel error "${src[@]}" -an -vf "$vf" -r "$fps" -c:v libsvtav1 -preset 6 -crf "${AV1_CRF:-42}" -g "$((fps * 4))" -movflags +faststart "$out/$name-$h.av1.mp4"
  ffmpeg -y -loglevel error "${src[@]}" -an -vf "$vf" -r "$fps" -c:v libx264 -preset veryfast -crf "${H264_CRF:-28}" -profile:v high -pix_fmt yuv420p -movflags +faststart "$out/$name-$h.h264.mp4"
done
top="${heights%% *}"
ffmpeg -y -loglevel error -ss "$poster_at" -i "$out/$name-$top.h264.mp4" -frames:v 1 "$out/$name-poster.png"
python3 - "$out/$name-poster.png" <<'PY'
import sys
from pathlib import Path
from PIL import Image
p = Path(sys.argv[1])
img = Image.open(p).convert("RGB")
if img.width > 1600:
    img = img.resize((1600, round(img.height * 1600 / img.width)), Image.LANCZOS)
stem = str(p)[:-4]
img.save(stem + ".jpg", quality=72, optimize=True, progressive=True)
img.save(stem + ".webp", quality=70, method=6)
img.save(stem + ".avif", quality=48, speed=4)
p.unlink()
PY
status=0
for f in "$out/$name"-*.mp4; do
  size=$(stat -c %s "$f")
  if [ "$size" -gt "$limit" ]; then echo "OVER 2.5 MB: $(basename "$f") $size"; status=1; else echo "ok $(basename "$f") $((size / 1024)) KB"; fi
done
exit $status
