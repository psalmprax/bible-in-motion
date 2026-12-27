import asyncio
from playwright.async_api import async_playwright
from PIL import Image
import io
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':390,'height':780});x.on('pageerror',lambda e:print('ERR',e))
        S=[]
        await x.goto('http://localhost:8124/pub/index.html');await x.wait_for_timeout(1500)
        await x.click('#lg');await x.wait_for_timeout(300);S.append(await x.screenshot());await x.click('#langs [data-x]')
        N=await x.evaluate("Object.keys(LANGS??{}).length") if False else 0
        for l in 'yo sw tw ee ln lg sn ny ki luo om ig ha fr es pt de it ru ar hi vi tl en'.split():
            await x.click('#lg');await x.click(f'#lglist [data-l={l}]');await x.wait_for_timeout(500);print('  ',await x.inner_text('#home h1'),'|',await x.inner_text('#ref'),'|',await x.inner_text('#play1'));S.append(await x.screenshot()) if l in('fr','ar','ny') else 0;await x.click('#ways [data-lib=books]');await x.fill('#find','john 3:16');await x.wait_for_timeout(900);await x.click('#shelf button >> nth=0');await x.wait_for_timeout(1300)
            t=await x.inner_text('#read p >> nth=0');print(l,t[:90].replace('\n',' '))
            if l in('yo','fr','ar'):S.append(await x.screenshot())
            if l in('yo','ar'):await x.click('#play2');await x.wait_for_timeout(5000);print('  voice note:',await x.is_visible('#nov'),(await x.inner_text('#nov'))[:60]);S.append(await x.screenshot());await x.evaluate("document.getElementById('quit').click()")
            await x.evaluate("document.getElementById('back').click()");await x.click('#lib [data-x]')
        await x.click('#lg');await x.click('#lglist [data-l=yo]');await x.wait_for_timeout(500);await x.click('#ways [data-lib=stories]');await x.wait_for_timeout(300);S.append(await x.screenshot());await x.click('#lib .lang [data-lib=books]');await x.click('#shelf button >> nth=8');await x.wait_for_timeout(300);S.append(await x.screenshot());await x.fill('#find','joel 2:28-29');await x.wait_for_timeout(900);await x.click('#shelf button >> nth=0');await x.wait_for_timeout(1300);S.append(await x.screenshot());print('JOEL',await x.inner_text('#read'))
        I=[Image.open(io.BytesIO(s)) for s in S];o=Image.new('RGB',(390*len(I),780))
        for i,m in enumerate(I):o.paste(m,(390*i,0))
        o.save('lt.png');await b.close()
asyncio.run(main())
