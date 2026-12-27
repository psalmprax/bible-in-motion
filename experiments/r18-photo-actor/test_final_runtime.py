import functools,threading,http.server,pathlib,json,base64,io,hashlib,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import numpy as np
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'runtime';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for mode in ('r16','r17','classic'):
  # identical original shots, same actual time and route, original fallback preserved.
  p=b.new_page(viewport={'width':430,'height':800},reduced_motion='no-preference')
  p.add_init_script("sessionStorage.setItem('no3d','1')")
  p.on('pageerror',lambda e:errs.append(str(e)))
  requests=[]; p.on('response',lambda r:requests.append((r.url,r.status)))
  q='?photoActor=1&framing=1' if mode=='r17' else '?classic=1&photoActor=1' if mode=='classic' else ''
  for id in (['isa-2-1','isa-22-15','isa-33-13'] if mode!='classic' else ['isa-2-1']):
   p.goto(u+'/moments.html'+q+'#'+id+'~bare',wait_until='domcontentloaded');p.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);p.evaluate('film.off=1');p.evaluate('async id=>{await film.show(film.SC.findIndex(s=>s[0]===id));film.draw()}',id)
   n=24 if id=='isa-2-1' and mode!='classic' else 1
   for i in range(n):
    data=p.evaluate('''t=>{film.t(film.cur.t0+t);film.step(0.001);film.draw();const A=film.cur.A;return {image:document.querySelector('#c').toDataURL(),scene:film.cur.r16?.id||null,actor:film.cur.shot?.s,count:A.N,way:A.way,fps:A.fps,mouth:!!A.M,box:A.box}}''',0.15+i/15)
    im=Image.open(io.BytesIO(base64.b64decode(data.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{mode}-{id}-{i:03}.png')
    assert data['actor']=='sayyoung' and data['count']==23 and data['mouth'],data
    assert (data['scene']==id)==(mode!='classic'),data
    if i==0:rows.append({'mode':mode,'id':id,'data':data,'hash':hashlib.sha256(im.tobytes()).hexdigest()})
   print(mode,id,n,'PASS',flush=True)
  exact=[r for r in requests if 'h_sayyoung' in r[0]]
  assert any(('r18' in a)==(mode=='r17') and status==200 for a,status in exact),(mode,exact)
  if mode!='r17':assert not any('r18/h_sayyoung' in a for a,_ in exact)
  p.close()
 b.close()
assert not errs,errs
(O/'receipt.json').write_text(json.dumps({'rows':rows,'page_errors':errs,'animated_frames_per_arm':24},indent=2))
