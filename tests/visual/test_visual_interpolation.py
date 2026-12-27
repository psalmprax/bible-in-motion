"""Run from archive root, requires Python Playwright and PIL. Silent visual test."""
import argparse, base64, functools, io, json, os, pathlib, threading, http.server
from playwright.sync_api import sync_playwright
from PIL import Image
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root',required=True);ap.add_argument('--chromium',required=True);ap.add_argument('--patch',default=str(pathlib.Path(__file__).parent/'real-view/moments.html'));ap.add_argument('--output',default='visual-regression');a=ap.parse_args()
 out=pathlib.Path(a.output);out.mkdir(exist_ok=True,parents=True)
 class Quiet(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=a.root))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 url=f'http://127.0.0.1:{server.server_port}/real-view/moments.html'
 results={}
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--mute-audio'])
  for label in ('baseline','patched'):
   page=b.new_page(viewport={'width':430,'height':800},device_scale_factor=1)
   errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
   if label=='patched':
    # Instrument the same actual function for an isolated pixel assertion.
    html=pathlib.Path(a.patch).read_text().replace('function draw3(){','window.testBlendPose=blendPose;window.testMotion=sampleMotion;window.testCamera=cameraProfile;function draw3(){').replace('const sayText=t=>','window.testMouth={sayWord,mouthNow};const sayText=t=>')
    page.route('**/moments.html',lambda r:r.fulfill(status=200,content_type='text/html',body=html))
   page.goto(url+'#gen-1-26~bare',wait_until='domcontentloaded');page.wait_for_function('window.film && film.cur && document.querySelector("#stage").classList.contains("in")',timeout=90000);page.evaluate('film.off=1')
   if label=='patched':
    pix=page.evaluate("""()=>{const p=()=>{const c=document.createElement('canvas');c.width=2;c.height=1;return c};const a=p(),b=p(),x=a.getContext('2d'),y=b.getContext('2d');x.fillStyle='red';x.fillRect(0,0,1,1);y.fillStyle='blue';y.fillRect(1,0,1,1);const c=testBlendPose(a,b,.5,'actor',2,1);return Array.from(c.getContext('2d').getImageData(0,0,2,1).data)}""")
    assert pix[0]>250 and 126<=pix[3]<=129 and pix[6]>250 and 126<=pix[7]<=129,pix
    results['corrected_alpha_pixels']=pix
    page.emulate_media(reduced_motion='reduce')
    zero=page.evaluate("()=>{testMouth.sayWord('aaaa',performance.now()-100);return testMouth.mouthNow()}")
    assert zero==0,zero;results['reduced_motion_viseme']=zero;page.emulate_media(reduced_motion='no-preference')
    motion=page.evaluate('''()=>{const out={};const c={N:12,fps:12,smooth:true};for(const way of ['P','O','L']){const vals=[];for(let i=0;i<901;i++){const [a,b,f]=testMotion({...c,way},i/120);if(a<0||b<0||a>=12||b>=12||f<0||f>1)throw Error('timeline bounds');vals.push(a+f)}out[way]={first:vals[0],last:vals.at(-1),max:Math.max(...vals),min:Math.min(...vals),maxStep:Math.max(...vals.slice(1).map((v,i)=>Math.abs(v-vals[i]))),monotone:vals.every((v,i)=>!i||v>=vals[i-1])}}return out}''')
    assert motion['O']['monotone'] and motion['O']['first']==0 and motion['O']['last']==11,motion
    assert motion['P']['maxStep']<.16 and motion['P']['min']==0,motion
    results['timeline']=motion
    results['camera_profiles']=page.evaluate("()=>[testCamera('manger',true,true,4,false),testCamera('davidrun',false,false,4,true)]")

   rows=[]
   for id in ('gen-1-26','gen-2-17','gen-4-1','noah','redsea','den','birth','walk'):
    i=page.evaluate('(id)=>film.SC.findIndex(s=>s[0]===id)',id); assert i>=0
    data=page.evaluate("""async i=>{film.t(0);await film.show(i);film.step(.731);film.draw();const c=film.cur.shot?document.querySelector('#c').nextElementSibling:document.querySelector('#c');return c.toDataURL('image/png')}""",i)
    im=Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))); im.save(out/f'{label}-{id}.png')
    rows.append({'id':id,'size':im.size})
   if label=='patched':
    case=page.evaluate('''async()=>{const i=film.SC.findIndex(s=>s[0]==='gen-1-26');await film.show(i);const old=film.cur.A;await film.show(film.SC.findIndex(s=>s[0]==='gen-4-1'));await new Promise(r=>setTimeout(r,150));return {disposed:old.im===null&&old.F.length===0}}''')
    assert case['disposed'],case;results['actor_cache_cleanup']=case
   assert not errors,errors;results[label]=rows;page.close()
  b.close()
 print(json.dumps(results,indent=2));(out/'results.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
