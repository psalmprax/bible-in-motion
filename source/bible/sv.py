import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=await b.new_context(viewport={'width':390,'height':780});x=await c.new_page();x.on('pageerror',lambda e:print('ERR',e))
        await x.goto('http://localhost:8124/pwa/index.html');await x.wait_for_timeout(9000);await x.reload();await x.wait_for_timeout(2500)
        await x.click('#lg');await x.click('#lglist [data-l=yo]');await x.wait_for_timeout(800);await x.click('#lg');await x.wait_for_timeout(500);print(await x.inner_text('#savel'));await x.click('#savel');await x.wait_for_timeout(6000);print(await x.inner_text("#savel"))
        await c.set_offline(True);await x.reload();await x.wait_for_timeout(3000);print('offline:',await x.inner_text('#home h1'));await x.goto('http://localhost:8124/pwa/index.html#mal-3');await x.wait_for_timeout(2500);print((await x.inner_text('#read p >> nth=0'))[:80]);await b.close()
asyncio.run(main())
