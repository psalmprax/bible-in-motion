import asyncio,sys,base64,io
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    ks=sys.argv[2:]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':324,'height':576});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:900]) if m.type=='error' and '404' not in m.text else 0);im=[]
        for k in ks:
            await x.goto('about:blank');await x.goto('http://localhost:8127/#'+k);await x.wait_for_selector('#stage.in',timeout=60000);await x.evaluate("film.off=1;film.size(324,576)")
            for t in range(4):u=await x.evaluate("(()=>{for(let i=0;i<31;i++)film.step(1/30);film.draw();return document.getElementById('c').toDataURL('image/png')})()");im.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        n=len(im);c=min(n,8);o=Image.new('RGB',(c*324,576*-(-n//c)))
        for i,m in enumerate(im):o.paste(m,(i%c*324,i//c*576))
        o.save(sys.argv[1]);await b.close()
asyncio.run(main())
