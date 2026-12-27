"""Local actual web movie, seek/cue, catalogue and previous film integration checks."""
import argparse,functools,threading,http.server,pathlib,json,re,os
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,default=pathlib.Path(__file__).parents[1]/'repo/real-view');p.add_argument('--chromium',required=True);p.add_argument('--output',type=pathlib.Path,required=True);p.add_argument('--main-entry',action='store_true');a=p.parse_args();a.output.mkdir(exist_ok=True,parents=True)
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  # Python's simple local server does not implement byte ranges. Actual media
  # seeking requires 206 for non-buffered positions, as a proper server offers.
  rg=self.headers.get('Range');p=pathlib.Path(self.translate_path(self.path))
  if rg and p.is_file() and p.suffix=='.mp4':
   m=re.fullmatch(r'bytes=(\d+)-(\d*)',rg);size=p.stat().st_size
   if m:
    start=int(m.group(1));end=min(size-1,int(m.group(2)) if m.group(2) else size-1)
    if start>=size or end<start:self.send_error(416);return
    self.send_response(206);self.send_header('Content-type','video/mp4');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Range',f'bytes {start}-{end}/{size}');self.send_header('Content-Length',str(end-start+1));self.end_headers()
    try:
     with p.open('rb') as f:
      f.seek(start);remaining=end-start+1
      while remaining>0:
       data=f.read(min(65536,remaining))
       if not data:break
       self.wfile.write(data);remaining-=len(data)
    except (BrokenPipeError,ConnectionResetError):pass
    return
  return super().do_GET()
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(a.root)));threading.Thread(target=s.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{s.server_port}'
meta=json.load(open(a.root/'films/genesis-creation-r15.json'));rows=[];errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--disable-gpu','--mute-audio']);page=b.new_page(viewport={'width':430,'height':800},reduced_motion='reduce');page.on('pageerror',lambda e:errs.append(str(e)));page.add_init_script("sessionStorage.setItem('no3d','1')");page.goto(u+'/moments.html#genesis-creation-r15',wait_until='domcontentloaded');page.wait_for_function("window.film?.cur?.filmAsset==='genesis-creation-r15'",timeout=30000);page.wait_for_function("film.cur.movie.readyState>=1");assert page.evaluate('film.SC.length')==565;assert page.evaluate('film.cur.movie.paused');assert page.locator('#filmTimeline').is_visible();
 page.locator('#filmPlay').click();page.wait_for_function('film.cur.movie.currentTime>.25&&film.cur.movie.readyState>=2',timeout=30000);assert page.evaluate('film.cur.movie.videoWidth')==540;page.locator('#filmPlay').click();page.wait_for_function('film.cur.movie.paused===true')
 for i,c in enumerate(meta['cues']):
  t=(c['start_ms']+c['end_ms'])/2000;page.evaluate('(t)=>{film.cur.movie.currentTime=t}',t);page.wait_for_function("([c,t])=>!film.cur.movie.seeking&&Math.abs(film.cur.movie.currentTime-t)<.1&&document.querySelector('#s1').textContent===c.label&&document.querySelector('#cap').textContent.includes(c.caption)",arg=[c,t],timeout=15000);r=page.evaluate('({current:film.cur.movie.currentTime,top:document.querySelector("#s1").textContent,caption:document.querySelector("#cap").textContent})');assert c['reference'] in r['caption'];rows.append({'expected':c['reference'],'seek':t,'runtime':r});
  if i in (0,2,4,6,8,9):page.screenshot(path=str(a.output/f'cue-{i:02d}.png'))
 # Regression: moving to old physical film pauses the long movie; 9s play-all timer no longer cuts films.
 assert page.evaluate('film.cur.movie.loop')==False
 page.evaluate("async()=>{const v=film.cur.movie;await film.show(film.SC.findIndex(x=>x[0]==='genesis-land-r14'));if(!v.paused)throw Error('old video continued');}");assert page.evaluate("film.cur.filmAsset==='genesis-land-r14'");assert not page.locator('#filmTimeline').is_visible();page.evaluate("async()=>await film.show(film.SC.findIndex(x=>x[0]==='creation-land'))");assert page.evaluate('film.cur.creation===2');assert not errs,errs;page.close();result={'actual_local_moments_entry':True,'catalogue_count':565,'native_h264_play_pause':True,'seek_cue_checks':rows,'old_r14_3d_and_r13_route_retained':True,'page_errors':errs,'physical_android':'not tested'}
 if a.main_entry:
  q=b.new_page(viewport={'width':320,'height':640},reduced_motion='reduce');q.on('pageerror',lambda e:errs.append(str(e)));q.add_init_script("sessionStorage.setItem('no3d','1');const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>setTimeout(()=>r(f),200)");q.goto(u+'/index.html',wait_until='commit',timeout=20000);q.wait_for_function("document.querySelector('#ncin')?.textContent==='565 scenes'",timeout=90000);q.evaluate("document.querySelector('#great').click()");q.wait_for_function("document.querySelector('#shelf')?.textContent.includes('In the Beginning')",timeout=30000);q.evaluate("Array.from(document.querySelectorAll('#shelf button')).find(e=>e.textContent.includes('In the Beginning · Genesis 1:1–31')).click()");q.wait_for_function("document.querySelector('#gm iframe')?.getAttribute('src')==='moments.html#genesis-creation-r15'",timeout=30000);q.wait_for_function("document.querySelector('#gm iframe')?.contentWindow?.film?.cur?.filmAsset==='genesis-creation-r15'",timeout=30000);q.evaluate("document.querySelector('#gm iframe').contentDocument.querySelector('#filmPlay').click()");q.wait_for_function("document.querySelector('#gm iframe')?.contentWindow?.film?.cur?.movie?.currentTime>.25",timeout=30000);q.screenshot(path=str(a.output/'main-entry.png'));result['main_index_entry']='actual DOM-handler smoke passed, 200ms RAF throttle, reduced motion';q.close()
 b.close()
(a.output/'runtime-receipt.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps({k:v if k!='seek_cue_checks' else len(v) for k,v in result.items()},ensure_ascii=False))
