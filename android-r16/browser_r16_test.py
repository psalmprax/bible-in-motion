"""Actual offline packaged web routes and Android-host bridge doubles (not device run)."""
import argparse,functools,threading,http.server,pathlib,json,re
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser()
p.add_argument('webroot',type=pathlib.Path);p.add_argument('out',type=pathlib.Path)
p.add_argument('--chromium',default='/tmp/bible-r15/chromium')
a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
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
      while remaining>0:
       d=q.read(min(65536,remaining))
       if not d:break
       self.wfile.write(d);remaining-=len(d)
    except (BrokenPipeError,ConnectionResetError):pass
    return
  return super().do_GET()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Local,directory=str(a.webroot.resolve())))
threading.Thread(target=srv.serve_forever,daemon=True).start();u=f'http://127.0.0.1:{srv.server_port}'
mock="""
window.BIMTest={screens:[],speech:[],records:[],current:null};
window.AndroidHost={screen(a,b){BIMTest.screens.push([a,b])}};
window.AndroidVoice={
 getVoices(){return JSON.stringify([{name:'Installed offline test voice',voiceURI:'mock-offline-en',lang:'en-US',localService:true}])},
 speak(id,text,voice,rate){BIMTest.speech.push({id,text,voice,rate});setTimeout(()=>window.BIMNativeSpeechEvent?.(id,'start',0),20);setTimeout(()=>window.BIMNativeSpeechEvent?.(id,'boundary',6),80);setTimeout(()=>window.BIMNativeSpeechEvent?.(id,'end',text.length),10000)},cancel(){}
};
window.AndroidFiles={begin(name,mime){BIMTest.current={name,mime,part:[]};return true},part(b64){BIMTest.current.part.push(atob(b64));return true},end(share){BIMTest.records.push({...BIMTest.current,share});return true},down(){return true},abort(){BIMTest.current=null},text(t){BIMTest.records.push({text:t})}};
"""
errors=[];external=[];http_errors=[];responses=[];resource_urls=[];result={}
def enforce(route):
 if route.request.url.startswith(u):route.continue_()
 else:external.append(route.request.url);route.abort()
def attach(page):
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('response',lambda r:(responses.append(r.status),resource_urls.append(r.url.replace(u,'')),http_errors.append([r.url,r.status]) if r.status>=400 else None))
def wait(page,expression,timeout=30000):
 page.wait_for_function(expression,polling=100,timeout=timeout)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--disable-gpu','--mute-audio'])
 c=b.new_context(viewport={'width':430,'height':800},reduced_motion='reduce')
 c.route('**/*',enforce);c.add_init_script("sessionStorage.setItem('no3d','1')")
 rows=[]
 for ident,kind in [('gen-1-26','composite'),('gen-4-10','composite'),('noah','bespoke'),('redsea','bespoke')]:
  page=c.new_page();attach(page);page.goto(u+'/moments.html#'+ident,wait_until='domcontentloaded',timeout=20000)
  wait(page,"window.film?.cur?.r16 && film.cur.r16.lastFrame",45000)
  r=page.evaluate("""()=>{const x=film.cur.r16;return {id:x.id,kind:x.kind,plateId:x.plateId,assetPath:x.assetPath,actor:x.actor,profileId:x.profileId,lastFrame:!!x.lastFrame,legacyShot:!!film.cur.shot,sceneCount:film.SC.length}}""")
  assert r['id']==ident and r['kind']==kind and r['lastFrame'] and r['sceneCount']==565,r
  assert 'cinema-r16/' in r['assetPath'],r
  if kind=='composite':assert r['legacyShot'],r
  rows.append(r)
  if ident=='gen-1-26':
   page.evaluate("document.querySelector('#classicView').click()")
   wait(page,"location.search.includes('classic=1')&&window.film?.cur?.shot&&!film.cur.r16")
   page.evaluate("document.querySelector('#classicView').click()")
   wait(page,"!location.search.includes('classic=1')&&window.film?.cur?.r16?.id==='gen-1-26'")
   result['actual_classic_toggle_roundtrip']=True
  page.close()
 result['default_renderer_routes']=rows
 assert '/cinema-r16/motion/h_abeldown-mid.webp' in resource_urls,resource_urls
 result['actual_actor_flow_sidecar_loaded']='/cinema-r16/motion/h_abeldown-mid.webp'
 page=c.new_page();attach(page);page.goto(u+'/moments.html?classic=1#gen-1-26',wait_until='domcontentloaded',timeout=20000)
 wait(page,'window.film?.cur?.shot')
 assert page.evaluate('!film.cur.r16')
 result['explicit_classic_fallback']=True;page.close()
 page=c.new_page();attach(page);page.goto(u+'/moments.html#genesis-creation-r15',wait_until='domcontentloaded',timeout=20000)
 wait(page,"window.film?.cur?.filmAsset==='genesis-creation-r15'")
 wait(page,"film.cur.movie.readyState>=1")
 assert page.evaluate("film.SC.length===565&&film.cur.movie.videoWidth===540")
 page.evaluate("document.querySelector('#filmPlay').click()")
 wait(page,"film.cur.movie.currentTime>.25&&film.cur.movie.readyState>=2")
 page.evaluate("document.querySelector('#filmPlay').click()")
 wait(page,'film.cur.movie.paused')
 meta=json.loads((a.webroot/'films/genesis-creation-r15.json').read_text())
 cues=[]
 for q in [meta['cues'][0],meta['cues'][4],meta['cues'][-1]]:
  t=(q['start_ms']+q['end_ms'])/2000
  page.evaluate("(t)=>film.cur.movie.currentTime=t",t)
  page.wait_for_function("([q,t])=>!film.cur.movie.seeking&&Math.abs(film.cur.movie.currentTime-t)<.1&&document.querySelector('#s1').textContent===q.label&&document.querySelector('#cap').textContent.includes(q.caption)",arg=[q,t],polling=100,timeout=20000)
  cues.append({'reference':q['reference'],'seek':t})
 result['real_prior_r15_film_play_pause_and_seek']=cues
 page.close();c.close()
 # Exact host-patched app entry with mock native interfaces. Disable only
 # continuous TOP-LEVEL rendering for deterministic functional flows.
 c=b.new_context(viewport={'width':393,'height':852},is_mobile=True,has_touch=True,device_scale_factor=1,reduced_motion='reduce')
 c.route('**/*',enforce);c.add_init_script("sessionStorage.setItem('no3d','1');if(window===window.top){window.requestAnimationFrame=()=>1;window.cancelAnimationFrame=()=>{}}");c.add_init_script(mock)
 page=c.new_page();attach(page);page.goto(u+'/index.html',wait_until='domcontentloaded',timeout=30000)
 wait(page,"document.querySelector('#ncin')?.textContent==='565 scenes'",45000)
 assert page.evaluate("document.documentElement.classList.contains('native-android')")
 # Exactly the same JS entrypoint as native Android Home/Films button invokes.
 page.evaluate("window.libOpen('cine')")
 wait(page,"document.querySelectorAll('#shelf button.pic').length===565")
 count=page.evaluate("document.querySelectorAll('#shelf button.pic').length")
 result['native_cinema_entry_count']=count
 page.evaluate("""()=>[...document.querySelectorAll('#shelf button.pic')].find(x=>x.textContent.includes('Genesis 1:26')).click()""")
 wait(page,"document.querySelector('#gm iframe')?.getAttribute('src')==='moments.html#gen-1-26'")
 wait(page,"document.querySelector('#gm iframe')?.contentWindow?.film?.cur?.r16?.id==='gen-1-26'")
 result['native_cinema_entry_default_route']='gen-1-26'
 assert page.evaluate('BIMNativeBack()')
 wait(page,"document.querySelector('#gm').hidden")
 # Existing host bridge functionality: save backup, return to home and use story transport.
 page.evaluate("window.BIMNativeBack();document.querySelector('#tmine').click()")
 wait(page,"!document.querySelector('#mine').hidden")
 page.evaluate("[...document.querySelectorAll('#mine button')].find(b=>b.textContent==='Back up to a file').click()")
 wait(page,"BIMTest.records.some(x=>x.name==='bible-in-motion-backup.json')")
 backup=page.evaluate("BIMTest.records.find(x=>x.name==='bible-in-motion-backup.json')")
 assert json.loads(''.join(backup['part']))['app']=='bible-in-motion'
 result['existing_native_backup_bridge']=True
 page.evaluate("BIMNativeBack();document.querySelector('#play1').click()")
 wait(page,"!document.querySelector('#story').hidden && document.querySelector('#cap').textContent.trim().length>0",45000)
 wait(page,"BIMTest.speech.length>0")
 page.evaluate("document.querySelector('#native-play-pause').click()")
 assert page.evaluate("document.querySelector('#native-play-pause').textContent")== 'Play'
 assert page.evaluate('BIMNativeBack()')
 wait(page,"!document.querySelector('#reader').hidden")
 result['existing_native_tts_story_transport_reader']=True
 page.close();c.close();b.close()
result.update(page_errors=errors,external_attempts=external,http_errors=http_errors,local_response_count=len(responses),physical_android='not tested')
(a.out/'browser-r16-result.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
print(json.dumps(result,indent=2,ensure_ascii=False))
assert not errors and not external and not http_errors,result
