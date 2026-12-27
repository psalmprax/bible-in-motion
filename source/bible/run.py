import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':844});x.on('pageerror',lambda e:print('ERR',e));x.on('response',lambda r:print('BAD',r.status,r.url) if r.status>399 and 'google' not in r.url else None)
        await x.goto('http://localhost:8124/pub/index.html');await x.wait_for_timeout(2000);await x.evaluate("(()=>{const s=E_=0})()") if False else None
        # play verse 49 at reading pace and log each beat against the caption
        await x.evaluate("localStorage.setItem('lb2-mute','false')");await x.click('#ways [data-lib=stories]');await x.fill('#find','goliath');await x.wait_for_timeout(400);await x.click('#shelf button:has-text("David and Goliath")');await x.wait_for_timeout(2500);print('open',await x.inner_text('#sref'))
        for _ in range(17):await x.click('#next');await x.wait_for_timeout(120)
        print(await x.inner_text('#sref'))
        for i in range(16):
            await x.wait_for_timeout(1100);print(f'{(i+1)*1.1:.1f}',await x.inner_text('#sref'),'|',await x.evaluate("[...document.querySelectorAll('#cap .now')].map(e=>e.textContent).join()"),end=' ; ')
            if i in(5,8,12,14):await x.screenshot(path=f'r{i}.png')
        print();await x.goto('http://localhost:8124/pub/index.html#mat-28');await x.reload();await x.wait_for_timeout(3000);await x.screenshot(path='rr.png');print(await x.inner_text('#where'));await b.close()
asyncio.run(main())
