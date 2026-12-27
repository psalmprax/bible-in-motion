import json,re,os,subprocess
import official as F
from mki18n_cut import cut
B=F.B;files={i:list(json.load(open(f'pub/text/kj{i}.json'))) for i in range(10)}
A=json.loads(os.popen("node -e \"global.CHAPTERS=require('./chapters.js');const{ALL}=require('./direct.js');console.log(JSON.stringify(ALL.map(x=>[x.b,x.c,x.v])))\"").read())
s=open('acts.js').read();ck=re.findall(r"'([\w.]+)':\{",s[s.index('const CUES='):]);redo=set()
for l in F.Z:
    X=json.load(open(f'langs/{l}.official.json'));N,H=X['t'],X['h']
    for b,c,v in(('jhn',7,52),('mrk',16,8)):
        t=N[b][c-1][v-1];N[b][c-1][v-1]=re.sub(r'\s*\[[^\]]*\]?$','',t)
    for k in ck:
        b,c,v=k.split('.');o=json.load(open(f'site/text/{b}-{l}.json'))[int(c)-1][int(v)-1]
        if len(o.split(' '))!=len(N[b][int(c)-1][int(v)-1].split(' ')):redo.add(l)
    for i,bs in files.items():json.dump({b:N[b] for b in bs},open(f'pub/text/{l}{i}.json','w'),ensure_ascii=False,separators=(',',':'))
    for b in B:json.dump(N[b],open(f'site/text/{b}-{l}.json','w'),ensure_ascii=False)
    o=json.load(open(f'pub/i18n/{l}.json'));n=m=0;op=[];own='groups' in o
    for i,(b,c,v) in enumerate(A):
        h=H[b].get(f'{c}.{v}')
        if not h and not own:   # inside a printed section: use that section's heading, if it began in the same chapter
            k=[(int(x.split('.')[1]),y) for x,y in H[b].items() if x.startswith(f'{c}.') and int(x.split('.')[1])<=v]
            if k:h=max(k)[1]
        if h:o['titles'][i]=h;n+=1
        elif not own:o['titles'][i]=cut(next(x for x in N[b][c-1][v-1:] if x));op.append(i)
    for b in B:
        r=[]
        for c in range(1,len(N[b])+1):
            k=sorted((int(x.split('.')[1]),y) for x,y in H[b].items() if x.startswith(f'{c}.'));m+=bool(k);r.append(k[0][1] if k else cut(next(x for x in N[b][c-1] if x)))
        o['chap'][b]=r
    o['op']=op
    if l=='hi':o['books']={b:X['n'][b] for b in B}
    for d in('pub','site'):json.dump(o,open(f'{d}/i18n/{l}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(l,'stand-ins',sum(x[:1]=='¶' for b in N for V in N[b] for x in V),'story headings',n,'opening words',len(op),'chapter headings',m,'|',o['titles'][50],'|',o['titles'][155],'|',o['chap']['amo'][0])
print('redo cues',redo);open('/tmp/redo','w').write(' '.join(redo|{'hi'}))
