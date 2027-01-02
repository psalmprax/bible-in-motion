#!/bin/sh
set -eu
ffmpeg -hide_banner -loglevel error -y -framerate 24 -start_number 1 -i "final-frames/frame-%04d.png" -vf "hqdn3d=3:2:4:3,eq=contrast=1.10:brightness=-0.018:saturation=1.14:gamma=1.03,colorbalance=rs=-0.025:gs=0.005:bs=0.025:rm=0.025:gm=-0.013:bm=-0.018:rh=0.025:gh=0.01:bh=-0.015" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -an -movflags +faststart Eden-Flight-R22-Cinematic.mp4
