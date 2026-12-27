import json,re,zipfile
from collections import Counter
Z='/mnt/user-data/uploads/7350f36c-b8d1feac6e94bd74-rev4.zip'
src=open('texts.py').read();ns={'re':re};a=src.index('def usfm(p):');exec(src[a:src.index('clean=')],ns)
import tempfile,os
d=tempfile.mkdtemp();zipfile.ZipFile(Z).extractall(d);O={}
for p,_,f in os.walk(d):
    for x in f:O[x[:3].lower()]=ns['usfm'](os.path.join(p,x))
cl=lambda s:re.sub(r'\s+([;,.:!?])',r'\1',re.sub(r'\s+',' ',s.replace('\u200b','').replace('~',' '))).strip();nz=lambda s:re.sub(r'\W','',s)
same=diff=fill=0;ex=[];extra=[];mark=[];miss=[]
new={}
for i in range(10):
    D=json.load(open(f'pub/text/yo{i}.json'))
    for b in D:
        new[b]=[]
        assert len(O[b])==len(D[b]),(b,len(O[b]),len(D[b]))
        for c,V in enumerate(D[b]):
            q=O[b][c+1];n=max(len(V),max(q));r=[cl(q.get(v,'')) for v in range(1,n+1)];new[b].append(r)
            for v in range(n):
                o=V[v] if v<len(V) else '';y=r[v]
                if re.search(r'[\\|*{}<>]',y):mark.append((b,c+1,v+1,y[:80]))
                if o[:1]=='¶':fill+=1
                elif nz(o)==nz(y):same+=1
                else:
                    diff+=1;ex.append((b,c+1,v+1,o[:90],y[:90]))
                if o and not y:miss.append((b,c+1,v+1))
                if y and v>=len(V):extra.append((b,c+1,v+1))
print('same',same,'filled',fill,'different',diff,'marks',mark[:5],'missing',miss[:20],'extra',extra[:9])
for e in ex[:14]:print(e)
json.dump(new,open('langs/yo.official.json','w'),ensure_ascii=False)
for k in(('jol',2,28),('jol',2,32),('job',41,34),('isa',9,21),('sng',6,13),('zec',1,21),('1ch',6,77)):print(k,new[k[0]][k[1]-1][k[2]-1])
