import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',str(e)[:200]))
        await x.route('**/fonts.g*/**',lambda r:r.abort());await x.goto('http://localhost:8128/index.html');await x.wait_for_timeout(5000);await x.screenshot(path='g0.png');await x.click('#great');await x.wait_for_timeout(9000);await x.screenshot(path='g1.png');await x.click('#gmx');print('closed',await x.evaluate("document.getElementById('gm').hidden"));await x.evaluate("location.hash='#jos-6'");await x.reload();await x.wait_for_timeout(5000);await x.screenshot(path='g2.png');await x.set_viewport_size({'width':1280,'height':800});await x.wait_for_timeout(5000);await x.screenshot(path='g3.png');await b.close()
asyncio.run(main())
