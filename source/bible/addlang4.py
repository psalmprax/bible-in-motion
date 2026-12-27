import json,re,os,gzip,glob,statistics as st
import addlang as A, addlang2 as Q, addlang3 as T
B=A.B;KJ=A.KJ;nz=T.nz
def tidy(t):
    t=t.replace('518heeft ','').replace('/fn/keyCorromperam-se...','').replace('´','’').replace('20-43 ','').replace(' 9-51 ',' ').replace(' 1: 15 ',' ')
    t=re.sub(r'[\(\[][HG]?\d+[:\-]\d+[ab]?[\)\]]?\s*|\[1b\]\s*|\s*\(\d\)|(?<=[^\W\d])\d$','',t)
    t=re.sub(r'[\(\[]0*\d+\s*[:\-.]\s*\d+[\)\]]\s*','',t);t=re.sub(r'[{}<>*#|\\_^]','',t);t=re.sub(r'(?<=[^\W\d])\d+[:.]\d+ .*?\. (?=\w)',' ',t) if re.search(r'[^\W\d]\d+[:.]\d+ ',t) else t
    return re.sub(r'\s+',' ',t).strip()
truth={l:{b:json.load(open(f'site/text/{b}-{l}.json')) for b in B} for l in('ig','ha')}
bad=set();good={}
for l in truth:
    F=json.load(open(f'langs/{l}.fill.json'))
    for b,c,v in F['fill']:
        y=truth[l][b][c-1];y=y[v-1] if v<=len(y) else ''
        if nz(y)==nz(F['t'][b][c-1][v-1]):good[b,c,v]=good.get((b,c,v),0)+1
        else:bad.add((b,c,v))
print('clipped in a known text',len(bad))
rep={}
def african(l):
    F=json.load(open(f'langs/{l}.fill.json'));t=F['t'];fs={tuple(x) for x in F['fill']};r=st.median(len(t[b][c][i])/len(x) for b in B for c,V in enumerate(KJ[b]) for i,x in enumerate(V) if t[b][c][i] and len(x)>40 and (b,c+1,i+1) not in fs);n=[]
    for k in fs:
        b,c,v=k;x=t[b][c-1][v-1];e=KJ[b][c-1][v-1]
        if not x:continue
        if k in bad or (len(x)/len(e)<.72*r and good.get(k,0)<2) or (re.search(r'[,;:\w]$',x) and re.search(r'[.!?]$',e)) or re.search(r'\w\d+[:.]\d+',x):t[b][c-1][v-1]='¶'+e;n.append(k)
    rep[l]=sorted(n,key=lambda k:(B.index(k[0]),k[1:]));return t
def spanish():
    c=[]
    D={};b=ch=v=None;s=open(Q.S+'ob/spa-rv1909.usfx.xml',encoding='utf8').read();s=re.sub(r'<(f|x)\b.*?</\1>','',s,flags=re.S)
    for m in re.finditer(r'<book id="(\w+)"|<c id="(\d+)"|<v id="(\d+)[^"]*"[^>]*>|<ve\s*/>|([^<]+)|<[^>]*>',s):
        if m[1]:b=m[1].lower();v=None
        elif m[2]:ch=int(m[2]);v=None
        elif m[3]:v=int(m[3])
        elif m[0].startswith('<ve'):v=None
        elif m[4] and v and b in B:D.setdefault((b,ch),{});D[b,ch][v]=D[b,ch].get(v,'')+m[4]
    c.append(('usfx',Q.shape(D)))
    for n,o in c:
        print('es',n,'empty',[(b,c+1,i+1) for b in B for c,V in enumerate(KJ[b]) for i in range(len(V)) if i>=len(o[b][c]) or not o[b][c][i]],'extra',[(b,c+1,len(r),len(KJ[b][c])) for b in B for c,r in enumerate(o[b]) if len(r)>len(KJ[b][c])],'drift',A.drift(o))
    return c
if __name__=='__main__':
    C=spanish()
    src={'es':C[0][1]}
    for l in 'yo tw ee sw lg sn ny ki luo om hi'.split():src[l]=african(l)
    src['ln']={b:[[Q.cl(x) for x in r] for r in A.conv('lin-lin')[b]] for b in B}
    for l in 'fr it ru pt tl ar de vi'.split():src[l]=json.load(open(f'langs/{l}.json'))
    e=src['es']
    for b,c in(('num',13),('num',30),('1sa',24),('hos',12),('jon',2)):
        w=e[b][c-1];q=e[b][c-2];n=len(KJ[b][c-2]);q+=['']*(n-len(q));assert not q[n-1],(b,c);q[n-1]=w[0];e[b][c-1]=w[1:]
    j=e['job'];a,h,f=j[37],j[38],j[39];a+=['']*(41-len(a));a[38:41]=h[:3];e['job'][38]=h[3:30];e['job'][39]=['']*5+f[:19]
    p=A.conv('por-porbr2018')['psa'][45][2];print('pt 46:3',p[:80]);src['pt']['psa'][45][2]=Q.cl(p)
    PK={}
    for i in range(10):
        for b in json.load(open(f'pub/text/kj{i}.json')):PK[b]=i
    for l,o in src.items():
        for b in B:o[b]=[[tidy(x) if x[:1]!='¶' else x for x in(re.sub(r'\s*\([^()]*\d+:\d+[^()]*\)','',y) if l=='hi' else y.replace('--',' — ') if l=='ru' else y for y in r)] for r in o[b]]
        em=[(b,c+1,i+1) for b in B for c,V in enumerate(KJ[b]) for i in range(len(V)) if i>=len(o[b][c]) or not o[b][c][i]];z=0
        for i in range(10):
            s=json.dumps({b:o[b] for b in B if PK[b]==i},ensure_ascii=False,separators=(',',':'));open(f'pub/text/{l}{i}.json','w').write(s);z+=len(gzip.compress(s.encode(),9))
        for b in B:json.dump(o[b],open(f'site/text/{b}-{l}.json','w'),ensure_ascii=False)
        print(l,'%.2f MB'%(z/1e6),'KJV shown',len(rep.get(l,[])),'empty',len(em),em[:20],'drift',len(A.drift(o)),'|',o['gen'][0][0][:70],'|',o['exo'][7][28][:50],'|',o['psa'][22][0][:60])
    json.dump(rep,open('langs/kjv_shown.json','w'))
