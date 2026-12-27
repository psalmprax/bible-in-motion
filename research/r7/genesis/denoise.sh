#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
P="$(cd "$1" && pwd)"
OIDN="$D/denoiser/oidn-2.5.1.x86_64.linux/bin/oidnDenoise"
blender -b --factory-startup --python "$D/denoise_io.py" -- export "$P" > "$P/denoise-export.log" 2>&1
"$OIDN" -d cpu --hdr "$P/beauty.pfm" --alb "$P/albedo.pfm" --nrm "$P/normal.pfm" -q high --threads 8 -o "$P/denoised.pfm" > "$P/oidn.log" 2>&1
blender -b --factory-startup --python "$D/denoise_io.py" -- import "$P" "$P/denoised.png" > "$P/denoise-import.log" 2>&1
