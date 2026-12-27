import asyncio,sys,json
from playwright.async_api import async_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8124/pub/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':390,'height':844},accept_downloads=True,permissions=['clipboard-read','clipboard-write','microphone']);x=await c.new_page();x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' and '404' not in m.text and 'ERR_' not in m.text else None)
        S=lambda n:x.screenshot(path=f'p-{n}.png')
        await x.goto(U);await x.wait_for_timeout(3000);await S('home')
        await x.click('#tplans');await x.wait_for_timeout(300);await x.click('#mlist .list button >> nth=2');await x.wait_for_timeout(300);await S('plans')
        await x.click('#mlist h3:has-text("Psalms") ~ .list button >> nth=0');await x.wait_for_timeout(2500);print('plan opened',await x.inner_text('#where'));
        for _ in range(8):await x.keyboard.press('ArrowDown');await x.wait_for_timeout(60)
        print('plan state',await x.evaluate("localStorage['lb2-plans']"))
        await x.goto(U+'#jhn-3');await x.reload();await x.wait_for_timeout(3500)
        await x.click('#read p >> nth=2');await x.wait_for_timeout(1200);await x.click('#keep');await x.wait_for_timeout(300);await S('panel')
        await x.click('#vscol button >> nth=1');await x.click('#vsact button >> nth=0');await x.click('#vsact button >> nth=1');await x.fill('#vsnote','Born again <b>x</b>');await x.click('#vsref');await x.click('#vsact button >> nth=2');await x.wait_for_timeout(200);print('clip',await x.evaluate('navigator.clipboard.readText()'));await x.click('#vsx');await S('marked');print(await x.evaluate("localStorage['lb2-marks']"))
        await x.click('#keep');await x.click('#vsact button >> nth=4');await x.wait_for_selector('#out:not([hidden])',timeout=20000);await S('picture')
        async with x.expect_download() as d:await x.click('#outd')
        await (await d.value).save_as('p-card.jpg');await x.click('#outx')
        # record two verses with the browser's pretend microphone
        await x.click('#keep');await x.click('#vsact button >> nth=6');await x.wait_for_timeout(600);await S('rec')
        for _ in range(2):
            await x.click('#rdo');await x.wait_for_timeout(2600);await S('rec2');await x.click('#rdo');await x.wait_for_timeout(1200)
        print('recorded',await x.inner_text('#rcount'),await x.inner_text('#rref'));await x.click('#rprev');await x.wait_for_timeout(200);await x.click('#rplay');await x.wait_for_timeout(300);await x.click('#rx')
        await x.click('#read p >> nth=2');await x.wait_for_timeout(1200);await x.click('#play2');w=[]
        for _ in range(12):await x.wait_for_timeout(400);w.append(await x.evaluate("document.querySelector('#sref').textContent.split(':')[1]+'/'+(document.querySelector('#cap .now')?.textContent||'')"))
        print('voice drives words',w);await x.keyboard.press('Escape')
        await x.click('#read p >> nth=2',timeout=4000) if not print('S0',await x.evaluate("[...document.querySelectorAll('section,main,div[id]')].filter(e=>!e.hidden&&e.getClientRects().length).map(e=>e.id).join()")) else 0;print('S1',await x.evaluate("[...document.querySelectorAll('section,main,div[id]')].filter(e=>!e.hidden&&e.getClientRects().length).map(e=>e.id).join()"));await x.wait_for_timeout(1200)
        await x.click('#vid');await x.wait_for_timeout(300);await x.click('#mkopt button >> nth=0');await S('mk');await x.click('#mkgo');await x.wait_for_timeout(3000);await S('film')
        await x.wait_for_selector('#out:not([hidden])',timeout=90000);await S('out');print(await x.inner_text('#outi'))
        async with x.expect_download() as d:await x.click('#outd')
        await (await d.value).save_as('p-film.'+(await x.inner_text('#outi')).split(' ')[0].split('.')[-1]);await x.click('#outx')
        await x.click('#back');await x.click('[data-x=lib]');await x.click('#tmine');await x.wait_for_timeout(300);await S('mine');await x.click('#mine [data-m=voice]');await x.wait_for_timeout(400);await S('voice')
        await x.click('#mlist .list button');
        async with x.expect_download() as d:await x.click('#mlist .main')
        await (await d.value).save_as('p.bimvoice')
        await x.click('#mlist .soft');await x.click('#mlist .soft');await x.wait_for_timeout(500);print('after remove',await x.locator('#mlist .list button').count())
        async with x.expect_file_chooser() as f:await x.click('#mlist .soft')
        await (await f.value).set_files('p.bimvoice');await x.wait_for_timeout(800);print('toast',await x.inner_text('#toast'),await x.inner_text('#mlist .list'))
        async with x.expect_file_chooser() as f:await x.click('#mlist .soft')
        await (await f.value).set_files('p-card.jpg');await x.wait_for_timeout(500);print('bad file:',await x.inner_text('#toast'))
        await x.click('#mine [data-m=verses]')
        async with x.expect_download() as d:await x.click('#mlist .soft >> nth=0')
        await (await d.value).save_as('p-backup.json');await x.evaluate("localStorage.removeItem('lb2-marks')");await x.goto(U.split('#')[0]+'?z');await x.wait_for_timeout(2500);await x.click('#tmine')
        async with x.expect_file_chooser() as f:await x.click('#mlist .soft >> nth=1')
        await (await f.value).set_files('p-backup.json');await x.wait_for_timeout(500);print('restore:',await x.inner_text('#toast'),await x.inner_text('#mlist .list'))
        await b.close()
asyncio.run(main())
