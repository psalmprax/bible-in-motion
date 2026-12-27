cd /home/claude/rv
while true;do
 k=$(flock p.lock sh -c 'head -1 p.txt; sed -i 1d p.txt'); [ -z "$k" ] && break
 env -i PATH=$PATH HOME=/root timeout 2400 python3 places2.py $k >logs/pl_$k.log 2>&1; grep -h "^PLACE\|^FAIL" logs/pl_$k.log >>pdone.txt
done; echo end>>pdone.txt
