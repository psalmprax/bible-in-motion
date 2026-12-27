import re,json,subprocess
N={'gen.7.11':[18],'gen.7.16':[18],'gen.7.17':[13],'gen.8.9':[12],'gen.8.10':[7],'exo.3.2':[6,21],'exo.3.4':[11,26],'exo.3.6':[23],'jos.6.13':[18],'jos.6.15':[19],'jos.6.16':[16],'jos.6.20':[33,39],'dan.3.19':[22],'dan.3.21':[17],'dan.3.22':[12],'dan.3.25':[10,22],'dan.3.26':[32],'dan.6.16':[8,16],'dan.6.22':[3],'jon.1.4':[20],'jon.1.5':[12],'jon.1.15':[12],'jon.1.17':[12],'jon.2.10':[7],'luk.2.7':[13],'luk.2.9':[10],'luk.2.15':[15],'luk.2.16':[5],'mrk.4.37':[8],'mrk.4.38':[14],'mrk.4.39':[7,15],'mat.14.25':[8],'mat.14.29':[4],'mat.14.30':[10],'mat.14.31':[10],'luk.23.34':[13],'luk.23.35':[5],'luk.23.45':[5],'luk.23.46':[19]}
s=open('al/cue.py').read();s=re.sub(r"^EN=\{.*?\}$","EN="+repr(N),s,count=1,flags=re.M).replace("if l in('ig','ha')","if 0")
s=s.replace("'al/'+('test' if LS[0]=='ig' else 'cues')+'.json'","'al/cues2.json'");open('al/cue2.py','w').write(s)
import os
P=json.load(open('books.json')) if os.path.exists('books.json') else None
# the per-book texts must be the ones now in the app
L=[l for l in json.load(open('pub/text/langs.json')) if l!='en']
for l in L:
    for i in range(10):
        for b,t in json.load(open(f'pub/text/{l}{i}.json')).items():json.dump(t,open(f'site/text/{b}-{l}.json','w'),ensure_ascii=False)
subprocess.run(['python3','al/cue2.py']+L,check=True)
R=json.load(open('al/cues2.json'));a=open('acts.js').read();i=a.index('const CUES=')
KJ={}
for j in range(10):KJ.update(json.load(open(f'pub/text/kj{j}.json')))
out=[];bad=0
for k in N:
    d={'en':N[k]}
    for l in L:
        if k in R[l]:
            c=R[l][k]
            if len(c)==len(N[k]) and all(x<y for x,y in zip(c,c[1:])) and c[0]>0:d[l]=c
            else:bad+=1
    out.append("'"+k+"':{"+','.join(f'{l}:{json.dumps(c,separators=(",",":"))}' for l,c in d.items())+'}')
j=a.index('};',i);a=a[:j]+',\n '+',\n '.join(out)+a[j:]
open('acts.js','w').write(a);print('added',len(out),'skipped',bad)
for l in('yo','fr'):
    for k in('dan.3.25','mrk.4.39','jos.6.20'):
        b,c,v=k.split('.');W=[x for i in range(10) for x in [json.load(open(f'pub/text/{l}{i}.json')).get(b)] if x][0][int(c)-1][int(v)-1].split(' ');print(l,k,[' '.join(W[q:q+4]) for q in R[l][k]])
