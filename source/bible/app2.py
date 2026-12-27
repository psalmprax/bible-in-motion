import asyncio,json
from playwright.async_api import async_playwright
U='http://localhost:8124/site/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for (w,h) in [(390,844)]:
            c=await b.new_context(viewport={'width':w,'height':h});x=await c.new_page();x.on('pageerror',lambda e:print('ERR',w,e))
            await x.goto(U);await x.wait_for_timeout(3500)
            ov=lambda: x.evaluate("document.documentElement.scrollWidth>innerWidth||[...document.querySelectorAll('.sheet:not([hidden]),#home,#dock')].some(e=>e.offsetParent!==null&&e.scrollWidth>e.clientWidth+1)")
            n=f'a{w}-';await x.screenshot(path=n+'home.png');r=[await ov()]
            await x.click('#ways [data-lib=stories]');await x.wait_for_timeout(300);await x.screenshot(path=n+'lib.png');r.append(await ov())
            await x.fill('#find','john 3:16');await x.wait_for_timeout(300);r.append(await x.evaluate("document.querySelector('#shelf button').textContent"))
            await x.fill('#find','lions');await x.wait_for_timeout(3500);r.append(await x.evaluate("[document.querySelectorAll('#shelf button').length,document.querySelector('#shelf p').textContent]"));await x.screenshot(path=n+'find.png')
            await x.fill('#find','');await x.click('#lib .lang [data-lib=books]');await x.click('#shelf button:has-text("Daniel")');await x.wait_for_timeout(200);await x.screenshot(path=n+'chap.png');await x.click('.nums button:nth-child(6)');await x.wait_for_timeout(2500);await x.screenshot(path=n+'read.png');r.append(await x.inner_text('#where'))
            await x.keyboard.press('ArrowDown');await x.wait_for_timeout(1200);r.append(await x.evaluate("[...document.querySelectorAll('#read p')].findIndex(p=>p.classList.contains('on'))"))
            await x.click('#mem');await x.screenshot(path=n+'mem.png');r.append(await ov());await x.click('#mem')
            await x.click('#play2');await x.wait_for_timeout(5000);await x.screenshot(path=n+'story.png')
            a=await x.inner_text('#sref');await x.click('#next');await x.wait_for_timeout(300);r+= [a,await x.inner_text('#sref')]
            await x.click('#mute');await x.click('#quit');await x.wait_for_timeout(300);await x.click('#back');await x.wait_for_timeout(300);await x.click('[data-x=lib]')
            await x.click('#top [data-l=ig]');await x.click('#read1');await x.wait_for_timeout(2000);await x.screenshot(path=n+'ig.png');r.append((await x.inner_text('#read p'))[:50])
            print(w,r);await c.close()
        # hash link, last chapter end card, offline text
        x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));await x.goto(U+'#rev-22');await x.wait_for_timeout(3000);print('hash',await x.inner_text('#where'));
        for _ in range(20):await x.keyboard.press('ArrowDown')
        await x.click('#play2');await x.wait_for_timeout(300)
        for _ in range(3):
            if await x.is_visible('#next'):await x.click('#next')
        print('end',await x.inner_text('#nt') if await x.is_visible('#after') else 'no after');await x.screenshot(path='a-after.png');print('fps',await x.evaluate('0'))
        await b.close()
asyncio.run(main())
