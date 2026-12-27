"""Silent side-by-side actual app motion comparison for Genesis 1:26."""
import argparse,pathlib,json,http.server,functools,threading,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',required=True);p.add_argument('--chromium',required=True);p.add_argument('--patch',required=True);p.add_argument('--pilot',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 pilot=pathlib.Path(a.pilot)/'real-view';out=pathlib.Path(a.output);out.mkdir(exist_ok=True,parents=True)
 class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
 src=pathlib.Path(a.root).resolve()
 srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(src)));threading.Thread(target=srv.serve_forever,daemon=True).start()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
  for style in ('r2','flow'):
   page=b.new_page(viewport={'width':270,'height':480},device_scale_factor=1);errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
   page.route('**/moments.html',lambda r:r.fulfill(path=a.patch,content_type='text/html'))
   if style=='flow':
    page.route('**/moments.json',lambda r:r.fulfill(path=str(pilot/'moments.json'),content_type='application/json'))
    page.route('**/art/h_adam.webp',lambda r:r.fulfill(path=str(pilot/'art/h_adam.webp'),content_type='image/webp'))
   page.goto(f'http://127.0.0.1:{srv.server_port}/real-view/moments.html#gen-1-26~bare');page.wait_for_function('window.film&&film.cur&&document.querySelector("#stage").classList.contains("in")',timeout=90000);page.evaluate('film.off=1');page.evaluate("async()=>{film.t(0);await film.show(film.SC.findIndex(s=>s[0]==='gen-1-26'))}")
   for k in range(72):
    data=page.evaluate("""k=>{film.t(k/24);film.draw();return document.querySelector('#c').nextElementSibling.toDataURL('image/png')}""",k)
    Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))).save(out/f'{style}-{k:03}.png')
   assert not errors,errors;page.close()
  b.close()
 for k in range(72):
  c=Image.new('RGB',(540,512),'#151515');d=ImageDraw.Draw(c)
  for i,s in enumerate(('r2','flow')):
   im=Image.open(out/f'{s}-{k:03}.png');c.paste(im,(i*270,32))
  d.text((10,10),'R2: original 8 fps source',fill='white');d.text((280,10),'R3: optical flow 16 fps',fill='white')
  c.save(out/f'comparison-{k:03}.png')
if __name__=='__main__':main()
