"""Replays 11 scenes that use the three optional high-density pilot clips."""
import argparse,pathlib,json,http.server,functools,threading,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',required=True);p.add_argument('--chromium',required=True);p.add_argument('--patch',required=True);p.add_argument('--pilot',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 pilot=pathlib.Path(a.pilot)/'real-view';out=pathlib.Path(a.output);out.mkdir(exist_ok=True,parents=True)
 cfg=json.loads((pilot/'moments.json').read_text());targets={f'{s[0]}-{s[1]}-{s[2]}':s[4] for s in cfg['shots']if s[4] in ('adam','noahpray','manger')}
 class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
 src=pathlib.Path(a.root).resolve()
 srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(src)));threading.Thread(target=srv.serve_forever,daemon=True).start()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
  page=b.new_page(viewport={'width':430,'height':800},device_scale_factor=1);errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.route('**/moments.html',lambda r:r.fulfill(path=a.patch,content_type='text/html'))
  page.route('**/moments.json',lambda r:r.fulfill(path=str(pilot/'moments.json'),content_type='application/json'))
  for actor in ('adam','noahpray','manger'):
   path=pilot/'art'/f'h_{actor}.webp'
   page.route(f'**/art/h_{actor}.webp',lambda r,request,path=path:r.fulfill(path=str(path),content_type='image/webp'))
  page.goto(f'http://127.0.0.1:{srv.server_port}/real-view/moments.html#gen-1-26~bare');page.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);page.evaluate('film.off=1')
  results=[]
  for id,actor in targets.items():
   r=page.evaluate("""async id=>{film.t(0);await film.show(film.SC.findIndex(s=>s[0]===id));film.step(.731);film.draw();const A=film.cur.A,c=document.querySelector('#c').nextElementSibling;return {N:A.N,fps:A.fps,asset:film.cur.shot.s,data:c.toDataURL('image/png')}}""",id)
   assert r['asset']==actor and r['N']==cfg['hd'][actor][13]['n'] and r['fps']==cfg['hd'][actor][13]['fps']
   im=Image.open(io.BytesIO(base64.b64decode(r.pop('data').split(',')[1])));im.thumbnail((215,400));im.save(out/f'{id}.png')
   results.append({'id':id,**r})
  assert not errors,errors;b.close()
 (out/'results.json').write_text(json.dumps({'rendered':len(results),'errors':errors,'scenes':results},indent=2));print(len(results),errors)
if __name__=='__main__':main()
