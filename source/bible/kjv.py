import json,re
B=json.load(open('/home/claude/bible/books.json'));K='/home/claude/kjv/'
R=json.load(open(K+'c/package/json/verses-1769.json'));names={re.sub(r' \d+:\d+$','',k) for k in R};print('extra names',names-{b[1] for b in B})
al={'Song of Songs':"Solomon's Song"}
nm=lambda t:re.sub(r'[^a-z]','',t.lower());out={};diff=[];cnt=[];ver=[]
def cl(t):
    t=re.sub(r'<<.*?>>','',t);t=t.replace('#','').replace('¶','');t=re.sub(r'[\[\]]','',t);return re.sub(r'\s+',' ',t).strip()
for id,name,n in B:
    f=al.get(name,name);O=[]
    for c in range(1,n+1):
        v=1;L=[]
        while f'{f} {c}:{v}' in R:L.append(cl(R[f'{f} {c}:{v}']));v+=1
        O.append(L)
    out[id]=O;a=json.load(open(K+'a/'+{'SongofSongs':'SongofSolomon'}.get(name.replace(' ',''),name.replace(' ',''))+'.json'));A=[[x['text'] for x in c['verses']] for c in a['chapters']];W=json.load(open(f'/home/claude/bible/site/text/{id}-en.json'))
    for c in range(n):
        if len(A[c])!=len(O[c]):cnt.append((id,c+1,len(O[c]),len(A[c])))
        if len(W[c])!=len(O[c]):ver.append((id,c+1,len(O[c]),len(W[c])))
        for v,(p,q) in enumerate(zip(O[c],A[c])):
            if nm(p)!=nm(q):diff.append((id,c+1,v+1,p,q))
T=[t for a in out.values() for c in a for t in c]
print(len(T),'verses, source',len(R),'empty',sum(not t for t in T),'odd',set(re.sub(r"[A-Za-z0-9 ,.;:?!'()\-]",'',''.join(T))));print('count diffs',cnt,'vs WEB',ver,'word diffs',len(diff))
import difflib
from collections import Counter
C=Counter()
for d in diff:
    p,q=[re.findall(r"[A-Za-z']+",x) for x in d[3:]]
    for t,i,j,k,l in difflib.SequenceMatcher(None,p,q,False).get_opcodes():
        if t!='equal':C[(' '.join(p[i:j]),' '.join(q[k:l]))]+=1
print(C.most_common(60))
json.dump(out,open('kjv.json','w'),ensure_ascii=False)
for r in(('amo',4,4),('psa',23,1),('jhn',3,16),('rev',22,21),('psa',119,9),('rom',16,25),('3jn',1,14)):print(r,out[r[0]][r[1]-1][r[2]-1])
