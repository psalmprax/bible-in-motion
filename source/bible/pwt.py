import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        c=await p.chromium.launch_persistent_context('/tmp/pw1',headless=True,viewport={'width':390,'height':844},args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        x=await c.new_page();bad=[];x.on('pageerror',lambda e:print('ERR',e));x.on('requestfailed',lambda r:bad.append(r.url));x.on('response',lambda r:bad.append((r.status,r.url)) if r.status>399 else None)
        await x.goto('http://localhost:8124/pwa/');await x.evaluate("navigator.serviceWorker.ready.then(()=>1)");await x.wait_for_timeout(3000)
        s=await c.new_cdp_session(x);print('install errors',(await s.send('Page.getInstallabilityErrors')));m=await s.send('Page.getAppManifest');print('manifest errors',m['errors'])
        print('saved MB',await x.evaluate("navigator.storage.estimate().then(e=>(e.usage/1e6).toFixed(1))"),'bad',bad[:4]);bad.clear()
        await c.set_offline(True);await x.goto('http://localhost:8124/pwa/#exo-14');await x.reload();await x.wait_for_timeout(3500);print('offline title:',await x.title(),'|',await x.inner_text('#where'),'|',(await x.inner_text('#read p'))[:60],bad[:4])
        await x.click('#play2');await x.wait_for_timeout(4000);await x.screenshot(path='pwa1.png');await c.set_offline(False)
        await x.evaluate("localStorage.setItem('lb2-lang','\"ig\"')");await x.goto('http://localhost:8124/pwa/#jhn-3');await x.reload();await x.wait_for_timeout(3500);await x.screenshot(path='pwa2.png');print('fonts',await x.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight).join()"));await c.close()
asyncio.run(main())
