"""Put an official USFM zip (e.g. yor_usfm.zip) into the app: python3 fill_usfm.py yo path.zip
Fills the verses that stand in King James English, checks each against the part we already have, and takes the printed headings as titles."""
import sys,re,os,json,zipfile,tempfile,subprocess
def main(l,z):
    B=[b[0] for b in json.load(open('books.json'))];src=open('texts.py').read();ns={'re':re};a=src.index('def usfm(p):');exec(src[a:src.index('clean=')],ns)
    d=tempfile.mkdtemp();n=0;zipfile.ZipFile(z).extractall(d);T={};H={}
    for p,_,f in os.walk(d):
        for x in f:
            if not x.lower().endswith(('.usfm','.sfm')):continue
            q=os.path.join(p,x);t=open(q,encoding='utf-8-sig').read();m=re.search(r'\\id\s+(\w{3})',t);b=m and m[1].lower()
            if b in B:
                T[b]=ns['usfm'](q);c=v=0;h=None;H[b]={}
                for ln in t.split('\n'):
                    m=re.match(r'\\c\s+(\d+)',ln)
                    if m:c=int(m[1])
                    m=re.match(r'\\s\d?\s+(.+)',ln)
                    if m:h=re.sub(r'\\\S+','',re.sub(r'\\f .*?\\f\*','',m[1])).strip()
                    for y in re.findall(r'\\v\s+(\d+)',ln):
                        if h:H[b][f'{c}.{y}']=h;h=None
    nz=lambda s:re.sub(r'\W','',s);F=json.load(open(f'langs/{l}.fill.json')) if os.path.exists(f'langs/{l}.fill.json') else None;ok=bad=0;cl=lambda s:re.sub(r'\s+',' ',s).strip()
    out={}
    for i in range(10):
        p=f'pub/text/{l}{i}.json';D=json.load(open(p))
        for b in D:
            for c,V in enumerate(D[b]):
                for v,x in enumerate(V):
                    if x[:1]!='¶':continue
                    y=cl(T.get(b,{}).get(c+1,{}).get(v+1,''));w=F['w'][b][c][v] if F and 'w' in F else ''
                    if y and (not w or nz(y).startswith(nz(re.sub(r'\d+[:.]\d+.*','',w))[:12])):V[v]=y;ok+=1
                    else:bad+=1;print('not filled',b,c+1,v+1,y[:50])
        out[p]=D
    print(l,'books',len(T),'filled',ok,'left',bad,'headings',sum(map(len,H.values())));return out,H
if __name__=='__main__':
    o,H=main(*sys.argv[1:3])
    if '--write' in sys.argv:
        for p,D in o.items():json.dump(D,open(p,'w'),ensure_ascii=False,separators=(',',':'))
        json.dump(H,open(f'langs/{sys.argv[1]}.heads.json','w'),ensure_ascii=False)
