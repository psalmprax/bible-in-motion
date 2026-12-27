#!/bin/sh
for a in $1; do /home/claude/rv/hq/run2.sh $a w$2; /home/claude/rv/hq/run3.sh $a w$2; done
echo ok > /tmp/new_$2
