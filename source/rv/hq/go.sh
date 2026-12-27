#!/bin/sh
while kill -0 $3 2>/dev/null; do sleep 2; done
exec ./run.sh "$(cat $1)" $2
