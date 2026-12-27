import asyncio,io,sys,base64
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
# bfilm.py out book.ch v v … : each verse as the app plays it, one picture per moment near its middle and end
async def main():
    out,bc,*vs=sys.argv[1:];bk,c=bc.split('.');rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':195,'height':422});x.on('pageerror',lambda e:print('ERR',e))
        await x.goto('http://localhost:8124/stage.html');await x.add_style_tag(content='canvas{width:195px!important;height:422px!important}');await x.add_script_tag(url='beats.js');await x.wait_for_timeout(1200)
        await x.evaluate(f"(async()=>{{E.rest(true);E.cinema(true);BEATS=await(await fetch('text/beats.json')).json();const S=await(await fetch('text/stage.json')).json(),i=[...Array(10).keys()];for(const k of i){{const r=await fetch('text/kj'+k+'.json');if(!r.ok)continue;const t=await r.json();if(t['{bk}'])window.KJ=t['{bk}'][{c}-1]}}window.D=direct('{bk}',{c},S['{bk}'][{c}-1],E.FIG)}})()")
        for v in vs:
            v=int(v);B=await x.evaluate(f"(()=>{{window.Q=enliven([...D[Math.min({v},D.length)-1]],'{bk}',{c},{v}-1,KJ[{v}-1],E.FIG);return Q.map(q=>[KJ[{v}-1].split(' ').slice(Math.round(q[0]*KJ[{v}-1].split(' ').length)).slice(0,3).join(' '),q[1].k?.[0]||'',JSON.stringify(q[1].a||'')])}})()")
            print(v,B);im=[]
            for k in range(len(B)):
                await x.evaluate(f"(async()=>{{const z=Q[{k}][1];E.soon(z);for(let i=0;i<80;i++){{E.show(z);if(E.ready)break;await new Promise(r=>setTimeout(r,50))}};E.show(z);{'E.shot('+str(v)+');' if k==0 else ''}}})()")
                for t in ([2.6] if k==0 else [1.2,1.8]):
                    u=await x.evaluate(f"(()=>{{E.tick({t});return document.getElementById('c').toDataURL('image/jpeg',.9)}})()");a=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).resize((195,422)).crop((0,70,195,350));ImageDraw.Draw(a).text((4,4),f'{v}.{k} {B[k][0]} [{B[k][1]}]',fill='white');im.append(a)
            rows.append(im)
        o=Image.new('RGB',(max(map(len,rows))*195,280*len(rows)))
        for r,im in enumerate(rows):
            for i,a in enumerate(im):o.paste(a,(i*195,r*280))
        o.save(out);await b.close()
asyncio.run(main())
