import asyncio,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for name,kb,lat,cpu,W in(('slow, tapped at once',180,300,4,1000),('slow, after 12 s on home',180,300,4,12000)):
            c=await b.new_context(viewport={'width':360,'height':760},device_scale_factor=3,is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (Linux; Android 11; Pixel 4a) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36');x=await c.new_page();er=[];n=[0]
            x.on('pageerror',lambda e:er.append(str(e)));s=await c.new_cdp_session(x);await s.send('Network.enable');await s.send('Network.emulateNetworkConditions',{'offline':False,'latency':lat,'downloadThroughput':kb*1024/8*8/1 if False else kb*125,'uploadThroughput':kb*125});await s.send('Emulation.setCPUThrottlingRate',{'rate':cpu});s.on('Network.loadingFinished',lambda e:n.__setitem__(0,n[0]+e['encodedDataLength']))
            t=time.time();await x.goto('http://localhost:8124/pub/index.html',timeout=90000,wait_until='commit');await x.wait_for_function("document.getElementById('ttl')?.textContent",timeout=90000);a=time.time()-t
            await x.wait_for_timeout(W);await x.tap('#play1',timeout=60000);t=time.time();await x.wait_for_timeout(900);busy=await x.is_visible('#wait');await x.wait_for_selector('#story:not([hidden])',timeout=90000);q=time.time()-t
            await x.wait_for_timeout(9000);print(f"{name}: home in {a:.1f}s, story opens in {q:.1f}s, {n[0]/1e6:.1f} MB so far, errors {er}, showed loading {busy}, caption: {(await x.inner_text('#cap'))[:40]!r}");await x.screenshot(path=f'ph{cpu}.png');await c.close()
        await b.close()
asyncio.run(main())
