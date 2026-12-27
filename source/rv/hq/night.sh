#!/bin/sh
# $1 pass2 list, $2 films, $3 pass2 after films, $4 tag
/home/claude/rv/hq/run3.sh "$1" n$4
/home/claude/rv/hq/run2.sh "$2" n$4
/home/claude/rv/hq/run3.sh "$3" m$4
echo NIGHTDONE > /tmp/night_$4
