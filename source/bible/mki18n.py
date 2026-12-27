# per-language menus, book names, story and chapter titles -> pub/i18n/<lang>.json
import json,re,os,glob,sys
sys.path.insert(0,'.')
import addlang as A,addlang2 as Q,addlang3 as T
B=A.B;U=[l.rstrip('\n').split('|') for l in open('tr/ui.txt')];K=U[0][1:];UI={r[0]:dict(zip(K,r[1:])) for r in U[1:]}
for r in U:assert len(r)<=len(U[0]),(r[0],len(r),len(U[0]))
BN={r[0]:r[1:] for r in(l.strip().split('|') for l in open('tr/books.txt'))}
for l,v in BN.items():assert len(v)==66,(l,len(v))
W={'ig':('ig-biuo','ibo-ibo'),'ha':('ha-bsrk','hau-hausa'),**Q.W}
S=json.loads(os.popen("node -e \"global.CHAPTERS=require('./chapters.js');const{ALL}=require('./direct.js');console.log(JSON.stringify(ALL.map(x=>[x.b,x.c,x.v,x.C,x.V])))\"").read())
def native(l):
    P=Q.S+'wl/bibles/'+W[l][0]+'/books/';F=Q.wl(W[l][0]);keep=T.Q.shape;m={}
    T.Q.shape=lambda D:m.update({(id(v)):b for (b,c),v in D.items() if c==1})
    T.match(F,{b:[[Q.cl(x) for x in r] for r in A.conv(W[l][1])[b]] for b in B});T.Q.shape=keep
    n={}
    for d,C in F.items():n[m[id(C[1])]]=json.load(open(P+d+'/chapters/1.json'))['data'][0]['book']
    return [n[b] for b in B]
def heads(l):
    D={'ig':'Igbo','ha':'Hausa'}[l];H={}
    for f in glob.glob(f'/home/claude/dl/{D}/**/usfm/*',recursive=True):
        b=os.path.basename(f)[2:5].lower();b={'1jn':'1jn'}.get(b,b)
        if b not in B:continue
        c=v=0;H[b]={};h=None
        for ln in open(f,encoding='utf8'):
            m=re.match(r'\\c\s+(\d+)',ln)
            if m:c=int(m[1]);v=0
            m=re.match(r'\\s\d?\s+(.+)',ln)
            if m:h=re.sub(r'\\\S+','',re.sub(r'\\f .*?\\f\*','',m[1])).strip()
            for x in re.findall(r'\\v\s+(\d+)',ln):
                v=int(x)
                if h:H[b][c,v]=h;h=None
    return H
def cut(t):   # the opening words of a passage, ended at a natural break
    t=re.sub(r'^\s*[“"«‘]+','',t);w=t.split(' ')
    for i in range(3,min(9,len(w))):
        if re.search(r'[,;:.!?،؛।]$',w[i]):return re.sub(r'[,;:.،؛।]+$','',' '.join(w[:i+1]))
    s=' '.join(w[:7]);return re.sub(r'[,;:.،؛।]+$','',s)+('…' if len(w)>7 else '')
os.makedirs('pub/i18n',exist_ok=True);os.makedirs('site/i18n',exist_ok=True)
for l in UI:
    if l=='en':continue
    n=BN.get(l) or native(l);o={'ui':{k:v for k,v in UI[l].items() if v},'books':dict(zip(B,n))}
    if l=='de':o['books']['1ch']='1. Chronik'
    f=f'tr/{l}.txt'
    X={}
    g=lambda b:X.setdefault(b,json.load(open(f'site/text/{b}-{l}.json')))
    first=lambda b,c,v:next((x for x in g(b)[c-1][v-1:] if x and x[0]!='¶'),'')
    if os.path.exists(f):t,gr=[x.strip().split('|') for x in open(f)];o['groups']=gr
    elif l in('ig','ha'):
        H=heads(l);t=[]
        for b,c,v,C,V in S:
            q=[k for k in H.get(b,{}) if k<=(c,v) and k[0]>=c-1];k=max(q) if q and (c,v)!=(1,1) else (c,v)
            t.append(H.get(b,{}).get(k) if (k==(c,v) or k[0]==c) and H.get(b,{}).get(k) else cut(first(b,c,v)))
        o['chap']={b:[next((h for k,h in sorted(H.get(b,{}).items()) if k[0]==c),'') or cut(first(b,c,1)) for c in range(1,len(g(b))+1)] for b in B}
        print(l,'headings',sum(len(x) for x in H.values()))
    else:t=[cut(first(b,c,v)) for b,c,v,C,V in S]
    assert len(t)==191;o['titles']=t
    if 'chap' not in o:o['chap']={b:[cut(first(b,c,1)) for c in range(1,len(g(b))+1)] for b in B}
    for d in('pub','site'):json.dump(o,open(f'{d}/i18n/{l}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(l,len(o['ui']),n[0],n[18],n[42],n[65],'|',t[0],'|',t[50],'|',t[155],'|',o['chap']['psa'][22],'|',os.path.getsize(f'pub/i18n/{l}.json')//1024,'KB')
