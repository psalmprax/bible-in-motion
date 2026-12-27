import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        async def pg(w,h,red=True):
            x=await b.new_page(viewport={'width':w,'height':h});x.on('pageerror',lambda e:print('ERR',e))
            if red: await x.emulate_media(reduced_motion='reduce')
            await x.goto('file:///home/claude/app/index.html',wait_until='domcontentloaded');await x.wait_for_timeout(900);return x
        a=await pg(1280,760)
        for i,(k,n) in enumerate((('psalm-23',1),('jonah-1',3))):
            await a.evaluate(f"__t.shot('{k}',{n-1})");await a.wait_for_timeout(300);await a.screenshot(path=f'w{i}.png')
        await a.evaluate("__t.shot('jonah-1',16)");await a.click('#play');await a.wait_for_timeout(2500);await a.screenshot(path='w2.png');await a.close()
        a=await pg(720,900);await a.click('#mem');await a.wait_for_timeout(300);await a.screenshot(path='p0.png')
        print('hidden',await a.evaluate("document.querySelectorAll('.hid').length"),'overflow',await a.evaluate("document.documentElement.scrollWidth"));await a.close()
        a=await pg(360,740);await a.screenshot(path='p1.png')
        print('360 dock right',await a.evaluate("[...document.querySelectorAll('header button,#dock>*')].map(e=>Math.round(e.getBoundingClientRect().right)).join()"));await a.close()
        a=await pg(390,844,False)   # motion on: real run
        await a.click('nav [data-b=jonah-1]');await a.evaluate("__t.go(3)");await a.click('#play');await a.wait_for_timeout(5000);await a.screenshot(path='p2.png')
        r0=await a.inner_text('#ref');await a.click('#next');await a.wait_for_timeout(300);r1=await a.inner_text('#ref')
        await a.click('#hold');c=await a.inner_text('#cap');await a.wait_for_timeout(1500);print(r0,'->',r1,'paused same',c==await a.inner_text('#cap'))
        await a.click('#hold');await a.wait_for_timeout(2500);print('moves',c!=await a.inner_text('#cap') or await a.locator('#cap .done').count()>0)
        await a.click('#close');await a.wait_for_timeout(800);print('back at',await a.inner_text('#where'),'gl',await a.evaluate('__t.err'))
        await a.mouse.move(200,650);await a.mouse.wheel(0,500);await a.wait_for_timeout(900);print('scroll to',await a.inner_text('#where'))
        await a.click('nav [data-b=psalm-23]');await a.click('#play');
        for _ in range(60):
            await a.wait_for_timeout(1000)
            if (await a.inner_text('#ref'))!='Psalm 23:1': break
        print('auto-advance',await a.inner_text('#ref'));await b.close()
asyncio.run(main())
