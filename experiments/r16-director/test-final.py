"""Representative actual renderer QA; exhaustive original-scene coverage is separate."""
import functools,threading,http.server,pathlib,json,base64,io,hashlib,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import numpy as np
P=pathlib.Path(__file__).resolve().parent;R=pathlib.Path(os.environ.get('BIBLE_WEB',str(P.parents[1]/'real-view')));O=pathlib.Path(os.environ.get('BIBLE_R16_OUT',str(P/'r16-ci-output')));O.mkdir(parents=True,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('R16_CHROMIUM','/tmp/bible-r15/chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
 for W,H,no3,mode,ids in [(430,800,True,'r16',['gen-1-26','gen-9-8','gen-22-9','gen-4-4','gen-8-20','noah','redsea','bush','birth','walk','cross','tomb']), (1000,620,False,'r16',['gen-1-26','gen-9-8','gen-22-9','noah','redsea','birth','walk','cross','tomb']), (430,800,True,'classic',['gen-1-26','gen-9-8','gen-22-9','noah','redsea','birth','walk','cross','tomb'])]:
  p=b.new_page(viewport={'width':W,'height':H},reduced_motion='no-preference');
  if no3:p.add_init_script("sessionStorage.setItem('no3d','1')")
  p.on('pageerror',lambda e:errs.append(str(e)));p.goto(u+'/moments.html'+('?classic=1'if mode=='classic'else '')+'#gen-1-26~bare',wait_until='domcontentloaded');p.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);p.evaluate('film.off=1');
  for id in ids:
   data=p.evaluate('''async id=>{film.t(0);await film.show(film.SC.findIndex(s=>s[0]===id));film.step(1.25);film.draw();const r=film.cur.r16;const gl=!!document.querySelector('#c').getContext('webgl2');const c=(gl&&(r||film.cur.shot))?document.querySelector('#c').nextElementSibling:document.querySelector('#c');if(c.tagName!=='CANVAS')throw Error('wrong canvas');return {image:c.toDataURL(),route:r?{id:r.id,kind:r.kind,assetPath:r.assetPath,actor:r.actor,profileId:r.profileId,lastFrame:r.lastFrame}:null,flow:film.cur.A?.flow,flowExtension:film.cur.A?.flowExtension,gl,sceneCount:film.SC.length}}''',id);im=Image.open(io.BytesIO(base64.b64decode(data.pop('image').split(',')[1]))).convert('RGB');im.save(O/f'{mode}-{W}-{id}.jpg',quality=94);assert data['sceneCount']==565;assert bool(data['route'])==(mode=='r16'),(id,mode,data);assert im.getextrema()!=((0,0),(0,0),(0,0));
   if id=='gen-9-8' and mode=='r16':assert 'covenant-rainbow' in data['route']['lastFrame']['semanticEffects'];
   rows.append({'viewport':[W,H],'mode':mode,'id':id,'imageSize':list(im.size),**data});print(mode,W,id,'PASS',flush=True)
  p.close()
 # User-visible classic switch: same ID both ways, no scene changes.
 p=b.new_page(viewport={'width':430,'height':800},reduced_motion='reduce');p.add_init_script("sessionStorage.setItem('no3d','1')");p.on('pageerror',lambda e:errs.append(str(e)));p.goto(u+'/moments.html#gen-9-8',wait_until='domcontentloaded');p.wait_for_function("window.film?.cur?.r16?.id==='gen-9-8'",timeout=90000);p.locator('#classicView').click();p.wait_for_function("location.search.includes('classic=1')&&window.film?.cur&&!window.film.cur.r16",timeout=90000);assert p.evaluate("location.hash==='#gen-9-8'");p.locator('#classicView').click();p.wait_for_function("!location.search.includes('classic')&&window.film?.cur?.r16?.id==='gen-9-8'",timeout=90000);p.screenshot(path=str(O/'visible-classic-toggle-restored.png'));p.close();b.close()
assert not errs,errs
(O/'runtime-receipt.json').write_text(json.dumps({'captures':len(rows),'rows':rows,'visible_classic_toggle_roundtrip':'passed same ID','page_errors':errs,'physical_android':'not tested'},indent=2));print('PASS',len(rows),'actual representative captures + visible legacy toggle roundtrip')
