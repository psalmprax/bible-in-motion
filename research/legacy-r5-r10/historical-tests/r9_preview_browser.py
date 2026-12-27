"""Private preview test, independent of production routes. Run explicitly."""
import argparse,functools,http.server,threading,pathlib,json
from playwright.sync_api import sync_playwright
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=pathlib.Path,required=True);p.add_argument('--chromium',default='/usr/bin/chromium');a=p.parse_args()
 root=a.root.resolve();research='research/r9/landscape/'
 class Quiet(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
 threading.Thread(target=server.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox','--mute-audio'])
   url=f'http://127.0.0.1:{server.server_port}/{research}preview.html'
   page=browser.new_page(viewport={'width':430,'height':800})
   page.goto(url);page.wait_for_function("document.querySelector('#status').textContent.startsWith('Verified still')")
   assert page.locator('#hero').evaluate('(im)=> im.complete && im.naturalWidth > 0')
   original=json.loads((root/research/'preview-manifest.json').read_text())
   has_video=original.get('video',{}).get('status')=='PASS_DECODE'
   if has_video:
    page.locator('#play').wait_for(state='visible');page.locator('#play').click()
    page.wait_for_function("document.querySelector('#clip').readyState>=2")
    assert page.locator('#clip').evaluate('(v)=>v.videoWidth>0 && v.duration>0')
    page.locator('#still').click()
    assert page.locator('#hero').is_visible() and page.locator('#clip').is_hidden()
    page.route('**/preview-manifest.json',lambda route:route.fulfill(json={**original,'video':{**original['video'],'sha256':'0'*64}}))
    page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Motion integrity check failed')")
    assert page.locator('#hero').is_visible() and page.locator('#play').is_hidden()
    page.unroute('**/preview-manifest.json')
   page.route('**/preview-manifest.json',lambda route:route.fulfill(json={**original,'image':{**original['image'],'sha256':'0'*64}}))
   page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Research preview is unavailable')")
   assert page.locator('#hero').is_hidden()
   page.unroute('**/preview-manifest.json')
   page.route('**/preview-manifest.json',lambda route:route.fulfill(json={**original,'image':{**original['image'],'path':'../../real-view/moments.html'}}))
   page.reload();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Research preview is unavailable')")
   assert page.locator('#hero').is_hidden()
   browser.close()
  print(json.dumps({'status':'PASS','valid_still':True,'wrong_digest_rejected':True,'path_escape_rejected':True,'video_and_invalid_video_checked':has_video,'production_changes':False}))
 finally:server.shutdown();server.server_close()
if __name__=='__main__':main()
