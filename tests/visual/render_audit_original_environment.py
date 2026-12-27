import asyncio,threading,http.server,functools,os,time,json,base64,io,pathlib,argparse
from playwright.async_api import async_playwright
from PIL import Image
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--root',required=True);ap.add_argument('--chromium',required=True);ap.add_argument('--patch');ap.add_argument('--output',required=True);a=ap.parse_args();ROOT=pathlib.Path(a.root).resolve();OUT=pathlib.Path(a.output);OUT.mkdir(exist_ok=True,parents=True);PATCH=pathlib.Path(a.patch).read_text() if a.patch else None
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path=str(pathlib.Path(a.chromium).resolve()),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
  async def worker(w):
   page=await b.new_page(viewport={'width':270,'height':480},device_scale_factor=1)
   errs=[];page.on('pageerror',lambda e: errs.append(str(e)));page.on('requestfailed',lambda r: errs.append(r.url+': '+str(r.failure)))
   if PATCH:await page.route('**/moments.html',lambda r:r.fulfill(status=200,content_type='text/html',body=PATCH))
   await page.goto(f'http://127.0.0.1:{srv.server_port}/real-view/moments.html#noah~bare',wait_until='domcontentloaded');await page.wait_for_function('window.film && film.cur && document.querySelector("#stage").classList.contains("in")',timeout=90000);await page.evaluate('film.off=1');
   scenes=await page.evaluate('film.SC.map(s=>[s[0],s[3],!!s[4]])'); ids=[i for i in range(len(scenes)) if not scenes[i][2]]+[i for i in range(len(scenes)) if scenes[i][2]]
   for i in ids[w::4]:
    start=time.monotonic();err=[]
    try:
     res=await page.evaluate('''async i=>{film.t(0);await film.show(i);const c=film.cur.shot?document.querySelector('#c').nextElementSibling:document.querySelector('#c');if(c.tagName!=='CANVAS')throw Error('wrong canvas'); const out=[];for(const dt of [.4,1.8]){film.step(dt);film.draw();out.push(c.toDataURL('image/png'))}return {out,shot:!!film.cur.shot,dimensions:[c.width,c.height]}}''',i)
     a=[]
     for ix,uri in enumerate(res['out']):
      im=Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1]))).convert('RGB');im.thumbnail((135,240));im.save(OUT/f'{i:03d}-{ix}.jpg',quality=84);a.append(np.array(im,dtype=np.float32))
     delta=float(np.mean(np.abs(a[0]-a[1]))); lum=a[0]@np.array([.2126,.7152,.0722]); row={'i':i,'id':scenes[i][0],'ref':scenes[i][1],'shot':res['shot'],'mean_luma':round(float(lum.mean()),2),'dark_fraction':round(float((lum<16).mean()),4),'motion_mae':round(delta,3),'dimensions':res['dimensions'],'seconds':round(time.monotonic()-start,3),'errors':errs[:]};errs.clear()
    except Exception as e:row={'i':i,'id':scenes[i][0],'error':str(e),'errors':errs[:]};errs.clear()
    with open(OUT/f'worker{w}.jsonl','a') as f:f.write(json.dumps(row)+'\n')
   await page.close()
  await asyncio.gather(*(worker(i) for i in range(4)));await b.close()
asyncio.run(main())
