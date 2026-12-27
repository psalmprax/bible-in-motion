import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,threading,http.server,json,hashlib,base64
P=Path(__file__).parent;R=P/'web'
class S(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
records=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/bible-r18/chromium'),args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for mode in ('default','missing-mid','missing-main','wide'):
  asset=R/'cinema-r18'/('h_breadbreak-photo-mid.webp' if mode=='missing-mid' else 'h_breadbreak-photo.webp')
  hide=mode.startswith('missing')
  if hide:asset.rename(asset.with_suffix('.disabled'))
  try:
   p=b.new_page(viewport={'width':1000,'height':620} if mode=='wide' else {'width':430,'height':800})
   p.add_init_script("sessionStorage.setItem('no3d','1')")
   errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
   p.goto(u+'/moments.html'+('' if mode=='default' else '?photoBread=1')+'#mat-26-26~bare',wait_until='domcontentloaded')
   p.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);p.evaluate('film.off=1');p.evaluate('async()=>{await film.show(film.SC.findIndex(s=>s[0]==="mat-26-26"));film.draw()}')
   d=p.evaluate('''()=>{film.t(film.cur.t0+1.9);film.step(.001);film.draw();return {photo:!!film.cur.A.photoBread,count:film.cur.A.N,rect:film.cur.r16.lastFrame.actorRect,height:document.querySelector('#c').height,image:document.querySelector('#c').toDataURL()}}''')
   raw=base64.b64decode(d.pop('image').split(',')[1]);(P/f'{mode}.png').write_bytes(raw)
   assert d['photo']==(mode=='wide') and d['count']==45 and not errs,(d,errs)
   if mode=='wide':assert d['rect'][1]+d['rect'][3]>=d['height']
   records.append({'mode':mode,**d,'sha':hashlib.sha256(raw).hexdigest(),'errors':errs})
   p.close()
  finally:
   if hide:asset.with_suffix('.disabled').rename(asset)
 b.close()
assert records[0]['sha']==records[1]['sha']==records[2]['sha'],records
(P/'fallback.json').write_text(json.dumps(records,indent=2));print('PASS 4/4; missing assets exact original rendered image, wide grounding.')
