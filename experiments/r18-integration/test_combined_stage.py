from pathlib import Path
import functools,threading,http.server,json,base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
P=Path(__file__).parent;R=Path(os.environ.get('BIBLE_WEB',str(P.parents[1]/'real-view')));O=Path(os.environ.get('BIBLE_TEST_OUT',str(P/'combined-test')));O.mkdir(parents=True,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/bible-stage/chromium'),args=['--no-sandbox','--disable-gpu','--mute-audio'])
 cases=[
 ('default-young','','isa-2-1',None,'art/h_sayyoung.webp',False,False,False),
 ('both-young','?photoActor=1&framing=1&photoBread=1','isa-2-1',None,'r18/h_sayyoung-photo.webp',False,True,False),
 ('both-old','?photoActor=1&grounding=1&photoBread=1','deu-30-11',None,'r18/h_sayold-photo.webp',False,False,True),
 ('default-bread','','mat-14-19',None,'art/h_breadbreak.webp',False,False,False),
 ('both-bread','?photoActor=1&framing=1&photoBread=1','mat-14-19',None,'cinema-r18/h_breadbreak-photo.webp',True,False,False),
 ('missing-bread-mid','?photoActor=1&framing=1&photoBread=1','mat-14-19','**/cinema-r18/h_breadbreak-photo-mid.webp','art/h_breadbreak.webp',False,False,False),
 ('missing-bread-base','?photoActor=1&framing=1&photoBread=1','mat-14-19','**/cinema-r18/h_breadbreak-photo.webp','art/h_breadbreak.webp',False,False,False),
 ('missing-young','?photoActor=1','isa-2-1','**/r18/h_sayyoung-photo.webp','art/h_sayyoung.webp',False,False,False),
 ('classic-bread','?classic=1&photoActor=1&framing=1&photoBread=1','mat-14-19',None,'art/h_breadbreak.webp',False,False,False),
 ('classic-young','?classic=1&photoActor=1&framing=1&photoBread=1','isa-2-1',None,'art/h_sayyoung.webp',False,False,False),
 ('default-bespoke','','noah',None,'cinema-r16/bespoke/noah.webp',False,False,False)
 ]
 for name,q,id,block,asset,bread,frame,ground in cases:
  p=b.new_page(viewport={'width':430,'height':800},reduced_motion='no-preference')
  req=[];es=[];p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('response',lambda r:req.append((r.url,r.status)));p.on('pageerror',lambda e:es.append(str(e)))
  if block:p.route(block,lambda r:r.abort())
  p.goto(u+'/moments.html'+q+'#'+id+'~bare',wait_until='domcontentloaded');p.wait_for_function('window.film?.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);p.evaluate('film.off=1')
  d=p.evaluate('''()=>{film.t(film.cur.t0+.8);film.draw();const A=film.cur.A,c=document.querySelector('#c'),r=film.cur.r16;return {count:film.SC.length,actor:film.cur.shot?.s||null,route:r?.id||null,photoBread:!!A?.photoBread,cropFraming:!!r?.lastFrame?.cropFraming,grounding:!!r?.lastFrame?.grounding,frames:A?.N||0,image:c.toDataURL(),rect:r?.lastFrame?.actorRect||null,height:c.height}}''')
  im=Image.open(io.BytesIO(base64.b64decode(d.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{name}.jpg',quality=92)
  assert d['count']==565 and bool(d['route'])==('classic' not in name),(name,d)
  assert d['photoBread']==bread and d['cropFraming']==frame and d['grounding']==ground,(name,d)
  assert any(r.endswith(asset) and status==200 for r,status in req),(name,asset,req)
  if bread:assert d['rect'][1]+d['rect'][3]>=d['height']
  if name.startswith('classic'):assert not any('/r18/' in r or '/cinema-r18/' in r for r,status in req)
  assert not es,(name,es)
  rows.append({'test':name,'id':id,'asset':asset,**d,'page_errors':es});print(name,'PASS',flush=True);p.close()
 b.close()
(O/'receipt.json').write_text(json.dumps({'cases':len(rows),'rows':rows},indent=2))
