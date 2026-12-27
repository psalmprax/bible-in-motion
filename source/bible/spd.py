import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for n in('engine_prev.js','engine.js'):
            x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));await x.route('**/site/engine.js',lambda r,q,n=n:r.fulfill(path=n,content_type='text/javascript'));await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:390px!important;height:844px!important}');await x.wait_for_timeout(1500)
            z="{m:'day',x:{mtn:.6,ground:1,bloom:.7},s:{crowd:[-.1,-.115,.3],camel:[.1,-.1,.24],king:[.02,-.09,.2]}}"
            print(n,await x.evaluate(f"(async()=>{{E.show({z},true);await new Promise(r=>setTimeout(r,1500));return E.bench({z},6)}})()"));await x.close()
        await b.close()
asyncio.run(main())
