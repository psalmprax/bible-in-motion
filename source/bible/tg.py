import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e))
        U='http://localhost:8124/pub/index.html';t=lambda s:x.inner_text(s)
        await x.goto(U);await x.wait_for_timeout(1500);await x.click('#more');await x.click('#ver');print(await t('#ver'));await x.click('#info [data-x]');await x.goto(U+'#psa-23');await x.wait_for_timeout(2000);print(await t('#read p'))
        await x.evaluate("document.getElementById('ver').click()");await x.wait_for_timeout(1500);print(await t('#read p'));await x.goto(U+'#rom-16');await x.wait_for_timeout(1500);print(await x.evaluate("[document.querySelectorAll('#read p').length,document.querySelector('#read p:nth-child(27)').textContent.slice(0,60)]"))
        await x.evaluate("localStorage.setItem('lb2-lang','\"ha\"');localStorage.setItem('lb2-under','false')");await x.goto(U+'#amo-4');await x.reload();await x.wait_for_timeout(2000);print(await t('#read p:nth-child(4)'));await x.evaluate("document.getElementById('und').click()");await x.wait_for_timeout(1500);print(await t('#read p:nth-child(4)'));await b.close()
asyncio.run(main())
