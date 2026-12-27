#!/bin/sh
while ! grep -q ALLDONE /tmp/r2_a.log /tmp/r2_b.log; do sleep 5; done
exec /home/claude/rv/hq/run2.sh "manger emptytomb abraise abeldown cainstrike" c
