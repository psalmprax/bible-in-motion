import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for sc in("{m:'day',x:{mtn:.6,ground:1,bloom:.7},s:{}}","{m:'day',x:{room:1,ground:0,mtn:0},s:{king:[0,-.09,.2]}}"):
          for n in('engine_prev.js','engine.js'):
            x=await b.new_page(viewport={'width':390,'height':844});await x.route('**/site/engine.js',lambda r,q,n=n:r.fulfill(path=n,content_type='text/javascript'));await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:390px!important;height:844px!important}');await x.wait_for_timeout(1200);print(n,await x.evaluate(f"E.bench({sc},5)"));await x.close()
        await b.close()
asyncio.run(main())
