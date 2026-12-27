#!/bin/sh
cd /home/claude/rv/hq
for s in $1; do timeout 3000 /home/claude/b3d/v/bin/python pass2.py $s >> /tmp/p2_$2.log 2>&1; done
echo ALLDONE >> /tmp/p2_$2.log
