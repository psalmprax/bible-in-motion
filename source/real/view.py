import asyncio,sys,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.type,m.text[:500]) if m.type=='error' else 0)
        await x.goto('http://localhost:8125/');await x.wait_for_timeout(5000);print(await x.inner_text('#cap'));await x.screenshot(path='v_ui.png');await x.evaluate("film.off=1;film.size(432,768)")
        async def g(n,js):
            await x.evaluate(js+";film.step(.01);film.draw()");u=await x.evaluate("(film.draw(),document.getElementById('c').toDataURL('image/png'))");open(n,'wb').write(base64.b64decode(u.split(',')[1]))
        await g('v0.png',"1");await g('v1.png',"for(let i=0;i<25;i++)film.step(.04)");await g('v2.png',"for(let i=0;i<25;i++)film.step(.04)");await g('v3.png',"document.getElementById('tod').value=100;for(let i=0;i<60;i++)film.step(.04)");await b.close()
asyncio.run(main())
