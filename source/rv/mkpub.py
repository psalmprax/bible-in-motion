"""mkpub.py: app/ -> r2/ (what gets published). The page's scripts become one app.js so the picture files fit under the 512-file limit."""
import re,os,shutil,filecmp,json
A='/home/claude/rv/app/';R='/home/claude/rv/r2/'
h=open(A+'index.html').read();S=re.findall(r'<script src="([^"]+)"></script>',h);print(S)
open(R+'app.js','w').write('\n'.join(f'/* ===== {f} ===== */\n'+open(A+f).read() for f in S))
f0=f'<script src="{S[0]}"></script>'
for f in S:h=h.replace(f'<script src="{f}"></script>','<script src="app.js"></script>' if f==S[0] else '')
open(R+'index.html','w').write(h)
for f in S:
    if os.path.exists(R+f):os.remove(R+f)
for f in os.listdir(R+'art'):
    if re.match(r'pk\d+\.bin$',f) or f.startswith('h_') and not os.path.exists(A+'art/'+f):os.remove(R+'art/'+f)
for f in os.listdir(A+'art'):
    if f.startswith('h_') or f in('shelf.webp','cine.webp'):shutil.copy(A+'art/'+f,R+'art/'+f)
for f in('moments.html','moments.json'):shutil.copy(A+f,R+f)
import glob
for k in('noah','bush','redsea','jericho','david','furnace','den','jonah','birth','calm','walk','cross','tomb'):
    for f in glob.glob(R+k+'/*'):
        if os.path.basename(f) not in('a.webp','b.webp'):os.remove(f)
    for f in 'ab':
        if os.path.exists(A+k+'/'+f+'.webp'):shutil.copy(A+k+'/'+f+'.webp',R+k+'/'+f+'.webp')
for f in glob.glob(R+'pl/c_*'):
    if not os.path.exists(A+'pl/'+os.path.basename(f)):os.remove(f)
for f in glob.glob(A+'pl/c_*'):shutil.copy(f,R+'pl/')
print(sum(len(x[2]) for x in os.walk(R)),'files')
