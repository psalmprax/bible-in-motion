from pathlib import Path
import json,re,sys
root=Path(sys.argv[1])
s=(root/'index.html').read_text()
books=json.loads(re.search(r'const BOOKS=(\[.*?\]);',s).group(1))
pk=json.loads(re.search(r'const PK=(\{.*?\})',s).group(1))
assert len(books)==66 and len(pk)==66
shards=[json.load(open(root/f'text/kj{i}.json')) for i in range(10)]
rows=[];num_chapters=0;num_verses=0
for bid,name,n in books:
    chapters=shards[pk[bid]][bid];assert len(chapters)==n,(bid,n,len(chapters))
    for ch in chapters:
        assert ch and all(isinstance(v,str) and v for v in ch)
        num_verses+=len(ch)
    num_chapters+=n;rows.append([bid,name,n,pk[bid]])
assert num_chapters==1189
(root/'native-book-index.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
print(json.dumps({'books':len(rows),'chapters':num_chapters,'verses':num_verses}))
