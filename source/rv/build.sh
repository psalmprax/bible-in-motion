#!/bin/sh
cd /home/claude/rv; python3 packhd.py -q | grep KB; python3 mkeng.py && python3 -W ignore mkapp.py && python3 cinepatch.py && node mkshots.js | head -1 && python3 mkcine.py && python3 filmpack.py && python3 mkpub.py | tail -1
sed -n '/<script>/,/<\/script>/p' app/moments.html | sed '1d;$d' > /tmp/m.js; node --check /tmp/m.js; node --check r2/app.js
