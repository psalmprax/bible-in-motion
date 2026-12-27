#!/usr/bin/env bash
# Produce individually guide-denoised frames with a reproducible mapping; never interpolate.
set -euo pipefail
D="$(cd "$(dirname "$0")"&&pwd)"
P="$(cd "$1"&&pwd)"
OIDN="$2"
FPS="$3"
EXPOSURE="${4:-.12}"
blender -b --factory-startup --python "$D/denoise_batch_io.py" -- export "$P" "$EXPOSURE" > "$P/denoise-export.log" 2>&1
for B in "$P"/beauty-*.pfm; do
 I="${B##*beauty-}";I="${I%.pfm}"
 "$OIDN" -d cpu --hdr "$B" --alb "$P/albedo-$I.pfm" --nrm "$P/normal-$I.pfm" -q high --threads 4 -o "$P/denoised-$I.pfm" > "$P/oidn-$I.log" 2>&1
done
blender -b --factory-startup --python "$D/denoise_batch_io.py" -- import "$P" "$EXPOSURE" > "$P/denoise-import.log" 2>&1
ffmpeg -v error -y -framerate "$FPS" -i "$P/denoised-%04d.png" -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart -an "$P/Eden-R9-motion.mp4"
ffmpeg -v error -i "$P/Eden-R9-motion.mp4" -f null -
