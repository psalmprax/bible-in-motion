import os
import functools,threading,http.server,pathlib,json,base64,io,hashlib
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'runtime';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
ids=['-'.join(map(str,row[:3])) for row in json.loads((R/'moments.json').read_text())['shots'] if row[4]=='breadbreak']
rows=[];errs=[]
def capture(p,t,tag):
 d=p.evaluate('''t=>{film.t(film.cur.t0+t);film.step(0.001);film.draw();const A=film.cur.A;return {image:document.querySelector('#c').toDataURL(),scene:film.cur.r16?.id||null,actor:film.cur.shot?.s,count:A.N,way:A.way,fps:A.fps,box:A.box,photoBread:!!A.photoBread,rect:film.cur.r16?.lastFrame?.actorRect||null,height:document.querySelector("#c").height}}''',t)
 im=Image.open(io.BytesIO(base64.b64decode(d.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{tag}.png')
 return d,hashlib.sha256(im.tobytes()).hexdigest()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/bible-r18/chromium'),args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for mode in ('r16','r18','classic'):
  page=b.new_page(viewport={'width':430,'height':800},reduced_motion='no-preference')
  page.add_init_script("sessionStorage.setItem('no3d','1')")
  page.on('pageerror',lambda e:errs.append(str(e)))
  requests=[];page.on('response',lambda r:requests.append((r.url,r.status)))
  q='?photoBread=1' if mode=='r18' else '?classic=1&photoBread=1' if mode=='classic' else ''
  for id in (ids if mode=='r18' else ['mat-26-26']):
   page.goto(u+'/moments.html'+q+'#'+id+'~bare',wait_until='domcontentloaded');page.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);page.evaluate('film.off=1');page.evaluate('async id=>{await film.show(film.SC.findIndex(s=>s[0]===id));film.draw()}',id)
   n=45 if id=='mat-26-26' and mode!='classic' else 1
   hashes=[]
   for i in range(n):
    d,h=capture(page,0.12+i/12.8,f'{mode}-{id}-{i:03}')
    assert d['actor']=='breadbreak' and d['count']==(23 if mode=='classic' else 45),d
    assert (d['scene']==id)==(mode!='classic'),d
    assert d['photoBread']==(mode=='r18'),d
    if mode=='r18':assert d['rect'][1]+d['rect'][3]>=d['height'],d
    hashes.append(h)
   rows.append({'mode':mode,'id':id,'data':d,'frames':n,'distinct':len(set(hashes))})
   print(mode,id,n,len(set(hashes)),'PASS',flush=True)
  req=[r for r in requests if 'breadbreak' in r[0] and '.webp' in r[0]]
  assert any(('cinema-r18' in a)==(mode=='r18') and status==200 for a,status in req),(mode,req)
  if mode!='r18':assert not any('cinema-r18' in a for a,_ in req)
  page.close()
 b.close()
assert not errs,errs
(O/'receipt.json').write_text(json.dumps({'rows':rows,'page_errors':errs,'routes':ids},indent=2))
# Contact sheet representative full playback (actual runtime).
out=Image.new('RGB',(960,900),'#161719'); d=ImageDraw.Draw(out)
for col,i in enumerate((0,5,10,14,20,28,34,44)):
 for j,mode in enumerate(('r16','r18')):
  im=Image.open(O/f'{mode}-mat-26-26-{i:03}.png');im.thumbnail((120,420));out.paste(im,(col*120,j*450));d.text((col*120+3,j*450+423),f'{mode} {i}',fill='white')
out.save(P/'runtime-contact.jpg',quality=90)
