import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':180,'height':320},accept_downloads=True);x=await c.new_page();x.on('pageerror',lambda e:print('ERR',e))
        s=open('plus.js').read().replace("tall:[720,1280]","tall:[144,256]")
        await x.route('**/plus.js',lambda r:r.fulfill(body=s,content_type='text/javascript'))
        await x.goto('http://localhost:8124/pub/index.html#exo-3');await x.wait_for_timeout(4000)
        await x.evaluate("()=>{const p=document.querySelectorAll('#read p')[1];p.click()}");await x.wait_for_timeout(800);await x.evaluate("document.getElementById('vid').click();document.querySelectorAll('#mkopt button')[0].click();document.getElementById('mkgo').click()")
        await x.wait_for_selector('#out:not([hidden])',timeout=90000);print(await x.inner_text('#outi'))
        async with x.expect_download() as d:await x.evaluate("document.getElementById('outd').click()")
        await (await d.value).save_as('vt.webm');await b.close()
asyncio.run(main())
