import functools,threading,http.server,pathlib,json,base64,io,hashlib
from playwright.sync_api import sync_playwright
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'all25';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
ids=['-'.join(map(str,x[:3])) for x in json.load(open(R/'moments.json'))['shots'] if x[4]=='sayyoung']
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 p=b.new_page(viewport={'width':430,'height':800},reduced_motion='no-preference')
 p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('pageerror',lambda e:errs.append(str(e)))
 p.goto(u+'/moments.html?photoActor=1&framing=1#'+ids[0]+'~bare',wait_until='domcontentloaded');p.wait_for_function('window.film?.cur?.A?.N===23',timeout=90000);p.evaluate('film.off=1')
 for id in ids:
  data=p.evaluate('''async id=>{await film.show(film.SC.findIndex(s=>s[0]===id));film.t(film.cur.t0+.8);film.draw();const A=film.cur.A,c=document.querySelector('#c'),r=film.cur.r16;return {id:r.id,actor:r.actor,atlas:A.N,way:A.way,mouth:!!A.M,framing:r.lastFrame.cropFraming,rect:r.lastFrame.actorRect,height:c.height,image:c.toDataURL()}}''',id)
  assert data['id']==id and data['actor']=='sayyoung' and data['atlas']==23 and data['mouth'],data
  assert data['framing']=='waist-exits-frame' and data['rect'][1]+data['rect'][3]>=data['height'],data
  d=base64.b64decode(data.pop('image').split(',')[1]);(O/f'{id}.png').write_bytes(d);rows.append({**data,'image_sha256':hashlib.sha256(d).hexdigest()});print(id,'PASS',flush=True)
 p.close();b.close()
assert not errs,errs
(O/'receipt.json').write_text(json.dumps({'coverage':len(rows),'rows':rows,'page_errors':errs},indent=2))
