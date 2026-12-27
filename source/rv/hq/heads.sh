#!/bin/sh
cd /home/claude/rv/hq
for a in $1; do timeout 3000 /home/claude/b3d/v/bin/python heads.py $a >> /tmp/hd_$2.log 2>&1; done
echo ok > /tmp/heads_$2
