"""shots.py out.png WxH ref ref ... : draws verses with the real engine, straight from the page"""
import asyncio,sys,base64,io
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
out,sz=sys.argv[1:3];W,H=map(int,sz.split('x'));R=sys.argv[3:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=await b.new_page(viewport={'width':W,'height':H});x.on('pageerror',lambda e:print('ERR',str(e)[:300]));x.on('console',lambda m:print('LOG',m.text[:600]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);x.on('requestfailed',lambda r:print('MISS',r.url[-40:]))
        await x.route('**/fonts.g*/**',lambda r:r.abort());await x.goto('http://localhost:8128/t.html');await x.wait_for_function('typeof E!="undefined"&&typeof direct!="undefined"',timeout=20000);T=[]
        for r in R:
            r0=r;k_=0
            if '#' in r:r,k_=r.split('#')
            b_,cv,*t=r.split('.',2)if r.count('.')>1 else r.split('.')+[];
            i=await x.evaluate("""async([b,c,v,t,k])=>{const st=await(await fetch('text/stage.json')).json();const D=direct(b,c,st[b][c-1],E.FIG);const z=D[v-1][k][1];E.rest(true);E.cinema(true);E.fix(%d,%d);E.show(z,true);for(let k=0;k<100&&!E.ready;k++)await new Promise(r=>setTimeout(r,100));const w=E.where;E.show(z,true);E.tick(.05);E.tick(t);return[E.canvas.toDataURL('image/jpeg',.9),JSON.stringify([w,Object.keys(z.s),z.m]),E.ready]}"""%(W,H),[b_,int(cv.split(':')[0]),int(cv.split(':')[1]),float(t[0]) if t else 1.5,int(k_)]);T.append(Image.open(io.BytesIO(base64.b64decode(i[0].split(',')[1]))));print(r0,i[1],i[2],flush=True)
        n=min(len(T),(20 if W<200 else 6) if W<H else 3);rw=-(-len(T)//n);O=Image.new('RGB',(W*n,H*rw))
        for i,t in enumerate(T):O.paste(t,(i%n*W,i//n*H))
        O.save(out);await b.close()
asyncio.run(main())
