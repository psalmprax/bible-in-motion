"""Actual local moments entry-point audit for original 557 scene IDs.
Baseline uses one representative composite per environment plus 13 bespoke.
Final covers all original IDs at low resolution, separate default GPU smoke.
"""
import asyncio,threading,http.server,functools,os,time,json,base64,io,pathlib,argparse
from playwright.async_api import async_playwright
from PIL import Image
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--root',required=True);ap.add_argument('--output',required=True);ap.add_argument('--chromium',default='/tmp/bible-r15/chromium');ap.add_argument('--mode',choices=['canvas','webgl'],default='canvas');ap.add_argument('--representative',action='store_true');ap.add_argument('--classic',action='store_true');ap.add_argument('--require-r16',action='store_true');ap.add_argument('--available-only',action='store_true');ap.add_argument('--workers',type=int,default=4);ap.add_argument('--width',type=int,default=180);ap.add_argument('--ids');a=ap.parse_args()
ROOT=pathlib.Path(a.root).resolve();OUT=pathlib.Path(a.output);OUT.mkdir(exist_ok=True,parents=True)
j=json.loads((ROOT/'real-view/moments.json').read_text())
bes=[k for k in j if k not in ('books','plates','hd','shots')]
shot=[{'id':f'{s[0]}-{s[1]}-{s[2]}','plate':s[3],'actor':s[4],'kind':'composite'} for s in j['shots']]
assert len(shot)==544 and len(bes)==13
if a.representative:
 seen=set();shot=[s for s in shot if not(s['plate'] in seen or seen.add(s['plate']))]
targets=[{'id':k,'kind':'bespoke'} for k in bes]+shot
if a.ids:
 selected=set(a.ids.split(','));targets=[t for t in targets if t['id'] in selected];assert len(targets)==len(selected),selected
if a.available_only:targets=[t for t in targets if (ROOT/'real-view'/'cinema-r16'/('plates' if t['kind']=='composite' else 'bespoke')/((t['plate'] if t['kind']=='composite' else t['id'])+'.webp')).is_file()]
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(ROOT)));threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
  async def worker(w):
   page=await b.new_page(viewport={'width':a.width,'height':round(a.width*16/9)},device_scale_factor=1)
   if a.mode=='canvas':await page.add_init_script("sessionStorage.setItem('no3d','1')")
   errs=[];bad=[]
   page.on('pageerror',lambda e: errs.append(str(e)))
   page.on('response',lambda r: bad.append([r.url,r.status]) if r.status>=400 else None)
   await page.goto(f'http://127.0.0.1:{srv.server_port}/real-view/moments.html'+('?classic=1' if a.classic else '')+'#noah~bare',wait_until='domcontentloaded',timeout=90000)
   await page.wait_for_function('window.film && film.cur && document.querySelector("#stage").classList.contains("in")',timeout=90000)
   await page.evaluate('film.off=1')
   ids=await page.evaluate('film.SC.map(s=>s[0])')
   for target in targets[w::a.workers]:
    start=time.monotonic();row=dict(target)
    try:
     i=ids.index(target['id'])
     data=await page.evaluate('''async ({i,id})=>{film.t(0);await film.show(i);const out=[];for(const dt of [.45,1.35]){film.step(dt);film.draw();const candidates=[...document.querySelectorAll('#stage canvas')].filter(c=>{let s=getComputedStyle(c);return s.display!='none'&&s.visibility!='hidden'&&Number(s.opacity)>0&&c.width>1&&c.height>1});const canvas=candidates[candidates.length-1];if(!canvas)throw Error('no visible render canvas');out.push(canvas.toDataURL('image/png'))}return {out,flags:{shot:!!film.cur.shot,matte:!!(film.cur.r16Matte||film.cur.r16matte||film.cur.bespokeR16||film.cur.matteR16),keys:Object.keys(film.cur),r16:film.cur.r16||null,route:film.cur.r16Route||film.cur.r16?.id||film.cur.r16?.route||null,caption:document.querySelector('#cap').textContent.slice(0,120),stageIn:document.querySelector('#stage').classList.contains('in')},count:film.SC.length}}''',{'i':i,'id':target['id']})
     imgs=[]
     for ix,uri in enumerate(data['out']):
      im=Image.open(io.BytesIO(base64.b64decode(uri.split(',')[1]))).convert('RGB');im.thumbnail((135,240));im.save(OUT/f"{target['id']}-{ix}.jpg",quality=81);imgs.append(np.array(im,dtype=np.float32))
     if a.require_r16:
      info=data['flags'].get('r16')
      expected=f"cinema-r16/plates/{target['plate']}.webp" if target['kind']=='composite' else f"cinema-r16/bespoke/{target['id']}.webp"
      assert info and info['id']==target['id'] and info['kind']==target['kind'] and info['assetPath']==expected,(target,info)
     delta=float(np.mean(np.abs(imgs[0]-imgs[1])));lum=imgs[0]@np.array([.2126,.7152,.0722]);row.update(mean_luma=round(float(lum.mean()),2),dark_fraction=round(float((lum<16).mean()),4),motion_mae=round(delta,3),pixel_std=round(float(lum.std()),3),flags=data['flags'],catalogue=data['count'])
    except Exception as e:row['error']=str(e)[:500]
    row.update(seconds=round(time.monotonic()-start,3),page_errors=errs[:],http_errors=bad[:]);errs.clear();bad.clear()
    with open(OUT/f'worker{w}.jsonl','a') as f:f.write(json.dumps(row)+'\n')
   await page.close()
  await asyncio.gather(*(worker(i) for i in range(a.workers)));await b.close()
asyncio.run(main())
rows=[]
for f in OUT.glob('worker*.jsonl'):rows.extend(json.loads(l) for l in f.read_text().splitlines() if l)
summary={'target_count':len(targets),'completed':len(rows),'errors':sum(bool(x.get('error') or x['page_errors'] or x['http_errors']) for x in rows),'non_static':sum(x.get('motion_mae',0)>.05 for x in rows),'black_or_flat':sum(x.get('pixel_std',0)<2 for x in rows),'mode':a.mode,'rows':rows}
(OUT/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps({k:v for k,v in summary.items() if k!='rows'},indent=2))
