import pathlib,functools,threading,http.server,base64,io,json
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'framing';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for W,H in ((430,800),(1000,620)):
  for mode in ('photo','framed'):
   p=b.new_page(viewport={'width':W,'height':H},reduced_motion='no-preference')
   p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('pageerror',lambda e:errs.append(str(e)))
   q='?photoActor=1'+('&framing=1' if mode=='framed' else '')
   id='isa-2-1';p.goto(u+'/moments.html'+q+'#'+id+'~bare',wait_until='domcontentloaded');p.wait_for_function('window.film?.cur?.A?.N===23',timeout=90000);p.evaluate('film.off=1')
   data=p.evaluate('''()=>{film.t(film.cur.t0+.95);film.draw();const c=document.querySelector('#c');return {image:c.toDataURL(),rect:film.cur.r16.lastFrame.actorRect,framing:film.cur.r16.lastFrame.cropFraming,height:c.height}}''')
   im=Image.open(io.BytesIO(base64.b64decode(data.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{mode}-{W}.png')
   assert bool(data['framing'])==(mode=='framed'),(mode,data)
   if mode=='framed':assert data['rect'][1]+data['rect'][3]>=data['height'],data
   rows.append({'viewport':[W,H],'mode':mode,**data});p.close();print(W,mode,'PASS',flush=True)
 b.close()
assert not errs,errs
(O/'receipt.json').write_text(json.dumps({'frames':rows,'page_errors':errs},indent=2))
