"""packsheet.py: bundle acted-scene sheets (app/art/h_*.webp) into a few pk*.bin files and write hd.js with
[pack, offset, length] at index 10 of each scene. Run after packhd.py. Keeps the h_ files locally (not published)."""
import json,os
B='/home/claude/rv/';O=B+'app/art/';D=json.load(open(B+'app/hd.json'))
SRC='/home/claude/rv/app/art/'
names=[n for n in D if os.path.exists(SRC+'h_'+n+'.webp')]
PER=10;ext={};HDR=b'BIM-PACK v1 sheets\n'
for k in range(0,len(names),PER):
    grp=names[k:k+PER];pk=k//PER;buf=HDR
    for n in grp:
        data=open(SRC+'h_'+n+'.webp','rb').read();ext[n]=[pk,len(buf),len(data)];buf+=data
    open(O+f'pk{pk}.bin','wb').write(buf)
    print('pk',pk,len(grp),'scenes',len(buf)//1024,'KB')
for n in D:
    if n not in ext: raise SystemExit('no sheet for '+n)
out={n:D[n]+ext[n] for n in D}
open(B+'app/hd.js','w').write("/* acted scenes: [frames, columns, way (P there and back, L round, O once), frames a second, close?, left, bottom, right, top (in body heights), cell height, pack, offset, length] */\nconst HDS="+json.dumps(out,separators=(',',':'))+";\n")
print('scenes',len(D),'packs',len(set(v[10] for v in out.values())))
