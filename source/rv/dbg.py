import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page();x.on('pageerror',lambda e:print('ERR',str(e)[:400]));x.on('console',lambda m:print('LOG',m.type,m.text[:1500]));x.on('response',lambda r:print(r.status,r.url[-50:]))
        await x.route('**/fonts.g*/**',lambda r:r.abort());await x.goto('http://localhost:8128/');await x.wait_for_timeout(5000);print(await x.evaluate("[typeof Engine,typeof direct,typeof E,document.readyState]"));await b.close()
asyncio.run(main())
