import json,re,glob,os,sys
B='/home/claude/dl/web/package/json/'
BK=[l.split('|') for l in '''gen|Genesis|genesis|GEN
exo|Exodus|exodus|EXO
lev|Leviticus|leviticus|LEV
num|Numbers|numbers|NUM
deu|Deuteronomy|deuteronomy|DEU
jos|Joshua|joshua|JOS
jdg|Judges|judges|JDG
rut|Ruth|ruth|RUT
1sa|1 Samuel|1samuel|1SA
2sa|2 Samuel|2samuel|2SA
1ki|1 Kings|1kings|1KI
2ki|2 Kings|2kings|2KI
1ch|1 Chronicles|1chronicles|1CH
2ch|2 Chronicles|2chronicles|2CH
ezr|Ezra|ezra|EZR
neh|Nehemiah|nehemiah|NEH
est|Esther|esther|EST
job|Job|job|JOB
psa|Psalms|psalms|PSA
pro|Proverbs|proverbs|PRO
ecc|Ecclesiastes|ecclesiastes|ECC
sng|Song of Songs|songofsolomon|SNG
isa|Isaiah|isaiah|ISA
jer|Jeremiah|jeremiah|JER
lam|Lamentations|lamentations|LAM
ezk|Ezekiel|ezekiel|EZK
dan|Daniel|daniel|DAN
hos|Hosea|hosea|HOS
jol|Joel|joel|JOL
amo|Amos|amos|AMO
oba|Obadiah|obadiah|OBA
jon|Jonah|jonah|JON
mic|Micah|micah|MIC
nam|Nahum|nahum|NAM
hab|Habakkuk|habakkuk|HAB
zep|Zephaniah|zephaniah|ZEP
hag|Haggai|haggai|HAG
zec|Zechariah|zechariah|ZEC
mal|Malachi|malachi|MAL
mat|Matthew|matthew|MAT
mrk|Mark|mark|MRK
luk|Luke|luke|LUK
jhn|John|john|JHN
act|Acts|acts|ACT
rom|Romans|romans|ROM
1co|1 Corinthians|1corinthians|1CO
2co|2 Corinthians|2corinthians|2CO
gal|Galatians|galatians|GAL
eph|Ephesians|ephesians|EPH
php|Philippians|philippians|PHP
col|Colossians|colossians|COL
1th|1 Thessalonians|1thessalonians|1TH
2th|2 Thessalonians|2thessalonians|2TH
1ti|1 Timothy|1timothy|1TI
2ti|2 Timothy|2timothy|2TI
tit|Titus|titus|TIT
phm|Philemon|philemon|PHM
heb|Hebrews|hebrews|HEB
jas|James|james|JAS
1pe|1 Peter|1peter|1PE
2pe|2 Peter|2peter|2PE
1jn|1 John|1john|1JN
2jn|2 John|2john|2JN
3jn|3 John|3john|3JN
jud|Jude|jude|JUD
rev|Revelation|revelation|REV'''.split('\n')]
def en(f):
    C={}
    for o in json.load(open(B+f+'.json')):
        if 'value' in o and 'verseNumber' in o:
            v=C.setdefault(o['chapterNumber'],{});v[o['verseNumber']]=v.get(o['verseNumber'],'')+' '+o['value']
    return C
def usfm(p):
    u=open(p,encoding='utf8').read();ch=re.split(r'\\c\s+(\d+)',u);C={}
    for k in range(1,len(ch),2):
        t=ch[k+1];t=re.sub(r'\\f .*?\\f\*','',t,flags=re.S);t=re.sub(r'\\x .*?\\x\*','',t,flags=re.S);t=re.sub(r'\\(s\d?|r|d|ms\d?|mr|sp|sr|qa|cl|cp|cd|mt\d?|toc\d|h|rem|is\d?|ip|iot|io\d)\b[^\n]*','',t)
        q=re.split(r'\\v\s+(\S+)\s',t);o={}
        for i in range(1,len(q),2):
            s=re.sub(r'\|[^\\]*(?=\\w\*)','',q[i+1]);s=re.sub(r'\\\+?[a-z]+\d?\*?','',s);n=int(re.match(r'\d+',q[i])[0]);o[n]=(o.get(n,'')+' '+s)
        C[int(ch[k])]=o
    return C
clean=lambda s:re.sub(r'\s+',' ',s).strip()
def pack(C):
    out=[]
    for c in range(1,max(C)+1):v=C.get(c,{});out.append([clean(v.get(i,'')) for i in range(1,max(v or {1:''})+1)])
    return out
tot={};mis=[]
for id,name,f,u in BK:
    E=pack(en(f));json.dump(E,open(f'site/text/{id}-en.json','w'),ensure_ascii=False,separators=(',',':'))
    for l,D in(('ig','Igbo'),('ha','Hausa')):
        p=[x for x in glob.glob(f'/home/claude/dl/{D}/**/usfm/*',recursive=True) if os.path.basename(x)[2:5]==u]
        if len(p)!=1:mis.append((id,l,'no file'));continue
        T=pack(usfm(p[0]));json.dump(T,open(f'site/text/{id}-{l}.json','w'),ensure_ascii=False,separators=(',',':'))
        if len(T)!=len(E):mis.append((id,l,'chapters',len(T),len(E)))
        d=[(i+1,len(a),len(b)) for i,(a,b) in enumerate(zip(T,E)) if len(a)!=len(b)];e=sum(1 for c in T for v in c if not v)
        if d or e:mis.append((id,l,d[:4],'empty',e))
    tot[id]=[len(c) for c in E]
json.dump([[i,n,len(tot[i])] for i,n,_,_ in BK],open('books.json','w'));print('chapters',sum(len(v) for v in tot.values()),'verses',sum(map(sum,tot.values())),'EN empty',sum(1 for i,_,_,_ in BK for c in json.load(open(f'site/text/{i}-en.json')) for v in c if not v))
print(len(mis));[print(m) for m in mis[:60]]
