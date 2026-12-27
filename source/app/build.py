s=open('src.html').read().replace('/*TEXT*/',open('text.json').read());open('index.html','w').write(s)
import gzip;b=s.encode();print(len(b),'bytes; gz',len(gzip.compress(b)))
