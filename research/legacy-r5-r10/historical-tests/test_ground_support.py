"""Actual browser comparison (candidate + existing renderer at matched time)."""
import argparse,asyncio,base64,functools,http.server,io,json,pathlib,threading
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
def main():
 P=argparse.ArgumentParser();P.add_argument('--root',type=pathlib.Path,required=True);P.add_argument('--out',type=pathlib.Path,required=True);P.add_argument('--chromium',default='/usr/bin/chromium');args=P.parse_args();root=args.root.resolve();out=args.out;out.mkdir(parents=True,exist_ok=True)
 class Quiet(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
 srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)));threading.Thread(target=srv.serve_forever,daemon=True).start()
 meta=json.loads((root/'real-view/moments.json').read_text());eligible={f'{x[0]}-{x[1]}-{x[2]}' for x in meta['shots'] if x[4] in meta['groundSupport']};controls={'noah','birth','redsea','gen-1-27','gen-4-1'}-eligible
 html=(root/'real-view/moments.html').read_text().replace('const groundSupportEnabled=', 'let groundSupportEnabled=').replace('function draw3(){','window.testSupport={set:v=>groundSupportEnabled=v,draw:drawGroundSupport};function draw3(){');samples={'gen-1-26','gen-2-7','gen-2-17','gen-4-1','gen-6-14','gen-22-9'}
 async def run_browser():
  async with async_playwright() as p:
   b=await p.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio']);rows=[]
   async def worker(w):
    page=await b.new_page(viewport={'width':270,'height':480},device_scale_factor=1);errors=[];page.on('pageerror',lambda e: errors.append(str(e)));await page.route('**/moments.html',lambda r:r.fulfill(status=200,content_type='text/html',body=html));await page.goto(f'http://127.0.0.1:{srv.server_port}/real-view/moments.html#noah~bare',wait_until='domcontentloaded');await page.wait_for_function('window.film && film.cur && document.querySelector("#stage").classList.contains("in")',timeout=90000);await page.evaluate('film.off=1');
    if w==0:
     synthetic=await page.evaluate('''()=>{const c=document.createElement('canvas');c.width=200;c.height=100;const g=c.getContext('2d');const measure=(flip)=>{g.fillStyle='white';g.fillRect(0,0,200,100);testSupport.set(true);testSupport.draw(g,[[[.25,.12],[.7,.1]]],0,0,0,flip,0,200,50,100);return [50,100,140,60,150].map(x=>g.getImageData(x,50,1,1).data[0])};return [measure(false),measure(true)]}''');assert synthetic[0][0]<160 and synthetic[0][2]<160 and synthetic[0][1]>250 and synthetic[1][3]<160 and synthetic[1][4]<160,synthetic;(out/'synthetic.json').write_text(json.dumps(synthetic))
    ids=await page.evaluate('film.SC.map(s=>s[0])');chosen=[(i,x) for i,x in enumerate(ids) if x in eligible|controls]
    for i,x in chosen[w::4]:
     try:
      res=await page.evaluate('''async i=>{film.t(0);await film.show(i);film.step(.731);const c=film.cur.shot?document.querySelector('#c').nextElementSibling:document.querySelector('#c');let data=[];for(const enabled of [false,true]){testSupport.set(enabled);film.draw();data.push(c.toDataURL('image/png'))}return {data,ground:!!film.cur.A?.groundSupport}}''',i)
      a=[Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGB') for v in res['data']];d=np.abs(np.asarray(a[0],np.float32)-np.asarray(a[1],np.float32));row={'id':x,'eligible':x in eligible,'runtime_has_support':res['ground'],'changed_fraction':float(np.any(d>0,axis=2).mean()),'mae':float(d.mean()),'errors':errors[:]};assert res['ground']==(x in eligible);assert not errors;errors.clear()
      if x in samples or x in controls:
       for j,im in enumerate(a):im.save(out/f'{x}-{j}.png')
     except Exception as e:row={'id':x,'error':str(e),'errors':errors[:]};errors.clear()
     rows.append(row)
    await page.close()
   await asyncio.gather(*(worker(i) for i in range(4)));await b.close();rows.sort(key=lambda r:r['id']);(out/'rows.json').write_text(json.dumps(rows,indent=2));assert len(rows)==len(eligible|controls);assert all('error' not in r and not r['errors'] for r in rows),[r for r in rows if 'error'in r or r['errors']];assert all(r['changed_fraction']==0 for r in rows if not r['eligible']),rows;print(json.dumps({'eligible':len(eligible),'controls':len(controls),'rendered':len(rows),'changed':sum(r['changed_fraction']>0 for r in rows),'max_changed_fraction':max(r['changed_fraction'] for r in rows)},indent=2))
 try:
  asyncio.run(run_browser())
 finally:
  srv.shutdown();srv.server_close()

if __name__=="__main__":main()
