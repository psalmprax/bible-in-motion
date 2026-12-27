import asyncio,io,sys,base64
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
# act.py out book.ch v v v… : every beat, five moments
async def main():
    out,bc,*vs=sys.argv[1:];b_,c=bc.split('.');TS=[4.5];rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':432,'height':768});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:900]) if m.type=='error' and '404' not in m.text else None)
        await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:432px!important;height:768px!important}');await x.wait_for_timeout(1500);await x.evaluate("E.rest(true)")
        for v in vs:
            n=await x.evaluate(f"ACTS['{bc}'][{v}].length")
            for k in range(n):
                await x.evaluate(f"(async()=>{{const z=ACTS['{bc}'][{v}][{k}][1];E.soon(z);for(let i=0;i<60;i++){{E.show(z);if(E.ready)break;await new Promise(r=>setTimeout(r,50))}};await new Promise(r=>setTimeout(r,350));for(let i=0;i<8;i++)E.tick(.034);E.show(z);E.shot({v})}})()")
                im=[]
                for i,t in enumerate(TS):
                    u=await x.evaluate(f"(()=>{{E.tick({t});return document.getElementById('c').toDataURL('image/jpeg',.9)}})()");a=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));im.append(a)
                a.save('/home/claude/real/old_%s_%s_%d.png'%(bc.replace('.',''),v,k));rows.append(im)
        o=Image.new('RGB',(3*(3*195+10),280*-(-len(rows)//3)))
        for r,im in enumerate(rows):
            for i,a in enumerate(im):o.paste(a,((r%3)*595+i*195,r//3*280))
        o.save(out);await b.close()
asyncio.run(main())
