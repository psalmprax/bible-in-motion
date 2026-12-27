import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for n,(w,h,play) in enumerate(((1280,760,0),(390,760,1),(390,760,0))):
            x=await b.new_page(viewport={'width':w,'height':h});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:300]) if 'ERROR:' in m.text else None)
            if n!=1: await x.emulate_media(reduced_motion='reduce')
            await x.goto('file:///home/claude/app/index.html',wait_until='domcontentloaded');await x.wait_for_timeout(900)
            if play: await x.click('#play');await x.wait_for_timeout(4500)
            await x.screenshot(path=f'z{n}.png')
        await b.close()
asyncio.run(main())
from PIL import Image
o=Image.new('RGB',(2060,760))
for i,X in enumerate((0,1280,1670)):o.paste(Image.open(f'z{i}.png'),(X,0))
o.save('z.png')
