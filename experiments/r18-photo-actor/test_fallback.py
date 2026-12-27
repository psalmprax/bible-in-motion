import functools,threading,http.server,pathlib,json
from playwright.sync_api import sync_playwright
P=pathlib.Path(__file__).parent
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(P/'web')));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
cases=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for name,q,hs,block,asset in [('present','?photoActor=1','~bare',False,'r18'),('missing','?photoActor=1','~bare',True,'art'),('query-classic','?classic=1&photoActor=1','~bare',False,'art'),('hash-classic','?photoActor=1','~classic',False,'art'),('default','','~bare',False,'art')]:
  p=b.new_page(viewport={'width':430,'height':800},reduced_motion='reduce');p.add_init_script("sessionStorage.setItem('no3d','1')");req=[];errs=[]
  if block:p.route('**/r18/h_sayyoung-photo.webp',lambda r:r.abort())
  p.on('response',lambda r:req.append((r.url,r.status)));p.on('pageerror',lambda e:errs.append(str(e)))
  p.goto(u+'/moments.html'+q+'#isa-2-1'+hs,wait_until='domcontentloaded');p.wait_for_function('window.film?.cur?.A?.N===23',timeout=90000); a=p.evaluate('({actor:film.cur.shot.s,r16:!!film.cur.r16,count:film.cur.A.N})')
  assert a['actor']=='sayyoung'; assert any('/'+asset+'/h_sayyoung' in x and c==200 for x,c in req),(name,req)
  assert not errs,errs; cases.append({'case':name,'asset':asset,**a,'page_errors':errs});print(name,'PASS',flush=True);p.close()
 b.close()
(P/'runtime/fallback-receipt.json').write_text(json.dumps(cases,indent=2))
