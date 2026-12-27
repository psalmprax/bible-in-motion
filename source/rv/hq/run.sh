#!/bin/sh
cd /home/claude/rv/hq
for s in $1; do W=1 timeout 1500 /home/claude/b3d/v/bin/python auto.py $s >> /tmp/run_$2.log 2>&1; done
echo ALLDONE >> /tmp/run_$2.log
