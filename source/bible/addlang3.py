import json,re,os,statistics as st
import addlang as A, addlang2 as Q
B=A.B;KJ=A.KJ;nz=lambda s:re.sub(r'\W','',s)
def match(F,ref):
    ix={}
    for b in B:
        for C in ref[b]:
            for t in C:
                if len(nz(t))>20:ix.setdefault(nz(t)[:22],b)
    sc=[]
    for d,C in F.items():
        k={}
        for v in C.values():
            for t in v.values():
                q=ix.get(nz(Q.cl(t))[:22])
                if q:k[q]=k.get(q,0)+1
        n=sum(len(v) for v in C.values());sc+=[(c/n,q,d) for q,c in k.items()]
    o={};used=set()
    for s,q,d in sorted(sc,reverse=True):
        if q in o or d in used:continue
        o[q]=F[d];used.add(d)
    # what is left is told apart by its number of chapters and verses
    for d,C in F.items():
        if d in used:continue
        c=[b for b in B if b not in o and len(KJ[b])==len(C)];c.sort(key=lambda b:abs(sum(map(len,KJ[b]))-sum(len(v) for v in C.values())));print('   by shape',d,c[:2]);o[c[0]]=C
    assert len(o)==66
    return Q.shape({(b,c):v for b in o for c,v in o[b].items()})
if __name__=='__main__':
    truth={l:{b:json.load(open(f'site/text/{b}-{l}.json')) for b in B} for l in('ig','ha')}
    W={'ig':('ig-biuo','ibo-ibo'),'ha':('ha-bsrk','hau-hausa'),**Q.W}
    for l in W:
        if l in('de','vi'):continue
        eb=W[l][1];ref=A.conv(eb);ref={b:[[Q.cl(x) for x in r] for r in ref[b]] for b in B};w=match(Q.wl(W[l][0]),ref)
        r=[len(ref[b][c][i])/len(x) for b in B for c,V in enumerate(KJ[b]) for i,x in enumerate(V) if ref[b][c][i] and len(x)>40];m=st.median(r);lo=sorted(r)[len(r)//200]
        fill=[];sus=[];none=[];ok=n=0
        for b in B:
            for c,V in enumerate(KJ[b]):
                for i,x in enumerate(V):
                    if ref[b][c][i]:continue
                    t=w[b][c][i] if i<len(w[b][c]) else ''
                    if not t:none.append((b,c+1,i+1));continue
                    fill.append((b,c+1,i+1));ref[b][c][i]=t
                    if len(t)/len(x)<.72*m:sus.append((b,c+1,i+1,round(len(t)/len(x)/m,2)))
                    if l in truth:
                        y=truth[l][b][c][i] if i<len(truth[l][b][c]) else '';n+=1;ok+=nz(y)==nz(t)
                        if nz(y)!=nz(t):print('   truth',b,c+1,i+1,t[:60],'|',y[:110])
        json.dump({'t':ref,'fill':fill},open(f'langs/{l}.fill.json','w'),ensure_ascii=False)
        print(l,'filled',len(fill),'still empty',none,'suspect',len(sus),sus,'truth',ok,'/',n)
