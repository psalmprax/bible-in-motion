import asyncio,base64,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e))
        await x.goto('http://localhost:8125/');await x.wait_for_timeout(4000);await x.screenshot(path='v_ui.png');await x.evaluate("film.off=1")
        for w,h in((360,640),(540,960)):print(w,h,'ms per picture, processor only:',await x.evaluate(f"(()=>{{film.size({w},{h});const g=document.getElementById('c').getContext('webgl2'),px=new Uint8Array(4);film.draw();g.readPixels(0,0,1,1,6408,5121,px);const t=performance.now();for(let i=0;i<20;i++){{film.step(.03);film.draw();g.readPixels(0,0,1,1,6408,5121,px)}}return ((performance.now()-t)/20).toFixed(1)}})()"))
        await x.evaluate("film.size(720,1280)");ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','Real-View-test-shot.mp4'],stdin=subprocess.PIPE)
        for i in range(450):
            v=0 if i<210 else min(100,(i-210)/1.2);u=await x.evaluate(f"(document.getElementById('tod').value={v},film.step(1/30),film.draw(),document.getElementById('c').toDataURL('image/jpeg',.95))");ff.stdin.write(base64.b64decode(u.split(',')[1]))
        ff.stdin.close();ff.wait();await b.close()
asyncio.run(main())
