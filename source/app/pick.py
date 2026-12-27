import json,re
B='/home/claude/dl/web/package/json/'
def g(f,c,a,b):
    v={}
    for o in json.load(open(B+f+'.json')):
        if o.get('chapterNumber')==c and 'value' in o and a<=o.get('verseNumber',0)<=b: v[o['verseNumber']]=v.get(o['verseNumber'],'')+' '+o['value']
    return {k:re.sub(r'\s+',' ',x).strip() for k,x in sorted(v.items())}
for q in(('psalms',23,1,6),('mark',4,35,41),('jonah',2,1,10),('luke',15,3,7),('1kings',19,9,13),('exodus',14,13,22),('matthew',6,25,34),('genesis',8,6,12),('genesis',9,12,16),('john',21,3,12),('psalms',121,1,8),('lamentations',3,21,26)):
    print('\n#',q);[print(k,x) for k,x in g(*q).items()]
