import asyncio,io,sys,base64
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
# act.py out book.ch v v v… : every beat, five moments
async def main():
    out,bc,*vs=sys.argv[1:];b_,c=bc.split('.');TS=[.5,.8,.9,1.2,2.2];rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':195,'height':422});x.on('pageerror',lambda e:print('ERR',e));x.on('console',lambda m:print(m.text[:900]) if m.type=='error' and '404' not in m.text else None)
        await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:195px!important;height:422px!important}');await x.wait_for_timeout(1500);await x.evaluate("E.rest(true)")
        for v in vs:
            n=await x.evaluate(f"ACTS['{bc}'][{v}].length")
            for k in range(n):
                await x.evaluate(f"(async()=>{{const z=ACTS['{bc}'][{v}][{k}][1];E.soon(z);for(let i=0;i<60;i++){{E.show(z);if(E.ready)break;await new Promise(r=>setTimeout(r,50))}};await new Promise(r=>setTimeout(r,350));for(let i=0;i<8;i++)E.tick(.034);E.show(z);E.shot({v})}})()")
                im=[]
                for i,t in enumerate(TS):
                    u=await x.evaluate(f"(()=>{{E.tick({t});return document.getElementById('c').toDataURL('image/jpeg',.9)}})()");a=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).resize((195,422)).crop((0,70,195,350));ImageDraw.Draw(a).text((4,4),f'v{v}.{k} {sum(TS[:i+1]):.1f}s',fill='white');im.append(a)
                rows.append(im)
        o=Image.new('RGB',(2*(5*195+10),280*-(-len(rows)//2)))
        for r,im in enumerate(rows):
            for i,a in enumerate(im):o.paste(a,((r%2)*(985)+i*195,r//2*280))
        o.save(out);await b.close()
asyncio.run(main())
