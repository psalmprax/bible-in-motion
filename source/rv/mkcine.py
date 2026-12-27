"""mkcine.py: places + shots -> app/pl/c_*.webp and app/moments.json"""
import json,os,glob
from PIL import Image
A='/home/claude/rv/app/';P='/home/claude/real/plates/';S=json.load(open('/home/claude/rv/shots.json'));J=json.load(open(A+'moments.json'));J.pop('plates',0);J.pop('hd',0);J.pop('shots',0)
src=open(A+'hd.js').read();H=json.loads(src[src.index('HDS=')+4:].rstrip().rstrip(';'));M={};miss=[]
OK={f[:-5] for f in os.listdir(P) if f.endswith('.json')}
for s in S:
    n=s[3]
    if n not in OK and 'd_'+n not in OK:c_=[x for x in sorted(OK) if x.split('_')[0]==n.split('_')[0]];s[3]=c_[-1] if c_ else 'road_day'
for n in sorted({s[3] for s in S}):
    f=P+n+'.png'
    if not os.path.exists(f[:-3]+'json'):f=P+'d_'+n+'.png';miss.append(n)
    if not os.path.exists(f):continue
    m=json.load(open(f[:-3]+'json'));t=n.split('_')[1];m['lt']='heaven' if 'heaven' in n else 'fire' if n in('room_night','palace_night','temple_night','camp_night','prison_night') else {'dawn':'eve'}.get(t,t)
    if m.get('ld')not in('l','r','b'):m['ld']='l'
    m.pop('flick',0);M[n]=m;d=A+'pl/c_'+n+'.webp'
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(f):(Image.open(f).convert('RGB').point([min(255,int(255*(i/255)**(.72 if t=='night' and n.split('_')[0] in('desert','field','pasture','street','camp','prison') else .66 if n in('desert_eve','camp_eve','ruins_eve') else .84 if t=='eve' else .90)*(1.06 if t=='night' else 1.))) for i in range(256)]*3)).save(d,quality=80,method=6)
B=json.loads(__import__('re').search(r'const BOOKS=(\[\[.*?\]\]);',open(A+'index.html').read(),16)[1]);J['books']={b[0]:b[1] for b in B};J['plates']=M;J['hd']={k:v for k,v in H.items() if k in {s[4] for s in S}};J['shots']=S;json.dump(J,open(A+'moments.json','w'),separators=(',',':'),ensure_ascii=False)
print(len(S),'shots',len(M),'places, still drafts:',miss,os.path.getsize(A+'moments.json')//1024,'KB')
