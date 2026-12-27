import asyncio,base64,subprocess
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':360,'height':640});x.on('pageerror',lambda e:print('ERR',e));await x.goto('http://localhost:8127/');await x.wait_for_selector('#stage.in',timeout=60000)
        await x.evaluate("""()=>{film.off=1;const c=document.createElement('canvas');c.width=720;c.height=1280;const g=c.getContext('2d');window.shot=(i,a)=>{film.step(1/24);film.draw();g.drawImage(document.getElementById('c'),0,0,720,1280);const s=film.SC[i],G=g.createLinearGradient(0,820,0,1280);G.addColorStop(0,'#07090d00');G.addColorStop(1,'#07090dcc');g.fillStyle=G;g.fillRect(0,820,720,460);g.textAlign='center';g.shadowColor='#000c';g.shadowBlur=18;g.fillStyle='#fffaf0';g.font='700 46px Georgia,serif';const W=s[2].split(' '),L=[''];for(const w of W){if(g.measureText(L.at(-1)+' '+w).width>620)L.push(w);else L[L.length-1]+=(L.at(-1)?' ':'')+w}L.forEach((l,k)=>g.fillText(l,360,1120-(L.length-1-k)*56));g.fillStyle='#ffd98a';g.font='600 26px system-ui,sans-serif';g.fillText(s[3]+' · King James',360,1172);g.shadowBlur=0;g.fillStyle='rgba(7,9,13,'+a+')';g.fillRect(0,0,720,1280);return c.toDataURL('image/jpeg',.94)}}""")
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','Real-View-in-motion.mp4'],stdin=subprocess.PIPE);N=120
        for i in range(13):
            await x.evaluate(f"film.show({i})");await x.evaluate("film.size(720,1280)")
            for f in range(N):a=max(0,1-f/9,(f-N+10)/9);u=await x.evaluate(f"shot({i},{a:.2f})");ff.stdin.write(base64.b64decode(u.split(',')[1]))
            print(i,flush=True)
        ff.stdin.close();ff.wait();print('done');await b.close()
asyncio.run(main())
