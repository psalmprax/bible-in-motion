import json,re,glob,os,sys
import xml.etree.ElementTree as ET
import addlang as A
S='/home/claude/src/';B=A.B;KJ=A.KJ
CP={chr(i):bytes([i]).decode('cp1252','ignore') for i in range(0x80,0xa0)}
def cl(t):
    t=''.join(CP.get(c,c) for c in t).replace('\u200b','').replace('\ufeff','').replace('^^','').replace('\u2060','')
    return re.sub(r'\s+',' ',t).strip()
def shape(D):
    o={}
    for b in B:
        o[b]=[]
        for ci,V in enumerate(KJ[b]):
            d=D.get((b,ci+1),{});n=max([len(V)]+list(d));o[b].append([cl(d.get(i,'')) for i in range(1,n+1)])
            while o[b][-1] and not o[b][-1][-1]:o[b][-1].pop()
    return o
def wl(i):
    P=S+'wl/bibles/'+i+'/books/';F={}
    # book folders carry local names: recognise each by its chapter and verse counts and by its place in ibo order
    for d in os.listdir(P):
        C={}
        for f in glob.glob(P+glob.escape(d)+'/chapters/*.json'):
            c=int(os.path.basename(f)[:-5]);v={}
            for x in json.load(open(f))['data']:
                m=re.match(r'\d+',str(x['verse']));n=int(m[0]);v[n]=(v.get(n,'')+' '+x['text']) if n in v and x['text'] not in v[n] else x['text']
            C[c]=v
        F[d]=C
    return F
OS='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
def osis(f,strip):
    D={}
    for x in ET.parse(S+f).getroot().iter():
        if x.tag.endswith('verse') and x.get('osisID'):
            b,c,v=x.get('osisID').split('.')
            if b in OS:D.setdefault((B[OS.index(b)],int(c)),{})[int(v)]=re.sub(strip,'',''.join(x.itertext()))
    return shape(D)
def sm(n):
    d=json.load(open(S+f'sm/formats/json/{n}.json'));assert len(d['books'])==66
    return shape({(B[i],c['chapter']):{v['verse']:v['text'] for v in c['verses']} for i,b in enumerate(d['books']) for c in b['chapters']})
def match(F,eb):
    """name each local folder by comparing its text with the same Bible in the eBible list"""
    ref=A.conv(eb,False) if eb not in A.HEB else A.conv(eb,True);nz=lambda s:re.sub(r'\W','',s)[:60];ix={}
    for b in B:
        for C in ref[b]:
            for t in C:
                if len(t)>25:ix[nz(t)]=b
    o={}
    for d,C in F.items():
        k={}
        for v in C.values():
            for t in v.values():
                q=ix.get(nz(cl(t)));
                if q:k[q]=k.get(q,0)+1
        r=sorted(k,key=k.get,reverse=True);assert r,('no match',d);assert r[0] not in o,(d,r[0]);o[r[0]]=C
    assert len(o)==66,len(o)
    return shape({(b,c):v for b in o for c,v in o[b].items()}),ref
W={'yo':('yo-oycb','yor-yor'),'tw':('tw-wasna','twi-twiasante'),'ee':('ee-oal','ewe-ewe'),'sw':('swh-onen','swh-swhonen'),'ln':('ln-smnb','lin-lin'),'lg':('lg-olcb','lug-lug'),'sn':('sn-bdrsc','sna-sna'),'ny':('ny-tccl','nya-nya'),'ki':('ki-kgnk','kik-kik'),'luo':('luo-onlt','luo-luo'),'om':('gaz-habh','gaz-gaz'),'de':('de-luther1912','deu-deu1912'),'vi':('vi-vie','vie-vie1934'),'hi':('hi-IN-irvhin','hin-hin2017')}
par=r'\(\d+[:\-]\d+\)\s*'
if __name__=='__main__':
    os.makedirs('langs',exist_ok=True);only=sys.argv[1:]
    for l in list(W)+['fr','it','ru','es','pt','tl','ar']:
        if only and l not in only:continue
        ref=None
        try:
            if l in W:o,ref=match(wl(W[l][0]),W[l][1])
            elif l=='fr':o=osis('gratis-bible_bible/fr/fren.xml',par)
            elif l=='it':o=osis('ob/ita-riveduta.osis.xml',par)
            elif l=='ru':o=osis('gratis-bible_bible/ru/russub.xml',par)
            elif l=='ar':o=A.conv('arb-arb_vd',True)
            else:o=sm({'es':'SpaRV','pt':'PorBLivre','tl':'TagAngBiblia'}[l])
        except AssertionError as e:print(l,'FAIL',e);continue
        miss=[(b,c+1,i+1) for b in B for c,V in enumerate(KJ[b]) for i in range(len(V)) if i>=len(o[b][c]) or not o[b][c][i]]
        extra=[(b,c+1,len(r)) for b in B for c,r in enumerate(o[b]) if len(r)>len(KJ[b][c])]
        ch=[(b,c+1,i+1,re.findall(r'[<>{}\[\]\\|_*#]|&\w+;|\(\d+[:\-]\d+\)|\ufffd|[\x00-\x1f]',x)[:2]) for b in B for c,r in enumerate(o[b]) for i,x in enumerate(r) if re.search(r'[<>{}\[\]\\|_*#]|&\w+;|\(\d+[:\-]\d+\)|\ufffd|[\x00-\x1f]',x)]
        lng=[(b,c+1,i+1,len(x)) for b in B for c,r in enumerate(o[b]) for i,x in enumerate(r) if i<len(KJ[b][c]) and len(x)>5*len(KJ[b][c][i])+200]
        f=lambda z:re.sub(r'\W','',z);df=sum(1 for b in B for c,r in enumerate(ref[b]) for i,x in enumerate(r) if x and i<len(o[b][c]) and f(x)!=f(o[b][c][i])) if ref else '-'
        bd=A.drift(o);json.dump(o,open(f'langs/{l}.json','w'),ensure_ascii=False,separators=(',',':'))
        print(l,'missing',len(miss),miss[:14],'| extra',extra[:6],'| odd marks',len(ch),ch[:4],'| long',lng[:4],'| differs from 2nd source',df,'| drift',bd)
