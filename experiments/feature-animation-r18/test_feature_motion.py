"""Actual source-space motion oracle and browser entry point smoke."""
import functools,http.server,json,os,pathlib,re,threading
from playwright.sync_api import sync_playwright
from render_day5_semantic_v2 import motion,frame
from render_day5 import bird,fish,deform
import numpy as np
root=pathlib.Path(__file__).resolve().parents[2]/'real-view'
out=pathlib.Path(os.environ.get('BIBLE_FEATURE_OUT','feature-motion-evidence'));out.mkdir(parents=True,exist_ok=True)
report=motion.verify()
assert report['max_static_error']==0 and frame(48).size==(540,960)
for key,a,flag in [('bird',bird,False),('fish',fish,True)]:
 v=np.asarray(deform(a,.0,0,flag));w=np.asarray(deform(a,.18,0,flag))
 u=(a[1]-a[3])/a[4][0];anchored=(u>=.47)&(u<=.58) if not flag else u>=.4
 solid=(v[:,:,3]>200)&(w[:,:,3]>200)&anchored
 assert solid.any() and np.array_equal(v[solid],w[solid]) and np.any(v!=w)
 report['components'][key]={'anchored_pixels':int(solid.sum()),'local_changed_pixels':int(np.any(v!=w,axis=2).sum())}
class Local(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  rg=self.headers.get('Range');f=pathlib.Path(self.translate_path(self.path))
  if rg and f.is_file() and f.suffix=='.mp4':
   m=re.fullmatch(r'bytes=(\d+)-(\d*)',rg);size=f.stat().st_size
   if m:
    start=int(m.group(1));end=min(size-1,int(m.group(2)) if m.group(2) else size-1)
    if start>=size or end<start:self.send_error(416);return
    self.send_response(206);self.send_header('Content-type','video/mp4');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Range',f'bytes {start}-{end}/{size}');self.send_header('Content-Length',str(end-start+1));self.end_headers()
    try:
     with f.open('rb') as q:
      q.seek(start);remaining=end-start+1
      while remaining:
       d=q.read(min(65536,remaining))
       if not d:break
       self.wfile.write(d);remaining-=len(d)
    except (BrokenPipeError,ConnectionResetError):pass
    return
  return super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Local,directory=str(root)))
threading.Thread(target=srv.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{srv.server_port}'
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':430,'height':764},reduced_motion='reduce')
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto(url+'/moments.html#genesis-creation-r15',wait_until='domcontentloaded',timeout=30000)
 page.wait_for_function("window.film?.cur?.filmAsset==='genesis-creation-r15'",timeout=60000)
 assert page.locator('#featureStudy').is_visible()
 assert page.evaluate('film.SC.length')==565
 page.locator('#featureStudy').click()
 page.wait_for_url('**/film-preview-r18.html')
 page.wait_for_function("document.querySelector('video').readyState>=2",timeout=30000)
 metadata=page.locator('video').evaluate("v=>({width:v.videoWidth,height:v.videoHeight,duration:v.duration,muted:v.muted})")
 assert metadata['width']==540 and metadata['height']==960 and abs(metadata['duration']-5)<.05 and metadata['muted']
 page.locator('video').evaluate('v=>v.play()')
 page.wait_for_function("document.querySelector('video').currentTime>.3",timeout=15000)
 page.locator('video').evaluate('v=>v.pause()')
 page.screenshot(path=str(out/'actual-preview.png'))
 page.get_by_role('link',name='Back to the complete Genesis film').click()
 page.wait_for_function("window.film?.cur?.filmAsset==='genesis-creation-r15'",timeout=60000)
 assert page.evaluate('film.SC.length')==565
 assert page.locator('#feature3d').is_visible()
 page.locator('#feature3d').click()
 page.wait_for_url('**/film-preview-r21-3d.html')
 page.wait_for_function("document.querySelector('video').readyState>=2",timeout=30000)
 native3d=page.locator('video').evaluate("v=>({width:v.videoWidth,height:v.videoHeight,duration:v.duration,muted:v.muted})")
 assert native3d['width']==360 and native3d['height']==640 and abs(native3d['duration']-2)<.05 and native3d['muted']
 page.locator('video').evaluate('v=>v.play()')
 page.wait_for_function("document.querySelector('video').currentTime>.2",timeout=15000)
 page.locator('video').evaluate('v=>v.pause()')
 page.screenshot(path=str(out/'actual-native-3d-preview.png'))
 page.get_by_role('link',name='Back to the complete Genesis film').click()
 page.wait_for_function("window.film?.cur?.filmAsset==='genesis-creation-r15'",timeout=60000)
 assert page.evaluate('film.SC.length')==565
 report['native_3d_preview']={'metadata':native3d,'actual_playback':True,'back_link':True}
 b.close()
assert not errors,errors
report['browser']={'metadata':metadata,'original_route_count':565,'actual_playback':True,'back_link':True,'page_errors':errors}
(out/'receipt.json').write_text(json.dumps(report,indent=2))
srv.shutdown()
