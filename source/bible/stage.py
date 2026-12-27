import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
async def main():
    out=sys.argv[1];J=sys.argv[2:]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':300,'height':460});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:500]) if m.type=='error' and '404' not in m.text else None)
        await x.emulate_media(reduced_motion='reduce');await x.goto('http://localhost:8124/stage.html');await x.wait_for_timeout(1200)
        c=8;r=-(-len(J)//c);o=Image.new('RGB',(300*c,460*r))
        for i,j in enumerate(J):
            q=j.split('.');s=await x.evaluate(f"at('{q[0]}',{q[1]},{q[2]})");await x.wait_for_timeout(250);im=Image.open(io.BytesIO(await x.screenshot()));ImageDraw.Draw(im).text((6,444),j+' '+s,fill='white');o.paste(im,(i%c*300,i//c*460))
        o.save(out);await b.close()
asyncio.run(main())
