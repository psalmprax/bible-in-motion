#!/bin/sh
set -eu
cd "$(dirname "$0")"
ffmpeg -hide_banner -loglevel error -y -framerate 24 -start_number 1 -i renders/frame-%04d.png -vf "nlmeans=s=2.3:p=5:r=9,hqdn3d=1.5:1.2:2.5:2,eq=contrast=1.09:brightness=-0.018:saturation=1.18:gamma=1.01,colorbalance=rs=-.014:gs=.003:bs=.012:rm=.010:gm=.005:bm=-.012:rh=.022:gh=.008:bh=-.018,unsharp=5:5:0.25:5:5:0" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -an -movflags +faststart Eden-R23-Lagoon-Flight.mp4
ffprobe -v error -show_streams -show_format -of json Eden-R23-Lagoon-Flight.mp4 > r23-video-ffprobe.json
ffmpeg -hide_banner -loglevel error -y -i Eden-R23-Lagoon-Flight.mp4 -f framemd5 r23-video-framemd5.txt
python3 - <<'PY'
import json,hashlib
from pathlib import Path
p=Path('Eden-R23-Lagoon-Flight.mp4');f=json.loads(Path('r23-video-ffprobe.json').read_text());s=f['streams'];lines=[l for l in Path('r23-video-framemd5.txt').read_text().splitlines() if not l.startswith('#')]
r=dict(video_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),frames=len(lines),unique_decoded_frames=len(set(x.split(',')[-1].strip() for x in lines)),width=s[0]['width'],height=s[0]['height'],fps=s[0]['r_frame_rate'],duration=f['format']['duration'],audio=any(x['codec_type']=='audio' for x in s))
assert r['frames']==r['unique_decoded_frames']==48 and r['duration']=='2.000000' and not r['audio'];print(r);Path('r23-video-receipt.json').write_text(json.dumps(r,indent=2)+'\n')
PY
