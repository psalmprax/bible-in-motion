#!/bin/sh
while ! grep -q ALLDONE /tmp/p2_$2.log; do sleep 5; done
/home/claude/rv/hq/run2.sh "$1" $2
/home/claude/rv/hq/run3.sh "$3" z$2
