import subprocess,re,json
P=[('GEN','01',1,1,5),('PSA','19',23,1,6),('MRK','42',4,35,41),('JON','32',2,1,6),('1KI','11',19,11,13),('MAT','41',6,26,30),('LUK','43',15,4,7)]
def text(D,l,b):
    fs=subprocess.run(['git','-C','/home/claude/dl/'+D,'ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True).stdout.split('\n')
    f=[x for x in fs if '/usfm/' in x and b in x][0]
    return subprocess.run(['git','-C','/home/claude/dl/'+D,'show','HEAD:'+f],capture_output=True,text=True).stdout
def verses(u,c,a,z):
    ch=re.split(r'\\c\s+(\d+)',u); t=ch[ch.index(str(c))+1]
    t=re.sub(r'\\f .*?\\f\*','',t,flags=re.S);t=re.sub(r'\\x .*?\\x\*','',t,flags=re.S)
    t=re.sub(r'\\(s\d?|r|d|ms\d?|mr|sp|sr|qa|cl|cp|cd)\b[^\n]*','',t)
    p=re.split(r'\\v\s+(\S+)\s',t);o={}
    for i in range(1,len(p),2):
        s=re.sub(r'\|[^\\]*(?=\\w\*)','',p[i+1]);s=re.sub(r'\\\+?[a-z]+\d?\*?','',s);o[p[i]]=re.sub(r'\s+',' ',s).strip()
    return [o.get(str(k),'?? '+str(list(o)[:50])) for k in range(a,z+1)]
def tim(D,l,b,c,a,z):
    fs=subprocess.run(['git','-C','/home/claude/dl/'+D,'ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True).stdout.split('\n')
    f=[x for x in fs if '/audio/' in x and b in x][0]
    j=json.loads(subprocess.run(['git','-C','/home/claude/dl/'+D,'show','HEAD:'+f],capture_output=True,text=True).stdout)
    sec=lambda s:sum(float(x)*m for x,m in zip(s.split(':'),(3600,60,1)));o={}
    for g in j['groups']:
        for r in g['records']:
            q=r['references'][1][0].split()[1].split(':')
            if q[0]==str(c) and q[1].isdigit() and a<=int(q[1])<=z:
                s,e=r['references'][0][0].split(' --> ');o[int(q[1])]=[round(sec(s),2),round(sec(e),2)];o['u']=g['documents'][0]['docid']
    return o
if __name__=='__main__':
    R={}
    for D,l in(('Igbo','ig'),('Hausa','ha')):
        R[l]=[]
        for b,n,c,a,z in P:
            v=verses(text(D,l,b),c,a,z);t=tim(D,l,b,c,a,z);R[l].append(v);print('\n',l,b,c,t);[print('  ',x) for x in v]
    json.dump(R,open('/home/claude/app/multi.json','w'),ensure_ascii=False)
