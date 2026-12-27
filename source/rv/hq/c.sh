#!/bin/sh
while ! grep -q ALLDONE /tmp/p2_za.log 2>/dev/null; do sleep 5; done
/home/claude/rv/hq/run2.sh "breadbreak" c
