import json,re
B='/home/claude/dl/web/package/json/'
out={}
for key,f,ch in(('psalm-23','psalms',23),('genesis-1','genesis',1),('jonah-1','jonah',1)):
    v={}
    for o in json.load(open(B+f+'.json')):
        if o.get('chapterNumber')==ch and 'verseNumber' in o and 'value' in o:
            v[o['verseNumber']]=v.get(o['verseNumber'],'')+' '+o['value']
    out[key]=[re.sub(r'\s+',' ',v[k]).strip() for k in sorted(v)]
json.dump(out,open('/home/claude/app/text.json','w'),ensure_ascii=False)
for k,v in out.items():
    print('\n',k,len(v)); [print(i+1,t) for i,t in enumerate(v)]
