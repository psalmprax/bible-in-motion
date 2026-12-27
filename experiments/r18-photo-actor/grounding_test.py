import pathlib,functools,threading,http.server,base64,io,json
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'grounding';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 for mode in ('photo','grounded','classic'):
  p=b.new_page(viewport={'width':430,'height':800},reduced_motion='no-preference')
  p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('pageerror',lambda e:errs.append(str(e)))
  q='?photoActor=1'+('&grounding=1' if mode!='photo' else '')+('&classic=1' if mode=='classic' else '')
  id='deu-30-11';p.goto(u+'/moments.html'+q+'#'+id+'~bare',wait_until='domcontentloaded');p.wait_for_function('window.film?.cur?.A?.N===23',timeout=90000);p.evaluate('film.off=1')
  for i in range(24 if mode!='classic' else 1):
   data=p.evaluate('''t=>{film.t(film.cur.t0+t);film.step(.001);film.draw();const A=film.cur.A;return {image:document.querySelector('#c').toDataURL(),grounding:film.cur.r16?.lastFrame?.grounding||null,actorRect:film.cur.r16?.lastFrame?.actorRect||null,ground:film.cur.r16?.lastFrame?.ground,foot:film.cur.r16?.lastFrame?.foot}}''',.15+i/15)
   im=Image.open(io.BytesIO(base64.b64decode(data.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{mode}-{i:03}.png')
   assert bool(data['grounding'])==(mode=='grounded'),(mode,i,data)
   if mode=='grounded':
    assert len(data['grounding']['groups'])==2
    assert abs(data['ground']-data['foot'])<=1
    assert all(abs(q['y']-data['ground'])<8 for q in data['grounding']['groups'])
   rows.append({'mode':mode,'frame':i,**data})
  p.close();print(mode,'PASS',flush=True)
 b.close()
assert not errs,errs
a=Image.open(O/'photo-012.png');b=Image.open(O/'grounded-012.png');c=Image.new('RGB',(860,830),'#161c20');c.paste(a,(0,30));c.paste(b,(430,30));d=ImageDraw.Draw(c);d.text((12,8),'R17 photo actor / old shadow',fill='white');d.text((442,8),'R18 exact sole contact',fill='white');c.save(O/'comparison.jpg',quality=95)
(O/'receipt.json').write_text(json.dumps({'frames':rows,'page_errors':errs},indent=2))
