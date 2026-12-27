"""One serial Chrome page; actual local research videos only, production unchanged."""
import argparse,copy,functools,http.server,threading,pathlib,json,hashlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[2]

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,default=ROOT);p.add_argument('--chromium',required=True);p.add_argument('--out',type=pathlib.Path);a=p.parse_args()
 root=a.root.resolve();research='research/r10/qa/'
 class Quiet(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
  def copyfile(self,source,outputfile):
   try:super().copyfile(source,outputfile)
   except (BrokenPipeError,ConnectionResetError):pass
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 manifest=json.loads((root/research/'study-manifest.json').read_text())
 report={'status':'PASS','viewport_studies':[],'negative_controls':[],'production_changed':False,'source_sha256':{name:hashlib.sha256((root/research/name).read_bytes()).hexdigest() for name in ('study-manifest.json','preview.html','preview.js')}}
 try:
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--mute-audio','--disable-dev-shm-usage'])
   report['browser_version']=browser.version
   url=f'http://127.0.0.1:{server.server_port}/{research}preview.html'
   page=browser.new_page(viewport={'width':320,'height':568},reduced_motion='reduce')
   page.set_default_timeout(12000)
   errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
   for width,height in [(320,568),(430,800),(768,1024),(1366,768)]:
    page.set_viewport_size({'width':width,'height':height});page.goto(url)
    page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
    for i,r in enumerate(manifest['records']):
     if i:page.locator('#study').select_option(str(i))
     lead='Verified still' if r['kind']=='image' else 'Verified silent motion'
     page.wait_for_function("(lead)=>document.querySelector('#status').textContent.startsWith(lead)",arg=lead)
     assert page.locator('#caption').text_content().startswith(r['title'])
     assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(width,r['study_id'])
     selected=page.locator('#image' if r['kind']=='image' else '#video')
     assert selected.is_visible()
     if r['kind']=='video':
      observed=selected.evaluate('(v)=>({resolution:[v.videoWidth,v.videoHeight],duration:v.duration,paused:v.paused,muted:v.muted})')
      assert observed['resolution']==r['resolution'] and abs(observed['duration']-r['duration_seconds'])<.05 and observed['paused'] and observed['muted'],observed
      # Real playback advances the decoder; neither silent video starts automatically.
      page.locator('#play').click()
      page.wait_for_function('document.querySelector("#video").currentTime>0.1')
      selected.evaluate('(v)=>v.pause()')
     else:
      observed=selected.evaluate('(i)=>({resolution:[i.naturalWidth,i.naturalHeight]})')
      assert observed['resolution']==r['resolution']
     report['viewport_studies'].append({'viewport':[width,height],'study_id':r['study_id'],'kind':r['kind'],'observed':observed,'horizontal_overflow':False,'playback_exercised':r['kind']=='video'})
   # Explicit R9 motion fallback must select its own still, not the later R10 portrait.
   old_motion_index=next(i for i,r in enumerate(manifest['records']) if r['study_id']=='noah-r9-motion')
   page.locator('#study').select_option(str(old_motion_index))
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified silent motion')")
   page.locator('#still').click()
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   assert page.locator('#study').input_value()=='2' and page.locator('#video').is_hidden()
   assert page.locator('#study').evaluate('(s)=>document.activeElement===s')
   report['negative_controls'].append('return_to_distinct_still_restores_focus')
   r10_motion_index=next(i for i,r in enumerate(manifest['records']) if r['study_id']=='noah-r10-motion')
   r10_still_index=next(i for i,r in enumerate(manifest['records']) if r['study_id']=='noah-r10-still')
   page.locator('#study').select_option(str(r10_motion_index))
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified silent motion')")
   page.locator('#still').click()
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   assert page.locator('#study').input_value()==str(r10_still_index) and page.locator('#video').is_hidden()
   report['negative_controls'].append('R10_motion_uses_its_own_still')
   cascade_motion_index=next(i for i,r in enumerate(manifest['records']) if r['study_id']=='eden-r10-cascade-motion')
   cascade_still_index=next(i for i,r in enumerate(manifest['records']) if r['study_id']=='eden-r10-cascade-still')
   page.locator('#study').select_option(str(cascade_motion_index))
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified silent motion')")
   page.locator('#still').click()
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   assert page.locator('#study').input_value()==str(cascade_still_index) and page.locator('#video').is_hidden()
   report['negative_controls'].append('R10_cascade_uses_its_own_still')


   def reject(name,mutate,index=1,expected='Research output unavailable'):
    altered=copy.deepcopy(manifest);mutate(altered['records'][index]);page.route('**/study-manifest.json',lambda route:route.fulfill(json=altered))
    try:
     page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
     if index:page.locator('#study').select_option(str(index))
     page.wait_for_function("(v)=>document.querySelector('#status').textContent.startsWith(v)",arg=expected)
     assert page.locator('#video').is_hidden() and page.locator('#play').is_hidden()
     if index and page.locator('#still').is_visible():
      page.locator('#still').click();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
     report['negative_controls'].append(name)
    finally:page.unroute('**/study-manifest.json')
   reject('video_hash_mismatch',lambda r:r.update(sha256='0'*64))
   reject('receipt_hash_mismatch',lambda r:r['receipt'].update(sha256='0'*64))
   reject('video_dimensions_mismatch',lambda r:r.update(resolution=[1,1]))
   reject('video_duration_mismatch',lambda r:r.update(duration_seconds=2.0,frames=16))
   reject('video_byte_length_mismatch',lambda r:r.update(bytes=r['bytes']+1))
   reject('video_path_escape',lambda r:r.update(path='research/r9/../r9/landscape/motion-v7/Eden-R9-motion.mp4'))
   reject('external_url',lambda r:r.update(path='https://invalid.example/video.mp4'))
   # Same-origin redirect rejected before decoding, rather than silently accepting redirected content.
   actual=manifest['records'][1]['path'];page.route('**/'+actual,lambda route:route.fulfill(status=302,headers={'Location':'/real-view/moments.html'}))
   page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   page.locator('#study').select_option('1');page.wait_for_function("document.querySelector('#status').textContent.startsWith('Research output unavailable')")
   assert page.locator('#video').is_hidden();report['negative_controls'].append('redirect_refused')
   page.unroute('**/'+actual)
   # Rapid study switching must not show stale results or resume old video.
   page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   page.evaluate("()=>{const s=document.querySelector('#study');for(const i of [1,3,2]){s.value=String(i);s.dispatchEvent(new Event('change'));}}")
   page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   assert page.locator('#caption').text_content().startswith(manifest['records'][2]['title']) and page.locator('#video').is_hidden()
   report['negative_controls'].append('rapid_switch_no_stale_media')
   # Cross-scene fallback links must be refused at manifest admission.
   altered=copy.deepcopy(manifest)
   altered['records'][r10_motion_index]['related_still_id']='eden-v6-still'
   page.route('**/study-manifest.json',lambda route:route.fulfill(json=altered))
   page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Research preview unavailable')")
   assert page.locator('#video').is_hidden() and page.locator('#play').is_hidden()
   page.unroute('**/study-manifest.json')
   report['negative_controls'].append('cross_scene_related_still_refused')

   assert not errors,errors
   report['page_errors']=errors;browser.close()
 finally:server.shutdown();server.server_close()
 if a.out:a.out.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({'status':report['status'],'viewport_studies':len(report['viewport_studies']),'actual_video_playbacks':sum(x['playback_exercised'] for x in report['viewport_studies']),'negative_controls':len(report['negative_controls']),'page_errors':len(report['page_errors'])}))
if __name__=='__main__':main()
