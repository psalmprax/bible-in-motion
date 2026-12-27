import json,re
B=json.load(open('books.json'));P=dict(me='meadow',de='desert',mo='mount',sh='shore',se='sea',ri='river',ci='city',te='temple',vi='village',ca='camp',ga='garden',fi='field',cl='calvary',gr='grave',cv='cavern',ro='room',pa='palace',pr='prison',he='heaven',vy='vineyard',va='valley',st='stable',rs='redsea',dp='deep');P['ge']='garden';P['ve']='village'
H=dict(d='day',w='dawn',e='evening',n='night',s='storm');A=dict(T='teacher',C='crowd',K='king',S='soldiers',F='family',W='woman',N='kneel',P='shepherd',L='flock',A='altar',G='angel',R='scroll',B='lamb',E='elijah',D='donkey',M='camel',Y='lying',H='heal',O='table',X='fire',V='throne',Q='tree',Z='wheat')
D={};b=None
for l in (open('chapters1.txt').read()+open('chapters2.txt').read()).split('\n'):
    if not l:continue
    if l[0]=='@':b=l[1:];D[b]=[];continue
    t,p,c=l.split('|');assert p[:2] in P and p[2] in H,l
    D[b].append('|'.join([t,P[p[:2]],H[p[2]],','.join(A.get(x,x) for x in c.split(',') if x and x!='birds')]+(['b'] if 'birds' in c else [])))
bad=[(i,n,len(D.get(i,[]))) for i,_,n in B if len(D.get(i,[]))!=n];print('counts wrong:',bad,sum(map(len,D.values())))
json.dump(D,open('chapters.json','w'),ensure_ascii=False)
