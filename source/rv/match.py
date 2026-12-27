"""match.py: verse -> existing acted scene. Checks each reference, never touches a verse already directed by hand. Writes acts3.js"""
import json,re,collections
K=json.load(open('/home/claude/bible/kjv.json'))
T='''
gen.2:4-5 x
gen.3:8-12,21 garden evening adameve
gen.6:13-22 field day noahark
gen.7:1-5 field day noahark
gen.9:8-11,17 mount dawn noahrainbow
gen.12:18-19 palace day pharno
gen.27:18-27 room evening askfather
gen.29:13 road evening runembrace
gen.29:14-15,18-19,21,25-27 camp evening askfather
gen.30:25-34 field day askfather
gen.31:26-32,36-44 camp day askfather
gen.33:4 road day runembrace
gen.41:1,4-5,7-8,14-15,17,24 palace night pharno
gen.41:16,25,28-30,33-36,41-44,46,49,55-56 palace day josegypt
gen.42:1-3,5,10-11,13,21-22,28 desert day brothers
gen.42:6-9,12,14-20,23 palace day josegypt
gen.43:3-14 camp evening askfather
gen.43:15,18-22,26,28 palace day brothers
gen.43:16,27,29,31 palace day josegypt
gen.44:7-9,13-14,16 city day brothers
gen.44:4,15,17 palace day josegypt
gen.48:10-11 room evening abembrace
gen.50:15,18 room evening brothers
gen.50:19-21 palace evening josegypt
exo.1:8-10,15-16,22 palace evening pharno
exo.12:8,11,14,26-27 room night homefeast
exo.13:8,14 room evening isaacask
exo.17:15 camp evening elijahpray
exo.24:4 mount dawn elijahpray
deu.4:1,9-10 camp day elijahcall
deu.5:1 camp day elijahcall
deu.6:4-6 camp day elijahcall
deu.6:7,20-21 room evening isaacask
deu.9:1 camp day elijahcall
deu.11:19 room evening isaacask
deu.11:26-28 mount day elijahcall
deu.27:5-7 mount day elijahpray
deu.27:9-10 camp day elijahcall
deu.30:11,15-16,19-20 camp evening elijahcall
deu.31:1-3 camp evening elijahcall
deu.32:1-4,46-47 camp evening elijahcall
deu.32:7 camp evening isaacask
jos.4:6-7,21-24 camp day isaacask
jos.8:30-31 mount day elijahpray
jos.23:2-6,14 city day elijahcall
jos.24:2,14-15,19-20,23 city day elijahcall
jdg.6:24 field evening elijahpray
jdg.21:4 camp dawn elijahpray
1sa.3:4-6,8-9,15-18 temple night isaacask
1sa.7:3,5 city day elijahcall
1sa.8:10-18 city day elijahcall
1sa.10:24-25 city day elijahcall
1sa.12:1-7,13-17,20-24 city day elijahcall
1sa.13:11,13-14 camp day elijahcall
1sa.14:35 field evening elijahpray
1sa.15:14,16-19,22-23,26,28-29 camp day elijahcall
1sa.17:4-7,16,23,44 field day goliathcry
1sa.18:8 palace evening kingrage
1sa.20:30-31 palace evening kingrage
1sa.22:7-8,13,16 palace evening kingrage
2sa.24:25 mount evening elijahpray
1ki.13:4 temple day kingrage
1ki.18:15 desert day elijahcall
1ki.19:10,14 mount evening elijahcall
2ki.1:10,12,16 mount day elijahcall
1ch.21:26 mount evening elijahpray
2ch.16:10 palace evening kingrage
2ch.26:19 temple day kingrage
ezr.3:2-3 city dawn elijahpray
neh.8:10,12 city day homefeast
est.1:5,7-9 palace evening banquet
est.1:13,15 palace evening kingrage
est.2:18 palace evening banquet
est.4:4-5,8,10-11 palace day estherface
est.5:5 palace evening banquet
est.6:1,3,6,10 palace night kingrage
est.8:7-8 palace day kingrage
est.9:12-13 palace day estherface
job.1:4,13 room evening homefeast
job.2:8,13 desert evening sonlow
job.3:1-3,11,20,25-26 desert night sonlow
job.7:3-7,11,16,20-21 desert night caincry
job.10:1-3,18 desert evening caincry
job.19:6-7,13-14,21 desert evening caincry
job.30:16-20,27-28 desert evening sonlow
job.42:3,5-6 desert dawn sonsay
psa.13:1-3 desert night caincry
psa.22:1-2 desert evening caincry
psa.31:9-10 desert evening sonlow
psa.32:3-5 room night sonsay
psa.34:11 room evening isaacask
psa.38:3-4,6,8 desert evening sonlow
psa.38:17-18 desert evening sonsay
psa.42:3,5,11 desert evening sonlow
psa.51:1-4,7,10-11,17 room night sonsay
psa.69:1-3 desert night caincry
psa.77:1-3 desert night caincry
psa.78:3-6 room evening isaacask
psa.88:1-3,9 desert night caincry
psa.102:1-2 desert night caincry
psa.102:3-7 desert night sonlow
psa.105:17 desert evening stript
psa.105:21-22 palace day josegypt
psa.105:23 palace day joembrace
psa.128:2-3 room evening homefeast
psa.130:1-2 desert night caincry
psa.142:1-2,5 desert night caincry
psa.143:4 desert night sonlow
pro.1:8,10,15 room evening isaacask
pro.2:1-2 room evening isaacask
pro.3:1,11-12,21 room day isaacask
pro.4:1-5,10-11,20-21 room evening isaacask
pro.5:1-2,7 room evening isaacask
pro.6:1,20 room day isaacask
pro.7:1-3,24 room evening isaacask
pro.10:1 room day isaacask
pro.13:1,24 room day isaacask
pro.15:15,17 room evening homefeast
pro.19:20,27 room day isaacask
pro.22:6 room day isaacask
pro.23:15,19,22,26 room evening isaacask
pro.24:13,21 room day isaacask
pro.27:11 room day isaacask
ecc.3:13 room evening homefeast
ecc.9:7 room evening homefeast
isa.7:14 village night manger
isa.9:6 village night manger
isa.25:6 mount evening homefeast
isa.54:9 mount dawn noahrainbow
isa.59:1-2 city day elijahcall
dan.2:1-3 palace night belfear
dan.2:5,12 palace day kingrage
dan.2:26-28,30-31,36-39,44-45,47 palace day danread
dan.3:13-14,19 palace day kingrage
dan.4:5 palace night belfear
dan.4:8-9,18,20-23 palace day danread
hab.1:2-3 city evening caincry
jon.4:1-4,9-11 desert day gourd
mal.4:5-6 mount evening elijahcall
mat.1:5 village day boazruth
mat.1:23,25 village night manger
mat.2:3 palace night belfear
mat.8:5-8 road day isiti
mat.8:19-20 road day isiti
mat.8:25-27 field evening stormcalm
mat.14:9 palace evening kingrage
mat.16:15-17 road day isiti
mat.19:4-6 garden day adameve
mat.19:16-21 road day isiti
mat.21:28-30 village day askfather
mat.22:7 palace evening kingrage
mat.22:35-39 temple day isiti
mat.24:37-38 field day noahark
mat.27:11 palace day isiti
mat.28:17 x
mrk.4:40-41 field dawn stormcalm
mrk.6:48-51 field night walkwater
mrk.10:6-8 garden day adameve
mrk.10:17-21 road day isiti
mrk.12:28-31,34 temple day isiti
mrk.15:2 palace day isiti
luk.1:40-45,56 room day ruthvow
luk.5:29 room evening homefeast
luk.7:40-43 room evening isiti
luk.8:24-25 field evening stormcalm
luk.9:57-62 road day isiti
luk.10:25-29,36-37 road day isiti
luk.12:13-14 village day isiti
luk.12:19 room evening homefeast
luk.14:16 room evening homefeast
luk.17:26-27 field day noahark
luk.18:18-22 road day isiti
luk.19:8-10 road day zacch
luk.23:3 palace day isiti
luk.24:4-6 garden dawn emptytomb
jhn.1:47-50 garden day isiti
jhn.3:2-5,7-8,10-16 room night isiti
jhn.4:47-50 road day isiti
jhn.6:19-21 field night walkwater
jhn.13:31,33-35 room night supper
jhn.13:36-38 room night isiti
jhn.14:1-4,10-13,15-18,21,25-28 room night supper
jhn.14:5-9,22-23 room night isiti
jhn.15:1,4-5,9,11-13,17 room night supper
jhn.16:1,5-7,16-20,31-33 room night supper
jhn.18:33-37 palace day isiti
jhn.20:17-18 garden dawn emptytomb
jhn.20:27-29 room evening isiti
jhn.21:15-19 field dawn isiti
act.2:46 room evening homefeast
act.4:24,29-30 room evening upperroom
act.5:3-4,8-9 room day peterspeaks
act.7:9 desert evening stript
act.7:10 palace day josegypt
act.7:12 desert day brothers
act.7:13-14 palace evening joembrace
act.8:20-23 city day peterspeaks
act.11:4-5,12,15-17 room day peterspeaks
act.12:5,12 room night upperroom
act.12:19 palace evening kingrage
act.15:7-11 room day peterspeaks
rom.5:12,14 garden evening adam
rom.11:2-3 mount evening elijahcall
1co.10:16 room night breadbreak
1co.15:22,45 garden dawn adam
gal.4:4 village night manger
eph.5:31 garden day adameve
eph.6:4 room evening isaacask
1ti.2:13 garden dawn adameve
heb.11:4 meadow dawn abelgift
heb.11:7 field day noahark
heb.11:17-19 mount evening abraise
heb.11:27 palace evening letgo
heb.11:33 pit night liondens
heb.12:5-7 room evening isaacask
jas.2:21 mount evening abraise
jas.5:17-18 mount evening elijahpray
1pe.3:20 field day noahark
2pe.2:5 field day noahark
1jn.3:12 field evening cainstrike
jud.1:11 field evening cainface
'''
M=collections.OrderedDict()
def add(b,c,v,p,t,s):
    k=(b,c,v)
    if k not in M:M[k]=(p,t,s)
for l in T.strip().splitlines():
    r,*a=l.split()
    if len(a)<3:continue
    k,vs=r.split(':');b,c=k.split('.');c=int(c)
    for q in vs.split(','):
        x,*y=map(int,q.split('-'))
        for v in range(x,(y or[x])[0]+1):K[b][c-1][v-1];add(b,c,v,*a)
hand=len(M)
def scan(bs,rx,p,t,s,cap,no=None):
    for b in bs.split():
        for c,ch in enumerate(K[b],1):
            n=0
            for v,x in enumerate(ch,1):
                if n<cap and re.search(rx,x,re.I) and not(no and re.search(no,x,re.I)):add(b,c,v,p,t,s);n+=1
AM=r'\b(were|was) (all |sore |greatly |exceedingly )*(astonished|amazed)|they marvelled|people (marvelled|wondered)|all (men )?(did )?(marvel|wonder)|wondered,? every'
scan('mat mrk luk jhn act',AM,'village','day','amazed',3,r'disciples|soldiers|Pilate|I marvelled|he was')
scan('exo lev num deu jos jdg 1sa 2sa 1ki 2ki 1ch 2ch neh rev ezr',r'(they|people|elders|congregation|children of Israel|Israel|angels)\b[^.:;]{0,60}\b(fell (down )?(up)?on their faces|bowed (down )?their heads,? and worshipped|bowed themselves with their faces|fell (down )?before the (throne|Lamb)|fell down and worshipped)','city','day','falldown',2)
scan('isa jer ezk hos jol amo mic zec mal hag zep nam oba',r'^(therefore |wherefore |but |and |yet |now |o )*(hear|hearken)\b.*(LORD|word|ye|O )|^(therefore |wherefore |for |and |but |yet |behold, )*thus (saith|hath) the lord|^the word (of the LORD )?that|Hear ye the word|^Cry aloud|^(turn|return|seek|wash|come now)\b.*(ye|you)','city','day','elijahcall',4,r'Zedekiah|unto me|the king said|king of Assyria|shewed')
for r in 'luk.2:48 mrk.16:8 jhn.7:21 mrk.10:26 mrk.10:32 act.12:16 luk.8:56 mat.22:22 isa.21:6 isa.31:6'.split():
    b,q=r.split('.');c,v=map(int,q.split(':'));M.pop((b,c,v),None)
for k,(p,t,z) in list(M.items()):
    if z=='falldown':M[k]=({'exo':'camp','lev':'camp','num':'camp','deu':'camp','rev':'temple','1ki':'mount','2ch':'temple'}.get(k[0],p),t,z)
rep=collections.OrderedDict()
for(b,c,v),a in sorted(M.items(),key=lambda i:(list(K).index(i[0][0]),i[0][1],i[0][2])):rep.setdefault((b,c),[]).append((v,*a))
json.dump([[b,c,x] for(b,c),x in rep.items()],open('match.json','w'))
Z=json.load(open('app/hd.json'));bad={a[2] for a in M.values()}-set(Z);assert not bad,bad
print('verses',len(M),'by hand',hand,'chapters',len(rep))
open('/tmp/review.txt','w').write('\n'.join(f'{b}.{c}:{v} [{s} {p} {t}] {K[b][c-1][v-1][:150]}' for(b,c),x in rep.items() for v,p,t,s in x))

g=collections.OrderedDict()
for(b,c),x in rep.items():
    for v,p,t,z in x:
        L=g.setdefault((b,c),[])
        if L and L[-1][1]==v-1 and L[-1][2:]==[p,t,z]:L[-1][1]=v
        else:L.append([v,v,p,t,z])
o=["/* verses matched to scenes that already exist: chapter, then [from, to, place, hour, scene]. Made by match.py, used at the end of acts2.js; a verse directed by hand always wins. */","const M3={"]
o+=[f"'{b}.{c}':"+json.dumps(x,separators=(',',':'))+',' for(b,c),x in g.items()]
open('acts3.js','w').write('\n'.join(o)+'\n};\n')
