import functools,threading,http.server,pathlib,json,base64,io
import numpy as np
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
P=pathlib.Path(__file__).parent;R=P/'web';O=P/'mouth-runtime';O.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
errs=[];imgs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/bible-r18/chromium',args=['--no-sandbox','--disable-gpu','--mute-audio'])
 p=b.new_page(viewport={'width':1000,'height':620},reduced_motion='no-preference')
 p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('pageerror',lambda e:errs.append(str(e)))
 p.goto(u+'/moments.html?photoActor=1&framing=1#isa-2-1~bare',wait_until='domcontentloaded');p.wait_for_function('window.film?.cur?.A?.N===23',timeout=90000);p.evaluate('film.off=1')
 for z in [0,.5,1]:
  data=p.evaluate('''z=>{const c=document.querySelector('#c'),orig=CinemaR16.drawComposite;CinemaR16.drawComposite=o=>orig({...o,mouthNow:()=>z});try{film.t(film.cur.t0+.8);film.draw()}finally{CinemaR16.drawComposite=orig}return {image:c.toDataURL(),rect:film.cur.r16.lastFrame.actorRect}}''',z)
  im=Image.open(io.BytesIO(base64.b64decode(data['image'].split(',')[1]))).convert('RGB');im.save(O/f'mouth-{z}.png');imgs.append(im)
 p.close();b.close()
assert not errs,errs
a=np.array(imgs[0]);c=np.array(imgs[2]);d=np.max(np.abs(a.astype(int)-c.astype(int)),axis=2);y,x=np.where(d>2)
box=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
out=Image.new('RGB',(3*(box[2]-box[0]+40)*4,(box[3]-box[1]+40)*4),'#162a30')
box2=(box[0]-20,box[1]-20,box[2]+20,box[3]+20)
for i,im in enumerate(imgs):out.paste(im.crop(box2).resize(((box[2]-box[0]+40)*4,(box[3]-box[1]+40)*4)),(i*(box[2]-box[0]+40)*4,0))
out.save(O/'comparison.jpg',quality=95)
assert len(x)>10 and box[2]-box[0]<100 and box[3]-box[1]<100
(O/'receipt.json').write_text(json.dumps({'actual_renderer_mouth_open_control':[0,.5,1],'changed_pixels_gt2':len(x),'delta_bbox':box,'page_errors':errs,'note':'Forced mouth state weights in production renderer, not actual speech synchronization.'},indent=2))
print('PASS',len(x),box)
