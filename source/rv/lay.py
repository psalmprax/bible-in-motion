import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for w,h in((390,844),(1280,800)):
            x=await b.new_page(viewport={'width':w,'height':h});await x.goto('http://localhost:8128/index.html#gen-4');await x.wait_for_timeout(2500);await x.click('#play2');await x.wait_for_timeout(5000);await x.screenshot(path=f't/lay{w}.png')
        await b.close()
asyncio.run(main())
