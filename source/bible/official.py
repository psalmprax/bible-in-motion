import json,re,zipfile,tempfile,os,sys
import addlang as A,addlang2 as Q
B=A.B;KJ=A.KJ;U='/mnt/user-data/uploads/'
Z={'hi':'6204826c-2133003bb8b5e62b-rev2','om':'6e11ebed-1849509e461c9a00-rev5','luo':'8de7a2d5-4d4df8722134c5ee-rev3','ki':'753545de-be8dc4ba39edf911-rev5','ny':'f0bd7132-43247c35dbe56e1c-rev4','sn':'9cd0b9d6-e8d99085dcb83ab5-rev2','lg':'f5fddd19-f276be3571f516cb-rev4','sw':'95f7589c-611f8eb23aec8f13-rev7','ee':'d7c8a4fe-ac90bfebd4ee9c4d-rev5','tw':'27160274-18f6cf27f7b43297-rev4'}
src=open('texts.py').read();ns={'re':re};a=src.index('def usfm(p):');exec(src[a:src.index('clean=')],ns)
cl=lambda s:re.sub(r'\s+([;,.:!?])',r'\1',re.sub(r'\s+',' ',s.replace('\u200b','').replace('\xad','').replace('~',' '))).strip();nz=lambda s:re.sub(r'\W','',s)
def load(l):
    d=tempfile.mkdtemp();zipfile.ZipFile(U+Z[l]+'.zip').extractall(d);O={};H={};N={}
    for p,_,f in os.walk(d):
        for x in f:
            t=open(os.path.join(p,x),encoding='utf-8-sig').read();b=re.search(r'\\id\s+(\w{3})',t)[1].lower();O[b]=ns['usfm'](os.path.join(p,x));N[b]=re.search(r'\\h\s+(.+)',t)[1].strip();H[b]={};c=0;h=None
            for ln in t.split('\n'):
                m=re.match(r'\\c\s+(\d+)',ln)
                if m:c=int(m[1])
                m=re.match(r'\\s\d?\s+(.+)',ln)
                if m:h=cl(re.sub(r'\\\S+','',re.sub(r'\\(f|x) .*?\\\1\*','',m[1])))
                for y in re.findall(r'\\v\s+(\d+)',ln):
                    if h:H[b][f'{c}.{y}']=h;h=None
    return O,H,N
if __name__=='__main__':
    for l in sys.argv[1:] or Z:
        O,H,N=load(l);old={}
        if l=='hi':old={b:[[Q.cl(x) for x in r] for r in v] for b,v in A.conv('hin-hincv').items()}
        else:
            for i in range(10):old.update(json.load(open(f'pub/text/{l}{i}.json')))
        new={};s=f=d=0;ex=[];mk=[];mi=[];xt=[];kept=0
        for b in B:
            assert len(O[b])==len(KJ[b]),(l,b,len(O[b]),len(KJ[b]));new[b]=[]
            for c,V in enumerate(KJ[b]):
                q=O[b][c+1];n=max(len(V),max(q));r=[cl(q.get(v,'')) for v in range(1,n+1)]
                for v in range(n):
                    o=old[b][c][v] if v<len(old[b][c]) else '';y=r[v]
                    if o[:1]=='¶' or not o:f+=bool(y)
                    elif nz(o)==nz(y):s+=1
                    else:
                        d+=1;ex.append((b,c+1,v+1,o,y))
                        m=re.search(r'\s*\[[^\]]*9\D{1,4}20[^\]]*\]$',y)
                        if m:r[v]=y[:m.start()]
                        elif b=='hab' and y and nz(o).startswith(nz(y)):r[v]=o;kept+=1
                    if re.search(r'[\\|*{}<>#]|\d+[.:]\d+',r[v]):mk.append((b,c+1,v+1,r[v][:90]))
                    if not r[v] and v<len(V):mi.append((b,c+1,v+1))
                    if v>=len(V) and r[v]:xt.append((b,c+1,v+1))
                new[b].append(r)
        json.dump({'t':new,'h':H,'n':N},open(f'langs/{l}.official.json','w'),ensure_ascii=False)
        print('==',l,'same',s,'filled',f,'different',d,'kept',kept,'marks',len(mk),mk[:4],'skipped',len(mi),mi[:18],'extra',xt,'drift',len(A.drift(new)),'headings',sum(map(len,H.values())))
        if l!='hi':
            for e in ex[:7]:
                i=next((i for i,(p,q) in enumerate(zip(e[3],e[4])) if p!=q),min(len(e[3]),len(e[4])));print('  ',e[:3],'OLD…',e[3][max(0,i-15):i+60],'| NEW…',e[4][max(0,i-15):i+60])
