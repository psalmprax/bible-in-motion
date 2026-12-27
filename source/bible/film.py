import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
async def main():
    out=sys.argv[1];J=sys.argv[2:];TS=[0.8,.8,.8,.8,1.2,2,3,4]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':300,'height':460});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:900]) if m.type=='error' and '404' not in m.text else None)
        await x.goto('http://localhost:8124/stage.html');await x.wait_for_timeout(1500);o=Image.new('RGB',(300*len(TS),460*len(J)))
        for r,j in enumerate(J):
            q=j.split('.');sh=int(q[3]) if len(q)>3 else 0
            await x.evaluate(f"(async()=>{{E.rest(false);await at('{q[0]}',{q[1]},{q[2]});const z=direct('{q[0]}',{q[1]},TT['{q[0]}'][{q[1]}-1],E.FIG)[{q[2]}-1][0][1];E.show({{m:z.m,x:z.x}},true);E.rest(true);E.show(z);E.shot({sh});window.Z=z;E.soon(z)}})()");await x.wait_for_timeout(500)
            await x.evaluate("(()=>{for(let i=0;i<8;i++)E.tick(.034);E.show({m:Z.m,x:Z.x},true);for(let i=0;i<4;i++)E.tick(.034);E.show(Z)})()")
            for i,t in enumerate(TS):
                u=await x.evaluate(f"(()=>{{E.tick({t});return document.getElementById('c').toDataURL('image/jpeg',.9)}})()");import base64
                im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).resize((300,460));ImageDraw.Draw(im).text((6,6),f'{j} +{sum(TS[:i+1]):.1f}s',fill='white');o.paste(im,(i*300,r*460))
        o.save(out);await b.close()
asyncio.run(main())
