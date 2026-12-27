import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for w,h in((360,640),(1280,800)):
            x=await b.new_page(viewport={'width':w,'height':h});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:300]) if m.type=='error' and '404' not in m.text else 0)
            await x.goto('http://localhost:8126/');await x.wait_for_selector('#stage.in',timeout=60000);await x.wait_for_timeout(900);await x.screenshot(path=f'u{w}.png');seen=[]
            for i in range(13):
                await x.click('#nx');await x.wait_for_function(f"document.querySelector('#stage.in')&&location.hash=='#'+film.SC[{(i+1)%13}][0]",timeout=60000);seen.append(await x.inner_text('#s1'));
                if w==360 and i in(3,9):await x.wait_for_timeout(700);await x.screenshot(path=f'u{w}_{i}.png')
            print(w,len(seen),seen[-1]);await x.click('#cmp');await x.wait_for_timeout(700);await x.screenshot(path=f'u{w}_c.png');await x.click('#cmp');await x.click('#all');await x.wait_for_timeout(11500);print('auto',await x.inner_text('#s1'))
        await b.close()
asyncio.run(main())
from PIL import Image
o=Image.new('RGB',(1440+1024,640))
for i,f in enumerate(('u360.png','u360_3.png','u360_9.png','u360_c.png')):o.paste(Image.open(f).convert('RGB'),(i*360,0))
o.paste(Image.open('u1280.png').convert('RGB').resize((1024,640)),(1440,0));o.save('w.png')
