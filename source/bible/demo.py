import asyncio,sys,base64,subprocess,time
from playwright.async_api import async_playwright
# demo.py audio|frames book-ch first last : the app's own film maker, once in real time for sound and once frame by frame for the picture
mode,pg,a,z=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':180,'height':320},accept_downloads=True);x=await c.new_page();x.on('pageerror',lambda e:print('ERR',e))
        s=open('plus.js').read().replace("$('mkgo').onclick=()=>make(...opts.r)",f"$('mkgo').onclick=()=>make({a-1},{z-1})")
        if mode=='audio':s=s.replace("tall:[720,1280]","tall:[144,256]")
        else:s=s.replace("const lo=E.sharp<.75||E.lite?.62:1","const lo=.8")
        await x.route('**/plus.js',lambda r:r.fulfill(body=s,content_type='text/javascript'))
        if mode!='audio':
            await x.clock.install()
            await x.add_init_script("window.MediaRecorder=class{static isTypeSupported(){return true}constructor(){this.state='inactive'}start(){this.state='recording'}stop(){this.state='inactive';window.OVER=1}};")
        await x.goto('http://localhost:8124/pub/index.html#'+pg)
        for _ in range(12):
            await x.wait_for_timeout(300) if mode=='audio' else (await x.clock.run_for(300),await asyncio.sleep(.6))
        n=await x.evaluate("document.querySelectorAll('#read p').length");print('verses',n)
        if mode!='audio':
            await x.clock.pause_at((await x.evaluate('Date.now()'))/1000+1)
        await x.evaluate("document.getElementById('vid').click();document.getElementById('mkgo').click()")
        if mode=='audio':
            await x.wait_for_selector('#out:not([hidden])',timeout=280000)
            async with x.expect_download() as d:await x.evaluate("document.getElementById('outd').click()")
            await (await d.value).save_as('demo-a.webm')
        else:
            await asyncio.sleep(2);ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','demo-v.mp4'],stdin=subprocess.PIPE);t=time.time();i=0
            while not await x.evaluate("window.OVER||0") and i<4000:
                await x.clock.run_for(33 if i%3 else 34);u=await x.evaluate("document.getElementById('film').toDataURL('image/jpeg',.93)");ff.stdin.write(base64.b64decode(u.split(',')[1]));i+=1
                if i%100==0:print(i,round(time.time()-t),flush=True)
            ff.stdin.close();ff.wait();print('frames',i)
        await b.close()
asyncio.run(main())
