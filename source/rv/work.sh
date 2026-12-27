cd /home/claude/rv; P=/home/claude/b3d/v/bin/python
while true;do
 L=$(flock q.lock sh -c 'head -1 q.txt; sed -i 1d q.txt'); [ -z "$L" ] && break
 n=$(echo $L|tr ' ' '_'); SKIP=1 timeout 1500 $P $L >logs/$n.log 2>&1 || echo "$L" >>fail.txt; echo "$L" >>done.txt
done; echo end>>done.txt
