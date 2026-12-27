import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for l in(0,1,0,1):
            x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:600]) if m.type=='error' and '404' not in m.text else None);await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:390px!important;height:844px!important}');await x.wait_for_timeout(1200)
            print('lite',l,await x.evaluate("async l=>{E.lite=l;const z={m:'dawn',x:{mtn:.6,ground:1,bloom:.7},s:{crowd:[-.1,-.115,.3],camel:[.1,-.1,.24]}};return E.bench(z,5)}",l));await x.close()
        await b.close()
asyncio.run(main())
