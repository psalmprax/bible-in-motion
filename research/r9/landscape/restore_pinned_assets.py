"""Rehydrate exactly the hash-pinned CC0 asset version used for R9."""
import argparse,concurrent.futures,hashlib,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--manifest',type=pathlib.Path,required=True);p.add_argument('--dest',type=pathlib.Path,required=True);p.add_argument('--verify-only',action='store_true');a=p.parse_args();manifest=json.loads(a.manifest.read_text());records=manifest['records'];assert len({r['relative_path'] for r in records})==len(records)
def verified(f,r):
 if not f.exists() or f.stat().st_size!=r['expected_size']:return False
 h=hashlib.sha256();m=hashlib.md5()
 with f.open('rb') as z:
  for b in iter(lambda:z.read(2**20),b''):h.update(b);m.update(b)
 return h.hexdigest()==r['sha256'] and m.hexdigest()==r['expected_md5']
def go(r):
 f=(a.dest/r['relative_path']).resolve();assert f.is_relative_to(a.dest.resolve())
 if not verified(f,r):
  if a.verify_only:raise ValueError('bad or missing: '+str(f))
  f.parent.mkdir(parents=True,exist_ok=True);tmp=f.with_suffix(f.suffix+'.tmp');subprocess.run(['curl','-fsSL','--retry','2','--max-time','180',r['url'],'-o',str(tmp)],check=True);assert verified(tmp,r),str(tmp);tmp.replace(f)
 return r['relative_path']
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:ok=list(ex.map(go,records))
print('VERIFIED',len(ok),sum(r['expected_size'] for r in records),'bytes')
