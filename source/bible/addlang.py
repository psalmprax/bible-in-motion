# eBible corpus (one verse per line, Hebrew numbering) -> English numbering, app shape
import json,re,sys,os,statistics as S
R='/home/claude/src/ebible/'
LG={'yo':'yor-yor','tw':'twi-twiasante','ee':'ewe-ewe','sw':'swh-swhonen','ln':'lin-lin','lg':'lug-lug','sn':'sna-sna','ny':'nya-nya','ki':'kik-kik','luo':'luo-luo','om':'gaz-gaz','fr':'fra-fraLSG','es':'spa-spaRV1909','pt':'por-porbr2018','de':'deu-deu1912','it':'ita-ita1927','ru':'rus-russyn','vi':'vie-vie1934','tl':'tgl-tglulb','hi':'hin-hincv','ar':'arb-arb_vd'}
REF=[l.strip() for l in open(R+'metadata/vref.txt')];B=[b[0] for b in json.load(open('books.json'))]
KJ={b:json.load(open(f'site/text/{b}-kj.json')) if os.path.exists(f'site/text/{b}-kj.json') else None for b in B}
if not KJ['gen']:
    KJ={}
    for i in range(10):KJ.update(json.load(open(f'pub/text/kj{i}.json')))
M={}
def ex(s):
    b,r=s.split(' ');c,v=r.split(':');a,_,z=v.partition('-');return[(b,int(c),x) for x in range(int(a),int(z or a)+1)]
for l in open(R+'metadata/eng.vrs'):
    l=l.strip()
    l=re.sub(r'(?<=\d)[ab]\b','',l.lstrip('&'))
    if l.startswith('#') or '=' not in l or l[:3].lower() not in B:continue
    a,b=[ex(x.strip()) for x in l.split('=')]
    for x,y in zip(a,b):M.setdefault(x,[]).append(y)
HEB={'lin-lin','arb-arb_vd'}
def conv(name,mp=None):
    mp=name in HEB if mp is None else mp
    D={}
    for r,t in zip(REF,open(R+f'corpus/{name}.txt',encoding='utf8').read().split('\n')):
        b,x=r.split(' ');c,v=x.split(':');D[b,int(c),int(v)]='' if t.strip()=='<range>' else re.sub(r'\s+',' ',t.replace('\u200b','').replace('\ufeff','')).strip()
    out={}
    for b in B:
        U=b.upper();out[b]=[]
        for ci,V in enumerate(KJ[b]):
            row=[]
            for vi in range(1,len(V)+1):
                k=(U,ci+1,vi);row.append(' '.join(x for x in(D.get(y,'') for y in (M.get(k,[k]) if mp else [k])) if x))
            out[b].append(row)
    return out
def drift(o):
    bad=[]
    for b in B:
        for ci,(W,V) in enumerate(zip(o[b],KJ[b])):
            n=len(V)
            if n<8:continue
            a=[len(x) for x in V]
            def cor(s):
                p=[(a[i],len(W[i+s])) for i in range(n) if 0<=i+s<len(W) and W[i+s]]
                if len(p)<6 or len({x[0] for x in p})<3 or len({x[1] for x in p})<3:return -1
                return S.correlation(*zip(*p))
            c0=cor(0);m,s=max((cor(s),s) for s in(-2,-1,1,2))
            if m>c0+.12:bad.append((b,ci+1,s,round(c0,2),round(m,2)))
    return bad
if __name__=='__main__':
    for l,n in [('ig','ibo-ibo'),('ha','hau-hausa')]:
        o=conv(n);s=d=0
        for b in B:
            X=json.load(open(f'site/text/{b}-{l}.json'))
            for c,(p,q) in enumerate(zip(o[b],X)):
                for i in range(max(len(p),len(q))):
                    x=p[i] if i<len(p) else '';y=q[i] if i<len(q) else ''
                    f=lambda z:re.sub(r'\W','',z)
                    if f(x)==f(y):s+=1
                    else:
                        d+=1
                        if d<6:print(l,b,c+1,i+1,x[:70],'|',y[:70])
        print('check',l,'same',s,'different',d)
    os.makedirs('langs',exist_ok=True)
    for l,n in LG.items():
        o=conv(n);json.dump(o,open(f'langs/{l}.json','w'),ensure_ascii=False);miss=[(b,c+1,i+1) for b in B for c,r in enumerate(o[b]) for i,x in enumerate(r) if not x];bd=drift(o)
        print(l,'missing',len(miss),miss[:12],'| drift',len(bd),bd[:40])
