import sys,asyncio
from playwright.async_api import async_playwright
async def main():
    jobs=sys.argv[2:];w,h=map(int,sys.argv[1].split('x'))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':w,'height':h})
        pg.on('console',lambda m:print('LOG',m.text[:600]));pg.on('pageerror',lambda e:print('ERR',e))
        await pg.emulate_media(reduced_motion='reduce')
        await pg.goto('file:///home/claude/app/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(1200)
        for j in jobs:
            if j=='atlas':
                d=await pg.evaluate("(()=>{const c=document.createElement('canvas');c.width=1024;c.height=768;const g=c.getContext('2d');g.fillStyle='#8899aa';g.fillRect(0,0,1024,768);g.drawImage(__t.AT,0,0,1024,768);return c.toDataURL()})()")
                import base64;open('s_atlas.png','wb').write(base64.b64decode(d.split(',')[1]));continue
            k,i=j.split(':');await pg.evaluate(f"__t.shot('{k}',{int(i)-1})");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f's_{k[:2]}{i}_{w}.png')
        await b.close()
asyncio.run(main())
