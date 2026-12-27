import asyncio,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=await b.new_context(viewport={'width':1280,'height':800},offline=True);x=await c.new_page();x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.type,m.text[:160]) if m.type in('error','warning') and 'GPU stall' not in m.text else 0);x.on('requestfailed',lambda r:print('FAIL',r.url[:90]))
        t=time.time();await x.goto('file:///home/claude/app/Bible-in-Motion.html');await x.wait_for_function("document.getElementById('ttl').textContent");print('opened in %.1fs'%(time.time()-t));await x.wait_for_timeout(5000);await x.screenshot(path='s1.png')
        for l in 'yo ig ha sw tw ee ln lg sn ny ki luo om fr es pt de it ru ar hi vi tl'.split():
            await x.click('#lg');await x.click(f'#lglist [data-l={l}]');await x.wait_for_timeout(350);await x.click('#read1');await x.wait_for_timeout(500);assert await x.locator('#read p').count()>3,l;await x.evaluate("document.getElementById('back').click()");await x.click('#lib [data-x]')
        print('24 languages read');await x.click('#lg');await x.click('#lglist [data-l=yo]');await x.click('#ways [data-lib=stories]');await x.fill('#find','goliati');await x.wait_for_timeout(500);await x.click('#shelf button >> nth=0');await x.wait_for_timeout(3000)
        if await x.is_visible('#nov'):await x.click('#novok')
        await x.wait_for_timeout(5000);print(await x.inner_text('#sref'),await x.inner_text('#cap'));await x.screenshot(path='s2.png');await x.reload();await x.wait_for_timeout(2500);print('remembers language:',await x.inner_text('#lgn'));await b.close()
asyncio.run(main())
